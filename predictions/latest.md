# FPL predictions: 2026-2027, GW15

Last generated: 2026-12-05 17:25 UTC

Data commit: `35908f9bb35f3c1323caa88ec577c805c3654295`

## Data freshness

**⚠️ Some relevant Premier League fixtures are not complete.**

- GW14: 1/10 fixtures finished. Completed clubs contribute current-season form; ARS, AVL, BHA, BOU, BRE, COV, CRY, EVE, FUL, HUL, IPS, LEE, MCI, MUN, NEW, NFO, SUN, TOT are deferred.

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
| McBurnie | HUL | Forward | GW10: 2, GW11: 13, GW12: 12, GW13: 6 | 33 | 8.25 | 4 |
| Barnes | NEW | Midfielder | GW10: 2, GW11: 7, GW12: 9, GW13: 15 | 33 | 8.25 | 4 |
| Muniz | FUL | Forward | GW10: 7, GW11: 8, GW12: 6, GW13: 9 | 30 | 7.50 | 4 |
| Szoboszlai | LIV | Midfielder | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | 30 | 6.00 | 5 |
| Hill | BOU | Defender | GW10: 4, GW11: 14, GW12: 4, GW13: 8 | 30 | 7.50 | 4 |
| Gibbs-White | NFO | Midfielder | GW10: 5, GW11: 2, GW12: 13, GW13: 8 | 28 | 7.00 | 4 |
| O.Dango | BRE | Midfielder | GW10: 1, GW11: 3, GW12: 14, GW13: 10 | 28 | 7.00 | 4 |
| Caicedo | CHE | Midfielder | GW10: 3, GW11: 1, GW12: 4, GW13: 3, GW14: 16 | 27 | 5.40 | 5 |
| Emegha | CHE | Forward | GW10: 1, GW11: 8, GW12: 12, GW13: 2, GW14: 4 | 27 | 5.40 | 5 |
| Alysson | AVL | Midfielder | GW10: 16, GW11: 3, GW12: 7, GW13: 1 | 27 | 6.75 | 4 |
| Okafor | LEE | Midfielder | GW10: 5, GW11: 15, GW12: 3, GW13: 2 | 25 | 6.25 | 4 |
| Barry | EVE | Forward | GW10: 16, GW11: 2, GW12: 2, GW13: 5 | 25 | 6.25 | 4 |
| Ajer | BRE | Defender | GW10: 2, GW11: 6, GW12: 14, GW13: 2 | 24 | 6.00 | 4 |
| Evanilson | BOU | Forward | GW10: 9, GW11: 6, GW12: 7, GW13: 2 | 24 | 6.00 | 4 |
| Rudoni | COV | Midfielder | GW10: 2, GW11: 10, GW12: 2, GW13: 10 | 24 | 6.00 | 4 |
| Silva | BOU | Defender | GW10: 3, GW11: 8, GW12: 4, GW13: 9 | 24 | 6.00 | 4 |
| Longstaff | LEE | Midfielder | GW10: 2, GW11: 1, GW12: 19, GW13: 1 | 23 | 5.75 | 4 |
| Eze | ARS | Midfielder | GW10: 1, GW11: 10, GW12: 4, GW13: 8 | 23 | 5.75 | 4 |
| Neto | CHE | Midfielder | GW10: 1, GW11: 1, GW12: 9, GW13: 4, GW14: 8 | 23 | 4.60 | 5 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW15 player forecasts

| Player | Last 5 GW points | Club | Pos | GW15 | GW16 | GW17 | GW18 | GW19 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Wirtz | GW10: 13, GW11: 14, GW12: 7, GW13: 10, GW14: 2 | LIV | Midfielder | 5.41 | 5.40 | 5.82 | 5.05 | 5.81 | 21.94 | 2.78 | high | 5-GW avg pts 9.20; mins 88; xGI 0.60; current GWs 14; fixture Elo diff +173 |
| Gabriel | GW9: 6, GW10: 8, GW11: 1, GW12: 1, GW13: 2 | ARS | Defender | 5.19 | 5.26 | 5.59 | 5.50 | 6.44 | 22.11 | 2.70 | high | 5-GW avg pts 3.60; mins 90; xGI 0.12; current GWs 13; fixture Elo diff +255 |
| Haaland | GW9: 2, GW10: 2, GW11: 2, GW12: 9, GW13: 8 | MCI | Forward | 5.10 | 6.57 | 4.75 | 5.62 | 5.83 | 22.24 | 1.42 | high | 5-GW avg pts 4.60; mins 90; xGI 0.63; current GWs 13; fixture Elo diff +214 |
| Gibbs-White | GW9: 2, GW10: 5, GW11: 2, GW12: 13, GW13: 8 | NFO | Midfielder | 5.01 | 5.10 | 4.89 | 5.08 | 5.10 | 20.12 | 2.55 | high | 5-GW avg pts 6.00; mins 90; xGI 0.55; current GWs 13; fixture Elo diff +1 |
| Barnes | GW9: 2, GW10: 2, GW11: 7, GW12: 9, GW13: 15 | NEW | Midfielder | 4.77 | 3.56 | 3.14 | 4.05 | 3.50 | 15.43 | 2.45 | high | 5-GW avg pts 7.00; mins 90; xGI 0.68; current GWs 13; fixture Elo diff +17 |
| Groß | GW9: 2, GW10: 10, GW11: 4, GW12: 2, GW13: 3 | BHA | Midfielder | 4.74 | 5.81 | 4.58 | 4.58 | 3.92 | 19.19 | 3.00 | high | 5-GW avg pts 4.20; mins 90; xGI 0.62; current GWs 13; fixture Elo diff +52 |
| Szoboszlai | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | LIV | Midfielder | 4.65 | 4.70 | 4.75 | 4.31 | 4.73 | 18.53 | 2.73 | high | 5-GW avg pts 6.00; mins 86; xGI 0.42; current GWs 14; fixture Elo diff +173 |
| Isak | GW10: 8, GW11: 5, GW12: 2, GW13: 2, GW14: 2 | LIV | Forward | 4.39 | 4.42 | 4.29 | 3.71 | 4.47 | 17.08 | 1.80 | high | 5-GW avg pts 3.80; mins 83; xGI 0.70; current GWs 14; fixture Elo diff +173 |
| Virgil | GW10: 4, GW11: 6, GW12: 4, GW13: 2, GW14: 1 | LIV | Defender | 4.30 | 4.39 | 4.64 | 3.66 | 4.77 | 17.39 | 2.68 | high | 5-GW avg pts 3.40; mins 90; xGI 0.14; current GWs 14; fixture Elo diff +173 |
| Burn | GW9: 1, GW10: 4, GW11: 2, GW12: 6, GW13: 4 | NEW | Defender | 4.24 | 3.26 | 2.84 | 3.69 | 3.39 | 14.06 | 2.93 | high | 5-GW avg pts 3.40; mins 90; xGI 0.09; current GWs 13; fixture Elo diff +17 |
| Jacquet | GW10: 4, GW11: 6, GW12: 4, GW13: 4, GW14: 1 | LIV | Defender | 4.23 | 4.41 | 4.26 | 3.63 | 4.36 | 16.76 | 3.22 | high | 5-GW avg pts 3.80; mins 90; xGI 0.14; current GWs 14; fixture Elo diff +173 |
| McBurnie | GW9: 12, GW10: 2, GW11: 13, GW12: 12, GW13: 6 | HUL | Forward | 4.15 | 2.98 | 3.82 | 4.19 | 4.39 | 15.45 | 2.76 | high | 5-GW avg pts 9.00; mins 89; xGI 0.48; current GWs 13; fixture Elo diff -306 |
| Thiaw | GW9: 0, GW10: 2, GW11: 7, GW12: 8, GW13: 5 | NEW | Defender | 4.13 | 3.20 | 2.78 | 3.78 | 3.15 | 13.77 | 2.81 | high | 5-GW avg pts 4.40; mins 71; xGI 0.24; current GWs 13; fixture Elo diff +17 |
| Tonali | GW9: 3, GW10: 1, GW11: 0, GW12: 3, GW13: 4 | TOT | Midfielder | 4.13 | 2.87 | 3.32 | 3.35 | 2.80 | 13.39 | 2.53 | high | 5-GW avg pts 2.20; mins 72; xGI 0.22; current GWs 13; fixture Elo diff -48 |
| Horníček | GW9: 3, GW10: 3, GW11: 1, GW12: 11, GW13: 2 | NEW | Goalkeeper | 4.07 | 3.15 | 2.74 | 3.56 | 3.10 | 13.45 | 2.69 | high | 5-GW avg pts 4.00; mins 90; xGI 0.01; current GWs 13; fixture Elo diff +17 |
| Manzambi | GW9: 7, GW10: 2, GW11: 1, GW12: 9, GW13: 2 | AVL | Midfielder | 4.06 | 3.33 | 4.23 | 3.77 | 3.35 | 15.09 | 2.40 | high | 5-GW avg pts 4.20; mins 75; xGI 0.33; current GWs 13; fixture Elo diff +106 |
| Khusanov | GW9: 4, GW10: 1, GW11: 2, GW12: 3, GW13: 8 | MCI | Defender | 3.99 | 4.95 | 3.54 | 4.12 | 4.50 | 16.86 | 3.18 | high | 5-GW avg pts 3.60; mins 90; xGI 0.07; current GWs 13; fixture Elo diff +214 |
| Hall | GW9: 2, GW10: 4, GW11: 1, GW12: 10, GW13: 3 | NEW | Defender | 3.98 | 3.23 | 2.71 | 3.57 | 3.35 | 13.57 | 2.66 | high | 5-GW avg pts 4.00; mins 90; xGI 0.12; current GWs 13; fixture Elo diff +17 |
| Gomez | GW9: 3, GW10: 9, GW11: 3, GW12: 2, GW13: 3 | BHA | Midfielder | 3.96 | 4.19 | 3.76 | 3.76 | 3.60 | 15.53 | 3.05 | high | 5-GW avg pts 4.00; mins 79; xGI 0.38; current GWs 13; fixture Elo diff +52 |
| Kinsky | GW9: 6, GW10: 2, GW11: 7, GW12: 6, GW13: 3 | TOT | Goalkeeper | 3.88 | 2.64 | 3.22 | 3.25 | 2.64 | 12.67 | 2.82 | high | 5-GW avg pts 4.80; mins 90; xGI 0.00; current GWs 13; fixture Elo diff -48 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.9m**. Total available funds: **£99.2m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.3m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW9: 6, GW10: 8, GW11: 1, GW12: 1, GW13: 2 | ARS | Defender | £8.2m | 22.11 | GW15, GW16, GW17, GW18, GW19 | GW19 | GW15, GW17, GW18 |
| Khusanov | GW9: 4, GW10: 1, GW11: 2, GW12: 3, GW13: 8 | MCI | Defender | £5.3m | 16.86 | GW15, GW16, GW19 | — | — |
| Jacquet | GW10: 4, GW11: 6, GW12: 4, GW13: 4, GW14: 1 | LIV | Defender | £5.2m | 16.76 | GW15, GW16, GW17, GW19 | — | — |
| Silva | GW9: 8, GW10: 3, GW11: 8, GW12: 4, GW13: 9 | BOU | Defender | £5.2m | 16.63 | GW16, GW17, GW18 | — | — |
| Muharemović | GW9: 3, GW10: 10, GW11: 2, GW12: 8, GW13: 1 | LEE | Defender | £5.3m | 16.17 | GW16, GW18, GW19 | — | — |
| Haaland | GW9: 2, GW10: 2, GW11: 2, GW12: 9, GW13: 8 | MCI | Forward | £15.7m | 22.24 | GW15, GW16, GW17, GW18, GW19 | GW16, GW18 | GW19 |
| McBurnie | GW9: 12, GW10: 2, GW11: 13, GW12: 12, GW13: 6 | HUL | Forward | £5.6m | 15.45 | GW15, GW17, GW18, GW19 | — | — |
| Kusi-Asare | GW9: 0, GW10: 0, GW11: 0, GW12: 0, GW13: 0 | FUL | Forward | £4.2m | 0.32 | Bench | — | — |
| Donnarumma | GW9: 2, GW10: 1, GW11: 2, GW12: 1, GW13: 6 | MCI | Goalkeeper | £5.4m | 14.66 | GW16, GW17, GW18, GW19 | — | — |
| Kinsky | GW9: 6, GW10: 2, GW11: 7, GW12: 6, GW13: 3 | TOT | Goalkeeper | £4.5m | 12.67 | GW15 | — | — |
| Wirtz | GW10: 13, GW11: 14, GW12: 7, GW13: 10, GW14: 2 | LIV | Midfielder | £7.9m | 21.94 | GW15, GW16, GW17, GW18, GW19 | GW15, GW17 | — |
| Gibbs-White | GW9: 2, GW10: 5, GW11: 2, GW12: 13, GW13: 8 | NFO | Midfielder | £7.9m | 20.12 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Groß | GW9: 2, GW10: 10, GW11: 4, GW12: 2, GW13: 3 | BHA | Midfielder | £6.4m | 19.19 | GW15, GW16, GW17, GW18, GW19 | — | GW16 |
| Szoboszlai | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | LIV | Midfielder | £6.8m | 18.53 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Lewis-Potter | GW9: 3, GW10: 1, GW11: 16, GW12: 3, GW13: 2 | BRE | Midfielder | £5.5m | 15.77 | GW15, GW17, GW18 | — | — |

Squad cost: £99.1m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW9: 6, GW10: 8, GW11: 1, GW12: 1, GW13: 2 | ARS | Defender | £8.2m | 22.11 | GW15, GW16, GW17, GW18, GW19 | GW18, GW19 | GW15, GW16, GW17 |
| Branthwaite | GW9: 9, GW10: 3, GW11: 2, GW12: 4, GW13: 3 | EVE | Defender | £5.5m | 14.85 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Bassey | GW9: 1, GW10: 2, GW11: 1, GW12: 3, GW13: 2 | FUL | Defender | £4.5m | 12.75 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Egan | GW9: 1, GW10: 2, GW11: 0, GW12: 0, GW13: 0 | HUL | Defender | £3.9m | 5.95 | Bench | — | — |
| Furlong | GW9: 0, GW10: 0, GW11: 1, GW12: 0, GW13: 0 | IPS | Defender | £3.9m | 0.53 | Bench | — | — |
| Isak | GW10: 8, GW11: 5, GW12: 2, GW13: 2, GW14: 2 | LIV | Forward | £9.5m | 17.08 | GW15, GW16, GW17, GW18, GW19 | — | — |
| N.Jackson | GW9: 9, GW10: 11, GW11: 2, GW12: 2, GW13: 2 | AVL | Forward | £7.2m | 13.87 | GW15, GW16, GW17, GW18, GW19 | — | — |
| Havertz | GW9: 9, GW10: 2, GW11: 5, GW12: 8, GW13: 1 | ARS | Forward | £7.4m | 11.51 | GW15, GW16, GW19 | — | — |
| Horníček | GW9: 3, GW10: 3, GW11: 1, GW12: 11, GW13: 2 | NEW | Goalkeeper | £5.0m | 13.45 | GW15, GW16, GW18, GW19 | — | — |
| Leno | GW9: 2, GW10: 3, GW11: 2, GW12: 2, GW13: 1 | FUL | Goalkeeper | £4.5m | 11.47 | GW17 | — | — |
| Wirtz | GW10: 13, GW11: 14, GW12: 7, GW13: 10, GW14: 2 | LIV | Midfielder | £7.9m | 21.94 | GW15, GW16, GW17, GW18, GW19 | GW15, GW16, GW17 | GW19 |
| Gibbs-White | GW9: 2, GW10: 5, GW11: 2, GW12: 13, GW13: 8 | NFO | Midfielder | £7.9m | 20.12 | GW15, GW16, GW17, GW18, GW19 | — | GW18 |
| Rogers | GW10: 2, GW11: 5, GW12: 2, GW13: 2, GW14: 3 | CHE | Midfielder | £8.1m | 14.66 | GW16, GW17, GW18, GW19 | — | — |
| Mbeumo | GW9: 1, GW10: 2, GW11: 1, GW12: 1, GW13: 4 | MUN | Midfielder | £7.7m | 12.24 | GW15, GW17, GW18 | — | — |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | ARS | Midfielder | £7.4m | 11.80 | GW15, GW16, GW17, GW18, GW19 | — | — |

Squad cost: £98.6m.

## One-transfer recommendation

**Rice → Groß** (projected weighted XI+captain gain 7.76).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | Groß | GW9: 2, GW10: 10, GW11: 4, GW12: 2, GW13: 3 | £7.4m | £6.4m | £2.3m | 7.76 |
| Mbeumo | GW9: 1, GW10: 2, GW11: 1, GW12: 1, GW13: 4 | Groß | GW9: 2, GW10: 10, GW11: 4, GW12: 2, GW13: 3 | £7.7m | £6.4m | £2.6m | 6.92 |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | Szoboszlai | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | £7.4m | £6.8m | £1.9m | 6.73 |
| Mbeumo | GW9: 1, GW10: 2, GW11: 1, GW12: 1, GW13: 4 | Szoboszlai | GW10: 7, GW11: 9, GW12: 10, GW13: 2, GW14: 2 | £7.7m | £6.8m | £2.2m | 5.89 |
| Egan | GW9: 1, GW10: 2, GW11: 0, GW12: 0, GW13: 0 | Silva | GW9: 8, GW10: 3, GW11: 8, GW12: 4, GW13: 9 | £3.9m | £5.2m | £0.0m | 5.57 |
| Furlong | GW9: 0, GW10: 0, GW11: 1, GW12: 0, GW13: 0 | Silva | GW9: 8, GW10: 3, GW11: 8, GW12: 4, GW13: 9 | £3.9m | £5.2m | £0.0m | 5.57 |
| Egan | GW9: 1, GW10: 2, GW11: 0, GW12: 0, GW13: 0 | Jacquet | GW10: 4, GW11: 6, GW12: 4, GW13: 4, GW14: 1 | £3.9m | £5.2m | £0.0m | 5.21 |
| Furlong | GW9: 0, GW10: 0, GW11: 1, GW12: 0, GW13: 0 | Jacquet | GW10: 4, GW11: 6, GW12: 4, GW13: 4, GW14: 1 | £3.9m | £5.2m | £0.0m | 5.21 |
| Rogers | GW10: 2, GW11: 5, GW12: 2, GW13: 2, GW14: 3 | Groß | GW9: 2, GW10: 10, GW11: 4, GW12: 2, GW13: 3 | £7.9m | £6.4m | £2.8m | 4.62 |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | Ødegaard | GW9: 3, GW10: 11, GW11: 5, GW12: 1, GW13: 2 | £7.4m | £6.6m | £2.1m | 4.28 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
