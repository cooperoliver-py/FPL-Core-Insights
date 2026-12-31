import unittest
import json

import numpy as np
import pandas as pd

from scripts import fpl_predictions as engine
from scripts.fpml_data import analyse, private_report
from test_fpml import fixture


def close_squad():
    frame, squad, snapshot = fixture()
    frame["GW9_predicted_points"] = [3, 2, 4, 4, 4, 4, 1, 3.63, 3.5, 5, 5, 1, 6, 6, 6]
    frame["appearance_rate"] = .9
    frame["sixty_minute_rate"] = .9
    frame["minutes_when_playing"] = 85.
    frame["rate_minutes"] = 600.
    frame["expected_goals_per90"] = .2
    frame["expected_assists_per90"] = .2
    frame.loc[8, "expected_goals_per90"] = .5
    frame["excluded"] = False
    return frame, squad, snapshot


class DecisionTests(unittest.TestCase):
    def test_close_attacker_is_surfaced_without_rewriting_model(self):
        frame, _, _ = close_squad()
        starters, captain = engine.best_lineup(frame, "GW9_predicted_points")
        self.assertIn(7, starters)
        self.assertNotIn(8, starters)
        review = engine.decision_review(frame, 9, starters, captain)
        choice = next(x for x in review["swaps"] if x["in_player_code"] == 9 and x["out_player_code"] == 8)
        self.assertAlmostEqual(choice["forecast_cost"], .13)
        self.assertIn("Higher recent attacking involvement", choice["reasons"])
        self.assertEqual(review["bench_order"][0], 2)
        self.assertAlmostEqual(review["boost_points"], frame.GW9_predicted_points.sum() + frame.at[captain, "GW9_predicted_points"])
        for swap in review["swaps"]:
            ids = set(frame.loc[starters, "player_code"])
            ids.remove(swap["out_player_code"])
            ids.add(swap["in_player_code"])
            counts = frame[frame.player_code.isin(ids)].position.value_counts()
            self.assertTrue(all(low <= counts.get(pos, 0) <= high for pos, (low, high) in engine.LINEUP_LIMITS.items()))
            self.assertIn(swap["captain_player_code"], ids)

    def test_exclusions_zero_availability_and_missing_role(self):
        frame, _, _ = close_squad()
        frame.loc[8, "excluded"] = True
        frame.loc[8, "GW9_predicted_points"] = 0.
        starters, captain = engine.best_lineup(frame, "GW9_predicted_points")
        review = engine.decision_review(frame, 9, starters, captain)
        self.assertFalse(any(x["in_player_code"] == 9 for x in review["swaps"]))
        frame.loc[8, "excluded"] = False
        frame.loc[8, "GW9_availability"] = 0.
        self.assertEqual(engine.decision_evidence(frame.loc[8], 9)["availability"], 0.)
        self.assertIsNone(engine.decision_evidence(pd.Series(dtype=float), 9)["xgi_per90"])

    def test_batch_transfer_scores_match_independent_milp_and_boost(self):
        frame, _, _ = close_squad()
        frame["purchase_price"] = 5.
        frame["now_cost"] = 5.
        frame["GW10_availability"] = 1.
        frame["GW10_predicted_points"] = np.arange(15) / 3
        incoming = frame.iloc[[5, 8, 12]].copy()
        incoming["player_code"] = [16, 17, 18]
        incoming["team_code"] = [8, 8, 9]
        incoming["now_cost"] = [4.5, 5.3, 5.4]
        incoming["GW9_predicted_points"] = [5., 4., 5.]
        incoming["GW10_predicted_points"] = [4., 8., 7.]
        pool = pd.concat([frame, incoming], ignore_index=True)
        options = engine._transfer_options(frame, .4, pool, [9, 10])
        self.assertGreater(len(options), 0)
        for option in options.to_dict("records"):
            replacement = pool[pool.player_code.isin((set(frame.player_code) - {option["out_player_code"]}) | {option["in_player_code"]})]
            engine.validate_squad(replacement)
            self.assertGreaterEqual(option["bank_after"], 0)
            for gw in [9, 10]:
                col = f"GW{gw}_predicted_points"
                before, before_c = engine.best_lineup(frame, col)
                after, after_c = engine.best_lineup(replacement, col)
                expected = replacement.loc[after, col].sum() + replacement.at[after_c, col] - frame.loc[before, col].sum() - frame.at[before_c, col]
                self.assertAlmostEqual(option["weekly_gains"][str(gw)], expected)
                boost = replacement[col].sum() + replacement.at[after_c, col] - frame[col].sum() - frame.at[before_c, col]
                self.assertAlmostEqual(option["bench_boost_gains"][str(gw)], boost)
            self.assertAlmostEqual(option["weighted_gain"], option["weekly_gains"]["9"] + .9 * option["weekly_gains"]["10"])
        route = engine.two_week_plan(frame, .4, pool, [9, 10], options)
        self.assertIsNotNone(route)
        first, second = route["first"], route["second"]
        self.assertNotEqual(first["in_player_code"], second["out_player_code"])
        self.assertNotEqual(first["out_player_code"], second["in_player_code"])
        self.assertGreaterEqual(route["bank_after"], 0)
        self.assertAlmostEqual(route["weighted_gain"], first["weighted_gain"] + .9 * second["weekly_gains"]["10"])
        self.assertGreater(route["weighted_gain"], options.iloc[0].weighted_gain)
        self.assertAlmostEqual(second["bank_after"], first["bank_after"] + second["selling_price"] - second["buy_price"])

    def test_api_review_and_markdown_share_private_forecast_policy(self):
        frame, squad, snapshot = close_squad()
        snapshot["players"] = frame.drop(columns="excluded").to_dict("records")
        result = analyse(snapshot, squad)
        json.dumps(result, allow_nan=False)
        lineup = result["current"]["lineups"]["9"]
        self.assertEqual(result["decision_policy"], engine.DECISION_POLICY_VERSION)
        self.assertTrue(lineup["review"]["swaps"])
        self.assertEqual(lineup["bench"], lineup["review"]["bench_order"])
        _, report = private_report(snapshot, result)
        self.assertIn("GW9 decision review", report)
        self.assertIn("Bench Boost", report)
