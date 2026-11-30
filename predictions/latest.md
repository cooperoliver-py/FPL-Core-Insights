# FPL predictions: 2026-2027, GW13

Last generated: 2026-11-30 08:53 UTC

Data commit: `aa8d2dbdae4e396c54b1d5aca320c87e165d1477`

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
| Wirtz | GW8: 6, GW9: 2, GW10: 13, GW11: 14, GW12: 7 | LIV | Midfielder | 6.13 | 4.94 | 5.68 | 5.76 | 5.85 | 22.66 | 2.98 | high | 5-GW avg pts 8.40; mins 82; xGI 0.62; current GWs 12; fixture Elo diff +176 |
| Isak | GW8: 9, GW9: 2, GW10: 8, GW11: 5, GW12: 2 | LIV | Forward | 6.11 | 4.61 | 5.54 | 5.76 | 5.55 | 22.06 | 2.35 | high | 5-GW avg pts 5.20; mins 86; xGI 0.69; current GWs 12; fixture Elo diff +176 |
| Haaland | GW8: 8, GW9: 2, GW10: 2, GW11: 2, GW12: 9 | MCI | Forward | 5.47 | 4.85 | 5.25 | 5.93 | 4.85 | 21.10 | 1.34 | high | 5-GW avg pts 4.60; mins 90; xGI 0.59; current GWs 12; fixture Elo diff +204 |
| N.Jackson | GW8: 13, GW9: 9, GW10: 11, GW11: 2, GW12: 2 | AVL | Forward | 5.04 | 5.04 | 5.17 | 4.17 | 5.03 | 19.66 | 2.69 | high | 5-GW avg pts 7.40; mins 82; xGI 0.54; current GWs 12; fixture Elo diff +142 |
| Gabriel | GW8: 17, GW9: 6, GW10: 8, GW11: 1, GW12: 1 | ARS | Defender | 4.94 | 5.64 | 5.46 | 5.29 | 5.54 | 21.42 | 2.64 | high | 5-GW avg pts 6.60; mins 90; xGI 0.12; current GWs 12; fixture Elo diff +223 |
| Gibbs-White | GW8: 2, GW9: 2, GW10: 5, GW11: 2, GW12: 13 | NFO | Midfielder | 4.72 | 4.10 | 4.37 | 4.63 | 3.70 | 17.37 | 2.23 | high | 5-GW avg pts 4.80; mins 90; xGI 0.59; current GWs 12; fixture Elo diff +56 |
| Mac Allister | GW8: 3, GW9: 1, GW10: 9, GW11: 3, GW12: 2 | LIV | Midfielder | 4.57 | 3.61 | 4.52 | 4.56 | 4.43 | 17.28 | 3.20 | high | 5-GW avg pts 3.60; mins 86; xGI 0.23; current GWs 12; fixture Elo diff +176 |
| B.Fernandes | GW8: 0, GW9: 2, GW10: 10, GW11: 2, GW12: 4 | MUN | Midfielder | 4.54 | 5.91 | 4.72 | 3.13 | 5.07 | 18.88 | 1.63 | high | 5-GW avg pts 3.60; mins 72; xGI 0.59; current GWs 12; fixture Elo diff +78 |
| Virgil | GW8: 9, GW9: 1, GW10: 4, GW11: 6, GW12: 4 | LIV | Defender | 4.51 | 3.59 | 4.43 | 4.48 | 4.24 | 16.97 | 2.65 | high | 5-GW avg pts 4.80; mins 90; xGI 0.14; current GWs 12; fixture Elo diff +176 |
| Rogers | GW8: 1, GW9: 9, GW10: 2, GW11: 5, GW12: 2 | CHE | Midfielder | 4.50 | 3.85 | 2.82 | 3.99 | 4.36 | 15.64 | 1.88 | high | 5-GW avg pts 3.80; mins 90; xGI 0.32; current GWs 12; fixture Elo diff -22 |
| Palmer | GW8: -1, GW9: 8, GW10: 2, GW11: 2, GW12: 2 | CHE | Midfielder | 4.48 | 3.95 | 3.18 | 4.23 | 4.70 | 16.37 | 1.69 | high | 5-GW avg pts 2.60; mins 88; xGI 0.30; current GWs 12; fixture Elo diff -22 |
| Barcola | GW8: 6, GW9: 1, GW10: 5, GW11: 5, GW12: 2 | LIV | Midfielder | 4.37 | 3.43 | 4.22 | 4.23 | 3.94 | 16.16 | 1.99 | high | 5-GW avg pts 3.80; mins 76; xGI 0.52; current GWs 10; fixture Elo diff +176 |
| Anderson | GW8: 1, GW9: 4, GW10: 2, GW11: 10, GW12: 2 | MCI | Midfielder | 4.34 | 3.66 | 3.84 | 4.60 | 3.66 | 16.13 | 2.60 | high | 5-GW avg pts 3.80; mins 90; xGI 0.29; current GWs 12; fixture Elo diff +204 |
| Tavernier | GW8: 10, GW9: 3, GW10: 3, GW11: 8, GW12: 10 | BOU | Midfielder | 4.14 | 5.17 | 2.96 | 5.10 | 4.22 | 17.25 | 2.54 | high | 5-GW avg pts 6.80; mins 89; xGI 0.64; current GWs 12; fixture Elo diff +96 |
| Enciso | GW8: 10, GW9: 8, GW10: 1, GW11: 2, GW12: 6 | IPS | Midfielder | 4.14 | 3.18 | 3.23 | 2.99 | 3.23 | 13.62 | 2.48 | high | 5-GW avg pts 5.40; mins 89; xGI 0.37; current GWs 12; fixture Elo diff -155 |
| Jacquet | GW8: 8, GW9: 2, GW10: 4, GW11: 6, GW12: 4 | LIV | Defender | 4.13 | 3.39 | 4.06 | 4.09 | 3.79 | 15.56 | 3.05 | high | 5-GW avg pts 4.80; mins 90; xGI 0.09; current GWs 12; fixture Elo diff +176 |
| Evanilson | GW8: 6, GW9: 9, GW10: 9, GW11: 6, GW12: 7 | BOU | Forward | 4.12 | 5.12 | 2.84 | 5.04 | 4.15 | 17.02 | 2.54 | high | 5-GW avg pts 7.40; mins 84; xGI 0.66; current GWs 12; fixture Elo diff +96 |
| Groß | GW8: 0, GW9: 2, GW10: 10, GW11: 4, GW12: 2 | BHA | Midfielder | 4.09 | 4.83 | 4.88 | 6.21 | 4.78 | 19.56 | 3.06 | high | 5-GW avg pts 3.60; mins 90; xGI 0.60; current GWs 12; fixture Elo diff +52 |
| Rudoni | GW8: 2, GW9: 9, GW10: 2, GW11: 10, GW12: 2 | COV | Midfielder | 4.08 | 3.15 | 3.31 | 3.14 | 3.33 | 13.76 | 2.75 | high | 5-GW avg pts 5.00; mins 83; xGI 0.27; current GWs 12; fixture Elo diff -174 |
| Konsa | GW8: 14, GW9: 10, GW10: 8, GW11: 1, GW12: 1 | ARS | Defender | 4.07 | 5.09 | 4.22 | 4.14 | 5.03 | 17.94 | 3.66 | high | 5-GW avg pts 6.80; mins 90; xGI 0.09; current GWs 12; fixture Elo diff +223 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.8m**. Total available funds: **£99.1m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.0m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW8: 17, GW9: 6, GW10: 8, GW11: 1, GW12: 1 | ARS | Defender | £8.1m | 21.42 | GW13, GW14, GW15, GW16, GW17 | — | GW14 |
| Konsa | GW8: 14, GW9: 10, GW10: 8, GW11: 1, GW12: 1 | ARS | Defender | £4.9m | 17.94 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Hill | GW8: 11, GW9: 6, GW10: 4, GW11: 14, GW12: 4 | BOU | Defender | £5.7m | 16.48 | GW14, GW16, GW17 | — | — |
| Van Hecke | GW8: 7, GW9: 15, GW10: 4, GW11: 6, GW12: 7 | TOT | Defender | £5.3m | 14.19 | GW13, GW15 | — | — |
| Hume | GW8: 6, GW9: 1, GW10: 6, GW11: 5, GW12: 0 | SUN | Defender | £4.1m | 12.77 | GW15 | — | — |
| Isak | GW8: 9, GW9: 2, GW10: 8, GW11: 5, GW12: 2 | LIV | Forward | £9.4m | 22.06 | GW13, GW14, GW15, GW16, GW17 | — | GW13, GW15, GW16, GW17 |
| N.Jackson | GW8: 13, GW9: 9, GW10: 11, GW11: 2, GW12: 2 | AVL | Forward | £7.3m | 19.66 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Evanilson | GW8: 6, GW9: 9, GW10: 9, GW11: 6, GW12: 7 | BOU | Forward | £6.7m | 17.02 | GW13, GW14, GW16 | — | — |
| Raya | GW8: 7, GW9: 5, GW10: 6, GW11: 1, GW12: 2 | ARS | Goalkeeper | £6.2m | 16.22 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Bentley | GW8: 0, GW9: 0, GW10: 0, GW11: 0, GW12: 0 | COV | Goalkeeper | £3.9m | 0.68 | Bench | — | — |
| Wirtz | GW8: 6, GW9: 2, GW10: 13, GW11: 14, GW12: 7 | LIV | Midfielder | £7.6m | 22.66 | GW13, GW14, GW15, GW16, GW17 | GW13, GW15, GW17 | — |
| Groß | GW8: 0, GW9: 2, GW10: 10, GW11: 4, GW12: 2 | BHA | Midfielder | £6.4m | 19.56 | GW14, GW15, GW16, GW17 | GW16 | — |
| B.Fernandes | GW8: 0, GW9: 2, GW10: 10, GW11: 2, GW12: 4 | MUN | Midfielder | £11.6m | 18.88 | GW13, GW14, GW15, GW17 | GW14 | — |
| Mac Allister | GW8: 3, GW9: 1, GW10: 9, GW11: 3, GW12: 2 | LIV | Midfielder | £5.4m | 17.28 | GW13, GW15, GW16, GW17 | — | — |
| Tavernier | GW8: 10, GW9: 3, GW10: 3, GW11: 8, GW12: 10 | BOU | Midfielder | £6.8m | 17.25 | GW13, GW14, GW16, GW17 | — | — |

Squad cost: £99.4m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW8: 17, GW9: 6, GW10: 8, GW11: 1, GW12: 1 | ARS | Defender | £8.1m | 21.42 | GW13, GW14, GW15, GW16, GW17 | GW14 | — |
| Bassey | GW8: 8, GW9: 1, GW10: 2, GW11: 1, GW12: 3 | FUL | Defender | £4.5m | 13.24 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Branthwaite | GW8: 0, GW9: 9, GW10: 3, GW11: 2, GW12: 4 | EVE | Defender | £5.5m | 12.68 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Egan | GW8: 4, GW9: 1, GW10: 2, GW11: 0, GW12: 0 | HUL | Defender | £4.0m | 9.49 | Bench | — | — |
| Furlong | GW8: 0, GW9: 0, GW10: 0, GW11: 1, GW12: 0 | IPS | Defender | £3.9m | 2.79 | Bench | — | — |
| Isak | GW8: 9, GW9: 2, GW10: 8, GW11: 5, GW12: 2 | LIV | Forward | £9.4m | 22.06 | GW13, GW14, GW15, GW16, GW17 | GW16 | GW13, GW15, GW17 |
| N.Jackson | GW8: 13, GW9: 9, GW10: 11, GW11: 2, GW12: 2 | AVL | Forward | £7.3m | 19.66 | GW13, GW14, GW15, GW16, GW17 | — | GW14 |
| Havertz | GW8: 1, GW9: 9, GW10: 2, GW11: 5, GW12: 8 | ARS | Forward | £7.4m | 17.06 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Horníček | GW8: 8, GW9: 3, GW10: 3, GW11: 1, GW12: 11 | NEW | Goalkeeper | £5.0m | 13.23 | GW14, GW15 | — | — |
| Leno | GW8: 8, GW9: 2, GW10: 3, GW11: 2, GW12: 2 | FUL | Goalkeeper | £4.5m | 12.86 | GW13, GW16, GW17 | — | — |
| Wirtz | GW8: 6, GW9: 2, GW10: 13, GW11: 14, GW12: 7 | LIV | Midfielder | £7.6m | 22.66 | GW13, GW14, GW15, GW16, GW17 | GW13, GW15, GW17 | GW16 |
| Gibbs-White | GW8: 2, GW9: 2, GW10: 5, GW11: 2, GW12: 13 | NFO | Midfielder | £7.8m | 17.37 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Rogers | GW8: 1, GW9: 9, GW10: 2, GW11: 5, GW12: 2 | CHE | Midfielder | £8.3m | 15.64 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Mbeumo | GW8: 2, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | MUN | Midfielder | £7.7m | 12.52 | GW13, GW14, GW15, GW16, GW17 | — | — |
| Rice | GW8: 3, GW9: 8, GW10: 3, GW11: 3, GW12: 0 | ARS | Midfielder | £7.5m | 5.71 | Bench | — | — |

Squad cost: £98.5m.

## One-transfer recommendation

**Rice → Groß** (projected weighted XI+captain gain 7.67).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Rice | GW8: 3, GW9: 8, GW10: 3, GW11: 3, GW12: 0 | Groß | GW8: 0, GW9: 2, GW10: 10, GW11: 4, GW12: 2 | £7.4m | £6.4m | £2.3m | 7.67 |
| Mbeumo | GW8: 2, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | Groß | GW8: 0, GW9: 2, GW10: 10, GW11: 4, GW12: 2 | £7.7m | £6.4m | £2.6m | 7.36 |
| Rice | GW8: 3, GW9: 8, GW10: 3, GW11: 3, GW12: 0 | Mac Allister | GW8: 3, GW9: 1, GW10: 9, GW11: 3, GW12: 2 | £7.4m | £5.4m | £3.3m | 5.08 |
| Rice | GW8: 3, GW9: 8, GW10: 3, GW11: 3, GW12: 0 | Tavernier | GW8: 10, GW9: 3, GW10: 3, GW11: 8, GW12: 10 | £7.4m | £6.8m | £1.9m | 5.05 |
| Mbeumo | GW8: 2, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | Mac Allister | GW8: 3, GW9: 1, GW10: 9, GW11: 3, GW12: 2 | £7.7m | £5.4m | £3.6m | 4.76 |
| Mbeumo | GW8: 2, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | Tavernier | GW8: 10, GW9: 3, GW10: 3, GW11: 8, GW12: 10 | £7.7m | £6.8m | £2.2m | 4.74 |
| Branthwaite | GW8: 0, GW9: 9, GW10: 3, GW11: 2, GW12: 4 | Virgil | GW8: 9, GW9: 1, GW10: 4, GW11: 6, GW12: 4 | £5.5m | £6.4m | £0.4m | 4.29 |
| Rogers | GW8: 1, GW9: 9, GW10: 2, GW11: 5, GW12: 2 | Groß | GW8: 0, GW9: 2, GW10: 10, GW11: 4, GW12: 2 | £8.0m | £6.4m | £2.9m | 4.24 |
| Rice | GW8: 3, GW9: 8, GW10: 3, GW11: 3, GW12: 0 | Barcola | GW8: 6, GW9: 1, GW10: 5, GW11: 5, GW12: 2 | £7.4m | £8.1m | £0.6m | 3.95 |
| Egan | GW8: 4, GW9: 1, GW10: 2, GW11: 0, GW12: 0 | Silva | GW8: 8, GW9: 8, GW10: 3, GW11: 8, GW12: 4 | £4.0m | £5.1m | £0.2m | 3.94 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
