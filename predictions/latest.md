# FPL predictions: 2026-2027, GW13

Last generated: 2026-11-29 17:06 UTC

Data commit: `6f7e72adafd23f8d1c3120aedb758b46d9467c9b`

## Data freshness

**⚠️ Some relevant Premier League fixtures are not complete.**

- GW12: 9/10 fixtures finished. Completed clubs contribute current-season form; ARS, MCI are deferred.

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

XI + captain is measured before autosubs; archived exclusions are omitted from forecast-skill metrics. These frozen forecasts may come from earlier model versions.

## Top 20 players over the last 5 Gameweeks

Ranked by recorded FPL points in GW8–GW12. Average is total divided by recorded Gameweeks, including zero-point weeks. Missing Gameweeks are not treated as zero. Injured and excluded players are included.

| Player | Club | Pos | GW points (oldest to newest) | Total | Average | GWs recorded |
| --- | --- | --- | --- | --- | --- | --- |
| McBurnie | HUL | Forward | GW8: 8, GW9: 12, GW10: 2, GW11: 13, GW12: 8 | 43 | 8.60 | 5 |
| Wirtz | LIV | Midfielder | GW8: 6, GW9: 2, GW10: 13, GW11: 14, GW12: 7 | 42 | 8.40 | 5 |
| N.Jackson | AVL | Forward | GW8: 13, GW9: 9, GW10: 11, GW11: 2, GW12: 2 | 37 | 7.40 | 5 |
| Evanilson | BOU | Forward | GW8: 6, GW9: 9, GW10: 9, GW11: 6, GW12: 6 | 36 | 7.20 | 5 |
| Hill | BOU | Defender | GW8: 11, GW9: 6, GW10: 4, GW11: 14, GW12: 1 | 36 | 7.20 | 5 |
| O.Dango | BRE | Midfielder | GW8: 10, GW9: 6, GW10: 1, GW11: 3, GW12: 14 | 34 | 6.80 | 5 |
| Konsa | ARS | Defender | GW8: 14, GW9: 10, GW10: 8, GW11: 1 | 33 | 8.25 | 4 |
| Tavernier | BOU | Midfielder | GW8: 10, GW9: 3, GW10: 3, GW11: 8, GW12: 9 | 33 | 6.60 | 5 |
| Van Hecke | TOT | Defender | GW8: 7, GW9: 15, GW10: 4, GW11: 6, GW12: 1 | 33 | 6.60 | 5 |
| Ajer | BRE | Defender | GW8: 2, GW9: 8, GW10: 2, GW11: 6, GW12: 14 | 32 | 6.40 | 5 |
| Gabriel | ARS | Defender | GW8: 17, GW9: 6, GW10: 8, GW11: 1 | 32 | 8.00 | 4 |
| Muharemović | LEE | Defender | GW8: 9, GW9: 3, GW10: 10, GW11: 2, GW12: 8 | 32 | 6.40 | 5 |
| Trafford | LEE | Goalkeeper | GW8: 10, GW9: 2, GW10: 10, GW11: 2, GW12: 7 | 31 | 6.20 | 5 |
| Roefs | SUN | Goalkeeper | GW8: 9, GW9: 1, GW10: 9, GW11: 11, GW12: 1 | 31 | 6.20 | 5 |
| Barry | EVE | Forward | GW8: 2, GW9: 9, GW10: 16, GW11: 2, GW12: 2 | 31 | 6.20 | 5 |
| Alysson | AVL | Midfielder | GW8: 1, GW9: 2, GW10: 16, GW11: 3, GW12: 7 | 29 | 5.80 | 5 |
| Barnes | NEW | Midfielder | GW8: 8, GW9: 2, GW10: 2, GW11: 7, GW12: 9 | 28 | 5.60 | 5 |
| Araujo | LIV | Defender | GW8: 10, GW9: 4, GW10: 7, GW11: 6, GW12: 1 | 28 | 5.60 | 5 |
| Silva | BOU | Defender | GW8: 8, GW9: 8, GW10: 3, GW11: 8, GW12: 1 | 28 | 5.60 | 5 |
| Justin | LEE | Defender | GW8: 6, GW9: 2, GW10: 9, GW11: 4, GW12: 6 | 27 | 5.40 | 5 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW13 player forecasts

| Player | Last 5 GW points | Club | Pos | GW13 | GW14 | GW15 | GW16 | GW17 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Wirtz | GW8: 6, GW9: 2, GW10: 13, GW11: 14, GW12: 7 | LIV | Midfielder | 6.24 | 4.92 | 5.79 | 5.87 | 5.82 | 22.89 | 3.01 | high | 5-GW avg pts 8.40; mins 82; xGI 0.60; current GWs 12; fixture Elo diff +176 |
| Isak | GW8: 9, GW9: 2, GW10: 8, GW11: 5, GW12: 2 | LIV | Forward | 5.96 | 4.61 | 5.39 | 5.60 | 5.55 | 21.66 | 2.30 | high | 5-GW avg pts 5.20; mins 86; xGI 0.68; current GWs 12; fixture Elo diff +176 |
| Haaland | GW7: 13, GW8: 8, GW9: 2, GW10: 2, GW11: 2 | MCI | Forward | 5.39 | 5.00 | 5.30 | 6.19 | 5.00 | 21.46 | 1.37 | high | 5-GW avg pts 5.40; mins 90; xGI 0.73; current GWs 11; fixture Elo diff +204 |
| N.Jackson | GW8: 13, GW9: 9, GW10: 11, GW11: 2, GW12: 2 | AVL | Forward | 5.04 | 5.04 | 5.17 | 4.17 | 5.03 | 19.66 | 2.69 | high | 5-GW avg pts 7.40; mins 82; xGI 0.54; current GWs 12; fixture Elo diff +142 |
| Doku | GW7: 6, GW8: 2, GW9: 2, GW10: 2, GW11: 2 | MCI | Midfielder | 4.75 | 4.30 | 4.58 | 5.30 | 4.30 | 18.59 | 2.48 | high | 5-GW avg pts 2.80; mins 87; xGI 0.40; current GWs 11; fixture Elo diff +204 |
| Gibbs-White | GW8: 2, GW9: 2, GW10: 5, GW11: 2, GW12: 13 | NFO | Midfielder | 4.72 | 4.10 | 4.37 | 4.63 | 3.70 | 17.37 | 2.23 | high | 5-GW avg pts 4.80; mins 90; xGI 0.59; current GWs 12; fixture Elo diff +56 |
| Mac Allister | GW8: 3, GW9: 1, GW10: 9, GW11: 3, GW12: 2 | LIV | Midfielder | 4.58 | 3.60 | 4.53 | 4.56 | 4.38 | 17.26 | 3.20 | high | 5-GW avg pts 3.60; mins 86; xGI 0.23; current GWs 12; fixture Elo diff +176 |
| Ødegaard | GW7: 3, GW8: 3, GW9: 3, GW10: 11, GW11: 5 | ARS | Midfielder | 4.56 | 5.11 | 4.61 | 4.46 | 4.95 | 18.94 | 2.83 | high | 5-GW avg pts 5.00; mins 89; xGI 0.39; current GWs 11; fixture Elo diff +223 |
| B.Fernandes | GW8: 0, GW9: 2, GW10: 10, GW11: 2, GW12: 4 | MUN | Midfielder | 4.54 | 5.91 | 4.72 | 3.13 | 5.07 | 18.88 | 1.63 | high | 5-GW avg pts 3.60; mins 72; xGI 0.59; current GWs 12; fixture Elo diff +78 |
| Virgil | GW8: 9, GW9: 1, GW10: 4, GW11: 6, GW12: 4 | LIV | Defender | 4.51 | 3.59 | 4.43 | 4.47 | 4.19 | 16.93 | 2.65 | high | 5-GW avg pts 4.80; mins 90; xGI 0.14; current GWs 12; fixture Elo diff +176 |
| Rogers | GW8: 1, GW9: 9, GW10: 2, GW11: 5, GW12: 2 | CHE | Midfielder | 4.50 | 3.85 | 2.82 | 3.99 | 4.36 | 15.64 | 1.88 | high | 5-GW avg pts 3.80; mins 90; xGI 0.32; current GWs 12; fixture Elo diff -22 |
| Palmer | GW8: -1, GW9: 8, GW10: 2, GW11: 2, GW12: 2 | CHE | Midfielder | 4.48 | 3.95 | 3.18 | 4.23 | 4.70 | 16.37 | 1.69 | high | 5-GW avg pts 2.60; mins 88; xGI 0.30; current GWs 12; fixture Elo diff -22 |
| Barcola | GW8: 6, GW9: 1, GW10: 5, GW11: 5, GW12: 2 | LIV | Midfielder | 4.44 | 3.42 | 4.29 | 4.30 | 3.88 | 16.28 | 2.01 | high | 5-GW avg pts 3.80; mins 76; xGI 0.52; current GWs 10; fixture Elo diff +176 |
| Gabriel | GW7: 8, GW8: 17, GW9: 6, GW10: 8, GW11: 1 | ARS | Defender | 4.31 | 4.94 | 5.05 | 4.95 | 4.88 | 19.19 | 2.37 | high | 5-GW avg pts 8.00; mins 90; xGI 0.20; current GWs 11; fixture Elo diff +223 |
| Anderson | GW7: 1, GW8: 1, GW9: 4, GW10: 2, GW11: 10 | MCI | Midfielder | 4.30 | 3.72 | 3.89 | 4.41 | 3.72 | 16.07 | 2.59 | high | 5-GW avg pts 3.60; mins 75; xGI 0.26; current GWs 11; fixture Elo diff +204 |
| Havertz | GW7: 2, GW8: 1, GW9: 9, GW10: 2, GW11: 5 | ARS | Forward | 4.19 | 4.61 | 4.37 | 4.35 | 4.57 | 17.63 | 2.38 | high | 5-GW avg pts 3.80; mins 64; xGI 0.28; current GWs 11; fixture Elo diff +223 |
| Enciso | GW8: 10, GW9: 8, GW10: 1, GW11: 2, GW12: 6 | IPS | Midfielder | 4.14 | 3.18 | 3.23 | 2.99 | 3.23 | 13.62 | 2.48 | high | 5-GW avg pts 5.40; mins 89; xGI 0.37; current GWs 12; fixture Elo diff -155 |
| Rice | GW7: 9, GW8: 3, GW9: 8, GW10: 3, GW11: 3 | ARS | Midfielder | 4.13 | 4.55 | 4.35 | 4.31 | 4.49 | 17.42 | 2.32 | high | 5-GW avg pts 5.20; mins 82; xGI 0.44; current GWs 11; fixture Elo diff +223 |
| Rúben | GW7: 1, GW8: 1, GW9: 2, GW10: 1, GW11: 2 | MCI | Defender | 4.13 | 3.46 | 3.73 | 4.24 | 3.46 | 15.27 | 2.78 | high | 5-GW avg pts 1.40; mins 90; xGI 0.16; current GWs 11; fixture Elo diff +204 |
| Jacquet | GW8: 8, GW9: 2, GW10: 4, GW11: 6, GW12: 2 | LIV | Defender | 4.12 | 3.36 | 4.06 | 4.09 | 3.76 | 15.51 | 3.04 | high | 5-GW avg pts 4.40; mins 90; xGI 0.09; current GWs 12; fixture Elo diff +176 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.9m**. Total available funds: **£99.2m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.5m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW7: 8, GW8: 17, GW9: 6, GW10: 8, GW11: 1 | ARS | Defender | £8.1m | 19.19 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Konsa | GW7: 9, GW8: 14, GW9: 10, GW10: 8, GW11: 1 | ARS | Defender | £4.9m | 17.09 | GW13, GW14, GW15, GW17 | — | — |
| Rúben | GW7: 1, GW8: 1, GW9: 2, GW10: 1, GW11: 2 | MCI | Defender | £5.5m | 15.27 | GW13, GW15, GW16, GW17 | — | — |
| Bogle | GW8: 5, GW9: 1, GW10: 7, GW11: 4, GW12: 5 | LEE | Defender | £4.9m | 11.19 | GW14, GW16 | — | — |
| Greaves | GW8: 0, GW9: 0, GW10: 0, GW11: 1, GW12: 0 | IPS | Defender | £3.8m | 2.07 | Bench | — | — |
| Isak | GW8: 9, GW9: 2, GW10: 8, GW11: 5, GW12: 2 | LIV | Forward | £9.4m | 21.66 | GW13, GW14, GW15, GW16, GW17 | — | GW13, GW15, GW16, GW17 |
| N.Jackson | GW8: 13, GW9: 9, GW10: 11, GW11: 2, GW12: 2 | AVL | Forward | £7.3m | 19.66 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Calvert-Lewin | GW8: 2, GW9: 2, GW10: 2, GW11: 9, GW12: 7 | LEE | Forward | £6.1m | 14.88 | GW14, GW16 | — | GW14 |
| Suzuki | GW8: 4, GW9: 1, GW10: 0, GW11: 6, GW12: 2 | AVL | Goalkeeper | £5.1m | 13.97 | GW13, GW15, GW17 | — | — |
| Trafford | GW8: 10, GW9: 2, GW10: 10, GW11: 2, GW12: 7 | LEE | Goalkeeper | £5.1m | 12.44 | GW14, GW16 | — | — |
| Wirtz | GW8: 6, GW9: 2, GW10: 13, GW11: 14, GW12: 7 | LIV | Midfielder | £7.6m | 22.89 | GW13, GW14, GW15, GW16, GW17 | GW13, GW15, GW16, GW17 | — |
| Ødegaard | GW7: 3, GW8: 3, GW9: 3, GW10: 11, GW11: 5 | ARS | Midfielder | £6.7m | 18.94 | GW13, GW14, GW15, GW16, GW17 | — | — |
| B.Fernandes | GW8: 0, GW9: 2, GW10: 10, GW11: 2, GW12: 4 | MUN | Midfielder | £11.6m | 18.88 | GW13, GW14, GW15, GW17 | GW14 | — |
| Doku | GW7: 6, GW8: 2, GW9: 2, GW10: 2, GW11: 2 | MCI | Midfielder | £7.5m | 18.59 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Mac Allister | GW8: 3, GW9: 1, GW10: 9, GW11: 3, GW12: 2 | LIV | Midfielder | £5.4m | 17.26 | GW13, GW15, GW16, GW17 | — | — |

Squad cost: £99.0m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW7: 8, GW8: 17, GW9: 6, GW10: 8, GW11: 1 | ARS | Defender | £8.1m | 19.19 | GW13, GW14, GW15, GW16, GW17 | — | GW14 |
| Branthwaite | GW8: 0, GW9: 9, GW10: 3, GW11: 2, GW12: 4 | EVE | Defender | £5.5m | 12.64 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Bassey | GW8: 8, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | FUL | Defender | £4.5m | 8.37 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Egan | GW8: 4, GW9: 1, GW10: 2, GW11: 0, GW12: 1 | HUL | Defender | £4.0m | 7.79 | Bench | — | — |
| Furlong | GW8: 0, GW9: 0, GW10: 0, GW11: 1, GW12: 0 | IPS | Defender | £3.9m | 2.79 | Bench | — | — |
| Isak | GW8: 9, GW9: 2, GW10: 8, GW11: 5, GW12: 2 | LIV | Forward | £9.4m | 21.66 | GW13, GW14, GW15, GW16, GW17 | — | GW13, GW15, GW16, GW17 |
| N.Jackson | GW8: 13, GW9: 9, GW10: 11, GW11: 2, GW12: 2 | AVL | Forward | £7.3m | 19.66 | GW13, GW14, GW15, GW16, GW17 | GW14 | — |
| Havertz | GW7: 2, GW8: 1, GW9: 9, GW10: 2, GW11: 5 | ARS | Forward | £7.4m | 17.63 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Horníček | GW8: 8, GW9: 3, GW10: 3, GW11: 1, GW12: 1 | NEW | Goalkeeper | £5.0m | 8.38 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Leno | GW8: 8, GW9: 2, GW10: 3, GW11: 2, GW12: 1 | FUL | Goalkeeper | £4.5m | 7.73 | Bench | — | — |
| Wirtz | GW8: 6, GW9: 2, GW10: 13, GW11: 14, GW12: 7 | LIV | Midfielder | £7.6m | 22.89 | GW13, GW14, GW15, GW16, GW17 | GW13, GW15, GW16, GW17 | — |
| Rice | GW7: 9, GW8: 3, GW9: 8, GW10: 3, GW11: 3 | ARS | Midfielder | £7.5m | 17.42 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Gibbs-White | GW8: 2, GW9: 2, GW10: 5, GW11: 2, GW12: 13 | NFO | Midfielder | £7.8m | 17.37 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Rogers | GW8: 1, GW9: 9, GW10: 2, GW11: 5, GW12: 2 | CHE | Midfielder | £8.3m | 15.64 | GW13, GW14, GW16, GW17 | — | — |
| Mbeumo | GW8: 2, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | MUN | Midfielder | £7.8m | 12.52 | GW15 | — | — |

Squad cost: £98.6m.

## One-transfer recommendation

**Egan → Jacquet** (projected weighted XI+captain gain 7.14).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Egan | GW8: 4, GW9: 1, GW10: 2, GW11: 0, GW12: 1 | Jacquet | GW8: 8, GW9: 2, GW10: 4, GW11: 6, GW12: 2 | £4.0m | £5.1m | £0.2m | 7.14 |
| Furlong | GW8: 0, GW9: 0, GW10: 0, GW11: 1, GW12: 0 | Jacquet | GW8: 8, GW9: 2, GW10: 4, GW11: 6, GW12: 2 | £3.9m | £5.1m | £0.1m | 7.14 |
| Bassey | GW8: 8, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | Jacquet | GW8: 8, GW9: 2, GW10: 4, GW11: 6, GW12: 2 | £4.5m | £5.1m | £0.7m | 7.14 |
| Bassey | GW8: 8, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | Rúben | GW7: 1, GW8: 1, GW9: 2, GW10: 1, GW11: 2 | £4.5m | £5.5m | £0.3m | 6.90 |
| Leno | GW8: 8, GW9: 2, GW10: 3, GW11: 2, GW12: 1 | A.Becker | GW8: 6, GW9: 2, GW10: 4, GW11: 7, GW12: 3 | £4.5m | £5.5m | £0.3m | 6.49 |
| Horníček | GW8: 8, GW9: 3, GW10: 3, GW11: 1, GW12: 1 | A.Becker | GW8: 6, GW9: 2, GW10: 4, GW11: 7, GW12: 3 | £5.0m | £5.5m | £0.8m | 6.49 |
| Egan | GW8: 4, GW9: 1, GW10: 2, GW11: 0, GW12: 1 | Khusanov | GW7: 1, GW8: 3, GW9: 4, GW10: 1, GW11: 2 | £4.0m | £5.3m | £0.0m | 6.18 |
| Bassey | GW8: 8, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | Khusanov | GW7: 1, GW8: 3, GW9: 4, GW10: 1, GW11: 2 | £4.5m | £5.3m | £0.5m | 6.18 |
| Leno | GW8: 8, GW9: 2, GW10: 3, GW11: 2, GW12: 1 | Donnarumma | GW7: 1, GW8: 1, GW9: 2, GW10: 1, GW11: 2 | £4.5m | £5.4m | £0.4m | 5.78 |
| Horníček | GW8: 8, GW9: 3, GW10: 3, GW11: 1, GW12: 1 | Donnarumma | GW7: 1, GW8: 1, GW9: 2, GW10: 1, GW11: 2 | £5.0m | £5.4m | £0.9m | 5.78 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
