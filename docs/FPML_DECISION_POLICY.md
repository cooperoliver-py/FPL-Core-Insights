# FPML decision review v1

31 December 2026. The local implementation separates expected-point forecasts from football judgment. It changes the decision engine and interface, not the fitted gradient-boosting ensemble, forecast targets or training data.

## Workflow

1. Use the raw model XI and captain as a baseline. Inspect timestamp and deadline.
2. Review legal one-player lineup alternatives costing at most 0.5 projected points, including a possible captain change. Review up to four other captain candidates; a difference over 1 point requires stronger evidence. Raw forecasts remain visible and unchanged.
3. Compare historical minutes, availability, expected attacking involvement and known penalty order. An availability difference of 15 percentage points or recent 60-minute-rate difference of 15 percentage points flags a candidate; attacking-role evidence is considered within the same MID/FWD position when both have sufficient observed data, availability and minutes. These are deliberately explicit review hypotheses, not calibrated confidence or automatic overrides. Check credible external team news independently, especially given festive rotation.
4. Compare the best raw normal transfer, rolling, a cash-releasing move (at least £0.3m and at most one weighted point lost), and a gross Bench Boost scenario. Weekly gains reoptimise the legal XI and captain each GW; Bench Boost totals include all 15 plus the captain, before automatic substitutions or hits. The chip is not activated and its availability is not known.
5. A conditional two-deadline route searches a bounded shortlist of the six highest weighted-gain first transfers, four funding moves (at most two weighted points lost), and two best gross Bench Boost moves. For each, it evaluates all legal same-position second transfers on the remaining forecast weeks, respecting selling prices, club limits and bank, excluding immediate reversals. It reports a route only when it improves on the best positive single transfer. Prices and projections are fixed, hits and future free transfers are not inferred. It is not a globally optimal multi-transfer solver.
6. A new analysis must be calculated to see this review on an old saved result; older analyses remain readable. Only the explicit revision-checked Save button records changes after the user has made them in official FPL.

## Validation

- Baseline: 67 Python tests and 29 frontend tests.
- Frozen archived forecasts for completed, data-checked GWs 5–18 were checked against their actual results, with forecast timestamps before each deadline. This is a retrospective diagnostic, not a held-out or prospective proof. On the 14 real locked rosters (independent of which XI was actually selected), the raw model XI plus captain scored 685 before autosubs. A hypothetical first evidence-supported close swap fired five times: actual deltas 0, +1, +1, −5, +13, totaling +10. Excluding the last GW gives −3. The supported captain alternative fired once and scored −1. Thus there is **no evidence for automatically overriding model choices**; the review surfaces the decisions for human judgment.
- The existing archived current-squad and model-selected-squad series were also scored, separately. The recorded current roster is not necessarily the actual locked roster. Do not conflate these groups.
- The frozen GW18 close decision surfaced the omitted attacking midfielder against the selected midfielder at a model cost of approximately 0.18 points, with stronger recent attacking involvement. Tests cover the equivalent synthetic 0.13-point margin, formation legality, excluded/blank players, and unknown evidence.
- On the 31 December 16:40 UTC public forecast for GWs 19–23, 695 catalogue players, the batched exact transfer calculation produced all 1,689 identical legal candidates as the old engine, with maximum weighted gain difference below 3e-14. Three repeat calls per implementation on the same Mac: old median 1.025 s, new median 0.079 s. Full new local analysis, including the bounded route and review, measured 1.186 s once. These times exclude network, Render startup and hosted database operations; they are not a claim about hosted latency.
- The risk review, new transfer maths, preview/save/parity and interface suites passed locally. Desktop, 390px and 320px browser widths were checked with the current public snapshot and an isolated temporary SQLite store. An actual hypothetical transfer was calculated and discarded; the stored revision and original team remained unchanged. No real squad, public forecast archive, Supabase database, Render configuration, or upstream data was modified.

## Reproduce

From repository root:

```sh
OMP_NUM_THREADS=1 .venv/bin/python -m scripts.evaluate_decisions
# For a newer copied public archive/data, pass --archive PATH and --data PATH.
# Optional --picks-dir PATH contains per-GW GWxx.json files with official locked picks.
OMP_NUM_THREADS=1 .venv/bin/python -m unittest discover -s tests
npm --prefix frontend test
npm --prefix frontend run build
```

The evaluator does not retrieve or modify data or forecasts. It consumes only supplied files; it skips missing labels, incomplete weeks, or post-deadline forecast timestamps. Player IDs are used only within their own season. Do not use the retrospective results to claim a future guaranteed improvement.

## Next evidence to collect

Keep the forecasting model version unchanged until a chronological comparison supports an estimator change. Capture prospective pre-deadline review choices and later actual outcomes (without hindsight changes), compare independent projections and calibration by player role, assess forecast revisions between origins, and test cheap funding routes over a larger sequence. Bench autosubstitution, full hit/banking optimisation, price-change probabilities, live press-conference ingestion, chip inventories, and a true globally optimal future transfer plan remain unimplemented.
