# FPL predictions: 2026-2027, GW15

Last generated: 2026-12-06 08:00 UTC

Data commit: `3fc09c5fd30bd84063ee8e2ba20ef2d1f3b540d8`

## Data freshness

**⚠️ Some relevant Premier League fixtures are not complete.**

- GW14: 7/10 fixtures finished. Completed clubs contribute current-season form; ARS, EVE, FUL, NEW, SUN, TOT are deferred.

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

XI + captain is measured before autosubs; archived exclusions are omitted from forecast-skill metrics. These frozen forecasts may come from earlier model versions.

## Top 20 players over the last 5 Gameweeks

Ranked by recorded FPL points in GW10–GW14. Average is total divided by recorded Gameweeks, including zero-point weeks. Missing Gameweeks are not treated as zero. Injured and excluded players are included.

| Player | Club | Pos | GW points (oldest to newest) | Total | Average | GWs recorded |
| --- | --- | --- | --- | --- | --- | --- |
| Wirtz | LIV | Midfielder | GW10: 13, GW11: 14, GW12: 7, GW13: 10, GW14: 2 | 46 | 9.20 | 5 |
| B.Fernandes | MUN | Midfielder | GW10: 10, GW11: 2, GW12: 4, GW13: 1, GW14: 16 | 33 | 6.60 | 5 |
| McBurnie | HUL | Forward | GW10: 2, GW11: 13, GW12: 12, GW13: 6, GW14: 0 | 33 | 6.60 | 5 |
| Calvert-Lewin | LEE | Forward | GW10: 2, GW11: 9, GW12: 7, GW13: 2, GW14: 13 | 33 | 6.60 | 5 |
| Barnes | NEW | Midfielder | GW10: 2, GW11: 7, GW12: 9, GW13: 15 | 33 | 8.25 | 4 |
| Alysson | AVL | Midfielder | GW10: 16, GW11: 3, GW12: 7, GW13: 1, GW14: 6 | 33 | 6.60 | 5 |
| Rudoni | COV | Midfielder | GW10: 2, GW11: 10, GW12: 2, GW13: 10, GW14: 8 | 32 | 6.40 | 5 |
| Gibbs-White | NFO | Midfielder | GW10: 5, GW11: 2, GW12: 13, GW13: 8, GW14: 3 | 31 | 6.20 | 5 |
| Hill | BOU | Defender | GW10: 4, GW11: 14, GW12: 4, GW13: 8, GW14: 1 | 31 | 6.20 | 5 |
| Tzolakis | HUL | Goalkeeper | GW10: 6, GW11: 10, GW12: 1, GW13: 3, GW14: 11 | 31 | 6.20 | 5 |
| Muniz | FUL | Forward | GW10: 7, GW11: 8, GW12: 6, GW13: 9 | 30 | 7.50 | 4 |
| Szoboszlai | LIV | Midfielder | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | 30 | 6.00 | 5 |
| O.Dango | BRE | Midfielder | GW10: 1, GW11: 3, GW12: 14, GW13: 10, GW14: 2 | 30 | 6.00 | 5 |
| Elvedi | LEE | Defender | GW10: 8, GW11: 4, GW12: 8, GW13: 1, GW14: 8 | 29 | 5.80 | 5 |
| Verbruggen | BHA | Goalkeeper | GW10: 6, GW11: 2, GW12: 2, GW13: 10, GW14: 9 | 29 | 5.80 | 5 |
| Yeremy | CRY | Midfielder | GW10: 1, GW11: 12, GW12: 0, GW13: 3, GW14: 12 | 28 | 5.60 | 5 |
| Ajayi | HUL | Defender | GW10: 6, GW11: 6, GW12: 3, GW13: 4, GW14: 8 | 27 | 5.40 | 5 |
| Haaland | MCI | Forward | GW10: 2, GW11: 2, GW12: 9, GW13: 8, GW14: 6 | 27 | 5.40 | 5 |
| Caicedo | CHE | Midfielder | GW10: 3, GW11: 1, GW12: 4, GW13: 3, GW14: 16 | 27 | 5.40 | 5 |
| Emegha | CHE | Forward | GW10: 1, GW11: 8, GW12: 12, GW13: 2, GW14: 4 | 27 | 5.40 | 5 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW15 player forecasts

| Player | Last 5 GW points | Club | Pos | GW15 | GW16 | GW17 | GW18 | GW19 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Wirtz | GW10: 13, GW11: 14, GW12: 7, GW13: 10, GW14: 2 | LIV | Midfielder | 5.37 | 5.39 | 5.81 | 4.97 | 5.80 | 21.82 | 2.76 | high | 5-GW avg pts 9.20; mins 88; xGI 0.60; current GWs 14; fixture Elo diff +173 |
| Gabriel | GW9: 6, GW10: 8, GW11: 1, GW12: 1, GW13: 2 | ARS | Defender | 5.19 | 5.26 | 5.54 | 5.46 | 6.44 | 22.04 | 2.69 | high | 5-GW avg pts 3.60; mins 90; xGI 0.12; current GWs 13; fixture Elo diff +255 |
| Haaland | GW10: 2, GW11: 2, GW12: 9, GW13: 8, GW14: 6 | MCI | Forward | 5.07 | 6.69 | 4.62 | 5.54 | 5.85 | 22.17 | 1.41 | high | 5-GW avg pts 5.40; mins 90; xGI 0.68; current GWs 14; fixture Elo diff +214 |
| Szoboszlai | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | LIV | Midfielder | 4.71 | 4.77 | 4.82 | 4.48 | 4.80 | 18.87 | 2.74 | high | 5-GW avg pts 6.00; mins 86; xGI 0.42; current GWs 14; fixture Elo diff +173 |
| Barnes | GW9: 2, GW10: 2, GW11: 7, GW12: 9, GW13: 15 | NEW | Midfielder | 4.60 | 3.52 | 3.14 | 4.02 | 3.46 | 15.18 | 2.37 | high | 5-GW avg pts 7.00; mins 90; xGI 0.68; current GWs 13; fixture Elo diff +17 |
| Groß | GW10: 10, GW11: 4, GW12: 2, GW13: 3, GW14: 3 | BHA | Midfielder | 4.51 | 5.56 | 4.36 | 4.43 | 3.85 | 18.41 | 2.88 | high | 5-GW avg pts 4.40; mins 90; xGI 0.71; current GWs 14; fixture Elo diff +52 |
| Gibbs-White | GW10: 5, GW11: 2, GW12: 13, GW13: 8, GW14: 3 | NFO | Midfielder | 4.42 | 4.77 | 4.36 | 4.35 | 4.77 | 18.12 | 2.29 | high | 5-GW avg pts 6.20; mins 90; xGI 0.63; current GWs 14; fixture Elo diff +1 |
| Isak | GW10: 8, GW11: 5, GW12: 2, GW13: 2, GW14: 2 | LIV | Forward | 4.39 | 4.42 | 4.29 | 3.81 | 4.47 | 17.15 | 1.81 | high | 5-GW avg pts 3.80; mins 83; xGI 0.71; current GWs 14; fixture Elo diff +173 |
| Burn | GW9: 1, GW10: 4, GW11: 2, GW12: 6, GW13: 4 | NEW | Defender | 4.26 | 3.28 | 2.84 | 3.69 | 3.41 | 14.11 | 2.94 | high | 5-GW avg pts 3.40; mins 90; xGI 0.09; current GWs 13; fixture Elo diff +17 |
| Jacquet | GW10: 4, GW11: 6, GW12: 4, GW13: 4, GW14: 1 | LIV | Defender | 4.24 | 4.42 | 4.27 | 3.69 | 4.37 | 16.84 | 3.24 | high | 5-GW avg pts 3.80; mins 90; xGI 0.14; current GWs 14; fixture Elo diff +173 |
| Virgil | GW10: 4, GW11: 6, GW12: 4, GW13: 2, GW14: 1 | LIV | Defender | 4.15 | 4.24 | 4.50 | 3.74 | 4.63 | 16.96 | 2.61 | high | 5-GW avg pts 3.40; mins 90; xGI 0.14; current GWs 14; fixture Elo diff +173 |
| Thiaw | GW9: 0, GW10: 2, GW11: 7, GW12: 8, GW13: 5 | NEW | Defender | 4.13 | 3.21 | 2.76 | 3.76 | 3.16 | 13.76 | 2.81 | high | 5-GW avg pts 4.40; mins 71; xGI 0.24; current GWs 13; fixture Elo diff +17 |
| Tonali | GW9: 3, GW10: 1, GW11: 0, GW12: 3, GW13: 4 | TOT | Midfielder | 4.13 | 2.87 | 3.32 | 3.35 | 2.80 | 13.39 | 2.53 | high | 5-GW avg pts 2.20; mins 72; xGI 0.22; current GWs 13; fixture Elo diff -48 |
| Horníček | GW9: 3, GW10: 3, GW11: 1, GW12: 11, GW13: 2 | NEW | Goalkeeper | 4.09 | 3.18 | 2.74 | 3.56 | 3.13 | 13.51 | 2.70 | high | 5-GW avg pts 4.00; mins 90; xGI 0.01; current GWs 13; fixture Elo diff +17 |
| B.Fernandes | GW10: 10, GW11: 2, GW12: 4, GW13: 1, GW14: 16 | MUN | Midfielder | 4.06 | 2.47 | 4.52 | 4.49 | 3.65 | 15.23 | 1.31 | high | 5-GW avg pts 6.60; mins 90; xGI 0.75; current GWs 14; fixture Elo diff +62 |
| Slater | GW10: 2, GW11: 3, GW12: 13, GW13: 2, GW14: 3 | HUL | Midfielder | 4.05 | 3.22 | 3.84 | 4.03 | 4.65 | 15.62 | 3.47 | high | 5-GW avg pts 4.60; mins 89; xGI 0.12; current GWs 14; fixture Elo diff -306 |
| Hall | GW9: 2, GW10: 4, GW11: 1, GW12: 10, GW13: 3 | NEW | Defender | 4.00 | 3.26 | 2.71 | 3.57 | 3.37 | 13.62 | 2.62 | high | 5-GW avg pts 4.00; mins 90; xGI 0.12; current GWs 13; fixture Elo diff +17 |
| Rudoni | GW10: 2, GW11: 10, GW12: 2, GW13: 10, GW14: 8 | COV | Midfielder | 3.90 | 3.67 | 3.81 | 3.82 | 3.66 | 15.12 | 2.97 | high | 5-GW avg pts 6.40; mins 83; xGI 0.40; current GWs 14; fixture Elo diff -213 |
| Kinsky | GW9: 6, GW10: 2, GW11: 7, GW12: 6, GW13: 3 | TOT | Goalkeeper | 3.88 | 2.64 | 3.22 | 3.25 | 2.54 | 12.62 | 2.80 | high | 5-GW avg pts 4.80; mins 90; xGI 0.00; current GWs 13; fixture Elo diff -48 |
| Ayari | GW10: 3, GW11: 3, GW12: 2, GW13: 1, GW14: 3 | BHA | Midfielder | 3.83 | 3.76 | 3.53 | 3.50 | 3.49 | 14.59 | 2.70 | high | 5-GW avg pts 2.40; mins 67; xGI 0.27; current GWs 14; fixture Elo diff +52 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.8m**. Total available funds: **£99.1m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.0m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW9: 6, GW10: 8, GW11: 1, GW12: 1, GW13: 2 | ARS | Defender | £8.2m | 22.04 | GW15, GW16, GW17, GW18, GW19 | GW19 | GW15, GW17, GW18 |
| Jacquet | GW10: 4, GW11: 6, GW12: 4, GW13: 4, GW14: 1 | LIV | Defender | £5.2m | 16.84 | GW15, GW16, GW17, GW19 | — | — |
| Hill | GW10: 4, GW11: 14, GW12: 4, GW13: 8, GW14: 1 | BOU | Defender | £5.8m | 16.23 | GW16, GW17, GW18, GW19 | — | — |
| Silva | GW10: 3, GW11: 8, GW12: 4, GW13: 9, GW14: 1 | BOU | Defender | £5.2m | 15.96 | GW16, GW17, GW18 | — | — |
| Burn | GW9: 1, GW10: 4, GW11: 2, GW12: 6, GW13: 4 | NEW | Defender | £4.8m | 14.11 | GW15 | — | — |
| Haaland | GW10: 2, GW11: 2, GW12: 9, GW13: 8, GW14: 6 | MCI | Forward | £15.7m | 22.17 | GW15, GW16, GW17, GW18, GW19 | GW16, GW18 | GW19 |
| Calvert-Lewin | GW10: 2, GW11: 9, GW12: 7, GW13: 2, GW14: 13 | LEE | Forward | £6.2m | 15.24 | GW15, GW16, GW18, GW19 | — | — |
| Kusi-Asare | GW9: 0, GW10: 0, GW11: 0, GW12: 0, GW13: 0 | FUL | Forward | £4.2m | 0.32 | Bench | — | — |
| Donnarumma | GW10: 1, GW11: 2, GW12: 1, GW13: 6, GW14: 3 | MCI | Goalkeeper | £5.4m | 14.60 | GW16, GW17, GW18, GW19 | — | — |
| Horníček | GW9: 3, GW10: 3, GW11: 1, GW12: 11, GW13: 2 | NEW | Goalkeeper | £5.0m | 13.51 | GW15 | — | — |
| Wirtz | GW10: 13, GW11: 14, GW12: 7, GW13: 10, GW14: 2 | LIV | Midfielder | £7.9m | 21.82 | GW15, GW16, GW17, GW18, GW19 | GW15, GW17 | — |
| Szoboszlai | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | LIV | Midfielder | £6.9m | 18.87 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Groß | GW10: 10, GW11: 4, GW12: 2, GW13: 3, GW14: 3 | BHA | Midfielder | £6.4m | 18.41 | GW15, GW16, GW17, GW18, GW19 | — | GW16 |
| Gibbs-White | GW10: 5, GW11: 2, GW12: 13, GW13: 8, GW14: 3 | NFO | Midfielder | £7.9m | 18.12 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Slater | GW10: 2, GW11: 3, GW12: 13, GW13: 2, GW14: 3 | HUL | Midfielder | £4.5m | 15.62 | GW15, GW17, GW18, GW19 | — | — |

Squad cost: £99.3m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW9: 6, GW10: 8, GW11: 1, GW12: 1, GW13: 2 | ARS | Defender | £8.2m | 22.04 | GW15, GW16, GW17, GW18, GW19 | GW18, GW19 | GW15, GW16, GW17 |
| Branthwaite | GW9: 9, GW10: 3, GW11: 2, GW12: 4, GW13: 3 | EVE | Defender | £5.5m | 14.90 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Bassey | GW9: 1, GW10: 2, GW11: 1, GW12: 3, GW13: 2 | FUL | Defender | £4.5m | 12.73 | GW15, GW16, GW17, GW19 | — | — |
| Egan | GW10: 2, GW11: 0, GW12: 0, GW13: 0, GW14: 8 | HUL | Defender | £3.9m | 9.90 | GW18 | — | — |
| Furlong | GW10: 0, GW11: 1, GW12: 0, GW13: 0, GW14: 0 | IPS | Defender | £3.9m | 0.27 | Bench | — | — |
| Isak | GW10: 8, GW11: 5, GW12: 2, GW13: 2, GW14: 2 | LIV | Forward | £9.5m | 17.15 | GW15, GW16, GW17, GW18, GW19 | — | — |
| N.Jackson | GW10: 11, GW11: 2, GW12: 2, GW13: 2, GW14: 1 | AVL | Forward | £7.2m | 13.37 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Havertz | GW9: 9, GW10: 2, GW11: 5, GW12: 8, GW13: 1 | ARS | Forward | £7.4m | 11.27 | GW15, GW16 | — | — |
| Horníček | GW9: 3, GW10: 3, GW11: 1, GW12: 11, GW13: 2 | NEW | Goalkeeper | £5.0m | 13.51 | GW15, GW16, GW18, GW19 | — | — |
| Leno | GW9: 2, GW10: 3, GW11: 2, GW12: 2, GW13: 1 | FUL | Goalkeeper | £4.5m | 11.39 | GW17 | — | — |
| Wirtz | GW10: 13, GW11: 14, GW12: 7, GW13: 10, GW14: 2 | LIV | Midfielder | £7.9m | 21.82 | GW15, GW16, GW17, GW18, GW19 | GW15, GW16, GW17 | GW18, GW19 |
| Gibbs-White | GW10: 5, GW11: 2, GW12: 13, GW13: 8, GW14: 3 | NFO | Midfielder | £7.9m | 18.12 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Rogers | GW10: 2, GW11: 5, GW12: 2, GW13: 2, GW14: 3 | CHE | Midfielder | £8.0m | 14.95 | GW16, GW17, GW18, GW19 | — | — |
| Mbeumo | GW10: 2, GW11: 1, GW12: 1, GW13: 4, GW14: 2 | MUN | Midfielder | £7.7m | 12.91 | GW15, GW17, GW18, GW19 | — | — |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | ARS | Midfielder | £7.4m | 11.60 | GW15, GW16, GW17, GW18, GW19 | — | — |

Squad cost: £98.5m.

## One-transfer recommendation

**Rice → Szoboszlai** (projected weighted XI+captain gain 7.27).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | Szoboszlai | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | £7.4m | £6.9m | £1.8m | 7.27 |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | Groß | GW10: 10, GW11: 4, GW12: 2, GW13: 3, GW14: 3 | £7.4m | £6.4m | £2.3m | 6.97 |
| Mbeumo | GW10: 2, GW11: 1, GW12: 1, GW13: 4, GW14: 2 | Szoboszlai | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | £7.7m | £6.9m | £2.1m | 5.73 |
| Mbeumo | GW10: 2, GW11: 1, GW12: 1, GW13: 4, GW14: 2 | Groß | GW10: 10, GW11: 4, GW12: 2, GW13: 3, GW14: 3 | £7.7m | £6.4m | £2.6m | 5.43 |
| Egan | GW10: 2, GW11: 0, GW12: 0, GW13: 0, GW14: 8 | Jacquet | GW10: 4, GW11: 6, GW12: 4, GW13: 4, GW14: 1 | £3.9m | £5.2m | £0.0m | 5.38 |
| Furlong | GW10: 0, GW11: 1, GW12: 0, GW13: 0, GW14: 0 | Jacquet | GW10: 4, GW11: 6, GW12: 4, GW13: 4, GW14: 1 | £3.9m | £5.2m | £0.0m | 5.38 |
| Egan | GW10: 2, GW11: 0, GW12: 0, GW13: 0, GW14: 8 | Silva | GW10: 3, GW11: 8, GW12: 4, GW13: 9, GW14: 1 | £3.9m | £5.2m | £0.0m | 4.50 |
| Furlong | GW10: 0, GW11: 1, GW12: 0, GW13: 0, GW14: 0 | Silva | GW10: 3, GW11: 8, GW12: 4, GW13: 9, GW14: 1 | £3.9m | £5.2m | £0.0m | 4.50 |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | Ødegaard | GW9: 3, GW10: 11, GW11: 5, GW12: 1, GW13: 2 | £7.4m | £6.6m | £2.1m | 4.11 |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | Slater | GW10: 2, GW11: 3, GW12: 13, GW13: 2, GW14: 3 | £7.4m | £4.5m | £4.2m | 4.02 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
