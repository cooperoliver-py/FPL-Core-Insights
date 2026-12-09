# FPL predictions: 2026-2027, GW15

Last generated: 2026-12-09 11:53 UTC

Data commit: `f416ed422d22335c104216261e1be4c90c4921e6`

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
| 14 | 1.219 | 2.189 | 0.745 | 4.75 | 1.84 | 46 | 48 |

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
| Haaland | GW10: 2, GW11: 2, GW12: 9, GW13: 8, GW14: 6 | MCI | Forward | 5.52 | 7.54 | 5.20 | 5.48 | 6.02 | 23.92 | 1.51 | high | 5-GW avg pts 5.40; mins 90; xGI 0.68; current GWs 14; fixture Elo diff +214 |
| Gabriel | GW10: 8, GW11: 1, GW12: 1, GW13: 2, GW14: 10 | ARS | Defender | 5.07 | 5.13 | 5.32 | 5.27 | 6.63 | 21.60 | 2.63 | high | 5-GW avg pts 4.40; mins 90; xGI 0.14; current GWs 14; fixture Elo diff +255 |
| Barnes | GW10: 2, GW11: 7, GW12: 9, GW13: 15, GW14: 2 | NEW | Midfielder | 4.88 | 3.76 | 3.36 | 4.34 | 3.69 | 16.21 | 2.53 | high | 5-GW avg pts 7.00; mins 90; xGI 0.75; current GWs 14; fixture Elo diff +17 |
| Wirtz | GW10: 13, GW11: 14, GW12: 7, GW13: 10, GW14: 2 | LIV | Midfielder | 4.54 | 4.77 | 6.17 | 4.05 | 6.87 | 20.73 | 2.59 | high | 5-GW avg pts 9.20; mins 88; xGI 0.60; current GWs 14; fixture Elo diff +173 |
| B.Fernandes | GW10: 10, GW11: 2, GW12: 4, GW13: 1, GW14: 16 | MUN | Midfielder | 4.41 | 2.83 | 5.21 | 6.27 | 4.18 | 18.02 | 1.55 | high | 5-GW avg pts 6.60; mins 90; xGI 0.75; current GWs 14; fixture Elo diff +62 |
| Gibbs-White | GW10: 5, GW11: 2, GW12: 13, GW13: 8, GW14: 3 | NFO | Midfielder | 4.34 | 4.70 | 4.09 | 4.14 | 4.70 | 17.56 | 2.19 | high | 5-GW avg pts 6.20; mins 90; xGI 0.63; current GWs 14; fixture Elo diff +1 |
| Szoboszlai | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | LIV | Midfielder | 4.34 | 4.68 | 5.10 | 3.75 | 5.66 | 18.65 | 2.70 | high | 5-GW avg pts 6.00; mins 86; xGI 0.42; current GWs 14; fixture Elo diff +173 |
| Groß | GW10: 10, GW11: 4, GW12: 2, GW13: 3, GW14: 3 | BHA | Midfielder | 4.32 | 5.93 | 4.02 | 4.01 | 4.11 | 18.14 | 2.83 | high | 5-GW avg pts 4.40; mins 90; xGI 0.71; current GWs 14; fixture Elo diff +52 |
| Hall | GW10: 4, GW11: 1, GW12: 10, GW13: 3, GW14: 2 | NEW | Defender | 4.24 | 3.35 | 2.90 | 3.87 | 3.30 | 14.27 | 2.74 | high | 5-GW avg pts 4.00; mins 90; xGI 0.16; current GWs 14; fixture Elo diff +17 |
| Horníček | GW10: 3, GW11: 1, GW12: 11, GW13: 2, GW14: 2 | NEW | Goalkeeper | 4.23 | 3.23 | 2.64 | 3.52 | 3.19 | 13.62 | 2.72 | high | 5-GW avg pts 3.80; mins 90; xGI 0.01; current GWs 14; fixture Elo diff +17 |
| Tonali | GW10: 1, GW11: 0, GW12: 3, GW13: 4, GW14: 1 | TOT | Midfielder | 4.17 | 2.94 | 3.55 | 3.55 | 2.83 | 13.83 | 2.66 | high | 5-GW avg pts 1.80; mins 72; xGI 0.24; current GWs 14; fixture Elo diff -48 |
| Rudoni | GW10: 2, GW11: 10, GW12: 2, GW13: 10, GW14: 8 | COV | Midfielder | 4.13 | 3.75 | 4.01 | 4.08 | 3.78 | 15.83 | 3.10 | high | 5-GW avg pts 6.40; mins 83; xGI 0.40; current GWs 14; fixture Elo diff -213 |
| McGinn | GW10: 10, GW11: 1, GW12: 1, GW13: 2, GW14: 2 | AVL | Midfielder | 4.12 | 3.30 | 3.72 | 3.50 | 3.31 | 14.51 | 2.69 | high | 5-GW avg pts 3.20; mins 69; xGI 0.40; current GWs 14; fixture Elo diff +106 |
| Thiaw | GW10: 2, GW11: 7, GW12: 8, GW13: 5, GW14: 2 | NEW | Defender | 4.10 | 3.39 | 2.93 | 3.91 | 3.34 | 14.23 | 2.91 | high | 5-GW avg pts 4.80; mins 89; xGI 0.29; current GWs 14; fixture Elo diff +17 |
| Isak | GW10: 8, GW11: 5, GW12: 2, GW13: 2, GW14: 2 | LIV | Forward | 4.09 | 4.24 | 4.25 | 3.77 | 5.00 | 16.94 | 1.80 | high | 5-GW avg pts 3.80; mins 83; xGI 0.71; current GWs 14; fixture Elo diff +173 |
| Rice | GW10: 3, GW11: 3, GW12: 0, GW13: 1, GW14: 7 | ARS | Midfielder | 4.03 | 4.03 | 3.86 | 3.86 | 4.22 | 15.98 | 2.16 | high | 5-GW avg pts 2.80; mins 54; xGI 0.17; current GWs 14; fixture Elo diff +255 |
| Muniz | GW10: 7, GW11: 8, GW12: 6, GW13: 9, GW14: 4 | FUL | Forward | 4.00 | 3.76 | 4.00 | 3.07 | 3.77 | 15.00 | 2.83 | high | 5-GW avg pts 6.80; mins 72; xGI 0.46; current GWs 14; fixture Elo diff -59 |
| Thiago | GW10: -2, GW11: 0, GW12: 0, GW13: 0, GW14: 9 | BRE | Forward | 4.00 | 4.45 | 4.35 | 4.38 | 4.47 | 17.24 | 2.24 | high | 5-GW avg pts 1.40; mins 22; xGI 0.27; current GWs 14; fixture Elo diff +85 |
| Kinsky | GW10: 2, GW11: 7, GW12: 6, GW13: 3, GW14: 3 | TOT | Goalkeeper | 3.99 | 2.68 | 3.22 | 3.22 | 2.53 | 12.74 | 2.83 | high | 5-GW avg pts 4.20; mins 90; xGI 0.00; current GWs 14; fixture Elo diff -48 |
| Anderson | GW10: 2, GW11: 10, GW12: 2, GW13: 3, GW14: 1 | MCI | Midfielder | 3.95 | 4.28 | 3.64 | 3.90 | 4.08 | 15.89 | 2.56 | high | 5-GW avg pts 3.60; mins 87; xGI 0.22; current GWs 14; fixture Elo diff +214 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£98.0m**. Total available funds: **£99.3m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.0m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW10: 8, GW11: 1, GW12: 1, GW13: 2, GW14: 10 | ARS | Defender | £8.2m | 21.60 | GW15, GW16, GW17, GW18, GW19 | — | GW15, GW19 |
| Virgil | GW10: 4, GW11: 6, GW12: 4, GW13: 2, GW14: 1 | LIV | Defender | £6.5m | 16.22 | GW15, GW16, GW17, GW19 | — | — |
| Muharemović | GW10: 10, GW11: 2, GW12: 8, GW13: 1, GW14: 4 | LEE | Defender | £5.3m | 15.28 | GW16, GW18, GW19 | — | — |
| Ajayi | GW10: 6, GW11: 6, GW12: 3, GW13: 4, GW14: 8 | HUL | Defender | £4.2m | 14.61 | GW15, GW17, GW18 | — | — |
| Hume | GW10: 6, GW11: 5, GW12: 0, GW13: 4, GW14: 14 | SUN | Defender | £4.1m | 14.58 | GW15, GW19 | — | — |
| Haaland | GW10: 2, GW11: 2, GW12: 9, GW13: 8, GW14: 6 | MCI | Forward | £15.8m | 23.92 | GW15, GW16, GW17, GW18, GW19 | GW15, GW16 | GW18 |
| Barry | GW10: 16, GW11: 2, GW12: 2, GW13: 5, GW14: 8 | EVE | Forward | £5.7m | 16.38 | GW15, GW16, GW17, GW19 | — | — |
| Calvert-Lewin | GW10: 2, GW11: 9, GW12: 7, GW13: 2, GW14: 13 | LEE | Forward | £6.3m | 16.02 | GW16, GW18, GW19 | — | — |
| Donnarumma | GW10: 1, GW11: 2, GW12: 1, GW13: 6, GW14: 3 | MCI | Goalkeeper | £5.4m | 14.58 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Dubravka | GW10: 0, GW11: 0, GW12: 0, GW13: 0, GW14: 0 | TOT | Goalkeeper | £3.8m | 0.60 | Bench | — | — |
| Wirtz | GW10: 13, GW11: 14, GW12: 7, GW13: 10, GW14: 2 | LIV | Midfielder | £8.0m | 20.73 | GW15, GW16, GW17, GW18, GW19 | GW17, GW19 | — |
| Rogers | GW10: 2, GW11: 5, GW12: 2, GW13: 2, GW14: 3 | CHE | Midfielder | £8.0m | 18.69 | GW16, GW17, GW18, GW19 | GW18 | GW17 |
| Szoboszlai | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | LIV | Midfielder | £6.9m | 18.65 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Groß | GW10: 10, GW11: 4, GW12: 2, GW13: 3, GW14: 3 | BHA | Midfielder | £6.4m | 18.14 | GW15, GW16, GW17, GW18 | — | GW16 |
| Rudoni | GW10: 2, GW11: 10, GW12: 2, GW13: 10, GW14: 8 | COV | Midfielder | £5.1m | 15.83 | GW15, GW17, GW18 | — | — |

Squad cost: £99.7m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW10: 8, GW11: 1, GW12: 1, GW13: 2, GW14: 10 | ARS | Defender | £8.2m | 21.60 | GW15, GW16, GW17, GW18, GW19 | GW15, GW16 | GW18, GW19 |
| Branthwaite | GW10: 3, GW11: 2, GW12: 4, GW13: 3, GW14: 6 | EVE | Defender | £5.5m | 14.06 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Egan | GW10: 2, GW11: 0, GW12: 0, GW13: 0, GW14: 8 | HUL | Defender | £3.9m | 9.94 | GW15, GW18 | — | — |
| Bassey | GW10: 2, GW11: 1, GW12: 3, GW13: 2, GW14: 0 | FUL | Defender | £4.5m | 8.49 | GW16, GW17, GW19 | — | — |
| Furlong | GW10: 0, GW11: 1, GW12: 0, GW13: 0, GW14: 0 | IPS | Defender | £3.9m | 0.35 | Bench | — | — |
| Isak | GW10: 8, GW11: 5, GW12: 2, GW13: 2, GW14: 2 | LIV | Forward | £9.4m | 16.94 | GW15, GW16, GW17, GW18, GW19 | — | — |
| N.Jackson | GW10: 11, GW11: 2, GW12: 2, GW13: 2, GW14: 1 | AVL | Forward | £7.1m | 13.82 | GW15, GW16, GW17, GW18 | — | — |
| Havertz | GW10: 2, GW11: 5, GW12: 8, GW13: 1, GW14: 2 | ARS | Forward | £7.4m | 13.32 | GW15, GW16, GW19 | — | — |
| Horníček | GW10: 3, GW11: 1, GW12: 11, GW13: 2, GW14: 2 | NEW | Goalkeeper | £5.0m | 13.62 | GW15, GW16, GW18 | — | — |
| Leno | GW10: 3, GW11: 2, GW12: 2, GW13: 1, GW14: 2 | FUL | Goalkeeper | £4.5m | 12.20 | GW17, GW19 | — | — |
| Wirtz | GW10: 13, GW11: 14, GW12: 7, GW13: 10, GW14: 2 | LIV | Midfielder | £8.0m | 20.73 | GW15, GW16, GW17, GW18, GW19 | GW17, GW19 | GW15, GW16 |
| Rogers | GW10: 2, GW11: 5, GW12: 2, GW13: 2, GW14: 3 | CHE | Midfielder | £8.0m | 18.69 | GW16, GW17, GW18, GW19 | GW18 | GW17 |
| Gibbs-White | GW10: 5, GW11: 2, GW12: 13, GW13: 8, GW14: 3 | NFO | Midfielder | £8.0m | 17.56 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Rice | GW10: 3, GW11: 3, GW12: 0, GW13: 1, GW14: 7 | ARS | Midfielder | £7.4m | 15.98 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Mbeumo | GW10: 2, GW11: 1, GW12: 1, GW13: 4, GW14: 2 | MUN | Midfielder | £7.7m | 13.64 | GW15, GW17, GW18, GW19 | — | — |

Squad cost: £98.5m.

## One-transfer recommendation

**Mbeumo → Groß** (projected weighted XI+captain gain 4.60).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mbeumo | GW10: 2, GW11: 1, GW12: 1, GW13: 4, GW14: 2 | Groß | GW10: 10, GW11: 4, GW12: 2, GW13: 3, GW14: 3 | £7.7m | £6.4m | £2.6m | 4.60 |
| Mbeumo | GW10: 2, GW11: 1, GW12: 1, GW13: 4, GW14: 2 | Szoboszlai | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | £7.7m | £6.9m | £2.1m | 4.38 |
| Egan | GW10: 2, GW11: 0, GW12: 0, GW13: 0, GW14: 8 | Jacquet | GW10: 4, GW11: 6, GW12: 4, GW13: 4, GW14: 1 | £3.9m | £5.2m | £0.0m | 4.26 |
| Furlong | GW10: 0, GW11: 1, GW12: 0, GW13: 0, GW14: 0 | Jacquet | GW10: 4, GW11: 6, GW12: 4, GW13: 4, GW14: 1 | £3.9m | £5.2m | £0.0m | 4.26 |
| Bassey | GW10: 2, GW11: 1, GW12: 3, GW13: 2, GW14: 0 | Jacquet | GW10: 4, GW11: 6, GW12: 4, GW13: 4, GW14: 1 | £4.5m | £5.2m | £0.6m | 4.26 |
| Bassey | GW10: 2, GW11: 1, GW12: 3, GW13: 2, GW14: 0 | Muharemović | GW10: 10, GW11: 2, GW12: 8, GW13: 1, GW14: 4 | £4.5m | £5.3m | £0.5m | 4.10 |
| Bassey | GW10: 2, GW11: 1, GW12: 3, GW13: 2, GW14: 0 | Mukiele | GW10: 9, GW11: 8, GW12: 1, GW13: 4, GW14: 8 | £4.5m | £5.3m | £0.5m | 3.74 |
| Bassey | GW10: 2, GW11: 1, GW12: 3, GW13: 2, GW14: 0 | De Cuyper | GW10: 6, GW11: 1, GW12: 2, GW13: 5, GW14: 6 | £4.5m | £5.7m | £0.1m | 3.58 |
| Egan | GW10: 2, GW11: 0, GW12: 0, GW13: 0, GW14: 8 | Silva | GW10: 3, GW11: 8, GW12: 4, GW13: 9, GW14: 1 | £3.9m | £5.2m | £0.0m | 3.56 |
| Furlong | GW10: 0, GW11: 1, GW12: 0, GW13: 0, GW14: 0 | Silva | GW10: 3, GW11: 8, GW12: 4, GW13: 9, GW14: 1 | £3.9m | £5.2m | £0.0m | 3.56 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
