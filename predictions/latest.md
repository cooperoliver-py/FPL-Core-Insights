# FPL predictions: 2026-2027, GW15

Last generated: 2026-12-07 08:48 UTC

Data commit: `f20328972b75f72d8e1e3e44b93bad56d826d514`

## Data freshness

All scheduled Premier League fixtures before GW15 are complete.

The model learns from 2025/26 and completed, checked current-season Gameweeks. An equal-weight blend balances the original features with recent participation, longer-window per-90 rates, set-piece roles and observed workload across league, cup, European and friendly matches. Five-GW forecast weights are [1.0, 0.9, 0.8, 0.7, 0.6]; prices remain fixed. Dated suspensions expire and later injury-return forecasts use a conservative historical recovery rate.

## Walk-forward evaluation (historical GWs 31-38)

| Method | MAE | RMSE | Spearman |
| --- | --- | --- | --- |
| HistGradientBoosting | 0.851 | 1.847 | 0.753 |
| Rolling points (5 GW) | 0.903 | 2.008 | 0.765 |
| Lagged FPL ep_next | 0.960 | 2.098 | 0.721 |

Evaluation covers 6,661 player-Gameweeks; 67.1% scored zero. Among 2,284 appearances, model MAE is 2.018 and Spearman is 0.370.

The predicted top 20 averaged 4.99 actual points versus 1.69 for the selectable pool.

## Live-season performance

| GW | MAE | RMSE | Spearman | Top 20 | Pool | XI + captain | FPL avg |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.528 | 2.580 | 0.553 | 3.40 | 1.88 | 39 | 50 |
| 2 | 1.211 | 2.131 | 0.697 | 6.60 | 1.74 | 112 | 81 |
| 3 | 1.211 | 2.030 | 0.750 | 4.25 | 1.83 | 44 | 51 |
| 4 | 1.278 | 2.257 | 0.711 | 5.40 | 1.91 | 72 | 69 |
| 5 | 1.240 | 2.245 | 0.746 | 5.15 | 2.02 | 47 | 48 |
| 6 | 1.120 | 2.092 | 0.724 | 4.70 | 1.85 | 55 | 58 |
| 7 | 1.190 | 2.075 | 0.708 | 4.40 | 1.80 | 81 | 59 |
| 8 | 1.198 | 2.107 | 0.720 | 4.40 | 1.89 | 71 | 45 |
| 9 | 1.100 | 1.908 | 0.760 | 5.25 | 1.78 | 62 | 47 |
| 10 | 1.148 | 2.067 | 0.759 | 4.80 | 1.83 | 70 | 55 |
| 11 | 1.277 | 2.327 | 0.718 | 2.90 | 1.91 | 45 | 35 |
| 12 | 1.178 | 2.199 | 0.745 | 4.50 | 1.78 | 61 | 46 |
| 13 | 1.089 | 1.917 | 0.757 | 3.80 | 1.84 | 38 | 43 |

XI + captain is measured before autosubs; archived exclusions are omitted from forecast-skill metrics. These frozen forecasts may come from earlier model versions.

## Top 20 players over the last 5 Gameweeks

Ranked by recorded FPL points in GW10–GW14. Average is total divided by recorded Gameweeks, including zero-point weeks. Missing Gameweeks are not treated as zero. Injured and excluded players are included.

| Player | Club | Pos | GW points (oldest to newest) | Total | Average | GWs recorded |
| --- | --- | --- | --- | --- | --- | --- |
| Wirtz | LIV | Midfielder | GW10: 13, GW11: 14, GW12: 7, GW13: 10, GW14: 2 | 46 | 9.20 | 5 |
| Barnes | NEW | Midfielder | GW10: 2, GW11: 7, GW12: 9, GW13: 15, GW14: 2 | 35 | 7.00 | 5 |
| Muniz | FUL | Forward | GW10: 7, GW11: 8, GW12: 6, GW13: 9, GW14: 4 | 34 | 6.80 | 5 |
| B.Fernandes | MUN | Midfielder | GW10: 10, GW11: 2, GW12: 4, GW13: 1, GW14: 16 | 33 | 6.60 | 5 |
| McBurnie | HUL | Forward | GW10: 2, GW11: 13, GW12: 12, GW13: 6, GW14: 0 | 33 | 6.60 | 5 |
| Calvert-Lewin | LEE | Forward | GW10: 2, GW11: 9, GW12: 7, GW13: 2, GW14: 13 | 33 | 6.60 | 5 |
| Barry | EVE | Forward | GW10: 16, GW11: 2, GW12: 2, GW13: 5, GW14: 8 | 33 | 6.60 | 5 |
| Alysson | AVL | Midfielder | GW10: 16, GW11: 3, GW12: 7, GW13: 1, GW14: 6 | 33 | 6.60 | 5 |
| Rudoni | COV | Midfielder | GW10: 2, GW11: 10, GW12: 2, GW13: 10, GW14: 8 | 32 | 6.40 | 5 |
| Roefs | SUN | Goalkeeper | GW10: 9, GW11: 11, GW12: 1, GW13: 2, GW14: 9 | 32 | 6.40 | 5 |
| Gibbs-White | NFO | Midfielder | GW10: 5, GW11: 2, GW12: 13, GW13: 8, GW14: 3 | 31 | 6.20 | 5 |
| Hill | BOU | Defender | GW10: 4, GW11: 14, GW12: 4, GW13: 8, GW14: 1 | 31 | 6.20 | 5 |
| Tzolakis | HUL | Goalkeeper | GW10: 6, GW11: 10, GW12: 1, GW13: 3, GW14: 11 | 31 | 6.20 | 5 |
| Mukiele | SUN | Defender | GW10: 9, GW11: 8, GW12: 1, GW13: 4, GW14: 8 | 30 | 6.00 | 5 |
| Szoboszlai | LIV | Midfielder | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | 30 | 6.00 | 5 |
| O.Dango | BRE | Midfielder | GW10: 1, GW11: 3, GW12: 14, GW13: 10, GW14: 2 | 30 | 6.00 | 5 |
| Elvedi | LEE | Defender | GW10: 8, GW11: 4, GW12: 8, GW13: 1, GW14: 8 | 29 | 5.80 | 5 |
| Hume | SUN | Defender | GW10: 6, GW11: 5, GW12: 0, GW13: 4, GW14: 14 | 29 | 5.80 | 5 |
| Verbruggen | BHA | Goalkeeper | GW10: 6, GW11: 2, GW12: 2, GW13: 10, GW14: 9 | 29 | 5.80 | 5 |
| Dewsbury-Hall | EVE | Midfielder | GW10: 9, GW11: 2, GW12: 6, GW13: 1, GW14: 10 | 28 | 5.60 | 5 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW15 player forecasts

| Player | Last 5 GW points | Club | Pos | GW15 | GW16 | GW17 | GW18 | GW19 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Wirtz | GW10: 13, GW11: 14, GW12: 7, GW13: 10, GW14: 2 | LIV | Midfielder | 5.37 | 5.39 | 5.81 | 4.97 | 5.80 | 21.82 | 2.73 | high | 5-GW avg pts 9.20; mins 88; xGI 0.60; current GWs 14; fixture Elo diff +173 |
| Haaland | GW10: 2, GW11: 2, GW12: 9, GW13: 8, GW14: 6 | MCI | Forward | 4.92 | 6.53 | 4.46 | 5.38 | 5.70 | 21.55 | 1.36 | high | 5-GW avg pts 5.40; mins 90; xGI 0.68; current GWs 14; fixture Elo diff +214 |
| Gabriel | GW10: 8, GW11: 1, GW12: 1, GW13: 2, GW14: 10 | ARS | Defender | 4.73 | 4.83 | 5.26 | 5.22 | 5.90 | 20.49 | 2.50 | high | 5-GW avg pts 4.40; mins 90; xGI 0.14; current GWs 14; fixture Elo diff +255 |
| Barnes | GW10: 2, GW11: 7, GW12: 9, GW13: 15, GW14: 2 | NEW | Midfielder | 4.68 | 3.56 | 3.23 | 4.15 | 3.61 | 15.54 | 2.43 | high | 5-GW avg pts 7.00; mins 90; xGI 0.75; current GWs 14; fixture Elo diff +17 |
| Szoboszlai | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | LIV | Midfielder | 4.67 | 4.72 | 4.77 | 4.43 | 4.75 | 18.68 | 2.71 | high | 5-GW avg pts 6.00; mins 86; xGI 0.42; current GWs 14; fixture Elo diff +173 |
| Groß | GW10: 10, GW11: 4, GW12: 2, GW13: 3, GW14: 3 | BHA | Midfielder | 4.51 | 5.56 | 4.36 | 4.43 | 3.85 | 18.41 | 2.88 | high | 5-GW avg pts 4.40; mins 90; xGI 0.71; current GWs 14; fixture Elo diff +52 |
| Gibbs-White | GW10: 5, GW11: 2, GW12: 13, GW13: 8, GW14: 3 | NFO | Midfielder | 4.42 | 4.77 | 4.36 | 4.35 | 4.77 | 18.12 | 2.29 | high | 5-GW avg pts 6.20; mins 90; xGI 0.63; current GWs 14; fixture Elo diff +1 |
| Isak | GW10: 8, GW11: 5, GW12: 2, GW13: 2, GW14: 2 | LIV | Forward | 4.39 | 4.42 | 4.29 | 3.81 | 4.47 | 17.15 | 1.82 | high | 5-GW avg pts 3.80; mins 83; xGI 0.71; current GWs 14; fixture Elo diff +173 |
| Jacquet | GW10: 4, GW11: 6, GW12: 4, GW13: 4, GW14: 1 | LIV | Defender | 4.24 | 4.42 | 4.27 | 3.69 | 4.37 | 16.84 | 3.24 | high | 5-GW avg pts 3.80; mins 90; xGI 0.14; current GWs 14; fixture Elo diff +173 |
| Virgil | GW10: 4, GW11: 6, GW12: 4, GW13: 2, GW14: 1 | LIV | Defender | 4.15 | 4.24 | 4.50 | 3.74 | 4.63 | 16.96 | 2.61 | high | 5-GW avg pts 3.40; mins 90; xGI 0.14; current GWs 14; fixture Elo diff +173 |
| Thiaw | GW10: 2, GW11: 7, GW12: 8, GW13: 5, GW14: 2 | NEW | Defender | 4.14 | 3.26 | 2.88 | 3.87 | 3.24 | 14.03 | 2.86 | high | 5-GW avg pts 4.80; mins 89; xGI 0.29; current GWs 14; fixture Elo diff +17 |
| B.Fernandes | GW10: 10, GW11: 2, GW12: 4, GW13: 1, GW14: 16 | MUN | Midfielder | 4.06 | 2.47 | 4.52 | 4.49 | 3.65 | 15.23 | 1.31 | high | 5-GW avg pts 6.60; mins 90; xGI 0.75; current GWs 14; fixture Elo diff +62 |
| Hall | GW10: 4, GW11: 1, GW12: 10, GW13: 3, GW14: 2 | NEW | Defender | 4.03 | 3.41 | 2.98 | 3.89 | 3.39 | 14.23 | 2.74 | high | 5-GW avg pts 4.00; mins 90; xGI 0.16; current GWs 14; fixture Elo diff +17 |
| Tonali | GW10: 1, GW11: 0, GW12: 3, GW13: 4, GW14: 1 | TOT | Midfielder | 4.03 | 2.89 | 3.45 | 3.51 | 2.86 | 13.56 | 2.61 | high | 5-GW avg pts 1.80; mins 72; xGI 0.24; current GWs 14; fixture Elo diff -48 |
| Slater | GW10: 2, GW11: 3, GW12: 13, GW13: 2, GW14: 3 | HUL | Midfielder | 4.01 | 3.18 | 3.80 | 3.99 | 4.65 | 15.48 | 3.44 | high | 5-GW avg pts 4.60; mins 89; xGI 0.12; current GWs 14; fixture Elo diff -306 |
| Rudoni | GW10: 2, GW11: 10, GW12: 2, GW13: 10, GW14: 8 | COV | Midfielder | 3.90 | 3.67 | 3.81 | 3.82 | 3.66 | 15.12 | 2.97 | high | 5-GW avg pts 6.40; mins 83; xGI 0.40; current GWs 14; fixture Elo diff -213 |
| Horníček | GW10: 3, GW11: 1, GW12: 11, GW13: 2, GW14: 2 | NEW | Goalkeeper | 3.89 | 3.14 | 2.82 | 3.53 | 3.07 | 13.27 | 2.65 | high | 5-GW avg pts 3.80; mins 90; xGI 0.01; current GWs 14; fixture Elo diff +17 |
| McGinn | GW10: 10, GW11: 1, GW12: 1, GW13: 2, GW14: 2 | AVL | Midfielder | 3.88 | 3.48 | 3.84 | 3.59 | 3.54 | 14.73 | 2.73 | high | 5-GW avg pts 3.20; mins 69; xGI 0.40; current GWs 14; fixture Elo diff +106 |
| Muniz | GW10: 7, GW11: 8, GW12: 6, GW13: 9, GW14: 4 | FUL | Forward | 3.83 | 3.74 | 3.84 | 2.95 | 3.72 | 14.57 | 2.75 | high | 5-GW avg pts 6.80; mins 72; xGI 0.46; current GWs 14; fixture Elo diff -59 |
| Burn | GW10: 4, GW11: 2, GW12: 6, GW13: 4, GW14: 1 | NEW | Defender | 3.82 | 3.16 | 2.77 | 3.66 | 3.12 | 13.31 | 2.77 | high | 5-GW avg pts 3.40; mins 90; xGI 0.09; current GWs 14; fixture Elo diff +17 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.9m**. Total available funds: **£99.2m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.0m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW10: 8, GW11: 1, GW12: 1, GW13: 2, GW14: 10 | ARS | Defender | £8.2m | 20.49 | GW15, GW16, GW17, GW18, GW19 | GW19 | GW17, GW18 |
| Jacquet | GW10: 4, GW11: 6, GW12: 4, GW13: 4, GW14: 1 | LIV | Defender | £5.2m | 16.84 | GW15, GW16, GW17, GW19 | — | — |
| Hill | GW10: 4, GW11: 14, GW12: 4, GW13: 8, GW14: 1 | BOU | Defender | £5.8m | 16.23 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Silva | GW10: 3, GW11: 8, GW12: 4, GW13: 9, GW14: 1 | BOU | Defender | £5.2m | 15.96 | GW16, GW17, GW18 | — | — |
| Muharemović | GW10: 10, GW11: 2, GW12: 8, GW13: 1, GW14: 4 | LEE | Defender | £5.3m | 15.23 | GW16, GW18, GW19 | — | — |
| Haaland | GW10: 2, GW11: 2, GW12: 9, GW13: 8, GW14: 6 | MCI | Forward | £15.8m | 21.55 | GW15, GW16, GW17, GW18, GW19 | GW16, GW18 | GW15 |
| Muniz | GW10: 7, GW11: 8, GW12: 6, GW13: 9, GW14: 4 | FUL | Forward | £5.3m | 14.57 | GW15, GW17 | — | — |
| Kusi-Asare | GW10: 0, GW11: 0, GW12: 0, GW13: 0, GW14: 0 | FUL | Forward | £4.2m | 0.32 | Bench | — | — |
| Raya | GW10: 6, GW11: 1, GW12: 2, GW13: 2, GW14: 3 | ARS | Goalkeeper | £6.2m | 15.14 | GW16, GW17, GW18, GW19 | — | — |
| Kinsky | GW10: 2, GW11: 7, GW12: 6, GW13: 3, GW14: 3 | TOT | Goalkeeper | £4.5m | 12.47 | GW15 | — | — |
| Wirtz | GW10: 13, GW11: 14, GW12: 7, GW13: 10, GW14: 2 | LIV | Midfielder | £8.0m | 21.82 | GW15, GW16, GW17, GW18, GW19 | GW15, GW17 | GW19 |
| Szoboszlai | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | LIV | Midfielder | £6.9m | 18.68 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Groß | GW10: 10, GW11: 4, GW12: 2, GW13: 3, GW14: 3 | BHA | Midfielder | £6.4m | 18.41 | GW15, GW16, GW17, GW18, GW19 | — | GW16 |
| Gibbs-White | GW10: 5, GW11: 2, GW12: 13, GW13: 8, GW14: 3 | NFO | Midfielder | £7.9m | 18.12 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Slater | GW10: 2, GW11: 3, GW12: 13, GW13: 2, GW14: 3 | HUL | Midfielder | £4.5m | 15.48 | GW15, GW18, GW19 | — | — |

Squad cost: £99.4m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW10: 8, GW11: 1, GW12: 1, GW13: 2, GW14: 10 | ARS | Defender | £8.2m | 20.49 | GW15, GW16, GW17, GW18, GW19 | GW18, GW19 | GW15, GW16, GW17 |
| Branthwaite | GW10: 3, GW11: 2, GW12: 4, GW13: 3, GW14: 6 | EVE | Defender | £5.5m | 14.22 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Egan | GW10: 2, GW11: 0, GW12: 0, GW13: 0, GW14: 8 | HUL | Defender | £3.9m | 9.90 | GW15, GW18 | — | — |
| Bassey | GW10: 2, GW11: 1, GW12: 3, GW13: 2, GW14: 0 | FUL | Defender | £4.5m | 8.12 | GW16, GW17, GW19 | — | — |
| Furlong | GW10: 0, GW11: 1, GW12: 0, GW13: 0, GW14: 0 | IPS | Defender | £3.9m | 0.27 | Bench | — | — |
| Isak | GW10: 8, GW11: 5, GW12: 2, GW13: 2, GW14: 2 | LIV | Forward | £9.4m | 17.15 | GW15, GW16, GW17, GW18, GW19 | — | — |
| N.Jackson | GW10: 11, GW11: 2, GW12: 2, GW13: 2, GW14: 1 | AVL | Forward | £7.1m | 13.37 | GW15, GW16, GW17, GW18 | — | — |
| Havertz | GW10: 2, GW11: 5, GW12: 8, GW13: 1, GW14: 2 | ARS | Forward | £7.4m | 12.04 | GW15, GW16, GW19 | — | — |
| Horníček | GW10: 3, GW11: 1, GW12: 11, GW13: 2, GW14: 2 | NEW | Goalkeeper | £5.0m | 13.27 | GW15, GW16, GW18, GW19 | — | — |
| Leno | GW10: 3, GW11: 2, GW12: 2, GW13: 1, GW14: 2 | FUL | Goalkeeper | £4.5m | 11.55 | GW17 | — | — |
| Wirtz | GW10: 13, GW11: 14, GW12: 7, GW13: 10, GW14: 2 | LIV | Midfielder | £8.0m | 21.82 | GW15, GW16, GW17, GW18, GW19 | GW15, GW16, GW17 | GW18, GW19 |
| Gibbs-White | GW10: 5, GW11: 2, GW12: 13, GW13: 8, GW14: 3 | NFO | Midfielder | £7.9m | 18.12 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Rogers | GW10: 2, GW11: 5, GW12: 2, GW13: 2, GW14: 3 | CHE | Midfielder | £8.0m | 14.95 | GW16, GW17, GW18, GW19 | — | — |
| Rice | GW10: 3, GW11: 3, GW12: 0, GW13: 1, GW14: 7 | ARS | Midfielder | £7.4m | 13.60 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Mbeumo | GW10: 2, GW11: 1, GW12: 1, GW13: 4, GW14: 2 | MUN | Midfielder | £7.7m | 12.91 | GW15, GW17, GW18, GW19 | — | — |

Squad cost: £98.4m.

## One-transfer recommendation

**Egan → Jacquet** (projected weighted XI+captain gain 5.78).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Egan | GW10: 2, GW11: 0, GW12: 0, GW13: 0, GW14: 8 | Jacquet | GW10: 4, GW11: 6, GW12: 4, GW13: 4, GW14: 1 | £3.9m | £5.2m | £0.0m | 5.78 |
| Furlong | GW10: 0, GW11: 1, GW12: 0, GW13: 0, GW14: 0 | Jacquet | GW10: 4, GW11: 6, GW12: 4, GW13: 4, GW14: 1 | £3.9m | £5.2m | £0.0m | 5.78 |
| Bassey | GW10: 2, GW11: 1, GW12: 3, GW13: 2, GW14: 0 | Jacquet | GW10: 4, GW11: 6, GW12: 4, GW13: 4, GW14: 1 | £4.5m | £5.2m | £0.6m | 5.78 |
| Mbeumo | GW10: 2, GW11: 1, GW12: 1, GW13: 4, GW14: 2 | Szoboszlai | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | £7.7m | £6.9m | £2.1m | 5.39 |
| Mbeumo | GW10: 2, GW11: 1, GW12: 1, GW13: 4, GW14: 2 | Groß | GW10: 10, GW11: 4, GW12: 2, GW13: 3, GW14: 3 | £7.7m | £6.4m | £2.6m | 5.27 |
| Bassey | GW10: 2, GW11: 1, GW12: 3, GW13: 2, GW14: 0 | Hill | GW10: 4, GW11: 14, GW12: 4, GW13: 8, GW14: 1 | £4.5m | £5.8m | £0.0m | 5.18 |
| Rice | GW10: 3, GW11: 3, GW12: 0, GW13: 1, GW14: 7 | Szoboszlai | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | £7.4m | £6.9m | £1.8m | 5.08 |
| Rice | GW10: 3, GW11: 3, GW12: 0, GW13: 1, GW14: 7 | Groß | GW10: 10, GW11: 4, GW12: 2, GW13: 3, GW14: 3 | £7.4m | £6.4m | £2.3m | 4.97 |
| Egan | GW10: 2, GW11: 0, GW12: 0, GW13: 0, GW14: 8 | Silva | GW10: 3, GW11: 8, GW12: 4, GW13: 9, GW14: 1 | £3.9m | £5.2m | £0.0m | 4.91 |
| Furlong | GW10: 0, GW11: 1, GW12: 0, GW13: 0, GW14: 0 | Silva | GW10: 3, GW11: 8, GW12: 4, GW13: 9, GW14: 1 | £3.9m | £5.2m | £0.0m | 4.91 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
