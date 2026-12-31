# FPL predictions: 2026-2027, GW19

Last generated: 2026-12-31 07:06 UTC

Data commit: `72e8cd01998012ad14293152afdec76eed6a430e`

## Data freshness

All scheduled Premier League fixtures before GW19 are complete.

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
| 17 | 1.096 | 2.008 | 0.767 | 4.65 | 1.85 | 60 | 60 |

XI + captain is measured before autosubs; archived exclusions are omitted from forecast-skill metrics. These frozen forecasts may come from earlier model versions.

## Top 20 players over the last 5 Gameweeks

Ranked by recorded FPL points in GW14–GW18. Average is total divided by recorded Gameweeks, including zero-point weeks. Missing Gameweeks are not treated as zero. Injured and excluded players are included.

| Player | Club | Pos | GW points (oldest to newest) | Total | Average | GWs recorded |
| --- | --- | --- | --- | --- | --- | --- |
| B.Fernandes | MUN | Midfielder | GW14: 16, GW15: 3, GW16: 15, GW17: 6, GW18: 10 | 50 | 10.00 | 5 |
| Barnes | NEW | Midfielder | GW14: 2, GW15: 3, GW16: 18, GW17: 2, GW18: 15 | 40 | 8.00 | 5 |
| Haaland | MCI | Forward | GW14: 6, GW15: 6, GW16: 13, GW17: 12, GW18: 2 | 39 | 7.80 | 5 |
| Caicedo | CHE | Midfielder | GW14: 16, GW15: 1, GW16: 4, GW17: 3, GW18: 15 | 39 | 7.80 | 5 |
| Rogers | CHE | Midfielder | GW14: 3, GW15: 10, GW16: 2, GW17: 5, GW18: 17 | 37 | 7.40 | 5 |
| Elvedi | LEE | Defender | GW14: 8, GW15: 6, GW16: 5, GW17: 3, GW18: 14 | 36 | 7.20 | 5 |
| Gomez | BHA | Midfielder | GW14: 3, GW15: 11, GW16: 16, GW17: 2, GW18: 3 | 35 | 7.00 | 5 |
| Manzambi | AVL | Midfielder | GW14: 1, GW15: 11, GW16: 11, GW17: 8, GW18: 4 | 35 | 7.00 | 5 |
| Alysson | AVL | Midfielder | GW14: 6, GW15: 13, GW16: 15, GW17: 0, GW18: 1 | 35 | 7.00 | 5 |
| Calvert-Lewin | LEE | Forward | GW14: 13, GW15: 2, GW16: 11, GW17: 2, GW18: 6 | 34 | 6.80 | 5 |
| De Cuyper | BHA | Defender | GW14: 6, GW15: 2, GW16: 14, GW17: 10, GW18: 2 | 34 | 6.80 | 5 |
| N.Jackson | AVL | Forward | GW14: 1, GW15: 20, GW16: 2, GW17: 9, GW18: 2 | 34 | 6.80 | 5 |
| Rashford | MUN | Midfielder | GW14: 0, GW15: 4, GW16: 4, GW17: 11, GW18: 14 | 33 | 6.60 | 5 |
| Thiago | BRE | Forward | GW14: 9, GW15: 2, GW16: 5, GW17: 2, GW18: 15 | 33 | 6.60 | 5 |
| Osorio | CRY | Midfielder | GW14: 5, GW15: 11, GW16: 13, GW17: 1, GW18: 3 | 33 | 6.60 | 5 |
| Hume | SUN | Defender | GW14: 14, GW15: 4, GW16: 8, GW17: 5, GW18: 1 | 32 | 6.40 | 5 |
| Vuskovic | BHA | Defender | GW14: 9, GW15: 4, GW16: 6, GW17: 8, GW18: 4 | 31 | 6.20 | 5 |
| Havertz | ARS | Forward | GW14: 2, GW15: 6, GW16: 8, GW17: 9, GW18: 5 | 30 | 6.00 | 5 |
| Kostoulas | BHA | Forward | GW14: 1, GW15: 8, GW16: 2, GW17: 11, GW18: 8 | 30 | 6.00 | 5 |
| Groß | BHA | Midfielder | GW14: 3, GW15: 10, GW16: 8, GW17: 3, GW18: 5 | 29 | 5.80 | 5 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW19 player forecasts

| Player | Last 5 GW points | Club | Pos | GW19 | GW20 | GW21 | GW22 | GW23 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW14: 10, GW15: 2, GW16: 3, GW17: 2, GW18: 2 | ARS | Defender | 5.82 | 5.13 | 5.18 | 5.13 | 3.99 | 20.57 | 2.45 | high | 5-GW avg pts 3.80; mins 90; xGI 0.07; current GWs 18; fixture Elo diff +300 |
| Haaland | GW14: 6, GW15: 6, GW16: 13, GW17: 12, GW18: 2 | MCI | Forward | 5.77 | 5.35 | 5.90 | 4.85 | 4.66 | 21.50 | 1.35 | high | 5-GW avg pts 7.80; mins 90; xGI 0.98; current GWs 18; fixture Elo diff +110 |
| Szoboszlai | GW14: 2, GW15: 3, GW16: 2, GW17: 10, GW18: 11 | LIV | Midfielder | 5.62 | 5.03 | 5.03 | 4.69 | 5.03 | 20.47 | 2.97 | high | 5-GW avg pts 5.60; mins 87; xGI 0.53; current GWs 18; fixture Elo diff +127 |
| Isak | GW14: 2, GW15: 2, GW16: 2, GW17: 2, GW18: 2 | LIV | Forward | 5.18 | 4.56 | 4.18 | 3.87 | 4.18 | 17.83 | 1.96 | high | 5-GW avg pts 2.00; mins 78; xGI 0.61; current GWs 18; fixture Elo diff +127 |
| Wirtz | GW14: 2, GW15: 3, GW16: 6, GW17: 1, GW18: 16 | LIV | Midfielder | 5.12 | 4.09 | 4.32 | 4.00 | 4.32 | 17.64 | 2.21 | high | 5-GW avg pts 5.60; mins 74; xGI 0.69; current GWs 18; fixture Elo diff +127 |
| Gibbs-White | GW14: 3, GW15: 2, GW16: 2, GW17: 2, GW18: 9 | NFO | Midfielder | 5.11 | 6.30 | 3.84 | 4.80 | 4.93 | 20.18 | 2.55 | high | 5-GW avg pts 3.60; mins 90; xGI 0.64; current GWs 18; fixture Elo diff +18 |
| Hume | GW14: 14, GW15: 4, GW16: 8, GW17: 5, GW18: 1 | SUN | Defender | 5.03 | 3.30 | 3.55 | 4.95 | 3.84 | 16.61 | 3.96 | high | 5-GW avg pts 6.40; mins 90; xGI 0.55; current GWs 18; fixture Elo diff -7 |
| Ødegaard | GW14: 2, GW15: 15, GW16: 2, GW17: 6, GW18: 4 | ARS | Midfielder | 4.89 | 4.25 | 4.53 | 4.25 | 3.69 | 17.52 | 2.54 | high | 5-GW avg pts 5.80; mins 83; xGI 0.46; current GWs 18; fixture Elo diff +300 |
| Thiago | GW14: 9, GW15: 2, GW16: 5, GW17: 2, GW18: 15 | BRE | Forward | 4.77 | 2.96 | 4.55 | 4.22 | 4.24 | 16.57 | 2.07 | high | 5-GW avg pts 6.60; mins 88; xGI 0.79; current GWs 18; fixture Elo diff -49 |
| Calvert-Lewin | GW14: 13, GW15: 2, GW16: 11, GW17: 2, GW18: 6 | LEE | Forward | 4.73 | 3.53 | 4.44 | 4.11 | 5.26 | 17.49 | 2.65 | high | 5-GW avg pts 6.80; mins 85; xGI 0.98; current GWs 18; fixture Elo diff -11 |
| Mukiele | GW14: 8, GW15: 3, GW16: 7, GW17: 6, GW18: 1 | SUN | Defender | 4.71 | 3.08 | 3.43 | 4.62 | 3.73 | 15.71 | 2.96 | high | 5-GW avg pts 5.00; mins 90; xGI 0.23; current GWs 18; fixture Elo diff -7 |
| Rice | GW14: 7, GW15: 2, GW16: 4, GW17: 2, GW18: 2 | ARS | Midfielder | 4.67 | 4.18 | 4.26 | 4.18 | 3.57 | 16.90 | 2.28 | high | 5-GW avg pts 3.40; mins 89; xGI 0.18; current GWs 18; fixture Elo diff +300 |
| Havertz | GW14: 2, GW15: 6, GW16: 8, GW17: 9, GW18: 5 | ARS | Forward | 4.66 | 4.39 | 4.24 | 4.39 | 3.61 | 17.24 | 2.27 | high | 5-GW avg pts 6.00; mins 78; xGI 0.51; current GWs 18; fixture Elo diff +300 |
| Danso | GW14: 7, GW15: 1, GW16: 9, GW17: 6, GW18: 1 | SUN | Defender | 4.56 | 2.94 | 3.29 | 4.43 | 3.64 | 15.13 | 3.03 | high | 5-GW avg pts 4.80; mins 90; xGI 0.07; current GWs 18; fixture Elo diff -7 |
| O'Nien | GW14: 8, GW15: 8, GW16: 1, GW17: 10, GW18: 0 | SUN | Defender | 4.55 | 3.02 | 3.20 | 4.51 | 3.53 | 15.10 | 3.87 | high | 5-GW avg pts 5.40; mins 90; xGI 0.22; current GWs 18; fixture Elo diff -7 |
| B.Fernandes | GW14: 16, GW15: 3, GW16: 15, GW17: 6, GW18: 10 | MUN | Midfielder | 4.47 | 4.86 | 4.44 | 4.72 | 4.47 | 18.40 | 1.56 | high | 5-GW avg pts 10.00; mins 90; xGI 1.01; current GWs 18; fixture Elo diff +46 |
| Rogers | GW14: 3, GW15: 10, GW16: 2, GW17: 5, GW18: 17 | CHE | Midfielder | 4.46 | 4.40 | 4.80 | 4.40 | 4.69 | 18.14 | 2.24 | high | 5-GW avg pts 7.40; mins 90; xGI 0.26; current GWs 18; fixture Elo diff +32 |
| Bogle | GW14: 2, GW15: 6, GW16: 7, GW17: 3, GW18: 6 | LEE | Defender | 4.34 | 2.99 | 4.06 | 3.61 | 4.31 | 15.39 | 3.14 | high | 5-GW avg pts 4.80; mins 90; xGI 0.19; current GWs 18; fixture Elo diff -11 |
| Mac Allister | GW14: 1, GW15: 0, GW16: 4, GW17: 9, GW18: 6 | LIV | Midfielder | 4.34 | 3.94 | 3.96 | 3.54 | 3.96 | 15.91 | 2.95 | high | 5-GW avg pts 4.00; mins 67; xGI 0.42; current GWs 18; fixture Elo diff +127 |
| Anderson | GW14: 1, GW15: 8, GW16: 5, GW17: 4, GW18: 3 | MCI | Midfielder | 4.32 | 3.99 | 4.40 | 3.54 | 3.35 | 15.92 | 2.57 | high | 5-GW avg pts 4.20; mins 88; xGI 0.22; current GWs 18; fixture Elo diff +110 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.7m**. Total available funds: **£99.0m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.2m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW14: 10, GW15: 2, GW16: 3, GW17: 2, GW18: 2 | ARS | Defender | £8.4m | 20.57 | GW19, GW20, GW21, GW22, GW23 | GW19, GW22 | GW21 |
| De Cuyper | GW14: 6, GW15: 2, GW16: 14, GW17: 10, GW18: 2 | BHA | Defender | £5.9m | 17.05 | GW19, GW20, GW21, GW23 | — | — |
| Hume | GW14: 14, GW15: 4, GW16: 8, GW17: 5, GW18: 1 | SUN | Defender | £4.2m | 16.61 | GW19, GW21, GW22, GW23 | — | GW22 |
| O'Nien | GW14: 8, GW15: 8, GW16: 1, GW17: 10, GW18: 0 | SUN | Defender | £3.9m | 15.10 | GW19, GW22 | — | — |
| Diop | GW14: 1, GW15: -1, GW16: 2, GW17: 8, GW18: 2 | IPS | Defender | £3.8m | 11.96 | GW20 | — | — |
| Haaland | GW14: 6, GW15: 6, GW16: 13, GW17: 12, GW18: 2 | MCI | Forward | £15.9m | 21.50 | GW19, GW20, GW21, GW22, GW23 | GW21 | GW19, GW20 |
| N.Jackson | GW14: 1, GW15: 20, GW16: 2, GW17: 9, GW18: 2 | AVL | Forward | £7.0m | 18.19 | GW20, GW21, GW22, GW23 | GW23 | — |
| Calvert-Lewin | GW14: 13, GW15: 2, GW16: 11, GW17: 2, GW18: 6 | LEE | Forward | £6.6m | 17.49 | GW19, GW21, GW22, GW23 | — | GW23 |
| Roefs | GW14: 9, GW15: 1, GW16: 1, GW17: 6, GW18: 6 | SUN | Goalkeeper | £4.8m | 14.17 | GW19, GW22 | — | — |
| Petrović | GW14: 1, GW15: 1, GW16: 2, GW17: 3, GW18: 6 | BOU | Goalkeeper | £4.5m | 13.52 | GW20, GW21, GW23 | — | — |
| Szoboszlai | GW14: 2, GW15: 3, GW16: 2, GW17: 10, GW18: 11 | LIV | Midfielder | £6.9m | 20.47 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Gibbs-White | GW14: 3, GW15: 2, GW16: 2, GW17: 2, GW18: 9 | NFO | Midfielder | £7.9m | 20.18 | GW19, GW20, GW22, GW23 | GW20 | — |
| Ødegaard | GW14: 2, GW15: 15, GW16: 2, GW17: 6, GW18: 4 | ARS | Midfielder | £6.9m | 17.52 | GW19, GW20, GW21, GW22 | — | — |
| Kluivert | GW14: 2, GW15: 5, GW16: 2, GW17: 2, GW18: 14 | BOU | Midfielder | £5.9m | 17.22 | GW20, GW21, GW22, GW23 | — | — |
| Groß | GW14: 3, GW15: 10, GW16: 8, GW17: 3, GW18: 5 | BHA | Midfielder | £6.4m | 16.92 | GW19, GW20, GW21, GW23 | — | — |

Squad cost: £99.0m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW14: 10, GW15: 2, GW16: 3, GW17: 2, GW18: 2 | ARS | Defender | £8.4m | 20.57 | GW19, GW20, GW21, GW22, GW23 | GW19, GW21, GW22 | GW20 |
| Branthwaite | GW14: 6, GW15: 3, GW16: 3, GW17: 3, GW18: 6 | EVE | Defender | £5.5m | 14.92 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Bassey | GW14: 0, GW15: 0, GW16: 3, GW17: -1, GW18: 7 | FUL | Defender | £4.5m | 11.75 | GW19, GW20, GW21 | — | — |
| Egan | GW14: 8, GW15: 7, GW16: 0, GW17: 8, GW18: 1 | HUL | Defender | £3.9m | 10.50 | GW22, GW23 | — | — |
| Furlong | GW14: 0, GW15: 0, GW16: 0, GW17: 0, GW18: 0 | IPS | Defender | £3.8m | 0.00 | Bench | — | — |
| N.Jackson | GW14: 1, GW15: 20, GW16: 2, GW17: 9, GW18: 2 | AVL | Forward | £7.0m | 18.19 | GW19, GW20, GW21, GW22, GW23 | GW23 | — |
| Isak | GW14: 2, GW15: 2, GW16: 2, GW17: 2, GW18: 2 | LIV | Forward | £9.1m | 17.83 | GW19, GW20, GW21, GW22, GW23 | — | GW19 |
| Havertz | GW14: 2, GW15: 6, GW16: 8, GW17: 9, GW18: 5 | ARS | Forward | £7.6m | 17.24 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Horníček | GW14: 2, GW15: 6, GW16: 2, GW17: 2, GW18: 3 | NEW | Goalkeeper | £5.0m | 12.52 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Leno | GW14: 2, GW15: 1, GW16: 7, GW17: 1, GW18: 2 | FUL | Goalkeeper | £4.5m | 10.91 | Bench | — | — |
| Gibbs-White | GW14: 3, GW15: 2, GW16: 2, GW17: 2, GW18: 9 | NFO | Midfielder | £7.9m | 20.18 | GW19, GW20, GW21, GW22, GW23 | GW20 | GW22, GW23 |
| Rogers | GW14: 3, GW15: 10, GW16: 2, GW17: 5, GW18: 17 | CHE | Midfielder | £8.1m | 18.14 | GW19, GW20, GW21, GW22, GW23 | — | GW21 |
| Wirtz | GW14: 2, GW15: 3, GW16: 6, GW17: 1, GW18: 16 | LIV | Midfielder | £8.0m | 17.64 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Rice | GW14: 7, GW15: 2, GW16: 4, GW17: 2, GW18: 2 | ARS | Midfielder | £7.4m | 16.90 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Mbeumo | GW14: 2, GW15: 6, GW16: 2, GW17: 3, GW18: 5 | MUN | Midfielder | £7.5m | 14.24 | Bench | — | — |

Squad cost: £98.2m.

## One-transfer recommendation

**Egan → Hume** (projected weighted XI+captain gain 4.84).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Egan | GW14: 8, GW15: 7, GW16: 0, GW17: 8, GW18: 1 | Hume | GW14: 14, GW15: 4, GW16: 8, GW17: 5, GW18: 1 | £3.9m | £4.2m | £1.0m | 4.84 |
| Furlong | GW14: 0, GW15: 0, GW16: 0, GW17: 0, GW18: 0 | Hume | GW14: 14, GW15: 4, GW16: 8, GW17: 5, GW18: 1 | £3.8m | £4.2m | £0.9m | 4.84 |
| Bassey | GW14: 0, GW15: 0, GW16: 3, GW17: -1, GW18: 7 | Hume | GW14: 14, GW15: 4, GW16: 8, GW17: 5, GW18: 1 | £4.5m | £4.2m | £1.6m | 4.76 |
| Mbeumo | GW14: 2, GW15: 6, GW16: 2, GW17: 3, GW18: 5 | Szoboszlai | GW14: 2, GW15: 3, GW16: 2, GW17: 10, GW18: 11 | £7.5m | £6.9m | £1.9m | 4.64 |
| Bassey | GW14: 0, GW15: 0, GW16: 3, GW17: -1, GW18: 7 | Muharemović | GW14: 4, GW15: 8, GW16: 6, GW17: 1, GW18: 6 | £4.5m | £5.5m | £0.3m | 4.26 |
| Bassey | GW14: 0, GW15: 0, GW16: 3, GW17: -1, GW18: 7 | Silva | GW14: 1, GW15: 2, GW16: 10, GW17: 2, GW18: 9 | £4.5m | £5.3m | £0.5m | 4.10 |
| Bassey | GW14: 0, GW15: 0, GW16: 3, GW17: -1, GW18: 7 | Mukiele | GW14: 8, GW15: 3, GW16: 7, GW17: 6, GW18: 1 | £4.5m | £5.3m | £0.5m | 3.86 |
| Egan | GW14: 8, GW15: 7, GW16: 0, GW17: 8, GW18: 1 | Bogle | GW14: 2, GW15: 6, GW16: 7, GW17: 3, GW18: 6 | £3.9m | £4.9m | £0.3m | 3.81 |
| Furlong | GW14: 0, GW15: 0, GW16: 0, GW17: 0, GW18: 0 | Bogle | GW14: 2, GW15: 6, GW16: 7, GW17: 3, GW18: 6 | £3.8m | £4.9m | £0.2m | 3.81 |
| Egan | GW14: 8, GW15: 7, GW16: 0, GW17: 8, GW18: 1 | Danso | GW14: 7, GW15: 1, GW16: 9, GW17: 6, GW18: 1 | £3.9m | £5.0m | £0.2m | 3.59 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
