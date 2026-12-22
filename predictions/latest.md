# FPL predictions: 2026-2027, GW17

Last generated: 2026-12-22 16:04 UTC

Data commit: `8acb77b24ffd48d5b9e22371920e50b26c062a52`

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
| 16 | 1.161 | 2.166 | 0.759 | 5.10 | 1.85 | 55 | 68 |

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
| Rogers | GW12: 2, GW13: 2, GW14: 3, GW15: 10, GW16: 2 | CHE | Midfielder | 6.24 | 6.23 | 4.99 | 5.02 | 5.58 | 22.71 | 2.84 | high | 5-GW avg pts 3.80; mins 90; xGI 0.29; current GWs 16; fixture Elo diff +95 |
| Wirtz | GW12: 7, GW13: 10, GW14: 2, GW15: 3, GW16: 6 | LIV | Midfielder | 6.02 | 4.23 | 7.37 | 4.94 | 4.64 | 21.97 | 2.71 | high | 5-GW avg pts 5.60; mins 88; xGI 0.58; current GWs 16; fixture Elo diff +180 |
| Neto | GW12: 9, GW13: 4, GW14: 7, GW15: 9, GW16: 2 | CHE | Midfielder | 5.87 | 5.82 | 4.07 | 4.09 | 4.50 | 19.93 | 3.02 | high | 5-GW avg pts 6.20; mins 88; xGI 0.44; current GWs 16; fixture Elo diff +95 |
| B.Fernandes | GW12: 4, GW13: 1, GW14: 16, GW15: 3, GW16: 15 | MUN | Midfielder | 5.51 | 5.96 | 4.73 | 5.17 | 4.79 | 21.15 | 1.81 | high | 5-GW avg pts 7.80; mins 90; xGI 0.80; current GWs 16; fixture Elo diff +84 |
| Szoboszlai | GW12: 10, GW13: 2, GW14: 2, GW15: 3, GW16: 2 | LIV | Midfielder | 5.35 | 3.67 | 5.45 | 4.33 | 3.92 | 18.40 | 2.67 | high | 5-GW avg pts 3.80; mins 87; xGI 0.38; current GWs 16; fixture Elo diff +180 |
| Gabriel | GW12: 1, GW13: 2, GW14: 10, GW15: 2, GW16: 3 | ARS | Defender | 5.01 | 5.02 | 5.79 | 4.55 | 5.46 | 20.62 | 2.48 | high | 5-GW avg pts 3.60; mins 90; xGI 0.14; current GWs 16; fixture Elo diff +339 |
| Haaland | GW12: 9, GW13: 8, GW14: 6, GW15: 6, GW16: 13 | MCI | Forward | 4.87 | 5.13 | 5.80 | 5.13 | 5.64 | 21.10 | 1.33 | high | 5-GW avg pts 8.40; mins 90; xGI 0.95; current GWs 16; fixture Elo diff +163 |
| De Cuyper | GW12: 2, GW13: 5, GW14: 6, GW15: 2, GW16: 14 | BHA | Defender | 4.82 | 4.81 | 4.86 | 5.12 | 4.76 | 19.48 | 3.36 | high | 5-GW avg pts 5.80; mins 80; xGI 0.57; current GWs 16; fixture Elo diff -1 |
| N.Jackson | GW12: 2, GW13: 2, GW14: 1, GW15: 20, GW16: 2 | AVL | Forward | 4.72 | 4.33 | 4.04 | 4.17 | 4.33 | 17.36 | 2.44 | high | 5-GW avg pts 5.40; mins 78; xGI 0.66; current GWs 16; fixture Elo diff +61 |
| Havertz | GW12: 8, GW13: 1, GW14: 2, GW15: 6, GW16: 8 | ARS | Forward | 4.70 | 4.71 | 5.23 | 4.67 | 4.84 | 19.30 | 2.61 | high | 5-GW avg pts 5.00; mins 65; xGI 0.41; current GWs 16; fixture Elo diff +339 |
| Groß | GW12: 2, GW13: 3, GW14: 3, GW15: 10, GW16: 8 | BHA | Midfielder | 4.49 | 4.38 | 3.74 | 4.14 | 3.80 | 16.60 | 2.59 | high | 5-GW avg pts 5.20; mins 90; xGI 0.63; current GWs 16; fixture Elo diff -1 |
| Rice | GW12: 0, GW13: 1, GW14: 7, GW15: 2, GW16: 4 | ARS | Midfielder | 4.43 | 4.44 | 5.21 | 4.15 | 4.77 | 18.35 | 2.48 | high | 5-GW avg pts 2.80; mins 60; xGI 0.16; current GWs 16; fixture Elo diff +339 |
| Gomez | GW12: 2, GW13: 3, GW14: 3, GW15: 11, GW16: 16 | BHA | Midfielder | 4.37 | 4.45 | 3.91 | 4.01 | 3.95 | 16.68 | 3.34 | high | 5-GW avg pts 7.00; mins 78; xGI 0.46; current GWs 16; fixture Elo diff -1 |
| Mbeumo | GW12: 1, GW13: 4, GW14: 2, GW15: 6, GW16: 2 | MUN | Midfielder | 4.27 | 4.54 | 4.22 | 4.32 | 4.19 | 17.27 | 2.30 | high | 5-GW avg pts 3.00; mins 67; xGI 0.67; current GWs 16; fixture Elo diff +84 |
| Thiago | GW12: 0, GW13: 0, GW14: 9, GW15: 2, GW16: 5 | BRE | Forward | 4.23 | 4.23 | 3.77 | 2.60 | 3.69 | 15.08 | 1.93 | high | 5-GW avg pts 3.20; mins 52; xGI 0.48; current GWs 16; fixture Elo diff +34 |
| McGinn | GW12: 1, GW13: 2, GW14: 2, GW15: 6, GW16: 2 | AVL | Midfielder | 4.22 | 3.82 | 3.51 | 3.85 | 3.81 | 15.44 | 2.91 | high | 5-GW avg pts 2.60; mins 84; xGI 0.32; current GWs 16; fixture Elo diff +61 |
| Alysson | GW12: 7, GW13: 1, GW14: 6, GW15: 13, GW16: 15 | AVL | Midfielder | 4.22 | 3.87 | 3.54 | 3.85 | 3.87 | 15.55 | 3.11 | high | 5-GW avg pts 8.40; mins 49; xGI 0.43; current GWs 16; fixture Elo diff +61 |
| Gibbs-White | GW12: 13, GW13: 8, GW14: 3, GW15: 2, GW16: 2 | NFO | Midfielder | 4.17 | 4.20 | 4.66 | 7.47 | 3.30 | 18.89 | 2.36 | high | 5-GW avg pts 5.60; mins 90; xGI 0.68; current GWs 16; fixture Elo diff +8 |
| Dewsbury-Hall | GW12: 6, GW13: 1, GW14: 10, GW15: 2, GW16: 2 | EVE | Midfielder | 4.15 | 2.93 | 3.83 | 3.28 | 5.02 | 15.15 | 2.26 | high | 5-GW avg pts 4.20; mins 90; xGI 0.36; current GWs 16; fixture Elo diff -14 |
| Doku | GW12: 2, GW13: 6, GW14: 1, GW15: 5, GW16: 3 | MCI | Midfielder | 4.12 | 4.41 | 4.99 | 4.41 | 4.89 | 18.11 | 2.45 | high | 5-GW avg pts 3.40; mins 70; xGI 0.25; current GWs 16; fixture Elo diff +163 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.7m**. Total available funds: **£99.0m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.0m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW12: 1, GW13: 2, GW14: 10, GW15: 2, GW16: 3 | ARS | Defender | £8.3m | 20.62 | GW17, GW18, GW19, GW20, GW21 | — | GW19 |
| De Cuyper | GW12: 2, GW13: 5, GW14: 6, GW15: 2, GW16: 14 | BHA | Defender | £5.8m | 19.48 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Silva | GW12: 4, GW13: 9, GW14: 1, GW15: 2, GW16: 10 | BOU | Defender | £5.3m | 16.05 | GW17, GW18, GW20, GW21 | GW21 | — |
| Hume | GW12: 0, GW13: 4, GW14: 14, GW15: 4, GW16: 8 | SUN | Defender | £4.1m | 15.41 | GW19 | — | — |
| O'Nien | GW12: 3, GW13: 3, GW14: 8, GW15: 8, GW16: 1 | SUN | Defender | £3.9m | 13.94 | GW19 | — | — |
| Havertz | GW12: 8, GW13: 1, GW14: 2, GW15: 6, GW16: 8 | ARS | Forward | £7.4m | 19.30 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Calvert-Lewin | GW12: 7, GW13: 2, GW14: 13, GW15: 2, GW16: 11 | LEE | Forward | £6.5m | 17.90 | GW18, GW19, GW21 | — | — |
| N.Jackson | GW12: 2, GW13: 2, GW14: 1, GW15: 20, GW16: 2 | AVL | Forward | £7.1m | 17.36 | GW17, GW18, GW20, GW21 | — | — |
| Verbruggen | GW12: 2, GW13: 10, GW14: 9, GW15: 2, GW16: 8 | BHA | Goalkeeper | £5.0m | 14.29 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Dubravka | GW12: 0, GW13: 0, GW14: 0, GW15: 0, GW16: 0 | TOT | Goalkeeper | £3.8m | 0.50 | Bench | — | — |
| Rogers | GW12: 2, GW13: 2, GW14: 3, GW15: 10, GW16: 2 | CHE | Midfielder | £8.0m | 22.71 | GW17, GW18, GW19, GW20, GW21 | GW17, GW18 | GW21 |
| Wirtz | GW12: 7, GW13: 10, GW14: 2, GW15: 3, GW16: 6 | LIV | Midfielder | £8.1m | 21.97 | GW17, GW18, GW19, GW20, GW21 | GW19 | GW17 |
| B.Fernandes | GW12: 4, GW13: 1, GW14: 16, GW15: 3, GW16: 15 | MUN | Midfielder | £11.7m | 21.15 | GW17, GW18, GW19, GW20, GW21 | — | GW18, GW20 |
| Neto | GW12: 9, GW13: 4, GW14: 7, GW15: 9, GW16: 2 | CHE | Midfielder | £6.6m | 19.93 | GW17, GW18, GW20, GW21 | — | — |
| Gibbs-White | GW12: 13, GW13: 8, GW14: 3, GW15: 2, GW16: 2 | NFO | Midfielder | £8.0m | 18.89 | GW17, GW19, GW20 | GW20 | — |

Squad cost: £99.6m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW12: 1, GW13: 2, GW14: 10, GW15: 2, GW16: 3 | ARS | Defender | £8.3m | 20.62 | GW17, GW18, GW19, GW20, GW21 | — | GW18, GW19, GW21 |
| Branthwaite | GW12: 4, GW13: 3, GW14: 6, GW15: 3, GW16: 3 | EVE | Defender | £5.5m | 13.19 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Egan | GW12: 0, GW13: 0, GW14: 8, GW15: 7, GW16: 0 | HUL | Defender | £3.9m | 10.42 | GW17, GW18 | — | — |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | FUL | Defender | £4.5m | 10.00 | GW19, GW20, GW21 | — | — |
| Furlong | GW12: 0, GW13: 0, GW14: 0, GW15: 0, GW16: 0 | IPS | Defender | £3.9m | 0.00 | Bench | — | — |
| Havertz | GW12: 8, GW13: 1, GW14: 2, GW15: 6, GW16: 8 | ARS | Forward | £7.4m | 19.30 | GW17, GW18, GW19, GW20, GW21 | — | — |
| N.Jackson | GW12: 2, GW13: 2, GW14: 1, GW15: 20, GW16: 2 | AVL | Forward | £7.1m | 17.36 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Isak | GW12: 2, GW13: 2, GW14: 2, GW15: 2, GW16: 2 | LIV | Forward | £9.2m | 13.86 | GW21 | — | — |
| Horníček | GW12: 11, GW13: 2, GW14: 2, GW15: 6, GW16: 2 | NEW | Goalkeeper | £5.0m | 13.06 | GW18, GW19, GW20, GW21 | — | — |
| Leno | GW12: 2, GW13: 1, GW14: 2, GW15: 1, GW16: 7 | FUL | Goalkeeper | £4.5m | 10.61 | GW17 | — | — |
| Rogers | GW12: 2, GW13: 2, GW14: 3, GW15: 10, GW16: 2 | CHE | Midfielder | £8.0m | 22.71 | GW17, GW18, GW19, GW20, GW21 | GW17, GW18, GW21 | GW20 |
| Wirtz | GW12: 7, GW13: 10, GW14: 2, GW15: 3, GW16: 6 | LIV | Midfielder | £8.1m | 21.97 | GW17, GW18, GW19, GW20, GW21 | GW19 | GW17 |
| Gibbs-White | GW12: 13, GW13: 8, GW14: 3, GW15: 2, GW16: 2 | NFO | Midfielder | £8.0m | 18.89 | GW17, GW18, GW19, GW20 | GW20 | — |
| Rice | GW12: 0, GW13: 1, GW14: 7, GW15: 2, GW16: 4 | ARS | Midfielder | £7.4m | 18.35 | GW17, GW18, GW19, GW20, GW21 | — | — |
| Mbeumo | GW12: 1, GW13: 4, GW14: 2, GW15: 6, GW16: 2 | MUN | Midfielder | £7.5m | 17.27 | GW17, GW18, GW19, GW20, GW21 | — | — |

Squad cost: £98.3m.

## One-transfer recommendation

**Bassey → De Cuyper** (projected weighted XI+captain gain 8.86).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | De Cuyper | GW12: 2, GW13: 5, GW14: 6, GW15: 2, GW16: 14 | £4.5m | £5.8m | £0.0m | 8.86 |
| Branthwaite | GW12: 4, GW13: 3, GW14: 6, GW15: 3, GW16: 3 | De Cuyper | GW12: 2, GW13: 5, GW14: 6, GW15: 2, GW16: 14 | £5.5m | £5.8m | £1.0m | 6.29 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Silva | GW12: 4, GW13: 9, GW14: 1, GW15: 2, GW16: 10 | £4.5m | £5.3m | £0.5m | 5.47 |
| Furlong | GW12: 0, GW13: 0, GW14: 0, GW15: 0, GW16: 0 | F.Kadıoğlu | GW12: 2, GW13: 10, GW14: 6, GW15: 2, GW16: 6 | £3.9m | £4.3m | £0.9m | 5.39 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | F.Kadıoğlu | GW12: 2, GW13: 10, GW14: 6, GW15: 2, GW16: 6 | £4.5m | £4.3m | £1.5m | 5.39 |
| Egan | GW12: 0, GW13: 0, GW14: 8, GW15: 7, GW16: 0 | F.Kadıoğlu | GW12: 2, GW13: 10, GW14: 6, GW15: 2, GW16: 6 | £3.9m | £4.3m | £0.9m | 5.30 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Jacquet | GW12: 4, GW13: 4, GW14: 1, GW15: 8, GW16: 3 | £4.5m | £5.3m | £0.5m | 5.14 |
| Furlong | GW12: 0, GW13: 0, GW14: 0, GW15: 0, GW16: 0 | Hume | GW12: 0, GW13: 4, GW14: 14, GW15: 4, GW16: 8 | £3.9m | £4.1m | £1.1m | 4.79 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Hume | GW12: 0, GW13: 4, GW14: 14, GW15: 4, GW16: 8 | £4.5m | £4.1m | £1.7m | 4.79 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Gvardiol | GW12: 4, GW13: 8, GW14: 1, GW15: 3, GW16: 5 | £4.5m | £5.5m | £0.3m | 4.71 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
