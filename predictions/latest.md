# FPL predictions: 2026-2027, GW19

Last generated: 2027-01-01 16:53 UTC

Data commit: `34ffb96a1ad76b36bd52e8960063a395b5a673c9`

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
| 18 | 1.205 | 2.280 | 0.710 | 5.35 | 1.89 | 84 | 56 |

XI + captain is measured before autosubs; archived exclusions are omitted from forecast-skill metrics. These frozen forecasts may come from earlier model versions.

## Top 20 players over the last 5 Gameweeks

Ranked by recorded FPL points in GW14–GW18. Average is total divided by recorded Gameweeks, including zero-point weeks. Missing Gameweeks are not treated as zero. Injured and excluded players are included.

| Player | Club | Pos | GW points (oldest to newest) | Total | Average | GWs recorded |
| --- | --- | --- | --- | --- | --- | --- |
| B.Fernandes | MUN | Midfielder | GW14: 16, GW15: 3, GW16: 15, GW17: 6, GW18: 8 | 48 | 9.60 | 5 |
| Barnes | NEW | Midfielder | GW14: 2, GW15: 3, GW16: 18, GW17: 2, GW18: 15 | 40 | 8.00 | 5 |
| Haaland | MCI | Forward | GW14: 6, GW15: 6, GW16: 13, GW17: 12, GW18: 2 | 39 | 7.80 | 5 |
| Caicedo | CHE | Midfielder | GW14: 16, GW15: 1, GW16: 4, GW17: 3, GW18: 15 | 39 | 7.80 | 5 |
| Elvedi | LEE | Defender | GW14: 8, GW15: 6, GW16: 5, GW17: 3, GW18: 14 | 36 | 7.20 | 5 |
| Rogers | CHE | Midfielder | GW14: 3, GW15: 10, GW16: 2, GW17: 5, GW18: 16 | 36 | 7.20 | 5 |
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
| Wirtz | GW14: 2, GW15: 3, GW16: 6, GW17: 1, GW18: 16 | LIV | Midfielder | 7.67 | 6.03 | 6.28 | 5.76 | 6.28 | 25.92 | 3.20 | high | 5-GW avg pts 5.60; mins 74; xGI 0.67; current GWs 18; fixture Elo diff +127 |
| Szoboszlai | GW14: 2, GW15: 3, GW16: 2, GW17: 10, GW18: 11 | LIV | Midfielder | 6.11 | 5.11 | 5.22 | 5.38 | 5.22 | 21.79 | 3.16 | high | 5-GW avg pts 5.60; mins 87; xGI 0.56; current GWs 18; fixture Elo diff +127 |
| Gibbs-White | GW14: 3, GW15: 2, GW16: 2, GW17: 2, GW18: 9 | NFO | Midfielder | 5.69 | 7.54 | 4.45 | 5.47 | 5.30 | 23.04 | 2.92 | high | 5-GW avg pts 3.60; mins 90; xGI 0.64; current GWs 18; fixture Elo diff +18 |
| Haaland | GW14: 6, GW15: 6, GW16: 13, GW17: 12, GW18: 2 | MCI | Forward | 5.68 | 5.43 | 5.63 | 5.05 | 3.76 | 20.86 | 1.31 | high | 5-GW avg pts 7.80; mins 90; xGI 0.98; current GWs 18; fixture Elo diff +110 |
| Thiago | GW14: 9, GW15: 2, GW16: 5, GW17: 2, GW18: 15 | BRE | Forward | 5.53 | 3.72 | 5.81 | 4.52 | 5.54 | 20.02 | 2.50 | high | 5-GW avg pts 6.60; mins 88; xGI 0.81; current GWs 18; fixture Elo diff -49 |
| Havertz | GW14: 2, GW15: 6, GW16: 8, GW17: 9, GW18: 5 | ARS | Forward | 5.47 | 4.38 | 5.12 | 4.38 | 3.99 | 18.96 | 2.50 | high | 5-GW avg pts 6.00; mins 78; xGI 0.51; current GWs 18; fixture Elo diff +300 |
| Rogers | GW14: 3, GW15: 10, GW16: 2, GW17: 5, GW18: 16 | CHE | Midfielder | 5.45 | 4.60 | 5.87 | 4.60 | 5.81 | 21.00 | 2.56 | high | 5-GW avg pts 7.20; mins 90; xGI 0.26; current GWs 18; fixture Elo diff +32 |
| Gabriel | GW14: 10, GW15: 2, GW16: 3, GW17: 2, GW18: 2 | ARS | Defender | 5.33 | 4.55 | 5.05 | 4.57 | 3.81 | 18.95 | 2.26 | high | 5-GW avg pts 3.80; mins 90; xGI 0.06; current GWs 18; fixture Elo diff +300 |
| Hume | GW14: 14, GW15: 4, GW16: 8, GW17: 5, GW18: 1 | SUN | Defender | 5.30 | 3.85 | 3.77 | 5.24 | 4.12 | 17.92 | 4.27 | high | 5-GW avg pts 6.40; mins 90; xGI 0.55; current GWs 18; fixture Elo diff -7 |
| Isak | GW14: 2, GW15: 2, GW16: 2, GW17: 2, GW18: 2 | LIV | Forward | 5.30 | 4.47 | 3.60 | 3.54 | 3.60 | 16.84 | 1.87 | high | 5-GW avg pts 2.00; mins 78; xGI 0.61; current GWs 18; fixture Elo diff +127 |
| Palmer | GW14: 5, GW15: 7, GW16: 1, GW17: 6, GW18: 3 | CHE | Midfielder | 5.14 | 4.33 | 4.95 | 4.33 | 5.19 | 19.14 | 2.02 | high | 5-GW avg pts 4.40; mins 74; xGI 0.39; current GWs 18; fixture Elo diff +32 |
| O'Nien | GW14: 8, GW15: 8, GW16: 1, GW17: 10, GW18: 0 | SUN | Defender | 4.88 | 3.10 | 3.18 | 4.65 | 3.64 | 15.66 | 4.02 | high | 5-GW avg pts 5.40; mins 90; xGI 0.22; current GWs 18; fixture Elo diff -7 |
| B.Fernandes | GW14: 16, GW15: 3, GW16: 15, GW17: 6, GW18: 8 | MUN | Midfielder | 4.88 | 5.56 | 5.09 | 5.83 | 4.80 | 20.91 | 1.77 | high | 5-GW avg pts 9.60; mins 90; xGI 0.99; current GWs 18; fixture Elo diff +46 |
| Neto | GW14: 7, GW15: 9, GW16: 2, GW17: 2, GW18: 3 | CHE | Midfielder | 4.86 | 4.72 | 4.97 | 4.70 | 5.37 | 19.58 | 2.97 | high | 5-GW avg pts 4.60; mins 87; xGI 0.49; current GWs 18; fixture Elo diff +32 |
| Mukiele | GW14: 8, GW15: 3, GW16: 7, GW17: 6, GW18: 1 | SUN | Defender | 4.84 | 3.23 | 3.45 | 4.65 | 3.84 | 16.06 | 3.03 | high | 5-GW avg pts 5.00; mins 90; xGI 0.23; current GWs 18; fixture Elo diff -7 |
| Danso | GW14: 7, GW15: 1, GW16: 9, GW17: 6, GW18: 1 | SUN | Defender | 4.65 | 3.04 | 3.25 | 4.36 | 3.65 | 15.24 | 3.05 | high | 5-GW avg pts 4.80; mins 90; xGI 0.07; current GWs 18; fixture Elo diff -7 |
| Rice | GW14: 7, GW15: 2, GW16: 4, GW17: 2, GW18: 2 | ARS | Midfielder | 4.65 | 4.19 | 4.56 | 4.21 | 3.54 | 17.13 | 2.31 | high | 5-GW avg pts 3.40; mins 89; xGI 0.18; current GWs 18; fixture Elo diff +300 |
| McGinn | GW14: 2, GW15: 6, GW16: 2, GW17: 3, GW18: 14 | AVL | Midfielder | 4.63 | 4.40 | 4.77 | 4.71 | 5.73 | 19.13 | 3.61 | high | 5-GW avg pts 5.40; mins 87; xGI 0.47; current GWs 18; fixture Elo diff +112 |
| Ødegaard | GW14: 2, GW15: 15, GW16: 2, GW17: 6, GW18: 4 | ARS | Midfielder | 4.61 | 4.20 | 4.46 | 4.20 | 3.80 | 17.18 | 2.49 | high | 5-GW avg pts 5.80; mins 83; xGI 0.46; current GWs 18; fixture Elo diff +300 |
| Mac Allister | GW14: 1, GW15: 0, GW16: 4, GW17: 9, GW18: 6 | LIV | Midfielder | 4.58 | 4.09 | 3.99 | 3.68 | 3.99 | 16.43 | 3.04 | high | 5-GW avg pts 4.00; mins 67; xGI 0.40; current GWs 18; fixture Elo diff +127 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.6m**. Total available funds: **£98.9m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.1m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW14: 10, GW15: 2, GW16: 3, GW17: 2, GW18: 2 | ARS | Defender | £8.4m | 18.95 | GW19, GW20, GW21, GW22 | — | — |
| Hume | GW14: 14, GW15: 4, GW16: 8, GW17: 5, GW18: 1 | SUN | Defender | £4.2m | 17.92 | GW19, GW20, GW22, GW23 | — | — |
| Silva | GW14: 1, GW15: 2, GW16: 10, GW17: 2, GW18: 9 | BOU | Defender | £5.3m | 15.96 | GW20, GW21, GW23 | — | — |
| O'Nien | GW14: 8, GW15: 8, GW16: 1, GW17: 10, GW18: 0 | SUN | Defender | £3.9m | 15.66 | GW19, GW22 | — | — |
| Elvedi | GW14: 8, GW15: 6, GW16: 5, GW17: 3, GW18: 14 | LEE | Defender | £4.6m | 15.08 | GW21, GW23 | — | — |
| Thiago | GW14: 9, GW15: 2, GW16: 5, GW17: 2, GW18: 15 | BRE | Forward | £8.0m | 20.02 | GW19, GW21, GW22, GW23 | — | — |
| Havertz | GW14: 2, GW15: 6, GW16: 8, GW17: 9, GW18: 5 | ARS | Forward | £7.6m | 18.96 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Delap | GW14: 0, GW15: 11, GW16: 9, GW17: 1, GW18: 7 | NFO | Forward | £5.3m | 15.31 | GW20 | — | — |
| Roefs | GW14: 9, GW15: 1, GW16: 1, GW17: 6, GW18: 6 | SUN | Goalkeeper | £4.8m | 14.32 | GW19, GW22 | — | — |
| Kinsky | GW14: 3, GW15: 0, GW16: 2, GW17: 10, GW18: 3 | TOT | Goalkeeper | £4.5m | 13.42 | GW20, GW21, GW23 | — | — |
| Wirtz | GW14: 2, GW15: 3, GW16: 6, GW17: 1, GW18: 16 | LIV | Midfielder | £8.1m | 25.92 | GW19, GW20, GW21, GW22, GW23 | GW19, GW21, GW23 | GW20, GW22 |
| Gibbs-White | GW14: 3, GW15: 2, GW16: 2, GW17: 2, GW18: 9 | NFO | Midfielder | £7.9m | 23.04 | GW19, GW20, GW21, GW22, GW23 | GW20 | — |
| Szoboszlai | GW14: 2, GW15: 3, GW16: 2, GW17: 10, GW18: 11 | LIV | Midfielder | £6.9m | 21.79 | GW19, GW20, GW21, GW22, GW23 | — | GW19 |
| Rogers | GW14: 3, GW15: 10, GW16: 2, GW17: 5, GW18: 16 | CHE | Midfielder | £8.2m | 21.00 | GW19, GW20, GW21, GW22, GW23 | — | GW21, GW23 |
| B.Fernandes | GW14: 16, GW15: 3, GW16: 15, GW17: 6, GW18: 8 | MUN | Midfielder | £11.8m | 20.91 | GW19, GW20, GW21, GW22, GW23 | GW22 | — |

Squad cost: £99.5m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW14: 10, GW15: 2, GW16: 3, GW17: 2, GW18: 2 | ARS | Defender | £8.4m | 18.95 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Branthwaite | GW14: 6, GW15: 3, GW16: 3, GW17: 3, GW18: 6 | EVE | Defender | £5.5m | 14.81 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Egan | GW14: 8, GW15: 7, GW16: 0, GW17: 8, GW18: 1 | HUL | Defender | £3.9m | 11.16 | GW19, GW22, GW23 | — | — |
| Bassey | GW14: 0, GW15: 0, GW16: 3, GW17: -1, GW18: 7 | FUL | Defender | £4.5m | 10.01 | GW20, GW21 | — | — |
| Furlong | GW14: 0, GW15: 0, GW16: 0, GW17: 0, GW18: 0 | IPS | Defender | £3.8m | 0.00 | Bench | — | — |
| Havertz | GW14: 2, GW15: 6, GW16: 8, GW17: 9, GW18: 5 | ARS | Forward | £7.6m | 18.96 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Isak | GW14: 2, GW15: 2, GW16: 2, GW17: 2, GW18: 2 | LIV | Forward | £9.0m | 16.84 | GW19, GW20, GW23 | — | — |
| N.Jackson | GW14: 1, GW15: 20, GW16: 2, GW17: 9, GW18: 2 | AVL | Forward | £7.0m | 15.39 | GW19, GW21, GW22, GW23 | — | — |
| Horníček | GW14: 2, GW15: 6, GW16: 2, GW17: 2, GW18: 3 | NEW | Goalkeeper | £5.0m | 12.38 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Leno | GW14: 2, GW15: 1, GW16: 7, GW17: 1, GW18: 2 | FUL | Goalkeeper | £4.5m | 10.18 | Bench | — | — |
| Wirtz | GW14: 2, GW15: 3, GW16: 6, GW17: 1, GW18: 16 | LIV | Midfielder | £8.1m | 25.92 | GW19, GW20, GW21, GW22, GW23 | GW19, GW21, GW22, GW23 | GW20 |
| Gibbs-White | GW14: 3, GW15: 2, GW16: 2, GW17: 2, GW18: 9 | NFO | Midfielder | £7.9m | 23.04 | GW19, GW20, GW21, GW22, GW23 | GW20 | GW19, GW22 |
| Rogers | GW14: 3, GW15: 10, GW16: 2, GW17: 5, GW18: 16 | CHE | Midfielder | £8.2m | 21.00 | GW19, GW20, GW21, GW22, GW23 | — | GW21, GW23 |
| Rice | GW14: 7, GW15: 2, GW16: 4, GW17: 2, GW18: 2 | ARS | Midfielder | £7.4m | 17.13 | GW19, GW20, GW21, GW22 | — | — |
| Mbeumo | GW14: 2, GW15: 6, GW16: 2, GW17: 3, GW18: 5 | MUN | Midfielder | £7.5m | 14.64 | GW20, GW21, GW22, GW23 | — | — |

Squad cost: £98.3m.

## One-transfer recommendation

**Mbeumo → Szoboszlai** (projected weighted XI+captain gain 7.14).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mbeumo | GW14: 2, GW15: 6, GW16: 2, GW17: 3, GW18: 5 | Szoboszlai | GW14: 2, GW15: 3, GW16: 2, GW17: 10, GW18: 11 | £7.5m | £6.9m | £1.9m | 7.14 |
| Egan | GW14: 8, GW15: 7, GW16: 0, GW17: 8, GW18: 1 | Hume | GW14: 14, GW15: 4, GW16: 8, GW17: 5, GW18: 1 | £3.9m | £4.2m | £1.0m | 6.62 |
| Furlong | GW14: 0, GW15: 0, GW16: 0, GW17: 0, GW18: 0 | Hume | GW14: 14, GW15: 4, GW16: 8, GW17: 5, GW18: 1 | £3.8m | £4.2m | £0.9m | 6.62 |
| Bassey | GW14: 0, GW15: 0, GW16: 3, GW17: -1, GW18: 7 | Hume | GW14: 14, GW15: 4, GW16: 8, GW17: 5, GW18: 1 | £4.5m | £4.2m | £1.6m | 6.62 |
| Mbeumo | GW14: 2, GW15: 6, GW16: 2, GW17: 3, GW18: 5 | Neto | GW14: 7, GW15: 9, GW16: 2, GW17: 2, GW18: 3 | £7.5m | £6.6m | £2.2m | 4.93 |
| Bassey | GW14: 0, GW15: 0, GW16: 3, GW17: -1, GW18: 7 | Mukiele | GW14: 8, GW15: 3, GW16: 7, GW17: 6, GW18: 1 | £4.5m | £5.3m | £0.5m | 4.76 |
| Bassey | GW14: 0, GW15: 0, GW16: 3, GW17: -1, GW18: 7 | Silva | GW14: 1, GW15: 2, GW16: 10, GW17: 2, GW18: 9 | £4.5m | £5.3m | £0.5m | 4.66 |
| Rice | GW14: 7, GW15: 2, GW16: 4, GW17: 2, GW18: 2 | Szoboszlai | GW14: 2, GW15: 3, GW16: 2, GW17: 10, GW18: 11 | £7.4m | £6.9m | £1.8m | 4.65 |
| N.Jackson | GW14: 1, GW15: 20, GW16: 2, GW17: 9, GW18: 2 | Thiago | GW14: 9, GW15: 2, GW16: 5, GW17: 2, GW18: 15 | £7.0m | £8.0m | £0.3m | 4.63 |
| Mbeumo | GW14: 2, GW15: 6, GW16: 2, GW17: 3, GW18: 5 | McGinn | GW14: 2, GW15: 6, GW16: 2, GW17: 3, GW18: 14 | £7.5m | £5.3m | £3.5m | 4.48 |

## GW19 decision review

Raw forecasts remain unchanged. Close calls are review candidates, not validated overrides.
Projected bench: 9.07; gross Bench Boost total: 69.75 (before autosubs).
Bench order (reserve keeper first): Leno, Mbeumo, Bassey, Furlong

Check minutes/availability: Furlong

- Start Mbeumo instead of N.Jackson: 0.01 projected XI cost. More frequent 60-minute appearances.
- Start Bassey instead of Egan: 0.05 projected XI cost. Close forecast; check team news and role.
- Start Leno instead of Horníček: 0.39 projected XI cost. Close forecast; check team news and role.
- Captain alternative Gibbs-White: 1.98 projected points behind. More frequent 60-minute appearances.
- Captain alternative Havertz: 2.20 projected points behind. More frequent 60-minute appearances.
- Captain alternative Rogers: 2.21 projected points behind. More frequent 60-minute appearances.
- Captain alternative Gabriel: 2.34 projected points behind. More frequent 60-minute appearances.

Funding option: Mbeumo → Szoboszlai, £1.9m bank, +7.14 weighted XI gain.

Bench Boost option: Furlong → Hume, +5.30 projected full-15 plus captain gain.

Conditional two-week route: GW19 Mbeumo → Szoboszlai; GW20 Bassey → De Cuyper. +11.44 weighted XI gain, £0.5m bank. Bounded shortlist, fixed prices, before hits.

Check free transfers, chip availability, fixtures and late team news before confirming. Rolling is an option; gains are before hits.

## Limits

Predictions are estimates, not guarantees. Bench Boost totals are illustrative; other chips, transfer hits, price-change forecasts, or recursive future form.
