# FPL predictions: 2026-2027, GW17

Last generated: 2026-12-22 06:57 UTC

Data commit: `83627f8939b6997a4f404ba356a5c6cb524900b0`

## Data freshness

All scheduled Premier League fixtures before GW17 are complete.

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
| Alysson | AVL | Midfielder | GW12: 7, GW13: 1, GW14: 6, GW15: 13, GW16: 15 | 42 | 8.40 | 5 |
| B.Fernandes | MUN | Midfielder | GW12: 4, GW13: 1, GW14: 16, GW15: 3, GW16: 15 | 39 | 7.80 | 5 |
| O.Dango | BRE | Midfielder | GW12: 14, GW13: 10, GW14: 2, GW15: 6, GW16: 7 | 39 | 7.80 | 5 |
| Calvert-Lewin | LEE | Forward | GW12: 7, GW13: 2, GW14: 13, GW15: 2, GW16: 11 | 35 | 7.00 | 5 |
| Mateta | CRY | Forward | GW12: 0, GW13: 7, GW14: 13, GW15: 13, GW16: 2 | 35 | 7.00 | 5 |
| Gomez | BHA | Midfielder | GW12: 2, GW13: 3, GW14: 3, GW15: 11, GW16: 16 | 35 | 7.00 | 5 |
| Manzambi | AVL | Midfielder | GW12: 9, GW13: 2, GW14: 1, GW15: 11, GW16: 11 | 34 | 6.80 | 5 |
| Osorio | CRY | Midfielder | GW12: 4, GW13: 0, GW14: 5, GW15: 11, GW16: 13 | 33 | 6.60 | 5 |
| Neto | CHE | Midfielder | GW12: 9, GW13: 4, GW14: 7, GW15: 9, GW16: 2 | 31 | 6.20 | 5 |
| Hall | NEW | Defender | GW12: 10, GW13: 3, GW14: 2, GW15: 9, GW16: 7 | 31 | 6.20 | 5 |
| Verbruggen | BHA | Goalkeeper | GW12: 2, GW13: 10, GW14: 9, GW15: 2, GW16: 8 | 31 | 6.20 | 5 |
| Enzo | MCI | Midfielder | GW12: 6, GW13: 11, GW14: 3, GW15: 4, GW16: 6 | 30 | 6.00 | 5 |
| Hume | SUN | Defender | GW12: 0, GW13: 4, GW14: 14, GW15: 4, GW16: 8 | 30 | 6.00 | 5 |
| Maddison | TOT | Midfielder | GW12: 16, GW13: 0, GW14: 2, GW15: 2, GW16: 9 | 29 | 5.80 | 5 |
| De Cuyper | BHA | Defender | GW12: 2, GW13: 5, GW14: 6, GW15: 2, GW16: 14 | 29 | 5.80 | 5 |
| Elvedi | LEE | Defender | GW12: 8, GW13: 1, GW14: 8, GW15: 6, GW16: 5 | 28 | 5.60 | 5 |
| Gibbs-White | NFO | Midfielder | GW12: 13, GW13: 8, GW14: 3, GW15: 2, GW16: 2 | 28 | 5.60 | 5 |
| Caicedo | CHE | Midfielder | GW12: 4, GW13: 3, GW14: 16, GW15: 1, GW16: 4 | 28 | 5.60 | 5 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW17 player forecasts

| Player | Last 5 GW points | Club | Pos | GW17 | GW18 | GW19 | GW20 | GW21 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW12: 1, GW13: 2, GW14: 10, GW15: 2, GW16: 3 | ARS | Defender | 5.43 | 5.47 | 6.24 | 5.05 | 5.84 | 22.38 | 2.70 | high | 5-GW avg pts 3.60; mins 90; xGI 0.14; current GWs 16; fixture Elo diff +339 |
| Haaland | GW12: 9, GW13: 8, GW14: 6, GW15: 6, GW16: 13 | MCI | Forward | 5.31 | 5.30 | 5.65 | 5.30 | 5.67 | 21.71 | 1.37 | high | 5-GW avg pts 8.40; mins 90; xGI 0.95; current GWs 16; fixture Elo diff +163 |
| Wirtz | GW12: 7, GW13: 10, GW14: 2, GW15: 3, GW16: 6 | LIV | Midfielder | 5.14 | 4.17 | 5.84 | 4.61 | 4.51 | 19.50 | 2.41 | high | 5-GW avg pts 5.60; mins 88; xGI 0.58; current GWs 16; fixture Elo diff +180 |
| B.Fernandes | GW12: 4, GW13: 1, GW14: 16, GW15: 3, GW16: 15 | MUN | Midfielder | 5.02 | 6.18 | 4.37 | 4.73 | 4.45 | 20.06 | 1.71 | high | 5-GW avg pts 7.80; mins 90; xGI 0.80; current GWs 16; fixture Elo diff +84 |
| Szoboszlai | GW12: 10, GW13: 2, GW14: 2, GW15: 3, GW16: 2 | LIV | Midfielder | 5.02 | 3.96 | 5.07 | 4.49 | 4.09 | 18.24 | 2.64 | high | 5-GW avg pts 3.80; mins 87; xGI 0.38; current GWs 16; fixture Elo diff +180 |
| Rogers | GW12: 2, GW13: 2, GW14: 3, GW15: 10, GW16: 2 | CHE | Midfielder | 4.81 | 4.69 | 4.40 | 4.36 | 4.80 | 18.49 | 2.31 | high | 5-GW avg pts 3.80; mins 90; xGI 0.29; current GWs 16; fixture Elo diff +95 |
| Havertz | GW12: 8, GW13: 1, GW14: 2, GW15: 6, GW16: 8 | ARS | Forward | 4.53 | 4.63 | 4.83 | 4.51 | 4.90 | 18.66 | 2.52 | high | 5-GW avg pts 5.00; mins 65; xGI 0.41; current GWs 16; fixture Elo diff +339 |
| Gibbs-White | GW12: 13, GW13: 8, GW14: 3, GW15: 2, GW16: 2 | NFO | Midfielder | 4.49 | 4.43 | 4.89 | 6.60 | 3.60 | 19.17 | 2.40 | high | 5-GW avg pts 5.60; mins 90; xGI 0.68; current GWs 16; fixture Elo diff +8 |
| N.Jackson | GW12: 2, GW13: 2, GW14: 1, GW15: 20, GW16: 2 | AVL | Forward | 4.46 | 4.12 | 3.96 | 4.06 | 4.28 | 16.74 | 2.36 | high | 5-GW avg pts 5.40; mins 78; xGI 0.66; current GWs 16; fixture Elo diff +61 |
| Rice | GW12: 0, GW13: 1, GW14: 7, GW15: 2, GW16: 4 | ARS | Midfielder | 4.46 | 4.50 | 4.97 | 4.25 | 5.08 | 18.50 | 2.50 | high | 5-GW avg pts 2.80; mins 60; xGI 0.16; current GWs 16; fixture Elo diff +339 |
| McGinn | GW12: 1, GW13: 2, GW14: 2, GW15: 6, GW16: 2 | AVL | Midfielder | 4.45 | 4.15 | 4.08 | 4.39 | 4.19 | 17.04 | 3.22 | high | 5-GW avg pts 2.60; mins 84; xGI 0.32; current GWs 16; fixture Elo diff +61 |
| Neto | GW12: 9, GW13: 4, GW14: 7, GW15: 9, GW16: 2 | CHE | Midfielder | 4.42 | 4.41 | 3.68 | 3.89 | 4.30 | 16.64 | 2.52 | high | 5-GW avg pts 6.20; mins 88; xGI 0.42; current GWs 16; fixture Elo diff +95 |
| Dewsbury-Hall | GW12: 6, GW13: 1, GW14: 10, GW15: 2, GW16: 2 | EVE | Midfielder | 4.36 | 3.06 | 3.96 | 3.48 | 4.50 | 15.42 | 2.30 | high | 5-GW avg pts 4.20; mins 90; xGI 0.36; current GWs 16; fixture Elo diff -14 |
| Barcola | GW12: 2, GW13: 7, GW14: -2, GW15: 0, GW16: 5 | LIV | Midfielder | 4.36 | 3.95 | 4.78 | 4.21 | 4.39 | 17.32 | 2.16 | high | 5-GW avg pts 2.40; mins 49; xGI 0.23; current GWs 14; fixture Elo diff +180 |
| Gomez | GW12: 2, GW13: 3, GW14: 3, GW15: 11, GW16: 16 | BHA | Midfielder | 4.25 | 4.31 | 3.95 | 3.88 | 3.88 | 16.33 | 3.27 | high | 5-GW avg pts 7.00; mins 78; xGI 0.46; current GWs 16; fixture Elo diff -1 |
| Groß | GW12: 2, GW13: 3, GW14: 3, GW15: 10, GW16: 8 | BHA | Midfielder | 4.16 | 4.16 | 3.94 | 3.92 | 3.96 | 16.17 | 2.53 | high | 5-GW avg pts 5.20; mins 90; xGI 0.63; current GWs 16; fixture Elo diff -1 |
| Thiago | GW12: 0, GW13: 0, GW14: 9, GW15: 2, GW16: 5 | BRE | Forward | 4.10 | 4.10 | 3.98 | 2.81 | 3.91 | 15.28 | 1.96 | high | 5-GW avg pts 3.20; mins 52; xGI 0.48; current GWs 16; fixture Elo diff +34 |
| Mbeumo | GW12: 1, GW13: 4, GW14: 2, GW15: 6, GW16: 2 | MUN | Midfielder | 4.06 | 4.39 | 3.89 | 3.94 | 3.95 | 16.25 | 2.17 | high | 5-GW avg pts 3.00; mins 67; xGI 0.67; current GWs 16; fixture Elo diff +84 |
| Barry | GW12: 2, GW13: 5, GW14: 8, GW15: 2, GW16: 2 | EVE | Forward | 4.05 | 3.02 | 3.84 | 3.35 | 4.11 | 14.65 | 2.57 | high | 5-GW avg pts 3.80; mins 83; xGI 0.39; current GWs 16; fixture Elo diff -14 |
| Branthwaite | GW12: 4, GW13: 3, GW14: 6, GW15: 3, GW16: 3 | EVE | Defender | 4.00 | 2.85 | 3.72 | 3.16 | 3.83 | 14.05 | 2.55 | high | 5-GW avg pts 3.80; mins 90; xGI 0.17; current GWs 16; fixture Elo diff -14 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.7m**. Total available funds: **£99.0m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.0m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW12: 1, GW13: 2, GW14: 10, GW15: 2, GW16: 3 | ARS | Defender | £8.3m | 22.38 | GW17, GW18, GW19, GW20, GW21 | GW17, GW19, GW21 | GW18, GW20 |
| Jacquet | GW12: 4, GW13: 4, GW14: 1, GW15: 8, GW16: 3 | LIV | Defender | £5.3m | 15.80 | GW17, GW19, GW20, GW21 | — | — |
| Silva | GW12: 4, GW13: 9, GW14: 1, GW15: 2, GW16: 10 | BOU | Defender | £5.3m | 15.61 | GW17, GW18, GW20, GW21 | — | — |
| Muharemović | GW12: 8, GW13: 1, GW14: 4, GW15: 8, GW16: 6 | LEE | Defender | £5.4m | 15.22 | GW18, GW19, GW21 | — | — |
| O'Nien | GW12: 3, GW13: 3, GW14: 8, GW15: 8, GW16: 1 | SUN | Defender | £3.9m | 13.83 | GW19 | — | — |
| Havertz | GW12: 8, GW13: 1, GW14: 2, GW15: 6, GW16: 8 | ARS | Forward | £7.4m | 18.66 | GW17, GW18, GW19, GW20, GW21 | — | GW21 |
| N.Jackson | GW12: 2, GW13: 2, GW14: 1, GW15: 20, GW16: 2 | AVL | Forward | £7.1m | 16.74 | GW17, GW18, GW20, GW21 | — | — |
| Kusi-Asare | GW12: 0, GW13: 0, GW14: 0, GW15: 0, GW16: 0 | FUL | Forward | £4.2m | 0.33 | Bench | — | — |
| Raya | GW12: 2, GW13: 2, GW14: 3, GW15: 2, GW16: 2 | ARS | Goalkeeper | £6.2m | 14.86 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Dubravka | GW12: 0, GW13: 0, GW14: 0, GW15: 0, GW16: 0 | TOT | Goalkeeper | £3.8m | 0.45 | Bench | — | — |
| B.Fernandes | GW12: 4, GW13: 1, GW14: 16, GW15: 3, GW16: 15 | MUN | Midfielder | £11.7m | 20.06 | GW17, GW18, GW19, GW20, GW21 | GW18 | — |
| Wirtz | GW12: 7, GW13: 10, GW14: 2, GW15: 3, GW16: 6 | LIV | Midfielder | £8.1m | 19.50 | GW17, GW18, GW19, GW20, GW21 | — | GW17, GW19 |
| Gibbs-White | GW12: 13, GW13: 8, GW14: 3, GW15: 2, GW16: 2 | NFO | Midfielder | £8.0m | 19.17 | GW17, GW18, GW19, GW20 | GW20 | — |
| Rogers | GW12: 2, GW13: 2, GW14: 3, GW15: 10, GW16: 2 | CHE | Midfielder | £8.0m | 18.49 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Szoboszlai | GW12: 10, GW13: 2, GW14: 2, GW15: 3, GW16: 2 | LIV | Midfielder | £6.9m | 18.24 | GW17, GW18, GW19, GW20, GW21 | — | — |

Squad cost: £99.6m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW12: 1, GW13: 2, GW14: 10, GW15: 2, GW16: 3 | ARS | Defender | £8.3m | 22.38 | GW17, GW18, GW19, GW20, GW21 | GW17, GW18, GW19, GW21 | GW20 |
| Branthwaite | GW12: 4, GW13: 3, GW14: 6, GW15: 3, GW16: 3 | EVE | Defender | £5.5m | 14.05 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Egan | GW12: 0, GW13: 0, GW14: 8, GW15: 7, GW16: 0 | HUL | Defender | £3.9m | 10.78 | GW17, GW18, GW19, GW21 | — | — |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | FUL | Defender | £4.5m | 9.73 | GW20 | — | — |
| Furlong | GW12: 0, GW13: 0, GW14: 0, GW15: 0, GW16: 0 | IPS | Defender | £3.9m | 0.00 | Bench | — | — |
| Havertz | GW12: 8, GW13: 1, GW14: 2, GW15: 6, GW16: 8 | ARS | Forward | £7.4m | 18.66 | GW17, GW18, GW19, GW20, GW21 | — | — |
| N.Jackson | GW12: 2, GW13: 2, GW14: 1, GW15: 20, GW16: 2 | AVL | Forward | £7.1m | 16.74 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Isak | GW12: 2, GW13: 2, GW14: 2, GW15: 2, GW16: 2 | LIV | Forward | £9.2m | 15.35 | GW19, GW21 | — | — |
| Horníček | GW12: 11, GW13: 2, GW14: 2, GW15: 6, GW16: 2 | NEW | Goalkeeper | £5.0m | 12.21 | GW18, GW19, GW21 | — | — |
| Leno | GW12: 2, GW13: 1, GW14: 2, GW15: 1, GW16: 7 | FUL | Goalkeeper | £4.5m | 10.70 | GW17, GW20 | — | — |
| Wirtz | GW12: 7, GW13: 10, GW14: 2, GW15: 3, GW16: 6 | LIV | Midfielder | £8.1m | 19.50 | GW17, GW18, GW19, GW20, GW21 | — | GW17, GW19 |
| Gibbs-White | GW12: 13, GW13: 8, GW14: 3, GW15: 2, GW16: 2 | NFO | Midfielder | £8.0m | 19.17 | GW17, GW18, GW19, GW20 | GW20 | — |
| Rice | GW12: 0, GW13: 1, GW14: 7, GW15: 2, GW16: 4 | ARS | Midfielder | £7.4m | 18.50 | GW17, GW18, GW19, GW20, GW21 | — | GW21 |
| Rogers | GW12: 2, GW13: 2, GW14: 3, GW15: 10, GW16: 2 | CHE | Midfielder | £8.0m | 18.49 | GW17, GW18, GW19, GW20, GW21 | — | GW18 |
| Mbeumo | GW12: 1, GW13: 4, GW14: 2, GW15: 6, GW16: 2 | MUN | Midfielder | £7.5m | 16.25 | GW17, GW18, GW20, GW21 | — | — |

Squad cost: £98.3m.

## One-transfer recommendation

**Bassey → Jacquet** (projected weighted XI+captain gain 5.00).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Jacquet | GW12: 4, GW13: 4, GW14: 1, GW15: 8, GW16: 3 | £4.5m | £5.3m | £0.5m | 5.00 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Silva | GW12: 4, GW13: 9, GW14: 1, GW15: 2, GW16: 10 | £4.5m | £5.3m | £0.5m | 4.82 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Muharemović | GW12: 8, GW13: 1, GW14: 4, GW15: 8, GW16: 6 | £4.5m | £5.4m | £0.4m | 4.43 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | De Cuyper | GW12: 2, GW13: 5, GW14: 6, GW15: 2, GW16: 14 | £4.5m | £5.8m | £0.0m | 4.23 |
| Egan | GW12: 0, GW13: 0, GW14: 8, GW15: 7, GW16: 0 | Maatsen | GW12: 1, GW13: 2, GW14: 0, GW15: 8, GW16: 8 | £3.9m | £4.4m | £0.8m | 3.66 |
| Furlong | GW12: 0, GW13: 0, GW14: 0, GW15: 0, GW16: 0 | Maatsen | GW12: 1, GW13: 2, GW14: 0, GW15: 8, GW16: 8 | £3.9m | £4.4m | £0.8m | 3.66 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Maatsen | GW12: 1, GW13: 2, GW14: 0, GW15: 8, GW16: 8 | £4.5m | £4.4m | £1.4m | 3.66 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Araujo | GW12: 1, GW13: 2, GW14: 2, GW15: 8, GW16: 1 | £4.5m | £5.5m | £0.3m | 3.54 |
| Egan | GW12: 0, GW13: 0, GW14: 8, GW15: 7, GW16: 0 | Struijk | GW12: 0, GW13: 6, GW14: 6, GW15: 3, GW16: 6 | £3.9m | £4.9m | £0.3m | 3.49 |
| Furlong | GW12: 0, GW13: 0, GW14: 0, GW15: 0, GW16: 0 | Struijk | GW12: 0, GW13: 6, GW14: 6, GW15: 3, GW16: 6 | £3.9m | £4.9m | £0.3m | 3.49 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
