#!/usr/bin/env python3
"""Leakage-safe FPL forecasts, legal squad selection, and one-transfer advice."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import subprocess
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path
from typing import Iterable

os.environ.setdefault("LOKY_MAX_CPU_COUNT", "1")

import numpy as np
import pandas as pd
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix
from scipy.stats import spearmanr
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingRegressor, VotingRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.pipeline import make_pipeline

if __package__:
    from .match_features import WORKLOAD_COLUMNS, build_match_features, load_match_data
    from .player_availability import availability_for_gameweek, estimate_return_availability
else:
    from match_features import WORKLOAD_COLUMNS, build_match_features, load_match_data
    from player_availability import availability_for_gameweek, estimate_return_availability

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
TRAIN_SEASON = "2025-2026"
MODEL_VERSION = "v3-snapshot-availability"
DECISION_POLICY_VERSION = "review-v1"
HORIZON_WEIGHTS = (1.0, 0.9, 0.8, 0.7, 0.6)
LAG_WINDOWS = (3, 5)
RECENT_EWM_ALPHA = 0.35
RECENT_EWM_METRICS = ("event_points", "minutes", "starts", "expected_goal_involvements")
POSITION_COUNTS = {
    "Goalkeeper": 2,
    "Defender": 5,
    "Midfielder": 5,
    "Forward": 3,
}
LINEUP_LIMITS = {
    "Goalkeeper": (1, 1),
    "Defender": (3, 5),
    "Midfielder": (2, 5),
    "Forward": (1, 3),
}
UNAVAILABLE = {"i", "u", "s"}
RAW_METRICS = (
    "event_points",
    "minutes",
    "starts",
    "goals_scored",
    "assists",
    "clean_sheets",
    "bonus",
    "bps",
    "expected_goals",
    "expected_assists",
    "expected_goal_involvements",
    "expected_goals_conceded",
    "influence",
    "creativity",
    "threat",
    "ict_index",
    "saves",
    "defensive_contribution",
)
LAG_COLUMNS = tuple(f"{metric}_lag{window}" for metric in RAW_METRICS for window in LAG_WINDOWS)
RECENT_COLUMNS = ("minutes_lag1",) + tuple(f"{metric}_ewm" for metric in RECENT_EWM_METRICS)
SET_PIECE_COLUMNS = ("penalties_order", "corners_and_indirect_freekicks_order", "direct_freekicks_order")
RATE_METRICS = ("expected_goals", "expected_assists", "defensive_contribution", "saves")
FORM_COLUMNS = (
    "appearance_rate", "sixty_minute_rate", "minutes_when_playing", "rate_minutes",
    *[f"{metric}_per90" for metric in RATE_METRICS],
    *[f"{column}_lag1" for column in SET_PIECE_COLUMNS],
)
BASE_MODEL_COLUMNS = LAG_COLUMNS + RECENT_COLUMNS + (
    "history_count",
    "cold_start",
    "now_cost",
    "availability",
    "fixture_count",
    "home_share",
    "team_elo",
    "opponent_elo",
    "elo_diff",
    "promoted_elo_fallback",
    "position_goalkeeper",
    "position_defender",
    "position_midfielder",
    "position_forward",
)
MODEL_COLUMNS = BASE_MODEL_COLUMNS + FORM_COLUMNS + WORKLOAD_COLUMNS


def calculate_selling_price(purchase_price: float, current_price: float) -> float:
    """Return the official FPL selling price, in millions."""
    try:
        purchase = float(purchase_price)
        current = float(current_price)
    except (TypeError, ValueError) as exc:
        raise ValueError("purchase_price and current_price must be numbers") from exc
    if not math.isfinite(purchase) or not math.isfinite(current) or min(purchase, current) < 0:
        raise ValueError("purchase_price and current_price must be finite and non-negative")
    purchase_tenths, current_tenths = round(purchase * 10), round(current * 10)
    selling_tenths = (
        current_tenths
        if current_tenths <= purchase_tenths
        else purchase_tenths + (current_tenths - purchase_tenths) // 2
    )
    return selling_tenths / 10


def validate_squad(squad, catalog: pd.DataFrame | None = None) -> bool:
    """Validate a 15-player FPL squad; raise ValueError and otherwise return True."""
    bank = 0.0
    if isinstance(squad, dict):
        if "bank" not in squad or "players" not in squad:
            raise ValueError("squad JSON must contain 'bank' and 'players'")
        try:
            bank = float(squad["bank"])
        except (TypeError, ValueError) as exc:
            raise ValueError("squad bank must be a number") from exc
        frame = pd.DataFrame(squad["players"])
    elif isinstance(squad, pd.DataFrame):
        frame = squad.copy()
    else:
        frame = pd.DataFrame(squad)

    if not math.isfinite(bank) or bank < 0:
        raise ValueError("squad bank must be finite and non-negative")
    if "player_code" not in frame:
        raise ValueError("squad players must contain player_code")
    if len(frame) != 15:
        raise ValueError(f"squad must contain exactly 15 players, found {len(frame)}")
    if frame["player_code"].isna().any() or frame["player_code"].duplicated().any():
        raise ValueError("squad player_code values must be present and unique")

    if catalog is not None:
        required_catalog = {"player_code", "position", "team_code"}
        missing = required_catalog - set(catalog.columns)
        if missing:
            raise ValueError(f"catalog is missing columns: {', '.join(sorted(missing))}")
        metadata = catalog.drop_duplicates("player_code").set_index("player_code")
        unknown = sorted(set(frame["player_code"]) - set(metadata.index))
        if unknown:
            raise ValueError(f"unknown player_code values: {unknown}")
        for column in ("position", "team_code"):
            if column not in frame:
                frame[column] = frame["player_code"].map(metadata[column])

    missing = {"position", "team_code"} - set(frame.columns)
    if missing:
        raise ValueError(f"squad is missing columns: {', '.join(sorted(missing))}")
    if frame[["position", "team_code"]].isna().any().any():
        raise ValueError("squad position and team_code values must be present")
    actual_positions = frame["position"].value_counts().to_dict()
    if actual_positions != POSITION_COUNTS:
        raise ValueError(f"illegal position counts: {actual_positions}; expected {POSITION_COUNTS}")
    crowded = frame["team_code"].value_counts()
    if not crowded.empty and crowded.max() > 3:
        raise ValueError("squad may contain at most three players from one club")
    if "purchase_price" in frame:
        prices = pd.to_numeric(frame["purchase_price"], errors="coerce")
        if prices.isna().any() or (~np.isfinite(prices)).any() or (prices < 0).any():
            raise ValueError("every purchase_price must be finite and non-negative")
    return True


def _linear_constraint(
    variable_count: int,
    rows: Iterable[tuple[dict[int, float], float, float]],
) -> LinearConstraint:
    row_ids: list[int] = []
    columns: list[int] = []
    values: list[float] = []
    lower: list[float] = []
    upper: list[float] = []
    for row_id, (coefficients, low, high) in enumerate(rows):
        for column, value in coefficients.items():
            row_ids.append(row_id)
            columns.append(column)
            values.append(value)
        lower.append(low)
        upper.append(high)
    matrix = coo_matrix(
        (values, (row_ids, columns)), shape=(len(lower), variable_count), dtype=float
    ).tocsr()
    return LinearConstraint(matrix, np.asarray(lower), np.asarray(upper))


def best_lineup(squad: pd.DataFrame, points_column: str) -> tuple[list[object], object]:
    """Return legal XI index labels and captain index label using SciPy MILP."""
    if len(squad) != 15 or "position" not in squad or points_column not in squad:
        raise ValueError("best_lineup needs 15 players plus position and the points column")
    if squad["position"].value_counts().to_dict() != POSITION_COUNTS:
        raise ValueError("best_lineup received illegal squad position counts")
    points = pd.to_numeric(squad[points_column], errors="coerce").fillna(0).to_numpy(float)
    if not np.isfinite(points).all():
        raise ValueError(f"{points_column} must contain finite values")

    count = len(squad)
    # Variables are XI[0:n] and captain[n:2n]. A tiny stable tie-break is harmless.
    tie_break = (count - np.arange(count)) * 1e-10
    objective = -np.concatenate((points + tie_break, points + tie_break))
    rows: list[tuple[dict[int, float], float, float]] = []
    rows.append(({i: 1.0 for i in range(count)}, 11, 11))
    for position, (low, high) in LINEUP_LIMITS.items():
        indices = np.flatnonzero(squad["position"].to_numpy() == position)
        rows.append(({int(i): 1.0 for i in indices}, low, high))
    excluded = squad.get("excluded", pd.Series(False, index=squad.index)).fillna(False).astype(bool)
    eligible_counts = squad.loc[~excluded, "position"].value_counts()
    can_avoid_excluded = (
        eligible_counts.get("Goalkeeper", 0) >= 1
        and all(eligible_counts.get(position, 0) >= low for position, (low, _) in LINEUP_LIMITS.items())
        and sum(
            min(eligible_counts.get(position, 0), high)
            for position, (_, high) in LINEUP_LIMITS.items()
        )
        >= 11
    )
    if excluded.any() and not can_avoid_excluded:
        raise ValueError("current squad cannot form a legal XI without excluded players")
    rows.extend(
        ({int(i): 1.0}, 0, 0) for i in np.flatnonzero(excluded.to_numpy())
    )
    rows.append(({count + i: 1.0 for i in range(count)}, 1, 1))
    rows.extend(({count + i: 1.0, i: -1.0}, -np.inf, 0) for i in range(count))
    if (~excluded).any():
        rows.extend(
            ({count + int(i): 1.0}, 0, 0) for i in np.flatnonzero(excluded.to_numpy())
        )
    result = milp(
        objective,
        integrality=np.ones(2 * count),
        bounds=Bounds(0, 1),
        constraints=_linear_constraint(2 * count, rows),
        options={"presolve": True},
    )
    if not result.success or result.x is None:
        raise RuntimeError(f"lineup optimization failed: {result.message}")
    lineup_positions = np.flatnonzero(result.x[:count] > 0.5)
    captain_position = int(np.argmax(result.x[count:]))
    labels = squad.index.to_numpy()
    return labels[lineup_positions].tolist(), labels[captain_position]


def _vice_captain(
    squad: pd.DataFrame, lineup: list[object], captain: object, points_column: str
) -> object:
    candidates = squad.loc[[index for index in lineup if index != captain]].sort_values(
        [points_column, "player_code"], ascending=[False, True], kind="mergesort"
    )
    if candidates.empty:
        raise ValueError("a vice-captain requires another player in the starting XI")
    return candidates.index[0]


def build_lagged_features(frame: pd.DataFrame, identity: str = "id") -> pd.DataFrame:
    """Add strictly shifted 3/5-GW rolling features to a player-GW frame."""
    missing = {identity, "gw"} - set(frame.columns)
    if missing:
        raise ValueError(f"lag input is missing columns: {', '.join(sorted(missing))}")
    order = [identity, *(["season"] if "season" in frame else []), "gw"]
    derived = [*LAG_COLUMNS, *RECENT_COLUMNS, *FORM_COLUMNS, "availability_lag1",
               "now_cost_lag1", "ep_next_lag", "status_lag1", "news_lag1", "news_added_lag1",
               "history_count", "cold_start", "data_coverage", "fixture_availability"]
    result = frame.drop(columns=derived, errors="ignore").sort_values(
        order, kind="mergesort"
    ).reset_index(drop=True)
    # Audited source defect: 2025/26 GW1 metadata was copied from GW15.
    # Keep match outcomes, but never propagate those later snapshots into GW2.
    untrusted = result.get("season", pd.Series("", index=result.index)).eq("2025-2026") & result["gw"].eq(1)
    for column in ("status", "news", "news_added", "now_cost", "ep_next",
                   "chance_of_playing_next_round", *SET_PIECE_COLUMNS):
        if column in result:
            result[column] = result[column].mask(untrusted)
    extra = {}
    for metric in RAW_METRICS:
        if metric not in result:
            continue
        result[metric] = pd.to_numeric(result[metric], errors="coerce")
        shifted = result.groupby(identity, sort=False)[metric].shift(1)
        for window in LAG_WINDOWS:
            extra[f"{metric}_lag{window}"] = shifted.groupby(
                result[identity], sort=False
            ).transform(lambda values: values.rolling(window, min_periods=1).mean())
        if metric == "minutes":
            extra["minutes_lag1"] = shifted
        if metric in RECENT_EWM_METRICS:
            extra[f"{metric}_ewm"] = shifted.groupby(
                result[identity], sort=False
            ).transform(
                lambda values: values.ewm(
                    alpha=RECENT_EWM_ALPHA, adjust=False, min_periods=1
                ).mean()
            )
    extra["history_count"] = result.groupby(identity, sort=False).cumcount()
    extra["cold_start"] = (extra["history_count"] == 0).astype(int)
    extra["data_coverage"] = extra["history_count"].clip(upper=5) / 5
    extra["availability_lag1"] = _availability(result).mask(untrusted).groupby(
        result[identity], sort=False
    ).shift(1)
    if "now_cost" in result:
        extra["now_cost_lag1"] = pd.to_numeric(
            result["now_cost"], errors="coerce"
        ).groupby(result[identity], sort=False).shift(1)
    if "ep_next" in result:
        extra["ep_next_lag"] = result.groupby(identity, sort=False)["ep_next"].shift(1)
    else:
        extra["ep_next_lag"] = np.nan
    if "minutes" in result:
        minutes = result.groupby(identity, sort=False)["minutes"].shift(1)
        for name, values in (
            ("appearance_rate", minutes.gt(0).where(minutes.notna())),
            ("sixty_minute_rate", minutes.ge(60).where(minutes.notna())),
            ("minutes_when_playing", minutes.where(minutes.gt(0))),
        ):
            extra[name] = values.groupby(result[identity], sort=False).transform(
                lambda values: values.rolling(5, min_periods=1).mean()
            )
        extra["rate_minutes"] = minutes.groupby(result[identity], sort=False).transform(
            lambda values: values.rolling(10, min_periods=1).sum()
        )
        for metric in RATE_METRICS:
            if metric in result:
                shifted = result.groupby(identity, sort=False)[metric].shift(1)
                total = shifted.groupby(result[identity], sort=False).transform(
                    lambda values: values.rolling(10, min_periods=1).sum()
                )
                extra[f"{metric}_per90"] = 90 * total / extra["rate_minutes"].where(
                    extra["rate_minutes"].ge(180)
                )
    for column in (*SET_PIECE_COLUMNS, "status", "news", "news_added"):
        if column in result:
            extra[f"{column}_lag1"] = result.groupby(identity, sort=False)[column].shift(1)
    if "season" in result:
        new_season = result["season"].ne(result.groupby(identity, sort=False)["season"].shift(1))
        # Summer prices, health and responsibilities cannot inherit a May snapshot.
        for column in ("availability_lag1", "now_cost_lag1", "ep_next_lag", "status_lag1",
                       "news_lag1", "news_added_lag1", *[f"{name}_lag1" for name in SET_PIECE_COLUMNS]):
            if column in extra and isinstance(extra[column], pd.Series):
                extra[column] = extra[column].where(~new_season)
    return pd.concat((result, pd.DataFrame(extra, index=result.index)), axis=1).copy()


def _read_csv(path: Path, required: Iterable[str] = ()) -> pd.DataFrame:
    if not path.is_file():
        raise FileNotFoundError(f"required data file not found: {path}")
    frame = pd.read_csv(path, low_memory=False)
    missing = set(required) - set(frame.columns)
    if missing:
        raise ValueError(f"{path} is missing columns: {', '.join(sorted(missing))}")
    return frame


def _season_path(season: str) -> Path:
    if not re.fullmatch(r"\d{4}-\d{4}", season):
        raise ValueError("season must use YYYY-YYYY, for example 2026-2027")
    path = DATA / season
    if not path.is_dir():
        raise FileNotFoundError(f"season directory not found: {path}")
    return path


def _latest_season() -> str:
    seasons = sorted(
        path.name
        for path in DATA.iterdir()
        if path.is_dir()
        and re.fullmatch(r"\d{4}-\d{4}", path.name)
        and (path / "players.csv").is_file()
        and (path / "teams.csv").is_file()
    )
    if not seasons:
        raise FileNotFoundError(f"no season data found under {DATA}")
    return seasons[-1]


def _fixture_file(season: str, gameweek: int) -> Path:
    return (
        DATA
        / season
        / "By Tournament"
        / "Premier League"
        / f"GW{gameweek}"
        / "fixtures.csv"
    )


def _next_unfinished_gameweek(season: str) -> int:
    summaries_path = DATA / season / "gameweek_summaries.csv"
    if summaries_path.is_file():
        summaries = _read_csv(summaries_path, ("id", "is_next", "deadline_time"))
        next_mask = summaries["is_next"].fillna(False).astype(str).str.lower().eq("true")
        if next_mask.any():
            return int(pd.to_numeric(summaries.loc[next_mask, "id"], errors="raise").min())
        deadlines = pd.to_datetime(summaries["deadline_time"], errors="coerce", utc=True)
        future = deadlines > pd.Timestamp.now(tz="UTC")
        if future.any():
            first_future = deadlines.loc[future].idxmin()
            return int(summaries.loc[first_future, "id"])
    for gameweek in range(1, 39):
        fixtures = _read_csv(_fixture_file(season, gameweek), ("finished",))
        finished = fixtures["finished"].fillna(False).astype(str).str.lower().eq("true")
        if fixtures.empty or not finished.all():
            return gameweek
    raise ValueError(f"all Premier League gameweeks are finished for {season}; pass --gameweek")


def _incomplete_source_gameweeks(season: str, target_gameweek: int) -> list[dict[str, object]]:
    teams = _read_csv(_season_path(season) / "teams.csv", ("code", "short_name"))
    team_names = dict(zip(teams["code"].astype(int), teams["short_name"].astype(str)))
    incomplete: list[dict[str, object]] = []
    for gameweek in range(1, target_gameweek + 1):
        fixtures = _read_csv(
            _fixture_file(season, gameweek), ("home_team", "away_team", "finished")
        )
        finished = fixtures["finished"].fillna(False).astype(str).str.lower().eq("true")
        if finished.all():
            continue
        if gameweek == target_gameweek and not finished.any():
            continue
        unfinished = fixtures.loc[~finished, ["home_team", "away_team"]]
        codes = pd.concat([unfinished["home_team"], unfinished["away_team"]]).dropna().astype(int)
        incomplete.append(
            {
                "gameweek": gameweek,
                "finished": int(finished.sum()),
                "total": len(fixtures),
                "deferred_teams": sorted(team_names.get(code, str(code)) for code in set(codes)),
                "is_target": gameweek == target_gameweek,
            }
        )
    return incomplete


def _availability(frame: pd.DataFrame) -> pd.Series:
    if "fixture_availability" in frame:
        return pd.to_numeric(frame["fixture_availability"], errors="coerce").fillna(1.0).clip(0, 1)
    if "availability_lag1" in frame:
        return pd.to_numeric(frame["availability_lag1"], errors="coerce").fillna(1.0).clip(0, 1)
    chance = pd.to_numeric(
        frame.get("chance_of_playing_next_round", pd.Series(np.nan, index=frame.index)),
        errors="coerce",
    )
    status = frame.get("status", pd.Series("a", index=frame.index)).fillna("a").astype(str)
    fallback = status.map({"a": 1.0, "d": 0.75, "i": 0.0, "u": 0.0, "s": 0.0, "n": 0.0})
    return (chance / 100).where(chance.notna(), fallback).fillna(0.5).clip(0, 1)


def _fixture_context(
    fixtures: pd.DataFrame,
    fallback_elo: dict[int, float],
    promoted_codes: set[int] | None = None,
) -> pd.DataFrame:
    required = {"home_team", "away_team", "home_team_elo", "away_team_elo"}
    missing = required - set(fixtures.columns)
    if missing:
        raise ValueError(f"fixture data is missing columns: {', '.join(sorted(missing))}")
    promoted_codes = promoted_codes or set()
    known_elos = np.asarray([value for value in fallback_elo.values() if np.isfinite(value)])
    if known_elos.size == 0:
        raise ValueError("no finite team Elo values are available for fallback")
    league_low, league_median = float(known_elos.min()), float(np.median(known_elos))

    def elo(code: int, raw) -> tuple[float, bool]:
        numeric = pd.to_numeric(pd.Series([raw]), errors="coerce").iloc[0]
        if pd.notna(numeric):
            return float(numeric), False
        if code in fallback_elo and np.isfinite(fallback_elo[code]):
            return float(fallback_elo[code]), False
        return (league_low if code in promoted_codes else league_median), code in promoted_codes

    records: list[dict[str, float | int]] = []
    for fixture in fixtures.itertuples(index=False):
        home_code, away_code = int(fixture.home_team), int(fixture.away_team)
        home_elo, home_promoted = elo(home_code, fixture.home_team_elo)
        away_elo, away_promoted = elo(away_code, fixture.away_team_elo)
        records.extend(
            (
                {
                    "team_code": home_code,
                    "fixture_count": 1,
                    "home_share": 1.0,
                    "team_elo": home_elo,
                    "opponent_elo": away_elo,
                    "elo_diff": home_elo - away_elo,
                    "promoted_elo_fallback": int(home_promoted or away_promoted),
                },
                {
                    "team_code": away_code,
                    "fixture_count": 1,
                    "home_share": 0.0,
                    "team_elo": away_elo,
                    "opponent_elo": home_elo,
                    "elo_diff": away_elo - home_elo,
                    "promoted_elo_fallback": int(home_promoted or away_promoted),
                },
            )
        )
    if not records:
        return pd.DataFrame(
            columns=(
                "team_code",
                "fixture_count",
                "home_share",
                "team_elo",
                "opponent_elo",
                "elo_diff",
                "promoted_elo_fallback",
            )
        )
    context = pd.DataFrame(records)
    return context.groupby("team_code", as_index=False).agg(
        fixture_count=("fixture_count", "sum"),
        home_share=("home_share", "mean"),
        team_elo=("team_elo", "mean"),
        opponent_elo=("opponent_elo", "mean"),
        elo_diff=("elo_diff", "mean"),
        promoted_elo_fallback=("promoted_elo_fallback", "max"),
    )


def _team_elo_map(teams: pd.DataFrame) -> dict[int, float]:
    required = {"code", "elo"}
    missing = required - set(teams.columns)
    if missing:
        raise ValueError(f"teams data is missing columns: {', '.join(sorted(missing))}")
    result: dict[int, float] = {}
    for row in teams[["code", "elo"]].itertuples(index=False):
        value = pd.to_numeric(pd.Series([row.elo]), errors="coerce").iloc[0]
        if pd.notna(value):
            result[int(row.code)] = float(value)
    return result


def _add_fixture_dates(frame: pd.DataFrame, fixtures: pd.DataFrame) -> pd.DataFrame:
    kickoffs = pd.concat([
        fixtures[[f"{side}_team", "kickoff_time"]].rename(columns={f"{side}_team": "team_code"})
        for side in ("home", "away")
    ]).assign(kickoff_time=lambda rows: pd.to_datetime(rows["kickoff_time"], utc=True))
    result = frame.copy()
    dates = kickoffs.groupby("team_code")["kickoff_time"]
    result["kickoff_time"] = result["team_code"].map(dates.min())
    result["fixture_kickoffs"] = result["team_code"].map(dates.agg(tuple))
    return result


def _deadline_elo(season: str, matches: pd.DataFrame, as_of) -> tuple[dict[int, float], set[int]]:
    """Use only prior-season ratings or ratings attached to already played matches."""
    start, end = (int(value) for value in season.split("-"))
    previous = DATA / f"{start - 1}-{end - 1}"
    path = previous / "teams.csv"
    if not path.is_file():
        path = previous / "teams" / "teams.csv"
    ratings = _team_elo_map(_read_csv(path)) if path.is_file() else {}
    current_codes = set(_read_csv(DATA / season / "teams.csv")["code"].astype(int))
    promoted = current_codes - set(ratings)
    past = matches.loc[matches["finished"] & (
        matches["kickoff_time"] + pd.Timedelta(hours=3) < pd.Timestamp(as_of)
    )]
    observations = pd.concat([
        past[[f"{side}_team", f"{side}_team_elo", "kickoff_time"]].rename(
            columns={f"{side}_team": "code", f"{side}_team_elo": "elo"}
        ) for side in ("home", "away")
    ]).dropna(subset=["code", "elo"]).sort_values("kickoff_time")
    ratings.update(_team_elo_map(observations.drop_duplicates("code", keep="last")))
    if not ratings:
        raise ValueError(f"no pre-deadline Elo history for {season}")
    return ratings, promoted


def _load_training_data(
    season: str = TRAIN_SEASON,
    before_gameweek: int = 39,
    prior_history: pd.DataFrame | None = None,
) -> pd.DataFrame:
    """Load completed labels and features available at each Gameweek deadline."""
    parts: list[pd.DataFrame] = []
    summaries = _read_csv(DATA / season / "gameweek_summaries.csv").set_index("id")
    deadlines = pd.to_datetime(summaries["deadline_time"], utc=True, errors="raise")
    match_data = load_match_data(DATA / season)
    fallback = _team_elo_map(_read_csv(DATA / TRAIN_SEASON / "teams.csv"))
    for gameweek in range(1, before_gameweek):
        summary = summaries.loc[gameweek]
        if not _truth(pd.Series([summary["finished"]])).iloc[0] or not _truth(
            pd.Series([summary["data_checked"]])
        ).iloc[0]:
            continue
        base = DATA / season / "By Gameweek" / f"GW{gameweek}"
        stats = _read_csv(base / "player_gameweek_stats.csv", ("id", "gw", "event_points"))
        players = _read_csv(
            base / "players.csv",
            ("player_id", "player_code", "team_code", "position"),
        )
        if players["player_id"].duplicated().any():
            raise ValueError(f"duplicate player_id values in {base / 'players.csv'}")
        merged = stats.merge(
            players[["player_id", "player_code", "team_code", "position"]],
            left_on="id",
            right_on="player_id",
            how="left",
            validate="many_to_one",
        )
        unmapped = merged[["player_code", "team_code", "position"]].isna().any(axis=1)
        # Upstream backfills zero rows for later signings into older stat files.
        # They were not in that Gameweek's roster and are not training examples.
        unlisted = unmapped & merged["event_points"].eq(0) & merged["minutes"].eq(0)
        merged = merged.loc[~unlisted].copy()
        if merged[["player_code", "team_code", "position"]].isna().any().any():
            raise ValueError(f"unmapped player rows in {base / 'player_gameweek_stats.csv'}")
        teams = _read_csv(base / "teams.csv", ("code", "elo"))
        fixtures = _read_csv(_fixture_file(season, gameweek))
        context = _fixture_context(fixtures, _team_elo_map(teams) or fallback)
        # Keep the v1 fixture-time context solely for reproducible legacy benchmarks.
        legacy = context.set_index("team_code").add_prefix("legacy_")
        ratings, promoted = _deadline_elo(season, match_data[0], deadlines.loc[gameweek])
        context = _fixture_context(
            fixtures.assign(home_team_elo=np.nan, away_team_elo=np.nan), ratings, promoted
        )
        merged = merged.merge(context, on="team_code", how="left", validate="many_to_one")
        merged = merged.join(legacy, on="team_code")
        merged["fixture_count"] = merged["fixture_count"].fillna(0)
        merged["season"] = season
        merged["deadline_time"] = deadlines.loc[gameweek]
        merged = _add_fixture_dates(merged, fixtures)
        merged = pd.concat((merged, build_match_features(
            merged, match_data, deadlines.loc[gameweek]
        )), axis=1)
        parts.append(merged)
    if prior_history is not None:
        parts.insert(0, prior_history)
    if not parts:
        return pd.DataFrame()
    training = pd.concat(parts, ignore_index=True)
    if training.duplicated(["season", "player_code", "gw"]).any():
        raise ValueError("training data contains duplicate player_id/gameweek rows")
    for metric in RAW_METRICS:
        if metric not in training:
            training[metric] = 0.0
    training = build_lagged_features(training, "player_code")
    training["fixture_availability"] = availability_for_gameweek(
        training, training["deadline_time"], is_next_round=True
    )
    return training


def _model_frame(frame: pd.DataFrame) -> pd.DataFrame:
    prepared = frame.copy()
    prepared["availability"] = _availability(prepared)
    if "now_cost_lag1" in prepared:
        prepared["now_cost"] = pd.to_numeric(prepared["now_cost_lag1"], errors="coerce")
    for position, suffix in (
        ("Goalkeeper", "goalkeeper"),
        ("Defender", "defender"),
        ("Midfielder", "midfielder"),
        ("Forward", "forward"),
    ):
        prepared[f"position_{suffix}"] = (prepared["position"] == position).astype(int)
    for column in MODEL_COLUMNS:
        if column not in prepared:
            prepared[column] = np.nan
    # -1 encodes unknown workload, distinct from observed zero. Some historical
    # folds have no friendly records at all; avoid an entirely missing column.
    prepared[list(WORKLOAD_COLUMNS)] = prepared[list(WORKLOAD_COLUMNS)].fillna(-1.0)
    return prepared.loc[:, MODEL_COLUMNS].apply(pd.to_numeric, errors="coerce")


def _new_model() -> VotingRegressor:
    parameters = dict(
        loss="squared_error",
        learning_rate=0.05,
        max_iter=200,
        max_leaf_nodes=15,
        min_samples_leaf=20,
        l2_regularization=0.1,
        random_state=42,
    )
    core = make_pipeline(
        ColumnTransformer([("core", "passthrough", list(BASE_MODEL_COLUMNS))]),
        HistGradientBoostingRegressor(**parameters),
    )
    return VotingRegressor([
        ("core", core), ("workload", HistGradientBoostingRegressor(**parameters)),
    ])


def _served_prediction(frame: pd.DataFrame, prediction, *, scale_availability: bool = True) -> np.ndarray:
    adjusted = np.maximum(np.asarray(prediction, dtype=float), 0)
    availability = _availability(frame).to_numpy(float)
    adjusted *= availability if scale_availability else (availability > 0)
    fixture_count = pd.to_numeric(frame["fixture_count"], errors="coerce").fillna(0).to_numpy(float)
    adjusted[fixture_count == 0] = 0
    return adjusted


def _metrics(actual: np.ndarray, predicted: np.ndarray) -> dict[str, float | None]:
    actual, predicted = np.asarray(actual, float), np.asarray(predicted, float)
    mae = float(mean_absolute_error(actual, predicted))
    rmse = float(np.sqrt(np.mean(np.square(actual - predicted))))
    correlation: float | None = None
    if len(actual) > 1 and np.std(actual) > 0 and np.std(predicted) > 0:
        value = spearmanr(actual, predicted, nan_policy="omit").statistic
        correlation = float(value) if np.isfinite(value) else None
    return {"mae": mae, "rmse": rmse, "spearman": correlation}


def _evaluate_and_fit(training: pd.DataFrame):
    target = pd.to_numeric(training["event_points"], errors="coerce")
    valid = target.notna()
    historical = training.get("season", pd.Series(TRAIN_SEASON, index=training.index)).eq(TRAIN_SEASON)
    test_gameweeks = sorted(training.loc[valid & historical & training["gw"].ge(31), "gw"].unique())
    if not test_gameweeks or not (valid & historical & training["gw"].lt(test_gameweeks[0])).any():
        raise ValueError("held-out evaluation requires historical GWs 1-38")
    actual_parts: list[np.ndarray] = []
    model_parts: list[np.ndarray] = []
    rolling_parts: list[np.ndarray] = []
    ep_next_parts: list[np.ndarray] = []
    played_parts: list[np.ndarray] = []
    top20_actual: list[float] = []
    pool_actual: list[float] = []
    for gameweek in test_gameweeks:
        train_mask = valid & historical & training["gw"].lt(gameweek)
        test_mask = valid & historical & training["gw"].eq(gameweek)
        evaluation_model = _new_model().fit(
            _model_frame(training.loc[train_mask]), target[train_mask]
        )
        rows = training.loc[test_mask]
        actual = target[test_mask].to_numpy(float)
        model_prediction = _served_prediction(
            rows, evaluation_model.predict(_model_frame(rows))
        )
        rolling = pd.to_numeric(rows["event_points_lag5"], errors="coerce").fillna(
            target[train_mask].mean()
        )
        ep_next = pd.to_numeric(rows["ep_next_lag"], errors="coerce").fillna(rolling)
        rolling_prediction = _served_prediction(rows, rolling)
        ep_next_prediction = _served_prediction(rows, ep_next)
        actual_parts.append(actual)
        model_parts.append(model_prediction)
        rolling_parts.append(rolling_prediction)
        ep_next_parts.append(ep_next_prediction)
        played_parts.append(pd.to_numeric(rows["minutes"], errors="coerce").fillna(0).gt(0).to_numpy())
        selectable = (_availability(rows).gt(0) & rows["fixture_count"].gt(0)).to_numpy()
        if selectable.any():
            selectable_actual = actual[selectable]
            selectable_prediction = model_prediction[selectable]
            amount = min(20, len(selectable_actual))
            top = np.argpartition(selectable_prediction, -amount)[-amount:]
            top20_actual.append(float(selectable_actual[top].mean()))
            pool_actual.append(float(selectable_actual.mean()))
    actual = np.concatenate(actual_parts)
    model_prediction = np.concatenate(model_parts)
    rolling_prediction = np.concatenate(rolling_parts)
    ep_next_prediction = np.concatenate(ep_next_parts)
    played = np.concatenate(played_parts)
    evaluation = {
        "HistGradientBoosting": _metrics(actual, model_prediction),
        "Rolling points (5 GW)": _metrics(actual, rolling_prediction),
        "Lagged FPL ep_next": _metrics(actual, ep_next_prediction),
    }
    context = {
        "rows": len(actual),
        "zero_actual_pct": float(np.mean(actual == 0) * 100),
        "played_rows": int(played.sum()),
        "played": _metrics(actual[played], model_prediction[played]),
        "top20_actual_mean": float(np.mean(top20_actual)),
        "pool_actual_mean": float(np.mean(pool_actual)),
    }
    final_model = _new_model().fit(_model_frame(training.loc[valid]), target[valid])
    return final_model, evaluation, context


def _current_catalog(season: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    base = _season_path(season)
    players = _read_csv(
        base / "players.csv",
        ("player_code", "player_id", "team_code", "position", "web_name"),
    )
    stats = _read_csv(base / "playerstats.csv", ("id", "status", "now_cost"))
    if "gw" in stats:
        stats = stats.sort_values(["id", "gw"], kind="mergesort")
    stats = stats.drop_duplicates("id", keep="last")
    teams = _read_csv(base / "teams.csv", ("code", "name", "short_name"))
    if players["player_code"].duplicated().any() or players["player_id"].duplicated().any():
        raise ValueError(f"duplicate player identities in {base / 'players.csv'}")
    # Player identity belongs to players.csv; avoid duplicate snapshot name columns.
    stats = stats[["id", *[column for column in stats if column != "id" and column not in players]]]
    catalog = players.merge(stats, left_on="player_id", right_on="id", how="left", validate="one_to_one")
    catalog = catalog.merge(
        teams[["code", "name", "short_name"]],
        left_on="team_code",
        right_on="code",
        how="left",
        validate="many_to_one",
    ).rename(columns={"name": "team", "short_name": "team_short_name"})
    if catalog[["status", "now_cost", "team"]].isna().any().any():
        raise ValueError("current players could not be joined to playerstats/teams")
    catalog["now_cost"] = pd.to_numeric(catalog["now_cost"], errors="coerce")
    if catalog["now_cost"].isna().any() or (catalog["now_cost"] <= 0).any():
        raise ValueError("current player prices must be positive numbers")
    return catalog, teams


def _completed_current_history(season: str, target_gameweek: int) -> pd.DataFrame:
    if season == TRAIN_SEASON or target_gameweek <= 1:
        return pd.DataFrame()
    parts: list[pd.DataFrame] = []
    for gameweek in range(1, target_gameweek):
        fixtures = _read_csv(
            _fixture_file(season, gameweek), ("home_team", "away_team", "finished")
        )
        finished = fixtures["finished"].fillna(False).astype(str).str.lower().eq("true")
        if fixtures.empty or not finished.any():
            continue
        team_fixtures = pd.concat(
            (
                pd.DataFrame({"team_code": fixtures["home_team"], "finished": finished}),
                pd.DataFrame({"team_code": fixtures["away_team"], "finished": finished}),
            ),
            ignore_index=True,
        ).dropna(subset=["team_code"])
        complete_teams = set(
            team_fixtures.assign(team_code=team_fixtures["team_code"].astype(int))
            .groupby("team_code")["finished"]
            .all()
            .loc[lambda values: values]
            .index
        )
        if not complete_teams:
            continue
        base = DATA / season / "By Gameweek" / f"GW{gameweek}"
        stats = _read_csv(base / "player_gameweek_stats.csv", ("id", "gw"))
        players = _read_csv(base / "players.csv", ("player_id", "player_code", "team_code"))
        history = stats.merge(
            players[["player_id", "player_code", "team_code"]],
            left_on="id",
            right_on="player_id",
            how="left",
            validate="many_to_one",
        )
        parts.append(history.loc[history["team_code"].isin(complete_teams)])
    return pd.concat(parts, ignore_index=True) if parts else pd.DataFrame()


def _recent_gameweek_points(history: pd.DataFrame, season: str, target_gameweek: int) -> pd.Series:
    """Display observed current-season GW totals, including zero-point weeks."""
    recent = history.loc[
        history["season"].eq(season) & history["gw"].lt(target_gameweek)
    ].sort_values("gw", kind="mergesort").groupby("player_code").tail(5).copy()
    recent["label"] = [
        f"GW{int(gw)}: {points:g}" if pd.notna(points) else f"GW{int(gw)}: unavailable"
        for gw, points in zip(recent["gw"], recent["total_points"])
    ]
    return recent.groupby("player_code")["label"].agg(", ".join)


def _recent_gameweek_summary(history: pd.DataFrame, season: str, target_gameweek: int) -> pd.DataFrame:
    """Summarize observed points in the same five calendar GWs for every player."""
    window = history.loc[
        history["season"].eq(season)
        & history["gw"].between(max(1, target_gameweek - 5), target_gameweek - 1)
    ]
    summary = window.groupby("player_code")["total_points"].agg(
        recent_points_total=lambda points: points.sum(min_count=1),
        recent_points_average="mean",
        recent_points_count="count",
    )
    summary["recent_points_breakdown"] = _recent_gameweek_points(window, season, target_gameweek)
    summary["recent_gameweeks"] = pd.Series({
        code: [dict(gameweek=int(row["gw"]),
                    points=float(row["total_points"]) if pd.notna(row["total_points"]) else None,
                    team_code=int(row["team_code"]) if pd.notna(row.get("team_code")) else None)
               for _, row in group.sort_values("gw").iterrows()]
        for code, group in window.groupby("player_code")
    }, dtype=object)
    return summary


def _recent_performers_markdown(forecast: pd.DataFrame, target_gameweek: int) -> list[str]:
    top = forecast.loc[forecast["recent_points_count"].gt(0)].sort_values(
        ["recent_points_total", "player_code"], ascending=[False, True], kind="mergesort"
    ).head(20)
    lines = [
        "## Top 20 players over the last 5 Gameweeks",
        "",
        f"Ranked by recorded FPL points in GW{max(1, target_gameweek - 5)}–GW{target_gameweek - 1}. "
        "Average is total divided by recorded Gameweeks, including zero-point weeks. "
        "Missing Gameweeks are not treated as zero. Injured and excluded players are included.",
        "",
    ]
    if top.empty:
        return [lines[0], "", "No completed Gameweek points are available in this window.", ""]
    lines.extend([
        _markdown_table(
            ["Player", "Club", "Pos", "GW points (oldest to newest)", "Total", "Average", "GWs recorded"],
            ((row.web_name, row.team_short_name, row.position, row.recent_points_breakdown,
              f"{row.recent_points_total:g}", f"{row.recent_points_average:.2f}",
              str(int(row.recent_points_count))) for row in top.itertuples(index=False)),
        ),
        "",
    ])
    return lines


def _current_lags(
    catalog: pd.DataFrame,
    training: pd.DataFrame,
    season: str,
    target_gameweek: int,
) -> pd.DataFrame:
    history = training.copy()
    if "season" not in history:
        history["season"] = TRAIN_SEASON
    history = history.loc[(history["season"] < season) | (
        history["season"].eq(season) & history["gw"].lt(target_gameweek)
    )]
    current = _completed_current_history(season, target_gameweek)
    if not current.empty:
        current["season"] = season
        # Completed training rows already carry context; only add new partial-GW rows.
        history = pd.concat((history, current), ignore_index=True).drop_duplicates(
            ["season", "player_code", "gw"], keep="first"
        )
    recent_points = _recent_gameweek_points(history, season, target_gameweek)
    recent_summary = _recent_gameweek_summary(history, season, target_gameweek)
    counts = history.loc[history["season"].eq(season)].groupby("player_code").size()
    sentinel = catalog[["player_id", "player_code"]].copy()
    sentinel["season"], sentinel["gw"], sentinel["_forecast_row"] = season, target_gameweek, True
    combined = build_lagged_features(pd.concat((history, sentinel), ignore_index=True), "player_code")
    features = combined.loc[combined["_forecast_row"].eq(True)].copy()
    features["recent_gameweek_points"] = features["player_code"].map(recent_points).fillna("No completed GW history")
    for column in recent_summary:
        features[column] = features["player_code"].map(recent_summary[column])
    features["recent_gameweeks"] = features["recent_gameweeks"].map(lambda value: value if isinstance(value, list) else [])
    features["recent_points_count"] = features["recent_points_count"].fillna(0).astype(int)
    features["current_season_matches"] = features["player_code"].map(counts).fillna(0).astype(int)
    # Live role information is known now; historical role snapshots are strictly shifted.
    for column in SET_PIECE_COLUMNS:
        if column in catalog:
            features[f"{column}_lag1"] = features["player_id"].map(catalog.set_index("player_id")[column])
    columns = ["player_id", "recent_gameweek_points", *recent_summary.columns, "history_count", "current_season_matches", "cold_start", "data_coverage",
               *LAG_COLUMNS, *RECENT_COLUMNS, *FORM_COLUMNS, "ep_next_lag"]
    return features.reindex(columns=columns).reset_index(drop=True)


def _forecast(
    model,
    training: pd.DataFrame,
    season: str,
    gameweeks: list[int],
) -> pd.DataFrame:
    catalog, _ = _current_catalog(season)
    lags = _current_lags(catalog, training, season, gameweeks[0])
    forecast = catalog.merge(lags, on="player_id", how="left", validate="one_to_one")
    match_data = load_match_data(DATA / season)
    deadline = pd.to_datetime(_read_csv(DATA / season / "gameweek_summaries.csv")
                              .set_index("id").loc[gameweeks[0], "deadline_time"], utc=True)
    as_of = min(deadline, pd.Timestamp.now(tz="UTC"))
    recovery = estimate_return_availability(training)
    previous_elos, promoted_codes = _deadline_elo(season, match_data[0], as_of)
    promoted_flags: list[pd.Series] = []
    future_columns: dict[str, np.ndarray] = {}

    for gameweek in gameweeks:
        fixtures = _read_csv(_fixture_file(season, gameweek))
        context = _fixture_context(
            fixtures.assign(home_team_elo=np.nan, away_team_elo=np.nan), previous_elos, promoted_codes
        )
        features = forecast.merge(context, on="team_code", how="left", validate="many_to_one")
        features["fixture_count"] = features["fixture_count"].fillna(0)
        features["promoted_elo_fallback"] = features["promoted_elo_fallback"].fillna(0)
        features = pd.concat((features, build_match_features(
            features, match_data, as_of
        )), axis=1).copy()
        features = _add_fixture_dates(features, fixtures)
        features["fixture_availability"] = availability_for_gameweek(
            features, as_of, injury_return_probability=recovery["probability"],
            is_next_round=gameweek == gameweeks[0],
        )
        prediction = _served_prediction(features, model.predict(_model_frame(features)))
        future_columns[f"GW{gameweek}_predicted_points"] = prediction
        promoted_flags.append(features["promoted_elo_fallback"])
        future_columns[f"_GW{gameweek}_elo_diff"] = features["elo_diff"].to_numpy()
        future_columns[f"_GW{gameweek}_fixture_count"] = features["fixture_count"].to_numpy()
        future_columns[f"GW{gameweek}_availability"] = features["fixture_availability"].to_numpy()
        if gameweek == gameweeks[0]:
            for column in WORKLOAD_COLUMNS:
                future_columns[column] = features[column].to_numpy()

    forecast = pd.concat(
        (forecast, pd.DataFrame(future_columns, index=forecast.index)), axis=1
    ).copy()
    weights = np.asarray(HORIZON_WEIGHTS[: len(gameweeks)])
    point_columns = [f"GW{gameweek}_predicted_points" for gameweek in gameweeks]
    forecast["weighted_score"] = forecast[point_columns].to_numpy(float) @ weights
    forecast["predicted_value"] = forecast["weighted_score"] / forecast["now_cost"]
    availability = forecast[f"GW{gameweeks[0]}_availability"]
    has_next_fixture = forecast[f"_GW{gameweeks[0]}_fixture_count"].gt(0)
    rolling_baseline = pd.to_numeric(forecast["event_points_lag5"], errors="coerce").fillna(0)
    forecast["baseline_rolling_points"] = rolling_baseline * availability * has_next_fixture
    forecast["baseline_ep_next"] = pd.to_numeric(forecast["ep_next_lag"], errors="coerce").fillna(
        rolling_baseline
    ) * availability * has_next_fixture
    forecast["baseline"] = forecast["baseline_rolling_points"]
    affected = pd.concat(promoted_flags, axis=1).max(axis=1).fillna(0).astype(int)
    confidence = forecast["data_coverage"].fillna(0) * (0.75 if gameweeks[0] == 1 else 1.0)
    confidence *= np.where(affected.astype(bool), 0.85, 1.0)
    forecast["confidence_score"] = confidence.clip(0, 1)
    forecast["confidence"] = pd.cut(
        forecast["confidence_score"],
        bins=[-np.inf, 0.5, 0.8, np.inf],
        labels=["low", "medium", "high"],
        right=False,
    ).astype(str)
    forecast["promoted_elo_fallback"] = affected
    mean_elo_diff = forecast[[f"_GW{gameweek}_elo_diff" for gameweek in gameweeks]].mean(axis=1)
    forecast["drivers"] = [
        f"5-GW avg pts {points:.2f}; mins {minutes:.0f}; xGI {xgi:.2f}; "
        f"current GWs {current}; fixture Elo diff {elo:+.0f}"
        for points, minutes, xgi, current, elo in zip(
            forecast["event_points_lag5"].fillna(0),
            forecast["minutes_lag5"].fillna(0),
            forecast["expected_goal_involvements_lag5"].fillna(0),
            forecast["current_season_matches"].fillna(0).astype(int),
            mean_elo_diff.fillna(0),
        )
    ]
    return forecast


def _apply_exclusions(
    forecast: pd.DataFrame, excluded_codes: set[int], gameweeks: list[int]
) -> pd.DataFrame:
    result = forecast.copy()
    result["excluded"] = result["player_code"].astype(int).isin(excluded_codes)
    mask = result["excluded"]
    projection_columns = [
        *[f"GW{gameweek}_predicted_points" for gameweek in gameweeks],
        "weighted_score",
        "predicted_value",
        "baseline",
        "baseline_rolling_points",
        "baseline_ep_next",
        "confidence_score",
    ]
    result.loc[mask, projection_columns] = 0.0
    result.loc[mask, "confidence"] = "excluded"
    result.loc[mask, "drivers"] = "Excluded in squad.json; projection forced to zero"
    return result


def _selectable(forecast: pd.DataFrame, gameweeks: list[int]) -> pd.Series:
    columns = [f"GW{gw}_availability" for gw in gameweeks]
    if all(column in forecast for column in columns):
        available = forecast[columns].gt(0).any(axis=1)
    else:  # Older archived forecasts have no per-gameweek availability.
        available = ~forecast["status"].astype(str).isin(UNAVAILABLE)
    return available & ~forecast["status"].astype(str).isin({"u", "n"}) & ~forecast["excluded"]


def _squad_budget(
    forecast: pd.DataFrame, user_squad: pd.DataFrame | None = None, bank: float = 0.0,
) -> tuple[pd.Series, float]:
    if not math.isfinite(bank) or bank < 0:
        raise ValueError("bank must be finite and non-negative")
    if user_squad is None:
        return forecast["now_cost"], 100.0
    selling = user_squad.set_index("player_code")["selling_price"]
    # Keeping an owned player costs the sale proceeds forgone, not the buy-back
    # price. This is equivalent to purchases <= bank + proceeds from actual sales.
    costs = forecast["player_code"].map(selling).fillna(forecast["now_cost"])
    return costs, float(selling.sum()) + bank


def _select_initial_squad(
    forecast: pd.DataFrame, gameweeks: list[int],
    user_squad: pd.DataFrame | None = None, bank: float = 0.0,
) -> list[object]:
    candidates = forecast.loc[_selectable(forecast, gameweeks)].copy()
    candidates = candidates.sort_values("player_code", kind="mergesort")
    count = len(candidates)
    if count < 15:
        raise ValueError("fewer than 15 selectable players are available")
    costs, budget = _squad_budget(candidates, user_squad, bank)
    cost = costs.to_numpy(float)
    horizon = len(gameweeks)
    variable_count = count * (1 + 2 * horizon)
    objective = np.zeros(variable_count)
    # Squad, XI, and captain variables. Only the latter two score material points.
    objective[:count] = -candidates["weighted_score"].to_numpy(float) * 1e-8
    for horizon_index, (gameweek, weight) in enumerate(
        zip(gameweeks, HORIZON_WEIGHTS[:horizon])
    ):
        points = candidates[f"GW{gameweek}_predicted_points"].to_numpy(float)
        lineup_offset = count * (1 + horizon_index)
        captain_offset = count * (1 + horizon + horizon_index)
        objective[lineup_offset : lineup_offset + count] = -weight * points
        objective[captain_offset : captain_offset + count] = -weight * points
    objective[:count] += cost * 1e-10 + np.arange(count) * 1e-12
    rows: list[tuple[dict[int, float], float, float]] = []
    rows.append(({i: 1.0 for i in range(count)}, 15, 15))
    for position, required in POSITION_COUNTS.items():
        indices = np.flatnonzero(candidates["position"].to_numpy() == position)
        rows.append(({int(i): 1.0 for i in indices}, required, required))
    for _, indices in candidates.groupby("team_code", sort=True).indices.items():
        rows.append(({int(i): 1.0 for i in indices}, 0, 3))
    rows.append(({i: float(cost[i]) for i in range(count)}, 0, budget + 1e-9))
    for horizon_index in range(horizon):
        lineup_offset = count * (1 + horizon_index)
        captain_offset = count * (1 + horizon + horizon_index)
        rows.append(({lineup_offset + i: 1.0 for i in range(count)}, 11, 11))
        for position, (low, high) in LINEUP_LIMITS.items():
            indices = np.flatnonzero(candidates["position"].to_numpy() == position)
            rows.append(({lineup_offset + int(i): 1.0 for i in indices}, low, high))
        rows.append(({captain_offset + i: 1.0 for i in range(count)}, 1, 1))
        for i in range(count):
            rows.append(({lineup_offset + i: 1.0, i: -1.0}, -np.inf, 0))
            rows.append(
                ({captain_offset + i: 1.0, lineup_offset + i: -1.0}, -np.inf, 0)
            )
    result = milp(
        objective,
        integrality=np.ones(variable_count),
        bounds=Bounds(0, 1),
        constraints=_linear_constraint(variable_count, rows),
        options={"presolve": True},
    )
    if not result.success or result.x is None:
        raise RuntimeError(f"initial squad optimization failed: {result.message}")
    selected = candidates.index.to_numpy()[result.x[:count] > 0.5].tolist()
    squad = forecast.loc[selected]
    validate_squad(squad)
    if costs.loc[selected].sum() > budget + 1e-8:
        raise RuntimeError(f"optimizer returned a squad above the £{budget:.1f}m available budget")
    return selected


def _resolve_user_squad(
    path: Path, catalog: pd.DataFrame
) -> tuple[pd.DataFrame, float, set[int]]:
    if not path.is_file():
        raise FileNotFoundError(f"squad file not found: {path}")
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid squad JSON in {path}: {exc}") from exc
    return resolve_squad(payload, catalog)


def resolve_squad(
    payload: dict, catalog: pd.DataFrame
) -> tuple[pd.DataFrame, float, set[int]]:
    """Resolve an in-memory squad using the same rules as the CLI."""
    validate_squad(payload, catalog)
    excluded = payload.get("excluded_player_codes", [])
    if not isinstance(excluded, list) or any(
        isinstance(code, bool) or not isinstance(code, int) for code in excluded
    ):
        raise ValueError("excluded_player_codes must be a list of integer player_code values")
    excluded_codes = set(excluded)
    if len(excluded_codes) != len(excluded):
        raise ValueError("excluded_player_codes must not contain duplicates")
    bank = float(payload["bank"])
    selections = pd.DataFrame(payload["players"])
    if "purchase_price" not in selections:
        raise ValueError("every squad player must contain purchase_price")
    columns = [
        "player_code",
        "player_id",
        "web_name",
        "team_code",
        "team",
        "position",
        "status",
        "now_cost",
    ]
    resolved = selections.merge(
        catalog[columns], on="player_code", how="left", validate="one_to_one"
    )
    resolved["purchase_price"] = pd.to_numeric(resolved["purchase_price"], errors="raise")
    resolved["selling_price"] = [
        calculate_selling_price(purchase, current)
        for purchase, current in zip(resolved["purchase_price"], resolved["now_cost"])
    ]
    return resolved, bank, excluded_codes


def _lineup_scores(points: np.ndarray, positions: np.ndarray) -> np.ndarray:
    """Exact legal XI plus captain scores for a batch of squads and Gameweeks."""
    ranked = {
        position: np.sort(points[:, positions == position, :], axis=1)[:, ::-1, :]
        for position in POSITION_COUNTS
    }
    best = np.full((points.shape[0], points.shape[2]), -np.inf)
    for defenders in range(3, 6):
        for midfielders in range(2, 6):
            forwards = 10 - defenders - midfielders
            if not 1 <= forwards <= 3:
                continue
            formation = (("Goalkeeper", 1), ("Defender", defenders),
                         ("Midfielder", midfielders), ("Forward", forwards))
            selected = [ranked[position][:, :amount, :] for position, amount in formation]
            total = sum(values.sum(axis=1) for values in selected)
            captain = np.maximum.reduce([values[:, 0, :] for values in selected])
            best = np.maximum(best, total + captain)
    return best


def _exact_lineup_score(squad: pd.DataFrame, points_column: str) -> float:
    points = pd.to_numeric(squad[points_column], errors="coerce").fillna(0).to_numpy(float)
    excluded = squad.get("excluded", pd.Series(False, index=squad.index)).fillna(False)
    points = np.where(excluded.to_numpy(bool), -np.inf, points)
    best = float(_lineup_scores(points[None, :, None], squad["position"].to_numpy())[0, 0])
    if not np.isfinite(best):
        raise ValueError("no legal starting XI can be formed")
    return best


def _transfer_options(
    user_squad: pd.DataFrame,
    bank: float,
    forecast: pd.DataFrame,
    gameweeks: list[int],
) -> pd.DataFrame:
    point_columns = [f"GW{gw}_predicted_points" for gw in gameweeks]
    pool = forecast.set_index("player_code", drop=False)
    squad = user_squad.reset_index(drop=True)
    owned = pool.loc[squad["player_code"]]
    squad_points = owned[point_columns].to_numpy(float)
    exclusions = owned["excluded"].to_numpy(bool)
    eligible_points = np.where(exclusions[:, None], -np.inf, squad_points)
    positions = squad["position"].to_numpy()
    weights = np.asarray(HORIZON_WEIGHTS[:len(gameweeks)])
    base = _lineup_scores(eligible_points[None, :, :], positions)[0]
    if not np.isfinite(base).all():
        raise ValueError("current squad cannot form a legal XI without excluded players")
    base_boost = squad_points.sum(axis=0) + eligible_points.max(axis=0)
    candidates = pool.loc[_selectable(forecast, gameweeks).to_numpy() & ~pool.index.isin(owned.index)]
    club_counts = Counter(squad["team_code"])
    options = []
    for index, outgoing in squad.iterrows():
        selling = calculate_selling_price(outgoing["purchase_price"], outgoing["now_cost"])
        funds = bank + selling
        counts = club_counts.copy()
        counts[outgoing["team_code"]] -= 1
        full_clubs = [club for club, count in counts.items() if count >= 3]
        incoming = candidates.loc[
            candidates["position"].eq(outgoing["position"])
            & candidates["now_cost"].le(funds + 1e-9)
            & ~candidates["team_code"].isin(full_clubs)
        ]
        if incoming.empty:
            continue
        raw = incoming[point_columns].to_numpy(float)
        batch = np.repeat(eligible_points[None, :, :], len(incoming), axis=0)
        batch[:, index, :] = raw
        scores = _lineup_scores(batch, positions)
        gains = scores - base
        boost = (squad_points.sum(axis=0) - squad_points[index] + raw
                 + batch.max(axis=1) - base_boost)
        for j, player in enumerate(incoming.itertuples(index=False)):
            if not np.isfinite(gains[j]).all():
                continue
            options.append(dict(
                out_player_code=int(outgoing["player_code"]), out=outgoing["web_name"],
                in_player_code=int(player.player_code), **{"in": player.web_name},
                selling_price=selling, buy_price=float(player.now_cost),
                bank_after=round(funds - float(player.now_cost), 10),
                weighted_gain=float(gains[j] @ weights),
                weekly_gains={str(gw): float(gain) for gw, gain in zip(gameweeks, gains[j])},
                bench_boost_gains={str(gw): float(gain) for gw, gain in zip(gameweeks, boost[j])},
            ))
    columns = ["out_player_code", "out", "in_player_code", "in", "selling_price",
               "buy_price", "bank_after", "weighted_gain", "weekly_gains", "bench_boost_gains"]
    return pd.DataFrame(options, columns=columns).sort_values(
        ["weighted_gain", "out_player_code", "in_player_code"],
        ascending=[False, True, True], kind="mergesort",
    ).reset_index(drop=True)


def _observed_number(player: pd.Series, key: str) -> float | None:
    value = player.get(key)
    return float(value) if isinstance(value, (int, float, np.number)) and np.isfinite(value) else None


def decision_evidence(player: pd.Series, gw: int) -> dict:
    """Historical role indicators, not calibrated appearance probabilities."""
    appearance = _observed_number(player, "appearance_rate")
    minutes = _observed_number(player, "minutes_when_playing")
    xg = _observed_number(player, "expected_goals_per90")
    xa = _observed_number(player, "expected_assists_per90")
    rate_minutes = _observed_number(player, "rate_minutes")
    xgi = xg + xa if xg is not None and xa is not None and rate_minutes is not None and rate_minutes >= 180 else None
    threat = xgi * minutes / 90 * appearance if xgi is not None and minutes is not None and appearance is not None else None
    return dict(predicted_points=_observed_number(player, f"GW{gw}_predicted_points"),
                penalties_order=_observed_number(player, "penalties_order_lag1"),
                availability=_observed_number(player, f"GW{gw}_availability"),
                appearance_rate=appearance, minutes_when_playing=minutes,
                sixty_minute_rate=_observed_number(player, "sixty_minute_rate"),
                xgi_per90=xgi, attacking_involvement=threat)


def _review_reasons(challenger: dict, favourite: dict, compare_attack: bool) -> list[str]:
    reasons = []
    for key, threshold, label in (
        ("availability", .15, "Better forecast availability"),
        ("sixty_minute_rate", .15, "More frequent 60-minute appearances"),
    ):
        a, b = challenger[key], favourite[key]
        if a is not None and b is not None and a - b >= threshold - 1e-9:
            reasons.append(label)
    a, b = challenger["attacking_involvement"], favourite["attacking_involvement"]
    if compare_attack and a is not None and b is not None and a - b >= .1 - 1e-9 and all(
        e["availability"] is not None and e["availability"] >= .9
        and e["appearance_rate"] is not None and e["appearance_rate"] >= .8
        and e["minutes_when_playing"] is not None and e["minutes_when_playing"] >= 60
        for e in (challenger, favourite)
    ):
        reasons.append("Higher recent attacking involvement")
    return reasons


def decision_review(squad: pd.DataFrame, gw: int, starters: list, captain) -> dict:
    """Surface legal close calls without silently changing the raw model XI."""
    column = f"GW{gw}_predicted_points"
    excluded = squad.get("excluded", pd.Series(False, index=squad.index)).fillna(False).astype(bool)
    bench = squad.loc[~squad.index.isin(starters)].sort_values(
        [column, "player_code"], ascending=[False, True], kind="mergesort")
    bench = pd.concat([bench.loc[bench.position.eq("Goalkeeper")], bench.loc[~bench.position.eq("Goalkeeper")]])
    evidence = {idx: decision_evidence(row, gw) for idx, row in squad.iterrows()}
    code = lambda idx: int(squad.at[idx, "player_code"])
    raw_points = float(squad.loc[starters, column].sum() + squad.at[captain, column])
    swaps = []
    for incoming in bench.index:
        if excluded.at[incoming] or evidence[incoming]["availability"] == 0:
            continue
        for outgoing in starters:
            alternative = [idx for idx in starters if idx != outgoing] + [incoming]
            counts = squad.loc[alternative, "position"].value_counts()
            if not all(low <= counts.get(pos, 0) <= high for pos, (low, high) in LINEUP_LIMITS.items()):
                continue
            points = squad.loc[alternative, column]
            gap = max(0., raw_points - float(points.sum() + points.max()))
            if gap > .5 + 1e-9:
                continue
            reasons = _review_reasons(evidence[incoming], evidence[outgoing],
                                      squad.at[incoming, "position"] == squad.at[outgoing, "position"]
                                      and squad.at[incoming, "position"] in {"Midfielder", "Forward"})
            swaps.append(dict(in_player_code=code(incoming), out_player_code=code(outgoing),
                              forecast_cost=gap, reasons=reasons,
                              captain_player_code=code(captain if captain in alternative and abs(points.max() - squad.at[captain, column]) < 1e-9 else points.idxmax()),
                              incoming_evidence=evidence[incoming], outgoing_evidence=evidence[outgoing]))
    swaps.sort(key=lambda x: (not bool(x["reasons"]), x["forecast_cost"], x["in_player_code"], x["out_player_code"]))
    captains = []
    for idx in starters:
        gap = float(squad.at[captain, column] - squad.at[idx, column])
        if idx != captain and evidence[idx]["availability"] != 0:
            captains.append(dict(player_code=code(idx), forecast_cost=max(0., gap),
                                 reasons=_review_reasons(evidence[idx], evidence[captain],
                                                         squad.at[idx, "position"] == squad.at[captain, "position"]
                                                         and squad.at[idx, "position"] in {"Midfielder", "Forward"}),
                                 evidence=evidence[idx]))
    captains.sort(key=lambda x: (x["forecast_cost"] > 1.0 + 1e-9, not bool(x["reasons"]) if x["forecast_cost"] <= 1.0 + 1e-9 else False, x["forecast_cost"], x["player_code"]))
    flags = [code(idx) for idx in squad.index if not excluded.at[idx] and (
        evidence[idx]["availability"] is not None and evidence[idx]["availability"] < .9
        or evidence[idx]["sixty_minute_rate"] is not None and evidence[idx]["sixty_minute_rate"] < .6
    )]
    bench_points = float(bench[column].sum())
    return dict(bench_points=bench_points, boost_points=raw_points + bench_points,
                bench_order=bench.player_code.astype(int).tolist(), availability_flags=flags,
                swaps=swaps[:5], captains=captains[:4], captain_evidence=evidence[captain])


def transfer_review(transfers: pd.DataFrame, bank: float, gameweeks: list[int]) -> dict:
    """Compare the best normal, cash-raising and Bench Boost moves; never activate chips."""
    if transfers.empty or "weekly_gains" not in transfers:
        return dict(funding_transfer=None, bench_boost_transfers={str(gw): None for gw in gameweeks})
    funding = transfers.loc[transfers.bank_after.ge(bank + .3 - 1e-9) & transfers.weighted_gain.ge(-1)]
    boosts = {}
    for gw in gameweeks:
        key = str(gw)
        gains = transfers.bench_boost_gains.map(lambda g: g[key])
        best = gains.idxmax()
        boosts[key] = transfers.loc[best].to_dict() if gains.loc[best] > 1e-9 else None
    return dict(funding_transfer=funding.iloc[0].to_dict() if not funding.empty else None,
                bench_boost_transfers=boosts)


def two_week_plan(user_squad: pd.DataFrame, bank: float, forecast: pd.DataFrame,
                  gameweeks: list[int], transfers: pd.DataFrame) -> dict | None:
    """Bounded two-step lookahead; fixed prices and one transfer at each deadline."""
    if len(gameweeks) < 2 or transfers.empty:
        return None
    first_week, second_week = gameweeks[:2]
    cash_moves = transfers.loc[transfers.bank_after.ge(bank + .3 - 1e-9)
                               & transfers.weighted_gain.ge(-2)]
    boost_moves = transfers.sort_values("weighted_gain", ascending=False).copy()
    boost_moves["_boost"] = boost_moves.bench_boost_gains.map(lambda g: g[str(first_week)])
    shortlist = pd.concat([transfers.head(6), cash_moves.head(4),
                           boost_moves.nlargest(2, "_boost").drop(columns="_boost")])
    shortlist = shortlist.drop_duplicates(["out_player_code", "in_player_code"])
    metadata = forecast.set_index("player_code")
    weights = np.asarray(HORIZON_WEIGHTS[1:len(gameweeks)])
    best = None
    for _, first in shortlist.iterrows():
        updated = user_squad.copy()
        index = updated.index[updated.player_code.eq(first.out_player_code)][0]
        player = metadata.loc[first.in_player_code]
        for key in ("player_code", "player_id", "web_name", "team_code", "team", "position", "status", "now_cost"):
            if key in updated:
                updated.at[index, key] = first.in_player_code if key == "player_code" else player.get(key)
        updated.at[index, "purchase_price"] = first.buy_price
        later = _transfer_options(updated, float(first.bank_after), forecast, gameweeks[1:])
        # Avoid selling the player just bought or buying back the player just sold.
        later = later.loc[~later.out_player_code.eq(first.in_player_code) & ~later.in_player_code.eq(first.out_player_code)]
        if later.empty:
            continue
        gain = later.weekly_gains.map(lambda gains: float(np.asarray(
            [gains[str(gw)] for gw in gameweeks[1:]]) @ weights))
        index = gain.idxmax()
        if gain.loc[index] <= 1e-9:
            continue
        total = float(first.weighted_gain + gain.loc[index])
        if total > max(0., float(transfers.iloc[0].weighted_gain)) + 1e-9 and (best is None or total > best["weighted_gain"] + 1e-9):
            best = dict(first=first.to_dict(), second=later.loc[index].to_dict(),
                        first_week=first_week, second_week=second_week,
                        weighted_gain=total, bank_after=float(later.loc[index, "bank_after"]))
    return best


def _data_sha() -> str:
    override = os.environ.get("FPL_DATA_SHA", "").strip()
    if override:
        return override
    result = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    return result.stdout.strip() if result.returncode == 0 else "unknown"


def _model_sha() -> str:
    sources = ("fpl_predictions.py", "match_features.py", "player_availability.py")
    return hashlib.sha256(b"".join((ROOT / "scripts" / name).read_bytes() for name in sources)).hexdigest()


def _markdown_table(headers: list[str], rows: Iterable[Iterable[object]]) -> str:
    def clean(value: object) -> str:
        if value is None or (isinstance(value, float) and np.isnan(value)):
            return "n/a"
        return str(value).replace("|", "\\|").replace("\n", " ")

    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    lines.extend("| " + " | ".join(clean(value) for value in row) + " |" for row in rows)
    return "\n".join(lines)


def _render_markdown(
    forecast: pd.DataFrame,
    evaluation: dict[str, dict[str, float | None]],
    season: str,
    gameweeks: list[int],
    recommended_codes: set[int],
    transfers: pd.DataFrame | None,
    evaluation_context: dict[str, object] | None = None,
    incomplete_source: list[dict[str, object]] | None = None,
    live_performance: pd.DataFrame | None = None,
    user_squad: pd.DataFrame | None = None,
    bank: float = 0.0,
    strategy: dict | None = None,
) -> str:
    point_columns = [f"GW{gameweek}_predicted_points" for gameweek in gameweeks]
    lines = [
        f"# FPL predictions: {season}, GW{gameweeks[0]}",
        "",
        f"Last generated: {datetime.now(UTC):%Y-%m-%d %H:%M UTC}",
        "",
        f"Data commit: `{_data_sha()}`",
        "",
        "## Data freshness",
        "",
    ]
    if incomplete_source:
        lines.append("**⚠️ Some relevant Premier League fixtures are not complete.**")
        lines.append("")
        for progress in incomplete_source:
            deferred = ", ".join(progress["deferred_teams"])
            if progress.get("is_target"):
                lines.append(
                    f"- GW{progress['gameweek']}: {progress['finished']}/{progress['total']} fixtures "
                    "finished. This forecast targets a Gameweek already under way; played results "
                    "are not used because they were unavailable at its deadline."
                )
            else:
                lines.append(
                    f"- GW{progress['gameweek']}: {progress['finished']}/{progress['total']} fixtures "
                    f"finished. Completed clubs contribute current-season form; {deferred} are deferred."
                )
        lines.extend(
            (
                "",
                "Incomplete Gameweeks are not scored in live performance reporting until the "
                "official data is finished and checked.",
                "",
            )
        )
    else:
        lines.extend(
            (
                f"All scheduled Premier League fixtures before GW{gameweeks[0]} are complete.",
                "",
            )
        )
    lines.extend(
        (
        "The model learns from 2025/26 and completed, checked current-season Gameweeks. "
        "An equal-weight blend balances the original features with recent participation, "
        "longer-window per-90 rates, set-piece roles and observed "
        "workload across league, cup, European and friendly matches. Five-GW forecast weights are "
        f"{list(HORIZON_WEIGHTS[:len(gameweeks)])}; prices remain fixed. Dated suspensions expire "
        "and later injury-return forecasts use a conservative historical recovery rate.",
        "",
        "## Walk-forward evaluation (historical GWs 31-38)",
        "",
        _markdown_table(
            ["Method", "MAE", "RMSE", "Spearman"],
            (
                (
                    name,
                    f"{values['mae']:.3f}",
                    f"{values['rmse']:.3f}",
                    "n/a" if values["spearman"] is None else f"{values['spearman']:.3f}",
                )
                for name, values in evaluation.items()
            ),
        ),
        "",
        )
    )
    if evaluation_context:
        played = evaluation_context["played"]
        played_spearman = (
            "n/a" if played["spearman"] is None else f"{played['spearman']:.3f}"
        )
        lines.extend(
            (
                f"Evaluation covers {evaluation_context['rows']:,} player-Gameweeks; "
                f"{evaluation_context['zero_actual_pct']:.1f}% scored zero. Among "
                f"{evaluation_context['played_rows']:,} appearances, model MAE is "
                f"{played['mae']:.3f} and Spearman is {played_spearman}.",
                "",
                f"The predicted top 20 averaged {evaluation_context['top20_actual_mean']:.2f} "
                f"actual points versus {evaluation_context['pool_actual_mean']:.2f} for the "
                "selectable pool.",
                "",
            )
        )
    lines.extend(("## Live-season performance", ""))
    if live_performance is None or live_performance.empty:
        lines.extend(
            (
                "No completed archived Gameweek forecast is available yet. Forecasts are only "
                "scored after official data is finished and checked.",
                "",
            )
        )
    else:
        lines.extend(
            (
                _markdown_table(
                    ["GW", "MAE", "RMSE", "Spearman", "Top 20", "Pool", "XI + captain", "FPL avg"],
                    (
                        (
                            int(row.gameweek),
                            f"{row.model_mae:.3f}",
                            f"{row.model_rmse:.3f}",
                            "n/a" if pd.isna(row.model_spearman) else f"{row.model_spearman:.3f}",
                            f"{row.top20_actual_mean:.2f}",
                            f"{row.pool_actual_mean:.2f}",
                            f"{row.optimal_xi_captain_points:.0f}",
                            "n/a" if pd.isna(row.fpl_average) else f"{row.fpl_average:.0f}",
                        )
                        for row in live_performance.itertuples(index=False)
                    ),
                ),
                "",
                "XI + captain is measured before autosubs; archived exclusions are omitted from "
                "forecast-skill metrics. These frozen forecasts may come from earlier model versions.",
                "",
            )
        )
    if gameweeks[0] == 1:
        lines.extend(
            (
                "## GW1 history coverage",
                "",
                "GW1 history coverage is deliberately capped below `high`: returning players carry "
                "2025/26 history by `player_code`, while new players are marked cold starts. "
                "Blank current Elo uses 2025/26 club Elo; promoted clubs use the prior league-low "
                "Elo and are explicitly flagged.",
                "",
            )
        )
    lines.extend(_recent_performers_markdown(forecast, gameweeks[0]))
    recent_points = forecast.set_index("player_code")["recent_gameweek_points"]
    lines.extend((
        "Last 5 GW points are recorded current-season FPL totals, oldest to newest. "
        "Zero-point weeks are included. Double Gameweeks combine multiple matches; "
        "fewer entries mean fewer completed Gameweeks are available.",
        "",
    ))
    top = forecast.loc[~forecast["excluded"]].sort_values(
        [point_columns[0], "player_code"], ascending=[False, True], kind="mergesort"
    ).head(20)
    lines.extend(
        (
            f"## Top GW{gameweeks[0]} player forecasts",
            "",
            _markdown_table(
                [
                    "Player",
                    "Last 5 GW points",
                    "Club",
                    "Pos",
                    *[f"GW{gw}" for gw in gameweeks],
                    "5GW score",
                    "5GW value",
                    "History coverage",
                    "Raw drivers",
                ],
                (
                    (
                        row.web_name,
                        row.recent_gameweek_points,
                        row.team_short_name,
                        row.position,
                        *[f"{getattr(row, column):.2f}" for column in point_columns],
                        f"{row.weighted_score:.2f}",
                        f"{row.predicted_value:.2f}",
                        row.confidence,
                        row.drivers,
                    )
                    for row in top.itertuples(index=False)
                ),
            ),
            "",
            "Raw drivers are descriptive inputs, not SHAP or causal attributions.",
            "History coverage measures available rows, not calibrated prediction certainty. "
            "Missing match records do not prove that a player rested.",
            "",
        )
    )
    title = "ML-optimal £100m squad"
    if user_squad is not None:
        costs, budget = _squad_budget(forecast, user_squad, bank)
        remaining = budget - costs.loc[forecast["player_code"].isin(recommended_codes)].sum()
        lines.extend((
            "## Your budget", "",
            f"Bank: **£{bank:.1f}m**. Current squad selling value: **£{user_squad['selling_price'].sum():.1f}m**. "
            f"Total available funds: **£{budget:.1f}m**.", "",
            "A transfer can spend your bank plus the outgoing player's selling price. "
            "Keeping a player does not require buying them back at their current price.", "",
            f"The squad comparison below is affordable with **£{max(0.0, remaining):.1f}m** left in the bank. "
            "It may require multiple transfers; use the one-transfer recommendation for your next move.", "",
        ))
        title = "ML-optimal squad within your budget"
    squads = [(title, forecast["player_code"].isin(recommended_codes), "")]
    if transfers is not None:
        squads.append(("Your current squad", forecast["current_squad"], "current_"))
    for title, selected, prefix in squads:
        squad = forecast.loc[selected].sort_values(
            ["position", "weighted_score", "player_code"],
            ascending=[True, False, True],
            kind="mergesort",
        )
        lines.extend(
            (
                f"## {title}",
                "",
                _markdown_table(
                    [
                        "Player",
                        "Last 5 GW points",
                        "Club",
                        "Position",
                        "Cost",
                        "Weighted score",
                        "Starts",
                        "Captains",
                        "Vice-captains",
                    ],
                    (
                        (
                            row.web_name,
                            row.recent_gameweek_points,
                            row.team_short_name,
                            row.position,
                            f"£{row.now_cost:.1f}m",
                            f"{row.weighted_score:.2f}",
                            ", ".join(
                                f"GW{gw}"
                                for gw in gameweeks
                                if getattr(row, f"{prefix}GW{gw}_lineup")
                            ) or "Bench",
                            ", ".join(
                                f"GW{gw}"
                                for gw in gameweeks
                                if getattr(row, f"{prefix}GW{gw}_captain")
                            ) or "—",
                            ", ".join(
                                f"GW{gw}"
                                for gw in gameweeks
                                if getattr(row, f"{prefix}GW{gw}_vice_captain")
                            ) or "—",
                        )
                        for row in squad.itertuples(index=False)
                    ),
                ),
                "",
                f"Squad cost: £{squad['now_cost'].sum():.1f}m.",
                "",
            )
        )
    if transfers is not None:
        lines.extend(("## One-transfer recommendation", ""))
        if transfers.empty or transfers.iloc[0]["weighted_gain"] <= 1e-9:
            lines.extend(("**HOLD** — no legal same-position swap has a positive projected gain.", ""))
        else:
            best = transfers.iloc[0]
            lines.extend(
                (
                    f"**{best['out']} → {best['in']}** (projected weighted XI+captain gain "
                    f"{best['weighted_gain']:.2f}).",
                    "",
                )
            )
        lines.extend(
            (
                _markdown_table(
                    ["Out", "Last 5 GW points (out)", "In", "Last 5 GW points (in)", "Sell", "Buy", "Bank after", "XI+captain gain"],
                    (
                        (
                            row.out,
                            recent_points.loc[row.out_player_code],
                            row["in"],
                            recent_points.loc[row.in_player_code],
                            f"£{row.selling_price:.1f}m",
                            f"£{row.buy_price:.1f}m",
                            f"£{row.bank_after:.1f}m",
                            f"{row.weighted_gain:.2f}",
                        )
                        for _, row in transfers.head(10).iterrows()
                    ),
                ),
                "",
            )
        )
    if user_squad is not None:
        owned = forecast.loc[forecast.player_code.isin(user_squad.player_code)]
        gw = gameweeks[0]
        column = f"GW{gw}_predicted_points"
        starters, captain = best_lineup(owned, column)
        review = decision_review(owned, gw, starters, captain)
        names = owned.set_index("player_code").web_name
        lines.extend((f"## GW{gw} decision review", "",
                      "Raw forecasts remain unchanged. Close calls are review candidates, not validated overrides.",
                      f"Projected bench: {review['bench_points']:.2f}; gross Bench Boost total: {review['boost_points']:.2f} (before autosubs).",
                      "Bench order (reserve keeper first): " + ", ".join(names.loc[review["bench_order"]]), ""))
        if review["availability_flags"]:
            lines.extend(("Check minutes/availability: " + ", ".join(names.loc[review["availability_flags"]]), ""))
        for swap in review["swaps"]:
            reason = "; ".join(swap["reasons"]) or "Close forecast; check team news and role"
            lines.append(f"- Start {names.loc[swap['in_player_code']]} instead of {names.loc[swap['out_player_code']]}: {swap['forecast_cost']:.2f} projected XI cost. {reason}.")
        for alternative in review["captains"]:
            reason = "; ".join(alternative["reasons"]) or "Close forecast; compare role and news"
            lines.append(f"- Captain alternative {names.loc[alternative['player_code']]}: {alternative['forecast_cost']:.2f} projected points behind. {reason}.")
        lines.append("")
        if transfers is not None:
            strategy = strategy or transfer_review(transfers, bank, gameweeks)
            funding = strategy["funding_transfer"]
            boost = strategy["bench_boost_transfers"][str(gw)]
            if funding:
                lines.extend((f"Funding option: {funding['out']} → {funding['in']}, £{funding['bank_after']:.1f}m bank, {funding['weighted_gain']:+.2f} weighted XI gain.", ""))
            if boost:
                lines.extend((f"Bench Boost option: {boost['out']} → {boost['in']}, {boost['bench_boost_gains'][str(gw)]:+.2f} projected full-15 plus captain gain.", ""))
            plan = strategy.get("two_week_plan")
            if plan:
                first, second = plan["first"], plan["second"]
                lines.extend((f"Conditional two-week route: GW{plan['first_week']} {first['out']} → {first['in']}; GW{plan['second_week']} {second['out']} → {second['in']}. {plan['weighted_gain']:+.2f} weighted XI gain, £{plan['bank_after']:.1f}m bank. Bounded shortlist, fixed prices, before hits.", ""))
            lines.extend(("Check free transfers, chip availability, fixtures and late team news before confirming. Rolling is an option; gains are before hits.", ""))
    lines.extend(
        (
            "## Limits",
            "",
            "Predictions are estimates, not guarantees. Bench Boost totals are illustrative; other chips, transfer hits, "
            "price-change forecasts, or recursive future form.",
            "",
        )
    )
    return "\n".join(lines)


PERFORMANCE_COLUMNS = (
    "season",
    "gameweek",
    "data_commit_sha",
    "model_version",
    "players",
    "appeared",
    "zero_actual_pct",
    "model_mae",
    "model_rmse",
    "model_spearman",
    "rolling_mae",
    "rolling_rmse",
    "rolling_spearman",
    "ep_next_mae",
    "ep_next_rmse",
    "ep_next_spearman",
    "appeared_model_mae",
    "appeared_model_spearman",
    "top20_actual_mean",
    "pool_actual_mean",
    "optimal_xi_captain_points",
    "current_xi_captain_points",
    "fpl_average",
)


def _truth(values: pd.Series) -> pd.Series:
    return values.fillna(False).astype(str).str.lower().eq("true")


def _squad_actual_points(frame: pd.DataFrame, prefix: str, gameweek: int) -> float | None:
    lineup_column = f"{prefix}GW{gameweek}_lineup"
    captain_column = f"{prefix}GW{gameweek}_captain"
    vice_column = f"{prefix}GW{gameweek}_vice_captain"
    if lineup_column not in frame or not _truth(frame[lineup_column]).any():
        return None
    lineup = _truth(frame[lineup_column])
    captain = frame.loc[_truth(frame[captain_column])]
    vice = frame.loc[_truth(frame[vice_column])]
    captain_bonus = 0.0
    if not captain.empty and float(captain.iloc[0]["minutes"]) > 0:
        captain_bonus = float(captain.iloc[0]["actual_points"])
    elif not vice.empty and float(vice.iloc[0]["minutes"]) > 0:
        captain_bonus = float(vice.iloc[0]["actual_points"])
    return float(frame.loc[lineup, "actual_points"].sum() + captain_bonus)


def _live_performance(output_dir: Path, season: str) -> pd.DataFrame:
    archive_dir = output_dir / "archive" / season
    summaries = _read_csv(
        _season_path(season) / "gameweek_summaries.csv",
        ("id", "finished", "data_checked", "average_entry_score"),
    ).set_index("id")
    records: list[dict[str, object]] = []
    for path in sorted(archive_dir.glob("GW*.csv")) if archive_dir.is_dir() else []:
        match = re.fullmatch(r"GW(\d+)\.csv", path.name)
        if not match:
            continue
        gameweek = int(match.group(1))
        if gameweek not in summaries.index:
            continue
        summary = summaries.loc[gameweek]
        if not _truth(pd.Series([summary["finished"]])).iloc[0] or not _truth(
            pd.Series([summary["data_checked"]])
        ).iloc[0]:
            continue
        archived = _read_csv(
            path,
            (
                "player_id",
                f"GW{gameweek}_predicted_points",
                "baseline_rolling_points",
                "baseline_ep_next",
            ),
        )
        actual = _read_csv(
            DATA / season / "By Gameweek" / f"GW{gameweek}" / "player_gameweek_stats.csv",
            ("id", "event_points", "minutes"),
        )[["id", "event_points", "minutes"]]
        scored = archived.merge(
            actual,
            left_on="player_id",
            right_on="id",
            how="inner",
            validate="one_to_one",
        ).rename(columns={"event_points": "actual_points"})
        excluded = _truth(scored["excluded"]) if "excluded" in scored else pd.Series(False, index=scored.index)
        skill = scored.loc[~excluded].copy()
        observed = pd.to_numeric(skill["actual_points"], errors="raise").to_numpy(float)
        model = pd.to_numeric(
            skill[f"GW{gameweek}_predicted_points"], errors="raise"
        ).to_numpy(float)
        rolling = pd.to_numeric(skill["baseline_rolling_points"], errors="raise").to_numpy(float)
        ep_next = pd.to_numeric(skill["baseline_ep_next"], errors="raise").to_numpy(float)
        model_metrics = _metrics(observed, model)
        rolling_metrics = _metrics(observed, rolling)
        ep_next_metrics = _metrics(observed, ep_next)
        appeared = pd.to_numeric(skill["minutes"], errors="coerce").fillna(0).gt(0).to_numpy()
        appeared_metrics = _metrics(observed[appeared], model[appeared])
        fixtures = _read_csv(_fixture_file(season, gameweek), ("home_team", "away_team"))
        fixture_teams = set(
            pd.concat([fixtures["home_team"], fixtures["away_team"]]).dropna().astype(int)
        )
        selectable = _selectable(skill.assign(excluded=False), [gameweek]) & pd.to_numeric(
            skill["team_code"], errors="coerce"
        ).isin(fixture_teams)
        pool = skill.loc[selectable]
        top = pool.nlargest(min(20, len(pool)), f"GW{gameweek}_predicted_points")
        records.append(
            {
                "season": season,
                "gameweek": gameweek,
                "data_commit_sha": str(archived.get("data_commit_sha", pd.Series(["unknown"])).iloc[0]),
                "model_version": str(archived.get("model_version", pd.Series(["legacy_v1"])).iloc[0]),
                "players": len(skill),
                "appeared": int(appeared.sum()),
                "zero_actual_pct": float(np.mean(observed == 0) * 100),
                "model_mae": model_metrics["mae"],
                "model_rmse": model_metrics["rmse"],
                "model_spearman": model_metrics["spearman"],
                "rolling_mae": rolling_metrics["mae"],
                "rolling_rmse": rolling_metrics["rmse"],
                "rolling_spearman": rolling_metrics["spearman"],
                "ep_next_mae": ep_next_metrics["mae"],
                "ep_next_rmse": ep_next_metrics["rmse"],
                "ep_next_spearman": ep_next_metrics["spearman"],
                "appeared_model_mae": appeared_metrics["mae"],
                "appeared_model_spearman": appeared_metrics["spearman"],
                "top20_actual_mean": float(top["actual_points"].mean()),
                "pool_actual_mean": float(pool["actual_points"].mean()),
                "optimal_xi_captain_points": _squad_actual_points(scored, "", gameweek),
                "current_xi_captain_points": _squad_actual_points(scored, "current_", gameweek),
                "fpl_average": pd.to_numeric(summary["average_entry_score"], errors="coerce"),
            }
        )
    return pd.DataFrame(records, columns=PERFORMANCE_COLUMNS)


def _before_gameweek_deadline(
    season: str, gameweek: int, now: pd.Timestamp | None = None
) -> bool:
    summaries = _read_csv(
        _season_path(season) / "gameweek_summaries.csv", ("id", "deadline_time")
    )
    deadline = pd.to_datetime(
        summaries.loc[summaries["id"].eq(gameweek), "deadline_time"], errors="coerce", utc=True
    )
    current = now if now is not None else pd.Timestamp.now(tz="UTC")
    return len(deadline) == 1 and pd.notna(deadline.iloc[0]) and current < deadline.iloc[0]


def _write_outputs(
    forecast: pd.DataFrame,
    markdown: str,
    output_dir: Path,
    gameweeks: list[int],
    season: str,
    live_performance: pd.DataFrame,
) -> tuple[Path, Path]:
    identity = [
        "data_commit_sha",
        "model_version",
        "model_code_sha",
        "forecast_created_at",
        "player_code",
        "player_id",
        "first_name",
        "second_name",
        "web_name",
        "team_code",
        "team",
        "team_short_name",
        "position",
        "status",
        "excluded",
        "now_cost",
        "selected_by_percent",
    ]
    identity = [column for column in identity if column in forecast]
    point_columns = [f"GW{gameweek}_predicted_points" for gameweek in gameweeks]
    decision_columns = ["recommended_squad", "current_squad"]
    for gameweek in gameweeks:
        decision_columns.extend(
            (
                f"GW{gameweek}_lineup",
                f"GW{gameweek}_captain",
                f"GW{gameweek}_vice_captain",
                f"current_GW{gameweek}_lineup",
                f"current_GW{gameweek}_captain",
                f"current_GW{gameweek}_vice_captain",
            )
        )
    extra_columns = [column for column in (
        *[f"GW{gameweek}_availability" for gameweek in gameweeks], *WORKLOAD_COLUMNS,
        *FORM_COLUMNS,
    ) if column in forecast]
    columns = identity + point_columns + extra_columns + [
        "weighted_score",
        "predicted_value",
        "confidence",
        "confidence_score",
        "data_coverage",
        "current_season_matches",
        "cold_start",
        "promoted_elo_fallback",
        "baseline",
        "baseline_rolling_points",
        "baseline_ep_next",
        "drivers",
        *decision_columns,
    ]
    output = forecast.loc[:, columns].sort_values(
        ["weighted_score", "player_code"], ascending=[False, True], kind="mergesort"
    )
    numeric = [
        *point_columns,
        "weighted_score",
        "predicted_value",
        "confidence_score",
        "data_coverage",
        "baseline",
        "baseline_rolling_points",
        "baseline_ep_next",
    ]
    output[numeric] = output[numeric].round(4)
    output_dir.mkdir(parents=True, exist_ok=True)
    csv_path, markdown_path = output_dir / "latest.csv", output_dir / "latest.md"
    csv_temp, markdown_temp = output_dir / ".latest.csv.tmp", output_dir / ".latest.md.tmp"
    output.to_csv(csv_temp, index=False, lineterminator="\n")
    markdown_temp.write_text(markdown, encoding="utf-8", newline="\n")
    csv_temp.replace(csv_path)
    markdown_temp.replace(markdown_path)
    performance_path = output_dir / "performance.csv"
    performance_temp = output_dir / ".performance.csv.tmp"
    performance_output = live_performance.copy()
    performance_numeric = performance_output.select_dtypes(include="number").columns
    performance_output[performance_numeric] = performance_output[performance_numeric].round(4)
    performance_output.to_csv(performance_temp, index=False, lineterminator="\n")
    performance_temp.replace(performance_path)
    if _before_gameweek_deadline(season, gameweeks[0]):
        archive_dir = output_dir / "archive" / season
        archive_dir.mkdir(parents=True, exist_ok=True)
        archive_path = archive_dir / f"GW{gameweeks[0]:02d}.csv"
        archive_temp = archive_dir / f".GW{gameweeks[0]:02d}.csv.tmp"
        output.to_csv(archive_temp, index=False, lineterminator="\n")
        archive_temp.replace(archive_path)
    return csv_path, markdown_path


def run(
    season: str | None = None,
    gameweek: int | None = None,
    squad_path: Path | None = None,
    output_dir: Path = ROOT / "predictions",
) -> tuple[Path, Path]:
    latest_season = _latest_season()
    season = season or latest_season
    if season != latest_season:
        raise ValueError(
            "historical season replay is not supported; use the latest data season to avoid look-ahead bias"
        )
    _season_path(season)
    gameweek = _next_unfinished_gameweek(season) if gameweek is None else gameweek
    if not 1 <= gameweek <= 38:
        raise ValueError("gameweek must be between 1 and 38")
    if not _before_gameweek_deadline(season, gameweek):
        raise ValueError("past-deadline gameweek replay is not supported with the live catalog; use evaluate_predictions.py")
    gameweeks = list(range(gameweek, min(gameweek + 5, 39)))

    training = _load_training_data()
    if season != TRAIN_SEASON:
        training = _load_training_data(season, gameweek, prior_history=training)
    model, evaluation, evaluation_context = _evaluate_and_fit(training)
    forecast = _forecast(model, training, season, gameweeks)
    if __package__:
        from scripts.fpml_data import write_snapshot
    else:
        from fpml_data import write_snapshot
    incomplete_source = _incomplete_source_gameweeks(season, gameweek)
    live_performance = _live_performance(output_dir, season)
    write_snapshot(forecast, season, gameweeks, evaluation, evaluation_context,
                   incomplete_source, live_performance, output_dir)
    user_squad = None
    bank = 0.0
    excluded_codes: set[int] = set()
    if squad_path is not None:
        user_squad, bank, excluded_codes = _resolve_user_squad(squad_path, forecast)
        user_squad["excluded"] = user_squad["player_code"].astype(int).isin(excluded_codes)
    forecast = _apply_exclusions(forecast, excluded_codes, gameweeks)
    selected_indices = _select_initial_squad(forecast, gameweeks, user_squad, bank)
    recommended = forecast.loc[selected_indices]
    recommended_codes = set(recommended["player_code"].astype(int))
    forecast["data_commit_sha"] = _data_sha()
    forecast["model_version"] = MODEL_VERSION
    forecast["model_code_sha"] = _model_sha()
    forecast["forecast_created_at"] = datetime.now(UTC).isoformat()
    forecast["recommended_squad"] = forecast["player_code"].astype(int).isin(recommended_codes)
    forecast["current_squad"] = False
    for gameweek_value in gameweeks:
        column = f"GW{gameweek_value}_predicted_points"
        lineup, captain = best_lineup(recommended, column)
        vice_captain = _vice_captain(recommended, lineup, captain, column)
        lineup_codes = set(forecast.loc[lineup, "player_code"].astype(int))
        captain_code = int(forecast.at[captain, "player_code"])
        vice_captain_code = int(forecast.at[vice_captain, "player_code"])
        forecast[f"GW{gameweek_value}_lineup"] = forecast["player_code"].astype(int).isin(lineup_codes)
        forecast[f"GW{gameweek_value}_captain"] = forecast["player_code"].astype(int).eq(captain_code)
        forecast[f"GW{gameweek_value}_vice_captain"] = forecast["player_code"].astype(int).eq(
            vice_captain_code
        )
        forecast[f"current_GW{gameweek_value}_lineup"] = False
        forecast[f"current_GW{gameweek_value}_captain"] = False
        forecast[f"current_GW{gameweek_value}_vice_captain"] = False

    transfers = None
    strategy = None
    if user_squad is not None:
        user_codes = set(user_squad["player_code"].astype(int))
        forecast["current_squad"] = forecast["player_code"].astype(int).isin(user_codes)
        user_squad = user_squad.merge(
            forecast[["player_code", *[f"GW{gw}_predicted_points" for gw in gameweeks]]],
            on="player_code",
            how="left",
            validate="one_to_one",
        )
        for gameweek_value in gameweeks:
            column = f"GW{gameweek_value}_predicted_points"
            lineup, captain = best_lineup(user_squad, column)
            vice_captain = _vice_captain(user_squad, lineup, captain, column)
            lineup_codes = set(user_squad.loc[lineup, "player_code"].astype(int))
            captain_code = int(user_squad.at[captain, "player_code"])
            vice_captain_code = int(user_squad.at[vice_captain, "player_code"])
            forecast[f"current_GW{gameweek_value}_lineup"] = forecast["player_code"].astype(int).isin(
                lineup_codes
            )
            forecast[f"current_GW{gameweek_value}_captain"] = forecast["player_code"].astype(int).eq(
                captain_code
            )
            forecast[f"current_GW{gameweek_value}_vice_captain"] = forecast[
                "player_code"
            ].astype(int).eq(vice_captain_code)
        transfers = _transfer_options(user_squad, bank, forecast, gameweeks)
        strategy = transfer_review(transfers, bank, gameweeks)
        strategy["two_week_plan"] = two_week_plan(user_squad, bank, forecast, gameweeks, transfers)

    markdown = _render_markdown(
        forecast,
        evaluation,
        season,
        gameweeks,
        recommended_codes,
        transfers,
        evaluation_context=evaluation_context,
        incomplete_source=incomplete_source,
        live_performance=live_performance,
        user_squad=user_squad,
        bank=bank,
        strategy=strategy,
    )
    return _write_outputs(
        forecast, markdown, output_dir, gameweeks, season, live_performance
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--season", help="latest data season in YYYY-YYYY form (default: auto-detect)")
    parser.add_argument(
        "--gameweek", type=int, help="first gameweek to forecast (default: next editable/upcoming)"
    )
    parser.add_argument("--squad", type=Path, help="optional current-squad JSON file")
    parser.add_argument(
        "--output-dir", type=Path, default=ROOT / "predictions", help="output directory"
    )
    args = parser.parse_args(argv)
    if args.squad is None and (ROOT / "squad.json").is_file():
        args.squad = ROOT / "squad.json"
    try:
        csv_path, markdown_path = run(
            args.season, args.gameweek, args.squad, args.output_dir
        )
    except (FileNotFoundError, ValueError, RuntimeError) as exc:
        parser.error(str(exc))
    print(f"Wrote {csv_path}")
    print(f"Wrote {markdown_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
