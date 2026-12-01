# FPL predictions: 2026-2027, GW13

Last generated: 2026-12-01 07:12 UTC

Data commit: `ea7cb4371daec8e0251b450ae10582362dda586e`

## Data freshness

All scheduled Premier League fixtures before GW13 are complete.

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

XI + captain is measured before autosubs; archived exclusions are omitted from forecast-skill metrics. These frozen forecasts may come from earlier model versions.

## Top 20 players over the last 5 Gameweeks

Ranked by recorded FPL points in GW8–GW12. Average is total divided by recorded Gameweeks, including zero-point weeks. Missing Gameweeks are not treated as zero. Injured and excluded players are included.

| Player | Club | Pos | GW points (oldest to newest) | Total | Average | GWs recorded |
| --- | --- | --- | --- | --- | --- | --- |
| McBurnie | HUL | Forward | GW8: 8, GW9: 12, GW10: 2, GW11: 13, GW12: 12 | 47 | 9.40 | 5 |
| Wirtz | LIV | Midfielder | GW8: 6, GW9: 2, GW10: 13, GW11: 14, GW12: 7 | 42 | 8.40 | 5 |
| Hill | BOU | Defender | GW8: 11, GW9: 6, GW10: 4, GW11: 14, GW12: 4 | 39 | 7.80 | 5 |
| Van Hecke | TOT | Defender | GW8: 7, GW9: 15, GW10: 4, GW11: 6, GW12: 7 | 39 | 7.80 | 5 |
| Evanilson | BOU | Forward | GW8: 6, GW9: 9, GW10: 9, GW11: 6, GW12: 7 | 37 | 7.40 | 5 |
| N.Jackson | AVL | Forward | GW8: 13, GW9: 9, GW10: 11, GW11: 2, GW12: 2 | 37 | 7.40 | 5 |
| Konsa | ARS | Defender | GW8: 14, GW9: 10, GW10: 8, GW11: 1, GW12: 1 | 34 | 6.80 | 5 |
| Tavernier | BOU | Midfielder | GW8: 10, GW9: 3, GW10: 3, GW11: 8, GW12: 10 | 34 | 6.80 | 5 |
| O.Dango | BRE | Midfielder | GW8: 10, GW9: 6, GW10: 1, GW11: 3, GW12: 14 | 34 | 6.80 | 5 |
| Gabriel | ARS | Defender | GW8: 17, GW9: 6, GW10: 8, GW11: 1, GW12: 1 | 33 | 6.60 | 5 |
| Ajer | BRE | Defender | GW8: 2, GW9: 8, GW10: 2, GW11: 6, GW12: 14 | 32 | 6.40 | 5 |
| Muharemović | LEE | Defender | GW8: 9, GW9: 3, GW10: 10, GW11: 2, GW12: 8 | 32 | 6.40 | 5 |
| Trafford | LEE | Goalkeeper | GW8: 10, GW9: 2, GW10: 10, GW11: 2, GW12: 7 | 31 | 6.20 | 5 |
| Silva | BOU | Defender | GW8: 8, GW9: 8, GW10: 3, GW11: 8, GW12: 4 | 31 | 6.20 | 5 |
| Roefs | SUN | Goalkeeper | GW8: 9, GW9: 1, GW10: 9, GW11: 11, GW12: 1 | 31 | 6.20 | 5 |
| Barry | EVE | Forward | GW8: 2, GW9: 9, GW10: 16, GW11: 2, GW12: 2 | 31 | 6.20 | 5 |
| Kinsky | TOT | Goalkeeper | GW8: 9, GW9: 6, GW10: 2, GW11: 7, GW12: 6 | 30 | 6.00 | 5 |
| Alysson | AVL | Midfielder | GW8: 1, GW9: 2, GW10: 16, GW11: 3, GW12: 7 | 29 | 5.80 | 5 |
| Robertson | TOT | Defender | GW8: 6, GW9: 8, GW10: 2, GW11: 1, GW12: 11 | 28 | 5.60 | 5 |
| Barnes | NEW | Midfielder | GW8: 8, GW9: 2, GW10: 2, GW11: 7, GW12: 9 | 28 | 5.60 | 5 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW13 player forecasts

| Player | Last 5 GW points | Club | Pos | GW13 | GW14 | GW15 | GW16 | GW17 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Isak | GW8: 9, GW9: 2, GW10: 8, GW11: 5, GW12: 2 | LIV | Forward | 6.15 | 4.62 | 5.42 | 5.67 | 5.73 | 22.06 | 2.32 | high | 5-GW avg pts 5.20; mins 86; xGI 0.69; current GWs 12; fixture Elo diff +176 |
| Wirtz | GW8: 6, GW9: 2, GW10: 13, GW11: 14, GW12: 7 | LIV | Midfielder | 5.36 | 4.81 | 5.32 | 5.38 | 5.55 | 21.04 | 2.73 | high | 5-GW avg pts 8.40; mins 82; xGI 0.62; current GWs 12; fixture Elo diff +176 |
| Haaland | GW8: 8, GW9: 2, GW10: 2, GW11: 2, GW12: 9 | MCI | Forward | 5.24 | 4.98 | 5.01 | 5.66 | 4.97 | 20.68 | 1.32 | high | 5-GW avg pts 4.60; mins 90; xGI 0.59; current GWs 12; fixture Elo diff +204 |
| Szoboszlai | GW8: 0, GW9: 1, GW10: 7, GW11: 9, GW12: 10 | LIV | Midfielder | 5.20 | 4.47 | 5.15 | 5.18 | 5.10 | 20.04 | 2.95 | high | 5-GW avg pts 5.40; mins 56; xGI 0.27; current GWs 12; fixture Elo diff +176 |
| Gibbs-White | GW8: 2, GW9: 2, GW10: 5, GW11: 2, GW12: 13 | NFO | Midfielder | 4.82 | 4.32 | 4.43 | 4.72 | 4.36 | 18.16 | 2.33 | high | 5-GW avg pts 4.80; mins 90; xGI 0.59; current GWs 12; fixture Elo diff +56 |
| Gabriel | GW8: 17, GW9: 6, GW10: 8, GW11: 1, GW12: 1 | ARS | Defender | 4.69 | 5.37 | 5.20 | 5.64 | 5.30 | 20.82 | 2.57 | high | 5-GW avg pts 6.60; mins 90; xGI 0.12; current GWs 12; fixture Elo diff +223 |
| Rogers | GW8: 1, GW9: 9, GW10: 2, GW11: 5, GW12: 2 | CHE | Midfielder | 4.68 | 4.32 | 3.09 | 4.74 | 5.32 | 17.55 | 2.14 | high | 5-GW avg pts 3.80; mins 90; xGI 0.32; current GWs 12; fixture Elo diff -22 |
| B.Fernandes | GW8: 0, GW9: 2, GW10: 10, GW11: 2, GW12: 4 | MUN | Midfielder | 4.65 | 5.37 | 4.80 | 3.24 | 4.85 | 18.50 | 1.60 | high | 5-GW avg pts 3.60; mins 72; xGI 0.59; current GWs 12; fixture Elo diff +78 |
| Virgil | GW8: 9, GW9: 1, GW10: 4, GW11: 6, GW12: 4 | LIV | Defender | 4.57 | 3.67 | 4.19 | 4.47 | 4.61 | 17.12 | 2.67 | high | 5-GW avg pts 4.80; mins 90; xGI 0.14; current GWs 12; fixture Elo diff +176 |
| Havertz | GW8: 1, GW9: 9, GW10: 2, GW11: 5, GW12: 8 | ARS | Forward | 4.52 | 4.80 | 4.99 | 5.43 | 4.73 | 19.47 | 2.63 | high | 5-GW avg pts 5.00; mins 69; xGI 0.33; current GWs 12; fixture Elo diff +223 |
| Murillo | GW8: 1, GW9: 3, GW10: 4, GW11: 0, GW12: 3 | NFO | Defender | 4.50 | 3.33 | 4.07 | 3.98 | 3.42 | 15.59 | 2.83 | high | 5-GW avg pts 2.20; mins 90; xGI 0.10; current GWs 12; fixture Elo diff +56 |
| Jacquet | GW8: 8, GW9: 2, GW10: 4, GW11: 6, GW12: 4 | LIV | Defender | 4.47 | 3.45 | 4.07 | 4.40 | 4.35 | 16.53 | 3.18 | high | 5-GW avg pts 4.80; mins 90; xGI 0.09; current GWs 12; fixture Elo diff +176 |
| Palmer | GW8: -1, GW9: 8, GW10: 2, GW11: 2, GW12: 2 | CHE | Midfielder | 4.47 | 4.26 | 3.23 | 4.40 | 4.81 | 16.85 | 1.74 | high | 5-GW avg pts 2.60; mins 88; xGI 0.30; current GWs 12; fixture Elo diff -22 |
| Enciso | GW8: 10, GW9: 8, GW10: 1, GW11: 2, GW12: 6 | IPS | Midfielder | 4.47 | 3.64 | 3.55 | 3.46 | 3.52 | 15.11 | 2.75 | high | 5-GW avg pts 5.40; mins 89; xGI 0.37; current GWs 12; fixture Elo diff -155 |
| Mac Allister | GW8: 3, GW9: 1, GW10: 9, GW11: 3, GW12: 2 | LIV | Midfielder | 4.43 | 3.73 | 4.32 | 4.41 | 4.05 | 16.76 | 3.10 | high | 5-GW avg pts 3.60; mins 86; xGI 0.23; current GWs 12; fixture Elo diff +176 |
| Neto | GW8: 3, GW9: 3, GW10: 1, GW11: 1, GW12: 9 | CHE | Midfielder | 4.42 | 4.02 | 3.44 | 4.36 | 4.56 | 16.59 | 2.51 | high | 5-GW avg pts 3.40; mins 70; xGI 0.24; current GWs 12; fixture Elo diff -22 |
| N.Jackson | GW8: 13, GW9: 9, GW10: 11, GW11: 2, GW12: 2 | AVL | Forward | 4.41 | 4.41 | 4.55 | 4.00 | 4.41 | 17.45 | 2.39 | high | 5-GW avg pts 7.40; mins 82; xGI 0.54; current GWs 12; fixture Elo diff +142 |
| McBurnie | GW8: 8, GW9: 12, GW10: 2, GW11: 13, GW12: 12 | HUL | Forward | 4.36 | 3.66 | 4.36 | 3.40 | 3.94 | 15.88 | 2.84 | high | 5-GW avg pts 9.40; mins 88; xGI 0.47; current GWs 12; fixture Elo diff -338 |
| Barcola | GW8: 6, GW9: 1, GW10: 5, GW11: 5, GW12: 2 | LIV | Midfielder | 4.21 | 3.39 | 3.96 | 4.12 | 4.16 | 15.81 | 1.95 | high | 5-GW avg pts 3.80; mins 76; xGI 0.52; current GWs 10; fixture Elo diff +176 |
| Anderson | GW8: 1, GW9: 4, GW10: 2, GW11: 10, GW12: 2 | MCI | Midfielder | 4.20 | 3.99 | 3.88 | 4.24 | 4.01 | 16.27 | 2.62 | high | 5-GW avg pts 3.80; mins 90; xGI 0.29; current GWs 12; fixture Elo diff +204 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.8m**. Total available funds: **£99.1m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.3m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW8: 17, GW9: 6, GW10: 8, GW11: 1, GW12: 1 | ARS | Defender | £8.1m | 20.82 | GW13, GW14, GW15, GW16, GW17 | GW14 | GW16 |
| Konsa | GW8: 14, GW9: 10, GW10: 8, GW11: 1, GW12: 1 | ARS | Defender | £4.9m | 17.61 | GW13, GW14, GW15, GW16, GW17 | — | — |
| De Cuyper | GW8: 1, GW9: 9, GW10: 6, GW11: 1, GW12: 2 | BHA | Defender | £5.6m | 17.53 | GW15, GW16, GW17 | — | — |
| Van Hecke | GW8: 7, GW9: 15, GW10: 4, GW11: 6, GW12: 7 | TOT | Defender | £5.3m | 14.90 | GW13, GW15 | — | — |
| Muharemović | GW8: 9, GW9: 3, GW10: 10, GW11: 2, GW12: 8 | LEE | Defender | £5.2m | 14.79 | GW14 | — | — |
| Isak | GW8: 9, GW9: 2, GW10: 8, GW11: 5, GW12: 2 | LIV | Forward | £9.5m | 22.06 | GW13, GW14, GW15, GW16, GW17 | GW13, GW15, GW16, GW17 | — |
| Havertz | GW8: 1, GW9: 9, GW10: 2, GW11: 5, GW12: 8 | ARS | Forward | £7.4m | 19.47 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Calvert-Lewin | GW8: 2, GW9: 2, GW10: 2, GW11: 9, GW12: 7 | LEE | Forward | £6.1m | 15.05 | GW14 | — | GW14 |
| Donnarumma | GW8: 1, GW9: 2, GW10: 1, GW11: 2, GW12: 1 | MCI | Goalkeeper | £5.4m | 14.72 | GW13, GW16, GW17 | — | — |
| Horníček | GW8: 8, GW9: 3, GW10: 3, GW11: 1, GW12: 11 | NEW | Goalkeeper | £5.0m | 14.20 | GW14, GW15 | — | — |
| Wirtz | GW8: 6, GW9: 2, GW10: 13, GW11: 14, GW12: 7 | LIV | Midfielder | £7.7m | 21.04 | GW13, GW14, GW15, GW16, GW17 | — | GW13, GW15, GW17 |
| Szoboszlai | GW8: 0, GW9: 1, GW10: 7, GW11: 9, GW12: 10 | LIV | Midfielder | £6.8m | 20.04 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Groß | GW8: 0, GW9: 2, GW10: 10, GW11: 4, GW12: 2 | BHA | Midfielder | £6.4m | 18.33 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Gibbs-White | GW8: 2, GW9: 2, GW10: 5, GW11: 2, GW12: 13 | NFO | Midfielder | £7.8m | 18.16 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Rogers | GW8: 1, GW9: 9, GW10: 2, GW11: 5, GW12: 2 | CHE | Midfielder | £8.2m | 17.55 | GW13, GW16, GW17 | — | — |

Squad cost: £99.4m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW8: 17, GW9: 6, GW10: 8, GW11: 1, GW12: 1 | ARS | Defender | £8.1m | 20.82 | GW13, GW14, GW15, GW16, GW17 | GW14 | GW16 |
| Branthwaite | GW8: 0, GW9: 9, GW10: 3, GW11: 2, GW12: 4 | EVE | Defender | £5.5m | 14.54 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Bassey | GW8: 8, GW9: 1, GW10: 2, GW11: 1, GW12: 3 | FUL | Defender | £4.5m | 13.51 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Egan | GW8: 4, GW9: 1, GW10: 2, GW11: 0, GW12: 0 | HUL | Defender | £4.0m | 9.80 | Bench | — | — |
| Furlong | GW8: 0, GW9: 0, GW10: 0, GW11: 1, GW12: 0 | IPS | Defender | £3.9m | 2.29 | Bench | — | — |
| Isak | GW8: 9, GW9: 2, GW10: 8, GW11: 5, GW12: 2 | LIV | Forward | £9.5m | 22.06 | GW13, GW14, GW15, GW16, GW17 | GW13, GW15, GW16, GW17 | — |
| Havertz | GW8: 1, GW9: 9, GW10: 2, GW11: 5, GW12: 8 | ARS | Forward | £7.4m | 19.47 | GW13, GW14, GW15, GW16, GW17 | — | — |
| N.Jackson | GW8: 13, GW9: 9, GW10: 11, GW11: 2, GW12: 2 | AVL | Forward | £7.3m | 17.45 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Horníček | GW8: 8, GW9: 3, GW10: 3, GW11: 1, GW12: 11 | NEW | Goalkeeper | £5.0m | 14.20 | GW14, GW15, GW16 | — | — |
| Leno | GW8: 8, GW9: 2, GW10: 3, GW11: 2, GW12: 2 | FUL | Goalkeeper | £4.5m | 12.84 | GW13, GW17 | — | — |
| Wirtz | GW8: 6, GW9: 2, GW10: 13, GW11: 14, GW12: 7 | LIV | Midfielder | £7.7m | 21.04 | GW13, GW14, GW15, GW16, GW17 | — | GW13, GW14, GW15, GW17 |
| Gibbs-White | GW8: 2, GW9: 2, GW10: 5, GW11: 2, GW12: 13 | NFO | Midfielder | £7.8m | 18.16 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Rogers | GW8: 1, GW9: 9, GW10: 2, GW11: 5, GW12: 2 | CHE | Midfielder | £8.2m | 17.55 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Mbeumo | GW8: 2, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | MUN | Midfielder | £7.7m | 12.74 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Rice | GW8: 3, GW9: 8, GW10: 3, GW11: 3, GW12: 0 | ARS | Midfielder | £7.5m | 5.93 | Bench | — | — |

Squad cost: £98.6m.

## One-transfer recommendation

**Rice → Szoboszlai** (projected weighted XI+captain gain 7.37).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Rice | GW8: 3, GW9: 8, GW10: 3, GW11: 3, GW12: 0 | Szoboszlai | GW8: 0, GW9: 1, GW10: 7, GW11: 9, GW12: 10 | £7.4m | £6.8m | £1.9m | 7.37 |
| Mbeumo | GW8: 2, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | Szoboszlai | GW8: 0, GW9: 1, GW10: 7, GW11: 9, GW12: 10 | £7.7m | £6.8m | £2.2m | 7.30 |
| Rice | GW8: 3, GW9: 8, GW10: 3, GW11: 3, GW12: 0 | Groß | GW8: 0, GW9: 2, GW10: 10, GW11: 4, GW12: 2 | £7.4m | £6.4m | £2.3m | 5.66 |
| Mbeumo | GW8: 2, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | Groß | GW8: 0, GW9: 2, GW10: 10, GW11: 4, GW12: 2 | £7.7m | £6.4m | £2.6m | 5.59 |
| Rice | GW8: 3, GW9: 8, GW10: 3, GW11: 3, GW12: 0 | Tavernier | GW8: 10, GW9: 3, GW10: 3, GW11: 8, GW12: 10 | £7.4m | £6.9m | £1.8m | 4.73 |
| Mbeumo | GW8: 2, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | Tavernier | GW8: 10, GW9: 3, GW10: 3, GW11: 8, GW12: 10 | £7.7m | £6.9m | £2.1m | 4.65 |
| Rice | GW8: 3, GW9: 8, GW10: 3, GW11: 3, GW12: 0 | Mac Allister | GW8: 3, GW9: 1, GW10: 9, GW11: 3, GW12: 2 | £7.4m | £5.4m | £3.3m | 4.10 |
| Mbeumo | GW8: 2, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | Mac Allister | GW8: 3, GW9: 1, GW10: 9, GW11: 3, GW12: 2 | £7.7m | £5.4m | £3.6m | 4.03 |
| Bassey | GW8: 8, GW9: 1, GW10: 2, GW11: 1, GW12: 3 | De Cuyper | GW8: 1, GW9: 9, GW10: 6, GW11: 1, GW12: 2 | £4.5m | £5.6m | £0.2m | 4.01 |
| Egan | GW8: 4, GW9: 1, GW10: 2, GW11: 0, GW12: 0 | Jacquet | GW8: 8, GW9: 2, GW10: 4, GW11: 6, GW12: 4 | £4.0m | £5.2m | £0.1m | 3.94 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
