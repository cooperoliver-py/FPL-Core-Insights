# FPL predictions: 2026-2027, GW18

Last generated: 2026-12-27 06:20 UTC

Data commit: `5421f61e5937d98b006d17b0e73bc5f37c2c754f`

## Data freshness

**⚠️ Some relevant Premier League fixtures are not complete.**

- GW17: 7/10 fixtures finished. Completed clubs contribute current-season form; ARS, CHE, COV, CRY, MUN, NFO are deferred.

Incomplete Gameweeks are not scored in live performance reporting until the official data is finished and checked.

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
| 14 | 1.219 | 2.189 | 0.745 | 4.75 | 1.84 | 46 | 48 |
| 15 | 1.232 | 2.255 | 0.725 | 3.95 | 1.85 | 61 | 55 |
| 16 | 1.161 | 2.166 | 0.759 | 5.10 | 1.85 | 55 | 68 |

XI + captain is measured before autosubs; archived exclusions are omitted from forecast-skill metrics. These frozen forecasts may come from earlier model versions.

## Top 20 players over the last 5 Gameweeks

Ranked by recorded FPL points in GW13–GW17. Average is total divided by recorded Gameweeks, including zero-point weeks. Missing Gameweeks are not treated as zero. Injured and excluded players are included.

| Player | Club | Pos | GW points (oldest to newest) | Total | Average | GWs recorded |
| --- | --- | --- | --- | --- | --- | --- |
| Haaland | MCI | Forward | GW13: 8, GW14: 6, GW15: 6, GW16: 13, GW17: 12 | 45 | 9.00 | 5 |
| Barnes | NEW | Midfielder | GW13: 15, GW14: 2, GW15: 3, GW16: 18, GW17: 2 | 40 | 8.00 | 5 |
| De Cuyper | BHA | Defender | GW13: 5, GW14: 6, GW15: 2, GW16: 14, GW17: 10 | 37 | 7.40 | 5 |
| Verbruggen | BHA | Goalkeeper | GW13: 10, GW14: 9, GW15: 2, GW16: 8, GW17: 7 | 36 | 7.20 | 5 |
| B.Fernandes | MUN | Midfielder | GW13: 1, GW14: 16, GW15: 3, GW16: 15 | 35 | 8.75 | 4 |
| Mateta | CRY | Forward | GW13: 7, GW14: 13, GW15: 13, GW16: 2 | 35 | 8.75 | 4 |
| Hume | SUN | Defender | GW13: 4, GW14: 14, GW15: 4, GW16: 8, GW17: 5 | 35 | 7.00 | 5 |
| Gomez | BHA | Midfielder | GW13: 3, GW14: 3, GW15: 11, GW16: 16, GW17: 2 | 35 | 7.00 | 5 |
| Alysson | AVL | Midfielder | GW13: 1, GW14: 6, GW15: 13, GW16: 15, GW17: 0 | 35 | 7.00 | 5 |
| N.Jackson | AVL | Forward | GW13: 2, GW14: 1, GW15: 20, GW16: 2, GW17: 9 | 34 | 6.80 | 5 |
| Manzambi | AVL | Midfielder | GW13: 2, GW14: 1, GW15: 11, GW16: 11, GW17: 8 | 33 | 6.60 | 5 |
| Vuskovic | BHA | Defender | GW13: 5, GW14: 9, GW15: 4, GW16: 6, GW17: 8 | 32 | 6.40 | 5 |
| O'Nien | SUN | Defender | GW13: 3, GW14: 8, GW15: 8, GW16: 1, GW17: 10 | 30 | 6.00 | 5 |
| Calvert-Lewin | LEE | Forward | GW13: 2, GW14: 13, GW15: 2, GW16: 11, GW17: 2 | 30 | 6.00 | 5 |
| F.Kadıoğlu | BHA | Defender | GW13: 10, GW14: 6, GW15: 2, GW16: 6, GW17: 6 | 30 | 6.00 | 5 |
| Osorio | CRY | Midfielder | GW13: 0, GW14: 5, GW15: 11, GW16: 13 | 29 | 7.25 | 4 |
| Mukiele | SUN | Defender | GW13: 4, GW14: 8, GW15: 3, GW16: 7, GW17: 6 | 28 | 5.60 | 5 |
| Tzolakis | HUL | Goalkeeper | GW13: 3, GW14: 11, GW15: 10, GW16: 0, GW17: 4 | 28 | 5.60 | 5 |
| Groß | BHA | Midfielder | GW13: 3, GW14: 3, GW15: 10, GW16: 8, GW17: 3 | 27 | 5.40 | 5 |
| J.Murphy | NEW | Midfielder | GW13: 1, GW14: 1, GW15: 11, GW16: 5, GW17: 9 | 27 | 5.40 | 5 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW18 player forecasts

| Player | Last 5 GW points | Club | Pos | GW18 | GW19 | GW20 | GW21 | GW22 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Rogers | GW12: 2, GW13: 2, GW14: 3, GW15: 10, GW16: 2 | CHE | Midfielder | 6.23 | 4.99 | 5.02 | 5.58 | 5.02 | 21.67 | 2.68 | high | 5-GW avg pts 3.80; mins 90; xGI 0.29; current GWs 16; fixture Elo diff +68 |
| Neto | GW12: 9, GW13: 4, GW14: 7, GW15: 9, GW16: 2 | CHE | Midfielder | 5.83 | 4.08 | 4.10 | 4.50 | 4.10 | 18.40 | 2.79 | high | 5-GW avg pts 6.20; mins 88; xGI 0.44; current GWs 16; fixture Elo diff +68 |
| B.Fernandes | GW12: 4, GW13: 1, GW14: 16, GW15: 3, GW16: 15 | MUN | Midfielder | 5.71 | 4.58 | 5.03 | 4.65 | 5.03 | 20.13 | 1.72 | high | 5-GW avg pts 7.80; mins 90; xGI 0.80; current GWs 16; fixture Elo diff +66 |
| Calvert-Lewin | GW13: 2, GW14: 13, GW15: 2, GW16: 11, GW17: 2 | LEE | Forward | 5.61 | 4.98 | 3.33 | 4.59 | 4.46 | 18.64 | 2.87 | high | 5-GW avg pts 6.00; mins 90; xGI 0.82; current GWs 17; fixture Elo diff +14 |
| Haaland | GW13: 8, GW14: 6, GW15: 6, GW16: 13, GW17: 12 | MCI | Forward | 5.29 | 6.07 | 5.29 | 5.95 | 4.56 | 21.89 | 1.38 | high | 5-GW avg pts 9.00; mins 90; xGI 1.06; current GWs 17; fixture Elo diff +162 |
| Gabriel | GW12: 1, GW13: 2, GW14: 10, GW15: 2, GW16: 3 | ARS | Defender | 4.95 | 5.74 | 4.57 | 5.38 | 4.57 | 20.28 | 2.41 | high | 5-GW avg pts 3.60; mins 90; xGI 0.14; current GWs 16; fixture Elo diff +332 |
| Thiago | GW13: 0, GW14: 9, GW15: 2, GW16: 5, GW17: 2 | BRE | Forward | 4.80 | 4.39 | 2.95 | 4.39 | 4.24 | 16.73 | 2.12 | high | 5-GW avg pts 3.60; mins 70; xGI 0.55; current GWs 17; fixture Elo diff +2 |
| Gvardiol | GW13: 8, GW14: 1, GW15: 3, GW16: 5, GW17: 5 | MCI | Defender | 4.77 | 5.06 | 4.77 | 5.12 | 4.30 | 19.30 | 3.51 | high | 5-GW avg pts 4.40; mins 77; xGI 0.26; current GWs 17; fixture Elo diff +162 |
| Havertz | GW12: 8, GW13: 1, GW14: 2, GW15: 6, GW16: 8 | ARS | Forward | 4.71 | 5.23 | 4.67 | 4.84 | 4.67 | 19.35 | 2.58 | high | 5-GW avg pts 5.00; mins 65; xGI 0.41; current GWs 16; fixture Elo diff +332 |
| Barnes | GW13: 15, GW14: 2, GW15: 3, GW16: 18, GW17: 2 | NEW | Midfielder | 4.52 | 3.97 | 3.77 | 4.55 | 2.93 | 16.05 | 2.43 | high | 5-GW avg pts 8.00; mins 86; xGI 0.69; current GWs 17; fixture Elo diff -52 |
| Mbeumo | GW12: 1, GW13: 4, GW14: 2, GW15: 6, GW16: 2 | MUN | Midfielder | 4.49 | 4.17 | 4.28 | 4.15 | 4.22 | 17.11 | 2.28 | high | 5-GW avg pts 3.00; mins 67; xGI 0.67; current GWs 16; fixture Elo diff +66 |
| Muharemović | GW13: 1, GW14: 4, GW15: 8, GW16: 6, GW17: 1 | LEE | Defender | 4.33 | 4.03 | 2.61 | 3.98 | 3.38 | 14.86 | 2.70 | high | 5-GW avg pts 4.00; mins 90; xGI 0.13; current GWs 17; fixture Elo diff +14 |
| Doku | GW13: 6, GW14: 1, GW15: 5, GW16: 3, GW17: 8 | MCI | Midfielder | 4.29 | 4.47 | 4.29 | 4.35 | 3.91 | 17.13 | 2.32 | high | 5-GW avg pts 4.60; mins 73; xGI 0.23; current GWs 17; fixture Elo diff +162 |
| Rice | GW12: 0, GW13: 1, GW14: 7, GW15: 2, GW16: 4 | ARS | Midfielder | 4.28 | 4.96 | 3.98 | 4.52 | 3.98 | 17.48 | 2.36 | high | 5-GW avg pts 2.80; mins 60; xGI 0.16; current GWs 16; fixture Elo diff +332 |
| Gibbs-White | GW12: 13, GW13: 8, GW14: 3, GW15: 2, GW16: 2 | NFO | Midfielder | 4.20 | 4.66 | 7.47 | 3.30 | 4.37 | 19.31 | 2.41 | high | 5-GW avg pts 5.60; mins 90; xGI 0.68; current GWs 16; fixture Elo diff +17 |
| De Cuyper | GW13: 5, GW14: 6, GW15: 2, GW16: 14, GW17: 10 | BHA | Defender | 4.14 | 4.02 | 4.19 | 3.94 | 3.41 | 15.91 | 2.74 | high | 5-GW avg pts 7.40; mins 78; xGI 0.62; current GWs 17; fixture Elo diff -32 |
| Gomez | GW13: 3, GW14: 3, GW15: 11, GW16: 16, GW17: 2 | BHA | Midfielder | 4.12 | 3.86 | 3.94 | 3.80 | 3.41 | 15.46 | 3.03 | high | 5-GW avg pts 7.00; mins 79; xGI 0.42; current GWs 17; fixture Elo diff -32 |
| Ødegaard | GW12: 1, GW13: 2, GW14: 2, GW15: 15, GW16: 2 | ARS | Midfielder | 4.06 | 4.95 | 4.14 | 4.60 | 4.14 | 17.54 | 2.58 | high | 5-GW avg pts 4.40; mins 76; xGI 0.43; current GWs 16; fixture Elo diff +332 |
| Groß | GW13: 3, GW14: 3, GW15: 10, GW16: 8, GW17: 3 | BHA | Midfielder | 4.04 | 3.68 | 4.04 | 3.66 | 3.13 | 15.03 | 2.35 | high | 5-GW avg pts 5.40; mins 90; xGI 0.64; current GWs 17; fixture Elo diff -32 |
| Manzambi | GW13: 2, GW14: 1, GW15: 11, GW16: 11, GW17: 8 | AVL | Midfielder | 4.03 | 3.73 | 4.08 | 3.99 | 4.03 | 15.86 | 2.52 | high | 5-GW avg pts 6.60; mins 70; xGI 0.43; current GWs 17; fixture Elo diff +58 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.8m**. Total available funds: **£99.1m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.0m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW12: 1, GW13: 2, GW14: 10, GW15: 2, GW16: 3 | ARS | Defender | £8.4m | 20.28 | GW18, GW19, GW20, GW21, GW22 | — | GW19 |
| Gvardiol | GW13: 8, GW14: 1, GW15: 3, GW16: 5, GW17: 5 | MCI | Defender | £5.5m | 19.30 | GW18, GW19, GW20, GW21, GW22 | — | — |
| Hume | GW13: 4, GW14: 14, GW15: 4, GW16: 8, GW17: 5 | SUN | Defender | £4.2m | 17.17 | GW18, GW19, GW20, GW21, GW22 | GW22 | — |
| O'Nien | GW13: 3, GW14: 8, GW15: 8, GW16: 1, GW17: 10 | SUN | Defender | £3.9m | 14.17 | GW19, GW22 | — | — |
| Diop | GW13: 3, GW14: 1, GW15: -1, GW16: 2, GW17: 8 | IPS | Defender | £3.8m | 11.94 | Bench | — | — |
| Haaland | GW13: 8, GW14: 6, GW15: 6, GW16: 13, GW17: 12 | MCI | Forward | £15.9m | 21.89 | GW18, GW19, GW20, GW21, GW22 | GW19, GW21 | GW20 |
| Havertz | GW12: 8, GW13: 1, GW14: 2, GW15: 6, GW16: 8 | ARS | Forward | £7.5m | 19.35 | GW18, GW19, GW20, GW21, GW22 | — | — |
| Calvert-Lewin | GW13: 2, GW14: 13, GW15: 2, GW16: 11, GW17: 2 | LEE | Forward | £6.5m | 18.64 | GW18, GW19, GW21, GW22 | — | — |
| Donnarumma | GW13: 6, GW14: 3, GW15: 1, GW16: 3, GW17: 3 | MCI | Goalkeeper | £5.3m | 14.46 | GW18, GW19, GW20, GW21, GW22 | — | — |
| Dubravka | GW13: 0, GW14: 0, GW15: 0, GW16: 0, GW17: 0 | TOT | Goalkeeper | £3.8m | 0.49 | Bench | — | — |
| Rogers | GW12: 2, GW13: 2, GW14: 3, GW15: 10, GW16: 2 | CHE | Midfielder | £8.1m | 21.67 | GW18, GW19, GW20, GW21, GW22 | GW18 | GW21, GW22 |
| Gibbs-White | GW12: 13, GW13: 8, GW14: 3, GW15: 2, GW16: 2 | NFO | Midfielder | £8.0m | 19.31 | GW18, GW19, GW20, GW22 | GW20 | — |
| Neto | GW12: 9, GW13: 4, GW14: 7, GW15: 9, GW16: 2 | CHE | Midfielder | £6.6m | 18.40 | GW18, GW20, GW21, GW22 | — | GW18 |
| Szoboszlai | GW13: 2, GW14: 2, GW15: 3, GW16: 2, GW17: 10 | LIV | Midfielder | £6.9m | 16.97 | GW19, GW20, GW21 | — | — |
| Gomez | GW13: 3, GW14: 3, GW15: 11, GW16: 16, GW17: 2 | BHA | Midfielder | £5.1m | 15.46 | GW18, GW20, GW21 | — | — |

Squad cost: £99.5m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW12: 1, GW13: 2, GW14: 10, GW15: 2, GW16: 3 | ARS | Defender | £8.4m | 20.28 | GW18, GW19, GW20, GW21, GW22 | GW19 | GW18, GW21 |
| Branthwaite | GW13: 3, GW14: 6, GW15: 3, GW16: 3, GW17: 3 | EVE | Defender | £5.5m | 13.10 | GW18, GW19, GW20, GW21, GW22 | — | — |
| Egan | GW13: 0, GW14: 8, GW15: 7, GW16: 0, GW17: 8 | HUL | Defender | £3.9m | 11.74 | GW18, GW19, GW20, GW21, GW22 | — | — |
| Bassey | GW13: 2, GW14: 0, GW15: 0, GW16: 3, GW17: -1 | FUL | Defender | £4.5m | 9.18 | Bench | — | — |
| Furlong | GW13: 0, GW14: 0, GW15: 0, GW16: 0, GW17: 0 | IPS | Defender | £3.9m | 0.00 | Bench | — | — |
| Havertz | GW12: 8, GW13: 1, GW14: 2, GW15: 6, GW16: 8 | ARS | Forward | £7.5m | 19.35 | GW18, GW19, GW20, GW21, GW22 | — | GW22 |
| Isak | GW13: 2, GW14: 2, GW15: 2, GW16: 2, GW17: 2 | LIV | Forward | £9.1m | 17.80 | GW18, GW19, GW20, GW21, GW22 | — | GW19 |
| N.Jackson | GW13: 2, GW14: 1, GW15: 20, GW16: 2, GW17: 9 | AVL | Forward | £7.0m | 14.61 | GW18, GW20, GW21, GW22 | — | — |
| Horníček | GW13: 2, GW14: 2, GW15: 6, GW16: 2, GW17: 2 | NEW | Goalkeeper | £5.0m | 12.50 | GW18, GW19, GW20, GW21 | — | — |
| Leno | GW13: 1, GW14: 2, GW15: 1, GW16: 7, GW17: 1 | FUL | Goalkeeper | £4.5m | 10.13 | GW22 | — | — |
| Rogers | GW12: 2, GW13: 2, GW14: 3, GW15: 10, GW16: 2 | CHE | Midfielder | £8.1m | 21.67 | GW18, GW19, GW20, GW21, GW22 | GW18, GW21, GW22 | GW20 |
| Gibbs-White | GW12: 13, GW13: 8, GW14: 3, GW15: 2, GW16: 2 | NFO | Midfielder | £8.0m | 19.31 | GW18, GW19, GW20, GW21, GW22 | GW20 | — |
| Rice | GW12: 0, GW13: 1, GW14: 7, GW15: 2, GW16: 4 | ARS | Midfielder | £7.4m | 17.48 | GW18, GW19, GW20, GW21, GW22 | — | — |
| Mbeumo | GW12: 1, GW13: 4, GW14: 2, GW15: 6, GW16: 2 | MUN | Midfielder | £7.5m | 17.11 | GW18, GW19, GW20, GW21, GW22 | — | — |
| Wirtz | GW13: 10, GW14: 2, GW15: 3, GW16: 6, GW17: 1 | LIV | Midfielder | £8.1m | 13.53 | GW19 | — | — |

Squad cost: £98.4m.

## One-transfer recommendation

**Bassey → Gvardiol** (projected weighted XI+captain gain 8.10).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bassey | GW13: 2, GW14: 0, GW15: 0, GW16: 3, GW17: -1 | Gvardiol | GW13: 8, GW14: 1, GW15: 3, GW16: 5, GW17: 5 | £4.5m | £5.5m | £0.3m | 8.10 |
| Furlong | GW13: 0, GW14: 0, GW15: 0, GW16: 0, GW17: 0 | Hume | GW13: 4, GW14: 14, GW15: 4, GW16: 8, GW17: 5 | £3.9m | £4.2m | £1.0m | 6.42 |
| Bassey | GW13: 2, GW14: 0, GW15: 0, GW16: 3, GW17: -1 | Hume | GW13: 4, GW14: 14, GW15: 4, GW16: 8, GW17: 5 | £4.5m | £4.2m | £1.6m | 6.42 |
| Branthwaite | GW13: 3, GW14: 6, GW15: 3, GW16: 3, GW17: 3 | Gvardiol | GW13: 8, GW14: 1, GW15: 3, GW16: 5, GW17: 5 | £5.5m | £5.5m | £1.3m | 6.20 |
| Egan | GW13: 0, GW14: 8, GW15: 7, GW16: 0, GW17: 8 | Hume | GW13: 4, GW14: 14, GW15: 4, GW16: 8, GW17: 5 | £3.9m | £4.2m | £1.0m | 5.88 |
| Bassey | GW13: 2, GW14: 0, GW15: 0, GW16: 3, GW17: -1 | De Cuyper | GW13: 5, GW14: 6, GW15: 2, GW16: 14, GW17: 10 | £4.5m | £5.8m | £0.0m | 4.71 |
| Branthwaite | GW13: 3, GW14: 6, GW15: 3, GW16: 3, GW17: 3 | Hume | GW13: 4, GW14: 14, GW15: 4, GW16: 8, GW17: 5 | £5.5m | £4.2m | £2.6m | 4.52 |
| Bassey | GW13: 2, GW14: 0, GW15: 0, GW16: 3, GW17: -1 | Jacquet | GW13: 4, GW14: 1, GW15: 8, GW16: 3, GW17: 2 | £4.5m | £5.3m | £0.5m | 4.10 |
| Bassey | GW13: 2, GW14: 0, GW15: 0, GW16: 3, GW17: -1 | Silva | GW13: 9, GW14: 1, GW15: 2, GW16: 10, GW17: 2 | £4.5m | £5.3m | £0.5m | 4.08 |
| Bassey | GW13: 2, GW14: 0, GW15: 0, GW16: 3, GW17: -1 | Guéhi | GW13: 9, GW14: 2, GW15: 1, GW16: 2, GW17: 2 | £4.5m | £5.8m | £0.0m | 4.05 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
