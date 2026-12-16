# FPL predictions: 2026-2027, GW16

Last generated: 2026-12-16 19:06 UTC

Data commit: `cf18dafa1ee988b0c4b551e267a86f4cb9aba78a`

## Data freshness

All scheduled Premier League fixtures before GW16 are complete.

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

Ranked by recorded FPL points in GW11–GW15. Average is total divided by recorded Gameweeks, including zero-point weeks. Missing Gameweeks are not treated as zero. Injured and excluded players are included.

| Player | Club | Pos | GW points (oldest to newest) | Total | Average | GWs recorded |
| --- | --- | --- | --- | --- | --- | --- |
| Barnes | NEW | Midfielder | GW11: 7, GW12: 9, GW13: 15, GW14: 2, GW15: 3 | 36 | 7.20 | 5 |
| Wirtz | LIV | Midfielder | GW11: 14, GW12: 7, GW13: 10, GW14: 2, GW15: 3 | 36 | 7.20 | 5 |
| McBurnie | HUL | Forward | GW11: 13, GW12: 12, GW13: 6, GW14: 0, GW15: 4 | 35 | 7.00 | 5 |
| Hill | BOU | Defender | GW11: 14, GW12: 4, GW13: 8, GW14: 1, GW15: 8 | 35 | 7.00 | 5 |
| Tzolakis | HUL | Goalkeeper | GW11: 10, GW12: 1, GW13: 3, GW14: 11, GW15: 10 | 35 | 7.00 | 5 |
| O.Dango | BRE | Midfielder | GW11: 3, GW12: 14, GW13: 10, GW14: 2, GW15: 6 | 35 | 7.00 | 5 |
| Calvert-Lewin | LEE | Forward | GW11: 9, GW12: 7, GW13: 2, GW14: 13, GW15: 2 | 33 | 6.60 | 5 |
| Mateta | CRY | Forward | GW11: 0, GW12: 0, GW13: 7, GW14: 13, GW15: 13 | 33 | 6.60 | 5 |
| Kelleher | BRE | Goalkeeper | GW11: 6, GW12: 7, GW13: 3, GW14: 5, GW15: 11 | 32 | 6.40 | 5 |
| Lewis-Potter | BRE | Midfielder | GW11: 16, GW12: 3, GW13: 2, GW14: 2, GW15: 9 | 32 | 6.40 | 5 |
| Rudoni | COV | Midfielder | GW11: 10, GW12: 2, GW13: 10, GW14: 8, GW15: 2 | 32 | 6.40 | 5 |
| Haaland | MCI | Forward | GW11: 2, GW12: 9, GW13: 8, GW14: 6, GW15: 6 | 31 | 6.20 | 5 |
| Ajayi | HUL | Defender | GW11: 6, GW12: 3, GW13: 4, GW14: 8, GW15: 9 | 30 | 6.00 | 5 |
| Neto | CHE | Midfielder | GW11: 1, GW12: 9, GW13: 4, GW14: 7, GW15: 9 | 30 | 6.00 | 5 |
| Thiaw | NEW | Defender | GW11: 7, GW12: 8, GW13: 5, GW14: 2, GW15: 8 | 30 | 6.00 | 5 |
| Yeremy | CRY | Midfielder | GW11: 12, GW12: 0, GW13: 3, GW14: 12, GW15: 3 | 30 | 6.00 | 5 |
| Alysson | AVL | Midfielder | GW11: 3, GW12: 7, GW13: 1, GW14: 6, GW15: 13 | 30 | 6.00 | 5 |
| Muniz | FUL | Forward | GW11: 8, GW12: 6, GW13: 9, GW14: 4, GW15: 2 | 29 | 5.80 | 5 |
| O'Nien | SUN | Defender | GW11: 6, GW12: 3, GW13: 3, GW14: 8, GW15: 8 | 28 | 5.60 | 5 |
| Gibbs-White | NFO | Midfielder | GW11: 2, GW12: 13, GW13: 8, GW14: 3, GW15: 2 | 28 | 5.60 | 5 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW16 player forecasts

| Player | Last 5 GW points | Club | Pos | GW16 | GW17 | GW18 | GW19 | GW20 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Haaland | GW11: 2, GW12: 9, GW13: 8, GW14: 6, GW15: 6 | MCI | Forward | 6.41 | 5.20 | 5.18 | 5.43 | 5.18 | 22.14 | 1.40 | high | 5-GW avg pts 6.20; mins 90; xGI 0.92; current GWs 15; fixture Elo diff +221 |
| Groß | GW11: 4, GW12: 2, GW13: 3, GW14: 3, GW15: 10 | BHA | Midfielder | 5.50 | 4.16 | 4.16 | 3.77 | 3.75 | 17.47 | 2.77 | high | 5-GW avg pts 4.40; mins 90; xGI 0.58; current GWs 15; fixture Elo diff +38 |
| Gomez | GW11: 3, GW12: 2, GW13: 3, GW14: 3, GW15: 11 | BHA | Midfielder | 5.06 | 4.17 | 4.25 | 3.83 | 3.78 | 17.16 | 3.43 | high | 5-GW avg pts 4.40; mins 78; xGI 0.50; current GWs 15; fixture Elo diff +38 |
| Wirtz | GW11: 14, GW12: 7, GW13: 10, GW14: 2, GW15: 3 | LIV | Midfielder | 4.92 | 5.43 | 4.10 | 6.09 | 4.85 | 20.26 | 2.50 | high | 5-GW avg pts 7.20; mins 88; xGI 0.79; current GWs 15; fixture Elo diff +185 |
| Gabriel | GW11: 1, GW12: 1, GW13: 2, GW14: 10, GW15: 2 | ARS | Defender | 4.81 | 5.25 | 5.30 | 6.19 | 4.96 | 21.08 | 2.54 | high | 5-GW avg pts 3.20; mins 90; xGI 0.14; current GWs 15; fixture Elo diff +262 |
| Hill | GW11: 14, GW12: 4, GW13: 8, GW14: 1, GW15: 8 | BOU | Defender | 4.76 | 4.02 | 4.09 | 3.58 | 3.57 | 16.30 | 2.76 | high | 5-GW avg pts 7.00; mins 90; xGI 0.16; current GWs 15; fixture Elo diff +71 |
| Gibbs-White | GW11: 2, GW12: 13, GW13: 8, GW14: 3, GW15: 2 | NFO | Midfielder | 4.75 | 3.90 | 3.84 | 4.75 | 6.78 | 18.73 | 2.34 | high | 5-GW avg pts 5.60; mins 90; xGI 0.70; current GWs 15; fixture Elo diff +42 |
| Szoboszlai | GW11: 9, GW12: 10, GW13: 2, GW14: 2, GW15: 3 | LIV | Midfielder | 4.67 | 5.77 | 4.12 | 5.98 | 4.80 | 20.23 | 2.93 | high | 5-GW avg pts 5.20; mins 90; xGI 0.45; current GWs 15; fixture Elo diff +185 |
| Isak | GW11: 5, GW12: 2, GW13: 2, GW14: 2, GW15: 2 | LIV | Forward | 4.56 | 4.51 | 4.34 | 5.07 | 4.46 | 18.31 | 1.97 | high | 5-GW avg pts 2.60; mins 81; xGI 0.63; current GWs 15; fixture Elo diff +185 |
| Havertz | GW11: 5, GW12: 8, GW13: 1, GW14: 2, GW15: 6 | ARS | Forward | 4.41 | 4.10 | 4.10 | 4.42 | 4.30 | 17.06 | 2.30 | high | 5-GW avg pts 4.40; mins 65; xGI 0.38; current GWs 15; fixture Elo diff +262 |
| Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | LIV | Defender | 4.40 | 4.02 | 3.67 | 4.34 | 4.20 | 16.52 | 3.18 | high | 5-GW avg pts 4.60; mins 90; xGI 0.13; current GWs 15; fixture Elo diff +185 |
| Silva | GW11: 8, GW12: 4, GW13: 9, GW14: 1, GW15: 2 | BOU | Defender | 4.31 | 3.65 | 3.72 | 3.34 | 3.28 | 14.88 | 2.86 | high | 5-GW avg pts 4.80; mins 90; xGI 0.18; current GWs 15; fixture Elo diff +71 |
| Doku | GW11: 2, GW12: 2, GW13: 6, GW14: 1, GW15: 5 | MCI | Midfielder | 4.25 | 3.85 | 4.06 | 4.23 | 4.06 | 16.37 | 2.21 | high | 5-GW avg pts 3.20; mins 70; xGI 0.19; current GWs 15; fixture Elo diff +221 |
| Neto | GW11: 1, GW12: 9, GW13: 4, GW14: 7, GW15: 9 | CHE | Midfielder | 4.24 | 5.11 | 5.10 | 4.39 | 4.63 | 18.77 | 2.89 | high | 5-GW avg pts 6.00; mins 76; xGI 0.36; current GWs 15; fixture Elo diff +58 |
| Thiago | GW11: 0, GW12: 0, GW13: 0, GW14: 9, GW15: 2 | BRE | Forward | 4.21 | 4.61 | 4.64 | 4.25 | 3.10 | 16.91 | 2.20 | high | 5-GW avg pts 2.20; mins 36; xGI 0.36; current GWs 15; fixture Elo diff +35 |
| Rice | GW11: 3, GW12: 0, GW13: 1, GW14: 7, GW15: 2 | ARS | Midfielder | 4.20 | 4.40 | 4.46 | 4.64 | 4.19 | 17.49 | 2.36 | high | 5-GW avg pts 2.60; mins 60; xGI 0.25; current GWs 15; fixture Elo diff +262 |
| Enzo | GW11: 1, GW12: 6, GW13: 11, GW14: 3, GW15: 4 | MCI | Midfielder | 4.19 | 3.51 | 3.90 | 4.06 | 3.90 | 15.65 | 2.30 | high | 5-GW avg pts 5.00; mins 61; xGI 0.25; current GWs 15; fixture Elo diff +221 |
| Mateta | GW11: 0, GW12: 0, GW13: 7, GW14: 13, GW15: 13 | CRY | Forward | 4.10 | 3.05 | 3.62 | 3.60 | 3.62 | 14.43 | 2.26 | high | 5-GW avg pts 6.60; mins 47; xGI 0.59; current GWs 15; fixture Elo diff -64 |
| Palmer | GW11: 2, GW12: 2, GW13: 2, GW14: 5, GW15: 7 | CHE | Midfielder | 4.09 | 4.86 | 4.86 | 4.19 | 4.04 | 17.71 | 1.86 | high | 5-GW avg pts 3.60; mins 88; xGI 0.31; current GWs 15; fixture Elo diff +58 |
| Calvert-Lewin | GW11: 9, GW12: 7, GW13: 2, GW14: 13, GW15: 2 | LEE | Forward | 4.09 | 3.55 | 4.65 | 4.21 | 3.21 | 15.88 | 2.48 | high | 5-GW avg pts 6.60; mins 87; xGI 0.74; current GWs 15; fixture Elo diff -11 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.8m**. Total available funds: **£99.1m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.0m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW11: 1, GW12: 1, GW13: 2, GW14: 10, GW15: 2 | ARS | Defender | £8.3m | 21.08 | GW16, GW17, GW18, GW19, GW20 | GW19 | GW18 |
| Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | LIV | Defender | £5.2m | 16.52 | GW16, GW17, GW19, GW20 | — | — |
| Colwill | GW11: 0, GW12: 1, GW13: 8, GW14: 5, GW15: 4 | CHE | Defender | £4.8m | 15.15 | GW17, GW18, GW20 | — | — |
| O'Nien | GW11: 6, GW12: 3, GW13: 3, GW14: 8, GW15: 8 | SUN | Defender | £3.9m | 14.44 | GW16, GW19 | — | — |
| Mendy | GW11: 5, GW12: 0, GW13: 6, GW14: 8, GW15: 8 | HUL | Defender | £4.1m | 14.44 | GW18 | — | — |
| Haaland | GW11: 2, GW12: 9, GW13: 8, GW14: 6, GW15: 6 | MCI | Forward | £15.8m | 22.14 | GW16, GW17, GW18, GW19, GW20 | GW16 | GW20 |
| Havertz | GW11: 5, GW12: 8, GW13: 1, GW14: 2, GW15: 6 | ARS | Forward | £7.4m | 17.06 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Kusi-Asare | GW11: 0, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | FUL | Forward | £4.2m | 0.33 | Bench | — | — |
| Tzolakis | GW11: 10, GW12: 1, GW13: 3, GW14: 11, GW15: 10 | HUL | Goalkeeper | £4.7m | 14.92 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Dubravka | GW11: 0, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | TOT | Goalkeeper | £3.8m | 0.49 | Bench | — | — |
| Wirtz | GW11: 14, GW12: 7, GW13: 10, GW14: 2, GW15: 3 | LIV | Midfielder | £8.1m | 20.26 | GW16, GW17, GW18, GW19, GW20 | — | GW16, GW19 |
| Szoboszlai | GW11: 9, GW12: 10, GW13: 2, GW14: 2, GW15: 3 | LIV | Midfielder | £6.9m | 20.23 | GW16, GW17, GW18, GW19, GW20 | GW17 | — |
| Rogers | GW11: 5, GW12: 2, GW13: 2, GW14: 3, GW15: 10 | CHE | Midfielder | £8.0m | 19.08 | GW16, GW17, GW18, GW19, GW20 | GW18 | GW17 |
| Neto | GW11: 1, GW12: 9, GW13: 4, GW14: 7, GW15: 9 | CHE | Midfielder | £6.5m | 18.77 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Gibbs-White | GW11: 2, GW12: 13, GW13: 8, GW14: 3, GW15: 2 | NFO | Midfielder | £8.0m | 18.73 | GW16, GW17, GW18, GW19, GW20 | GW20 | — |

Squad cost: £99.7m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW11: 1, GW12: 1, GW13: 2, GW14: 10, GW15: 2 | ARS | Defender | £8.3m | 21.08 | GW16, GW17, GW18, GW19, GW20 | GW19 | GW16, GW18, GW20 |
| Branthwaite | GW11: 2, GW12: 4, GW13: 3, GW14: 6, GW15: 3 | EVE | Defender | £5.5m | 13.62 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Egan | GW11: 0, GW12: 0, GW13: 0, GW14: 8, GW15: 7 | HUL | Defender | £3.9m | 10.51 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | FUL | Defender | £4.5m | 6.28 | Bench | — | — |
| Furlong | GW11: 1, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | IPS | Defender | £3.9m | 0.00 | Bench | — | — |
| Isak | GW11: 5, GW12: 2, GW13: 2, GW14: 2, GW15: 2 | LIV | Forward | £9.3m | 18.31 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Havertz | GW11: 5, GW12: 8, GW13: 1, GW14: 2, GW15: 6 | ARS | Forward | £7.4m | 17.06 | GW16, GW17, GW18, GW19, GW20 | — | — |
| N.Jackson | GW11: 2, GW12: 2, GW13: 2, GW14: 1, GW15: 20 | AVL | Forward | £7.1m | 17.01 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Horníček | GW11: 1, GW12: 11, GW13: 2, GW14: 2, GW15: 6 | NEW | Goalkeeper | £5.0m | 12.31 | GW16, GW18, GW19, GW20 | — | — |
| Leno | GW11: 2, GW12: 2, GW13: 1, GW14: 2, GW15: 1 | FUL | Goalkeeper | £4.5m | 11.11 | GW17 | — | — |
| Wirtz | GW11: 14, GW12: 7, GW13: 10, GW14: 2, GW15: 3 | LIV | Midfielder | £8.1m | 20.26 | GW16, GW17, GW18, GW19, GW20 | GW16 | GW17, GW19 |
| Rogers | GW11: 5, GW12: 2, GW13: 2, GW14: 3, GW15: 10 | CHE | Midfielder | £8.0m | 19.08 | GW16, GW17, GW18, GW19, GW20 | GW17, GW18 | — |
| Gibbs-White | GW11: 2, GW12: 13, GW13: 8, GW14: 3, GW15: 2 | NFO | Midfielder | £8.0m | 18.73 | GW16, GW19, GW20 | GW20 | — |
| Rice | GW11: 3, GW12: 0, GW13: 1, GW14: 7, GW15: 2 | ARS | Midfielder | £7.4m | 17.49 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Mbeumo | GW11: 1, GW12: 1, GW13: 4, GW14: 2, GW15: 6 | MUN | Midfielder | £7.6m | 15.50 | GW17, GW18 | — | — |

Squad cost: £98.5m.

## One-transfer recommendation

**Furlong → Jacquet** (projected weighted XI+captain gain 6.05).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Furlong | GW11: 1, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | £3.9m | £5.2m | £0.0m | 6.05 |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | £4.5m | £5.2m | £0.6m | 6.05 |
| Egan | GW11: 0, GW12: 0, GW13: 0, GW14: 8, GW15: 7 | Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | £3.9m | £5.2m | £0.0m | 6.00 |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | Araujo | GW11: 6, GW12: 1, GW13: 2, GW14: 2, GW15: 8 | £4.5m | £5.5m | £0.3m | 5.12 |
| Furlong | GW11: 1, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | Colwill | GW11: 0, GW12: 1, GW13: 8, GW14: 5, GW15: 4 | £3.9m | £4.8m | £0.4m | 4.69 |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | Colwill | GW11: 0, GW12: 1, GW13: 8, GW14: 5, GW15: 4 | £4.5m | £4.8m | £1.0m | 4.69 |
| Egan | GW11: 0, GW12: 0, GW13: 0, GW14: 8, GW15: 7 | Colwill | GW11: 0, GW12: 1, GW13: 8, GW14: 5, GW15: 4 | £3.9m | £4.8m | £0.4m | 4.64 |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | Muharemović | GW11: 2, GW12: 8, GW13: 1, GW14: 4, GW15: 8 | £4.5m | £5.4m | £0.4m | 4.43 |
| Furlong | GW11: 1, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | Silva | GW11: 8, GW12: 4, GW13: 9, GW14: 1, GW15: 2 | £3.9m | £5.2m | £0.0m | 4.42 |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | Silva | GW11: 8, GW12: 4, GW13: 9, GW14: 1, GW15: 2 | £4.5m | £5.2m | £0.6m | 4.42 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
