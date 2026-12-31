"""Audit close-call review candidates on frozen forecasts, never retrain or rewrite archives."""
from pathlib import Path
import argparse
import json

import pandas as pd

from scripts import fpl_predictions as engine


def evaluate(archive: Path, season_data: Path, picks_dir: Path | None = None) -> pd.DataFrame:
    summaries = pd.read_csv(season_data / "gameweek_summaries.csv").set_index("id")
    rows = []
    for path in sorted(archive.glob("GW*.csv")):
        gw = int(path.stem[2:])
        if gw not in summaries.index:
            continue
        summary = summaries.loc[gw]
        if not (summary.finished and summary.data_checked):
            continue
        forecast = pd.read_csv(path)
        required = {"forecast_created_at", "player_id", "current_squad", "recommended_squad", f"GW{gw}_predicted_points"}
        if not required.issubset(forecast):
            continue
        timestamps = pd.to_datetime(forecast.forecast_created_at, utc=True, errors="coerce")
        if timestamps.isna().any() or not timestamps.lt(pd.to_datetime(summary.deadline_time, utc=True)).all():
            continue
        actual_path = season_data / "By Gameweek" / f"GW{gw}" / "player_gameweek_stats.csv"
        if not actual_path.exists():
            continue
        actual = pd.read_csv(actual_path).groupby("id")["total_points"].sum()
        squads = {label: forecast.loc[forecast[label]] for label in ("current_squad", "recommended_squad")}
        if picks_dir is not None:
            picks_path = picks_dir / f"GW{gw:02d}.json"
            if picks_path.exists():
                picks = json.loads(picks_path.read_text())["picks"]
                ids = {pick["element"] for pick in picks}
                locked = forecast.loc[forecast.player_id.isin(ids)]
                if len(ids) == len(locked) == 15 and not locked.get("excluded", pd.Series(False, index=locked.index)).any():
                    squads["locked_roster"] = locked
        for label, source in squads.items():
            squad = source.copy().set_index("player_code", drop=False).rename_axis(None)
            try:
                engine.validate_squad(squad)
                starters, captain = engine.best_lineup(squad, f"GW{gw}_predicted_points")
            except ValueError:
                continue
            # A missing target label is not assumed to be zero.
            observed = squad.player_id.map(actual)
            if observed.isna().any():
                continue
            review = engine.decision_review(squad, gw, starters, captain)
            raw = observed.loc[starters].sum() + observed.loc[captain]
            # Hypothesis only: choose the first surfaced alternative with evidence.
            # Captain and XI experiments are separate, with no hindsight selection.
            swap = next((x for x in review["swaps"] if x["reasons"]), None)
            alt = next((x for x in review["captains"] if x["reasons"] and x["forecast_cost"] <= 1.0 + 1e-9), None)
            swap_delta = (observed.loc[swap["in_player_code"]] - observed.loc[swap["out_player_code"]]
                          + observed.loc[swap["captain_player_code"]] - observed.loc[captain]) if swap else 0
            cap_delta = observed.loc[alt["player_code"]] - observed.loc[captain] if alt else 0
            rows.append(dict(gameweek=gw, squad=label, raw_actual=raw, review_candidates=len(review["swaps"]),
                             supported_swap=bool(swap), swap_actual_delta=swap_delta,
                             supported_captain=bool(alt), captain_actual_delta=cap_delta))
    return pd.DataFrame(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--season", default="2026-2027")
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--data", type=Path)
    parser.add_argument("--picks-dir", type=Path, help="optional local folder of official locked GWxx.json picks")
    args = parser.parse_args()
    results = evaluate(args.archive or engine.ROOT / "predictions" / "archive" / args.season,
                       args.data or engine.DATA / args.season, args.picks_dir)
    if results.empty:
        print("No eligible frozen forecasts were scored.")
    else:
        print(results.to_string(index=False))
        print("\nTotals by roster (hypothetical selections, prior to autosubs):")
        print(results.groupby("squad")[["raw_actual", "review_candidates", "supported_swap",
                                         "swap_actual_delta", "supported_captain", "captain_actual_delta"]].sum())
