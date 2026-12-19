# FPL predictions: 2026-2027, GW17

Last generated: 2026-12-19 19:57 UTC

Data commit: `546ff28b76ac5f944d5b1b94432b7750a4620a8c`

## Data freshness

**⚠️ Some relevant Premier League fixtures are not complete.**

- GW16: 4/10 fixtures finished. Completed clubs contribute current-season form; ARS, AVL, BHA, CHE, CRY, EVE, IPS, LIV, MUN, NFO, SUN, TOT are deferred.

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

XI + captain is measured before autosubs; archived exclusions are omitted from forecast-skill metrics. These frozen forecasts may come from earlier model versions.

## Top 20 players over the last 5 Gameweeks

Ranked by recorded FPL points in GW12–GW16. Average is total divided by recorded Gameweeks, including zero-point weeks. Missing Gameweeks are not treated as zero. Injured and excluded players are included.

| Player | Club | Pos | GW points (oldest to newest) | Total | Average | GWs recorded |
| --- | --- | --- | --- | --- | --- | --- |
| Barnes | NEW | Midfielder | GW12: 9, GW13: 15, GW14: 2, GW15: 3, GW16: 18 | 47 | 9.40 | 5 |
| Haaland | MCI | Forward | GW12: 9, GW13: 8, GW14: 6, GW15: 6, GW16: 13 | 42 | 8.40 | 5 |
| O.Dango | BRE | Midfielder | GW12: 14, GW13: 10, GW14: 2, GW15: 6, GW16: 7 | 39 | 7.80 | 5 |
| Calvert-Lewin | LEE | Forward | GW12: 7, GW13: 2, GW14: 13, GW15: 2, GW16: 11 | 35 | 7.00 | 5 |
| Mateta | CRY | Forward | GW12: 0, GW13: 7, GW14: 13, GW15: 13 | 33 | 8.25 | 4 |
| Hall | NEW | Defender | GW12: 10, GW13: 3, GW14: 2, GW15: 9, GW16: 7 | 31 | 6.20 | 5 |
| Enzo | MCI | Midfielder | GW12: 6, GW13: 11, GW14: 3, GW15: 4, GW16: 6 | 30 | 6.00 | 5 |
| Neto | CHE | Midfielder | GW12: 9, GW13: 4, GW14: 7, GW15: 9 | 29 | 7.25 | 4 |
| Elvedi | LEE | Defender | GW12: 8, GW13: 1, GW14: 8, GW15: 6, GW16: 5 | 28 | 5.60 | 5 |
| Longstaff | LEE | Midfielder | GW12: 19, GW13: 1, GW14: 3, GW15: 2, GW16: 2 | 27 | 5.40 | 5 |
| Gudmundsson | LEE | Defender | GW12: 11, GW13: 0, GW14: 2, GW15: 8, GW16: 6 | 27 | 5.40 | 5 |
| Trafford | LEE | Goalkeeper | GW12: 7, GW13: 1, GW14: 2, GW15: 11, GW16: 6 | 27 | 5.40 | 5 |
| Gomes | AVL | Midfielder | GW12: 11, GW13: 9, GW14: 1, GW15: 6 | 27 | 6.75 | 4 |
| Muharemović | LEE | Defender | GW12: 8, GW13: 1, GW14: 4, GW15: 8, GW16: 6 | 27 | 5.40 | 5 |
| Alysson | AVL | Midfielder | GW12: 7, GW13: 1, GW14: 6, GW15: 13 | 27 | 6.75 | 4 |
| Gibbs-White | NFO | Midfielder | GW12: 13, GW13: 8, GW14: 3, GW15: 2 | 26 | 6.50 | 4 |
| Hill | BOU | Defender | GW12: 4, GW13: 8, GW14: 1, GW15: 8, GW16: 5 | 26 | 5.20 | 5 |
| Silva | BOU | Defender | GW12: 4, GW13: 9, GW14: 1, GW15: 2, GW16: 10 | 26 | 5.20 | 5 |
| Ajayi | HUL | Defender | GW12: 3, GW13: 4, GW14: 8, GW15: 9, GW16: 1 | 25 | 5.00 | 5 |
| Thiaw | NEW | Defender | GW12: 8, GW13: 5, GW14: 2, GW15: 8, GW16: 2 | 25 | 5.00 | 5 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW17 player forecasts

| Player | Last 5 GW points | Club | Pos | GW17 | GW18 | GW19 | GW20 | GW21 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Rogers | GW11: 5, GW12: 2, GW13: 2, GW14: 3, GW15: 10 | CHE | Midfielder | 5.57 | 5.51 | 4.15 | 4.21 | 4.56 | 19.53 | 2.44 | high | 5-GW avg pts 4.40; mins 90; xGI 0.31; current GWs 15; fixture Elo diff +95 |
| Szoboszlai | GW11: 9, GW12: 10, GW13: 2, GW14: 2, GW15: 3 | LIV | Midfielder | 5.49 | 4.15 | 5.72 | 4.73 | 4.45 | 19.79 | 2.87 | high | 5-GW avg pts 5.20; mins 90; xGI 0.45; current GWs 15; fixture Elo diff +180 |
| Wirtz | GW11: 14, GW12: 7, GW13: 10, GW14: 2, GW15: 3 | LIV | Midfielder | 5.43 | 4.13 | 6.07 | 4.85 | 4.58 | 20.14 | 2.49 | high | 5-GW avg pts 7.20; mins 88; xGI 0.79; current GWs 15; fixture Elo diff +180 |
| Haaland | GW12: 9, GW13: 8, GW14: 6, GW15: 6, GW16: 13 | MCI | Forward | 5.32 | 5.31 | 5.61 | 5.31 | 5.63 | 21.68 | 1.37 | high | 5-GW avg pts 8.40; mins 90; xGI 0.93; current GWs 16; fixture Elo diff +163 |
| Gabriel | GW11: 1, GW12: 1, GW13: 2, GW14: 10, GW15: 2 | ARS | Defender | 5.22 | 5.25 | 6.21 | 4.99 | 5.70 | 21.83 | 2.63 | high | 5-GW avg pts 3.20; mins 90; xGI 0.14; current GWs 15; fixture Elo diff +339 |
| Neto | GW11: 1, GW12: 9, GW13: 4, GW14: 7, GW15: 9 | CHE | Midfielder | 5.12 | 5.11 | 4.43 | 4.64 | 4.96 | 19.50 | 3.00 | high | 5-GW avg pts 6.00; mins 76; xGI 0.36; current GWs 15; fixture Elo diff +95 |
| B.Fernandes | GW11: 2, GW12: 4, GW13: 1, GW14: 16, GW15: 3 | MUN | Midfielder | 5.12 | 6.32 | 4.05 | 4.71 | 4.18 | 19.86 | 1.70 | high | 5-GW avg pts 5.20; mins 90; xGI 0.57; current GWs 15; fixture Elo diff +84 |
| Palmer | GW11: 2, GW12: 2, GW13: 2, GW14: 5, GW15: 7 | CHE | Midfielder | 4.83 | 4.83 | 4.22 | 4.05 | 4.61 | 18.15 | 1.91 | high | 5-GW avg pts 3.60; mins 88; xGI 0.31; current GWs 15; fixture Elo diff +95 |
| N.Jackson | GW11: 2, GW12: 2, GW13: 2, GW14: 1, GW15: 20 | AVL | Forward | 4.67 | 4.30 | 4.08 | 4.22 | 4.39 | 17.40 | 2.45 | high | 5-GW avg pts 5.40; mins 75; xGI 0.66; current GWs 15; fixture Elo diff +61 |
| McGinn | GW11: 1, GW12: 1, GW13: 2, GW14: 2, GW15: 6 | AVL | Midfielder | 4.35 | 4.06 | 4.05 | 4.35 | 4.10 | 16.76 | 3.10 | high | 5-GW avg pts 2.40; mins 73; xGI 0.36; current GWs 15; fixture Elo diff +61 |
| Rice | GW11: 3, GW12: 0, GW13: 1, GW14: 7, GW15: 2 | ARS | Midfielder | 4.33 | 4.37 | 4.67 | 4.19 | 4.67 | 17.73 | 2.40 | high | 5-GW avg pts 2.60; mins 60; xGI 0.25; current GWs 15; fixture Elo diff +339 |
| Isak | GW11: 5, GW12: 2, GW13: 2, GW14: 2, GW15: 2 | LIV | Forward | 4.28 | 4.07 | 4.74 | 4.19 | 4.13 | 17.14 | 1.84 | high | 5-GW avg pts 2.60; mins 81; xGI 0.63; current GWs 15; fixture Elo diff +180 |
| Gomez | GW11: 3, GW12: 2, GW13: 3, GW14: 3, GW15: 11 | BHA | Midfielder | 4.25 | 4.28 | 3.91 | 3.87 | 3.84 | 16.24 | 3.25 | high | 5-GW avg pts 4.40; mins 78; xGI 0.50; current GWs 15; fixture Elo diff -1 |
| Doku | GW12: 2, GW13: 6, GW14: 1, GW15: 5, GW16: 3 | MCI | Midfielder | 4.21 | 4.49 | 4.63 | 4.49 | 4.68 | 17.90 | 2.42 | high | 5-GW avg pts 3.40; mins 70; xGI 0.24; current GWs 16; fixture Elo diff +163 |
| Dewsbury-Hall | GW11: 2, GW12: 6, GW13: 1, GW14: 10, GW15: 2 | EVE | Midfielder | 4.18 | 3.03 | 3.94 | 3.47 | 4.56 | 15.23 | 2.27 | high | 5-GW avg pts 4.20; mins 85; xGI 0.34; current GWs 15; fixture Elo diff -14 |
| Groß | GW11: 4, GW12: 2, GW13: 3, GW14: 3, GW15: 10 | BHA | Midfielder | 4.15 | 4.15 | 3.77 | 3.75 | 3.80 | 15.81 | 2.47 | high | 5-GW avg pts 4.40; mins 90; xGI 0.58; current GWs 15; fixture Elo diff -1 |
| Mbeumo | GW11: 1, GW12: 1, GW13: 4, GW14: 2, GW15: 6 | MUN | Midfielder | 4.10 | 4.50 | 4.01 | 4.00 | 4.09 | 16.61 | 2.19 | high | 5-GW avg pts 2.80; mins 55; xGI 0.60; current GWs 15; fixture Elo diff +84 |
| Havertz | GW11: 5, GW12: 8, GW13: 1, GW14: 2, GW15: 6 | ARS | Forward | 4.10 | 4.10 | 4.42 | 4.30 | 4.17 | 16.84 | 2.28 | high | 5-GW avg pts 4.40; mins 65; xGI 0.38; current GWs 15; fixture Elo diff +339 |
| Ødegaard | GW11: 5, GW12: 1, GW13: 2, GW14: 2, GW15: 15 | ARS | Midfielder | 4.09 | 4.13 | 4.43 | 3.90 | 4.51 | 16.79 | 2.51 | high | 5-GW avg pts 5.00; mins 78; xGI 0.50; current GWs 15; fixture Elo diff +339 |
| Garner | GW11: 4, GW12: 2, GW13: 3, GW14: 4, GW15: 4 | EVE | Midfielder | 4.05 | 2.99 | 3.87 | 3.36 | 4.40 | 14.83 | 2.47 | high | 5-GW avg pts 3.40; mins 89; xGI 0.24; current GWs 15; fixture Elo diff -14 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.8m**. Total available funds: **£99.1m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.2m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW11: 1, GW12: 1, GW13: 2, GW14: 10, GW15: 2 | ARS | Defender | £8.3m | 21.83 | GW17, GW18, GW19, GW20, GW21 | GW19, GW21 | — |
| Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | LIV | Defender | £5.2m | 15.94 | GW17, GW19, GW20, GW21 | — | — |
| Colwill | GW11: 0, GW12: 1, GW13: 8, GW14: 5, GW15: 4 | CHE | Defender | £4.8m | 15.26 | GW17, GW18, GW20, GW21 | — | — |
| O'Nien | GW11: 6, GW12: 3, GW13: 3, GW14: 8, GW15: 8 | SUN | Defender | £3.9m | 14.01 | GW19 | — | — |
| Thiaw | GW12: 8, GW13: 5, GW14: 2, GW15: 8, GW16: 2 | NEW | Defender | £4.9m | 13.98 | GW18, GW21 | — | — |
| Haaland | GW12: 9, GW13: 8, GW14: 6, GW15: 6, GW16: 13 | MCI | Forward | £15.8m | 21.68 | GW17, GW18, GW19, GW20, GW21 | — | GW18, GW20, GW21 |
| Calvert-Lewin | GW12: 7, GW13: 2, GW14: 13, GW15: 2, GW16: 11 | LEE | Forward | £6.4m | 16.76 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Kusi-Asare | GW12: 0, GW13: 0, GW14: 0, GW15: 0, GW16: 0 | FUL | Forward | £4.2m | 0.33 | Bench | — | — |
| Tzolakis | GW12: 1, GW13: 3, GW14: 11, GW15: 10, GW16: 0 | HUL | Goalkeeper | £4.7m | 13.95 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Dubravka | GW11: 0, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | TOT | Goalkeeper | £3.8m | 0.51 | Bench | — | — |
| Wirtz | GW11: 14, GW12: 7, GW13: 10, GW14: 2, GW15: 3 | LIV | Midfielder | £8.1m | 20.14 | GW17, GW18, GW19, GW20, GW21 | — | GW19 |
| Szoboszlai | GW11: 9, GW12: 10, GW13: 2, GW14: 2, GW15: 3 | LIV | Midfielder | £6.9m | 19.79 | GW17, GW18, GW19, GW20, GW21 | — | GW17 |
| Rogers | GW11: 5, GW12: 2, GW13: 2, GW14: 3, GW15: 10 | CHE | Midfielder | £8.0m | 19.53 | GW17, GW18, GW19, GW20, GW21 | GW17, GW18 | — |
| Neto | GW11: 1, GW12: 9, GW13: 4, GW14: 7, GW15: 9 | CHE | Midfielder | £6.5m | 19.50 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Gibbs-White | GW11: 2, GW12: 13, GW13: 8, GW14: 3, GW15: 2 | NFO | Midfielder | £8.0m | 17.65 | GW17, GW18, GW19, GW20 | GW20 | — |

Squad cost: £99.5m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW11: 1, GW12: 1, GW13: 2, GW14: 10, GW15: 2 | ARS | Defender | £8.3m | 21.83 | GW17, GW18, GW19, GW20, GW21 | GW19, GW21 | GW18, GW20 |
| Branthwaite | GW11: 2, GW12: 4, GW13: 3, GW14: 6, GW15: 3 | EVE | Defender | £5.5m | 13.66 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Egan | GW12: 0, GW13: 0, GW14: 8, GW15: 7, GW16: 0 | HUL | Defender | £3.9m | 10.94 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | FUL | Defender | £4.5m | 9.68 | Bench | — | — |
| Furlong | GW11: 1, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | IPS | Defender | £3.9m | 0.00 | Bench | — | — |
| N.Jackson | GW11: 2, GW12: 2, GW13: 2, GW14: 1, GW15: 20 | AVL | Forward | £7.1m | 17.40 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Isak | GW11: 5, GW12: 2, GW13: 2, GW14: 2, GW15: 2 | LIV | Forward | £9.3m | 17.14 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Havertz | GW11: 5, GW12: 8, GW13: 1, GW14: 2, GW15: 6 | ARS | Forward | £7.4m | 16.84 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Horníček | GW12: 11, GW13: 2, GW14: 2, GW15: 6, GW16: 2 | NEW | Goalkeeper | £5.0m | 12.25 | GW18, GW19, GW21 | — | — |
| Leno | GW12: 2, GW13: 1, GW14: 2, GW15: 1, GW16: 7 | FUL | Goalkeeper | £4.5m | 10.73 | GW17, GW20 | — | — |
| Wirtz | GW11: 14, GW12: 7, GW13: 10, GW14: 2, GW15: 3 | LIV | Midfielder | £8.1m | 20.14 | GW17, GW18, GW19, GW20, GW21 | — | GW17, GW19 |
| Rogers | GW11: 5, GW12: 2, GW13: 2, GW14: 3, GW15: 10 | CHE | Midfielder | £8.0m | 19.53 | GW17, GW18, GW19, GW20, GW21 | GW17, GW18 | — |
| Rice | GW11: 3, GW12: 0, GW13: 1, GW14: 7, GW15: 2 | ARS | Midfielder | £7.4m | 17.73 | GW17, GW18, GW19, GW20, GW21 | — | GW21 |
| Gibbs-White | GW11: 2, GW12: 13, GW13: 8, GW14: 3, GW15: 2 | NFO | Midfielder | £8.0m | 17.65 | GW19, GW20 | GW20 | — |
| Mbeumo | GW11: 1, GW12: 1, GW13: 4, GW14: 2, GW15: 6 | MUN | Midfielder | £7.6m | 16.61 | GW17, GW18, GW21 | — | — |

Squad cost: £98.5m.

## One-transfer recommendation

**Furlong → Jacquet** (projected weighted XI+captain gain 5.03).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Furlong | GW11: 1, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | £3.9m | £5.2m | £0.0m | 5.03 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | £4.5m | £5.2m | £0.6m | 5.03 |
| Egan | GW12: 0, GW13: 0, GW14: 8, GW15: 7, GW16: 0 | Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | £3.9m | £5.2m | £0.0m | 5.00 |
| Furlong | GW11: 1, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | Silva | GW12: 4, GW13: 9, GW14: 1, GW15: 2, GW16: 10 | £3.9m | £5.2m | £0.0m | 4.61 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Silva | GW12: 4, GW13: 9, GW14: 1, GW15: 2, GW16: 10 | £4.5m | £5.2m | £0.6m | 4.61 |
| Egan | GW12: 0, GW13: 0, GW14: 8, GW15: 7, GW16: 0 | Silva | GW12: 4, GW13: 9, GW14: 1, GW15: 2, GW16: 10 | £3.9m | £5.2m | £0.0m | 4.58 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Araujo | GW11: 6, GW12: 1, GW13: 2, GW14: 2, GW15: 8 | £4.5m | £5.5m | £0.3m | 4.49 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Muharemović | GW12: 8, GW13: 1, GW14: 4, GW15: 8, GW16: 6 | £4.5m | £5.4m | £0.4m | 4.36 |
| Furlong | GW11: 1, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | Colwill | GW11: 0, GW12: 1, GW13: 8, GW14: 5, GW15: 4 | £3.9m | £4.8m | £0.4m | 4.35 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Colwill | GW11: 0, GW12: 1, GW13: 8, GW14: 5, GW15: 4 | £4.5m | £4.8m | £1.0m | 4.35 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
