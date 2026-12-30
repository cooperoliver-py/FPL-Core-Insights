# FPL predictions: 2026-2027, GW19

Last generated: 2026-12-30 22:21 UTC

Data commit: `766afe1ce1a0dcd79617df2ac620da978d8d9439`

## Data freshness

**⚠️ Some relevant Premier League fixtures are not complete.**

- GW18: 3/10 fixtures finished. Completed clubs contribute current-season form; ARS, AVL, BOU, BRE, CHE, COV, CRY, FUL, IPS, LIV, MUN, NEW, NFO, SUN are deferred.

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
| 14 | 1.219 | 2.189 | 0.745 | 4.75 | 1.84 | 46 | 48 |
| 15 | 1.232 | 2.255 | 0.725 | 3.95 | 1.85 | 61 | 55 |
| 16 | 1.161 | 2.166 | 0.759 | 5.10 | 1.85 | 55 | 68 |
| 17 | 1.096 | 2.008 | 0.767 | 4.65 | 1.85 | 60 | 60 |

XI + captain is measured before autosubs; archived exclusions are omitted from forecast-skill metrics. These frozen forecasts may come from earlier model versions.

## Top 20 players over the last 5 Gameweeks

Ranked by recorded FPL points in GW14–GW18. Average is total divided by recorded Gameweeks, including zero-point weeks. Missing Gameweeks are not treated as zero. Injured and excluded players are included.

| Player | Club | Pos | GW points (oldest to newest) | Total | Average | GWs recorded |
| --- | --- | --- | --- | --- | --- | --- |
| B.Fernandes | MUN | Midfielder | GW14: 16, GW15: 3, GW16: 15, GW17: 6 | 40 | 10.00 | 4 |
| Haaland | MCI | Forward | GW14: 6, GW15: 6, GW16: 13, GW17: 12, GW18: 2 | 39 | 7.80 | 5 |
| Elvedi | LEE | Defender | GW14: 8, GW15: 6, GW16: 5, GW17: 3, GW18: 14 | 36 | 7.20 | 5 |
| Gomez | BHA | Midfielder | GW14: 3, GW15: 11, GW16: 16, GW17: 2, GW18: 3 | 35 | 7.00 | 5 |
| Calvert-Lewin | LEE | Forward | GW14: 13, GW15: 2, GW16: 11, GW17: 2, GW18: 6 | 34 | 6.80 | 5 |
| De Cuyper | BHA | Defender | GW14: 6, GW15: 2, GW16: 14, GW17: 10, GW18: 2 | 34 | 6.80 | 5 |
| Alysson | AVL | Midfielder | GW14: 6, GW15: 13, GW16: 15, GW17: 0 | 34 | 8.50 | 4 |
| N.Jackson | AVL | Forward | GW14: 1, GW15: 20, GW16: 2, GW17: 9 | 32 | 8.00 | 4 |
| Hume | SUN | Defender | GW14: 14, GW15: 4, GW16: 8, GW17: 5 | 31 | 7.75 | 4 |
| Vuskovic | BHA | Defender | GW14: 9, GW15: 4, GW16: 6, GW17: 8, GW18: 4 | 31 | 6.20 | 5 |
| Manzambi | AVL | Midfielder | GW14: 1, GW15: 11, GW16: 11, GW17: 8 | 31 | 7.75 | 4 |
| Osorio | CRY | Midfielder | GW14: 5, GW15: 11, GW16: 13, GW17: 1 | 30 | 7.50 | 4 |
| Kostoulas | BHA | Forward | GW14: 1, GW15: 8, GW16: 2, GW17: 11, GW18: 8 | 30 | 6.00 | 5 |
| Groß | BHA | Midfielder | GW14: 3, GW15: 10, GW16: 8, GW17: 3, GW18: 5 | 29 | 5.80 | 5 |
| Mateta | CRY | Forward | GW14: 13, GW15: 13, GW16: 2, GW17: 0 | 28 | 7.00 | 4 |
| Verbruggen | BHA | Goalkeeper | GW14: 9, GW15: 2, GW16: 8, GW17: 7, GW18: 2 | 28 | 5.60 | 5 |
| O'Nien | SUN | Defender | GW14: 8, GW15: 8, GW16: 1, GW17: 10 | 27 | 6.75 | 4 |
| Trafford | LEE | Goalkeeper | GW14: 2, GW15: 11, GW16: 6, GW17: 2, GW18: 6 | 27 | 5.40 | 5 |
| J.Murphy | NEW | Midfielder | GW14: 1, GW15: 11, GW16: 5, GW17: 9 | 26 | 6.50 | 4 |
| Justin | LEE | Defender | GW14: 1, GW15: 6, GW16: 6, GW17: 1, GW18: 12 | 26 | 5.20 | 5 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW19 player forecasts

| Player | Last 5 GW points | Club | Pos | GW19 | GW20 | GW21 | GW22 | GW23 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Haaland | GW14: 6, GW15: 6, GW16: 13, GW17: 12, GW18: 2 | MCI | Forward | 5.77 | 5.35 | 5.90 | 4.85 | 4.66 | 21.50 | 1.35 | high | 5-GW avg pts 7.80; mins 90; xGI 0.98; current GWs 18; fixture Elo diff +110 |
| Isak | GW13: 2, GW14: 2, GW15: 2, GW16: 2, GW17: 2 | LIV | Forward | 5.68 | 4.78 | 4.68 | 4.08 | 4.68 | 19.40 | 2.13 | high | 5-GW avg pts 2.00; mins 80; xGI 0.63; current GWs 17; fixture Elo diff +127 |
| Szoboszlai | GW13: 2, GW14: 2, GW15: 3, GW16: 2, GW17: 10 | LIV | Midfielder | 5.61 | 4.83 | 4.39 | 4.20 | 4.39 | 19.05 | 2.76 | high | 5-GW avg pts 3.80; mins 87; xGI 0.50; current GWs 17; fixture Elo diff +127 |
| Hume | GW13: 4, GW14: 14, GW15: 4, GW16: 8, GW17: 5 | SUN | Defender | 5.28 | 3.30 | 3.55 | 5.22 | 3.80 | 17.02 | 4.05 | high | 5-GW avg pts 7.00; mins 90; xGI 0.54; current GWs 17; fixture Elo diff -7 |
| Gabriel | GW13: 2, GW14: 10, GW15: 2, GW16: 3, GW17: 2 | ARS | Defender | 5.23 | 4.64 | 4.75 | 4.64 | 3.76 | 18.70 | 2.23 | high | 5-GW avg pts 3.80; mins 90; xGI 0.14; current GWs 17; fixture Elo diff +300 |
| Ødegaard | GW13: 2, GW14: 2, GW15: 15, GW16: 2, GW17: 6 | ARS | Midfielder | 5.09 | 4.38 | 4.82 | 4.38 | 3.93 | 18.31 | 2.65 | high | 5-GW avg pts 5.40; mins 83; xGI 0.50; current GWs 17; fixture Elo diff +300 |
| Gibbs-White | GW13: 8, GW14: 3, GW15: 2, GW16: 2, GW17: 2 | NFO | Midfielder | 4.97 | 6.36 | 3.80 | 4.70 | 4.75 | 19.87 | 2.52 | high | 5-GW avg pts 3.40; mins 90; xGI 0.66; current GWs 17; fixture Elo diff +18 |
| Havertz | GW13: 1, GW14: 2, GW15: 6, GW16: 8, GW17: 9 | ARS | Forward | 4.94 | 4.60 | 4.50 | 4.60 | 3.84 | 18.20 | 2.39 | high | 5-GW avg pts 5.20; mins 64; xGI 0.41; current GWs 17; fixture Elo diff +300 |
| Mukiele | GW13: 4, GW14: 8, GW15: 3, GW16: 7, GW17: 6 | SUN | Defender | 4.92 | 3.19 | 3.54 | 4.90 | 3.79 | 16.32 | 3.08 | high | 5-GW avg pts 5.60; mins 90; xGI 0.24; current GWs 17; fixture Elo diff -7 |
| Rice | GW13: 1, GW14: 7, GW15: 2, GW16: 4, GW17: 2 | ARS | Midfielder | 4.76 | 4.23 | 4.32 | 4.23 | 3.66 | 17.18 | 2.32 | high | 5-GW avg pts 3.20; mins 78; xGI 0.17; current GWs 17; fixture Elo diff +300 |
| Calvert-Lewin | GW14: 13, GW15: 2, GW16: 11, GW17: 2, GW18: 6 | LEE | Forward | 4.73 | 3.53 | 4.44 | 4.11 | 5.26 | 17.49 | 2.65 | high | 5-GW avg pts 6.80; mins 85; xGI 0.98; current GWs 18; fixture Elo diff -11 |
| O'Nien | GW13: 3, GW14: 8, GW15: 8, GW16: 1, GW17: 10 | SUN | Defender | 4.69 | 3.05 | 3.26 | 4.58 | 3.68 | 15.45 | 3.96 | high | 5-GW avg pts 6.00; mins 90; xGI 0.22; current GWs 17; fixture Elo diff -7 |
| Thiago | GW13: 0, GW14: 9, GW15: 2, GW16: 5, GW17: 2 | BRE | Forward | 4.60 | 3.05 | 4.54 | 4.20 | 4.33 | 16.51 | 2.06 | high | 5-GW avg pts 3.60; mins 70; xGI 0.55; current GWs 17; fixture Elo diff -49 |
| Rogers | GW13: 2, GW14: 3, GW15: 10, GW16: 2, GW17: 5 | CHE | Midfielder | 4.55 | 4.61 | 4.66 | 4.61 | 4.55 | 18.37 | 2.27 | high | 5-GW avg pts 4.40; mins 90; xGI 0.29; current GWs 17; fixture Elo diff +32 |
| Danso | GW13: 3, GW14: 7, GW15: 1, GW16: 9, GW17: 6 | SUN | Defender | 4.51 | 3.02 | 3.37 | 4.47 | 3.73 | 15.28 | 3.06 | high | 5-GW avg pts 5.20; mins 90; xGI 0.07; current GWs 17; fixture Elo diff -7 |
| Ahoka | GW13: 4, GW14: 5, GW15: 4, GW16: 3, GW17: 3 | SUN | Midfielder | 4.49 | 3.07 | 3.27 | 4.42 | 3.63 | 15.15 | 3.44 | high | 5-GW avg pts 3.80; mins 90; xGI 0.13; current GWs 16; fixture Elo diff -7 |
| Palmer | GW13: 2, GW14: 5, GW15: 7, GW16: 1, GW17: 6 | CHE | Midfielder | 4.46 | 4.24 | 4.62 | 4.24 | 4.54 | 17.66 | 1.86 | high | 5-GW avg pts 4.20; mins 76; xGI 0.41; current GWs 17; fixture Elo diff +32 |
| Neto | GW13: 4, GW14: 7, GW15: 9, GW16: 2, GW17: 2 | CHE | Midfielder | 4.45 | 4.76 | 4.82 | 4.76 | 4.72 | 18.76 | 2.84 | high | 5-GW avg pts 4.80; mins 88; xGI 0.45; current GWs 17; fixture Elo diff +32 |
| Reinildo | GW13: 3, GW14: 8, GW15: 1, GW16: 1, GW17: 6 | SUN | Defender | 4.41 | 2.86 | 3.23 | 4.29 | 3.57 | 14.71 | 3.34 | high | 5-GW avg pts 3.80; mins 90; xGI 0.11; current GWs 17; fixture Elo diff -7 |
| N.Jackson | GW13: 2, GW14: 1, GW15: 20, GW16: 2, GW17: 9 | AVL | Forward | 4.39 | 4.59 | 4.61 | 4.60 | 5.83 | 18.93 | 2.70 | high | 5-GW avg pts 6.80; mins 77; xGI 0.72; current GWs 17; fixture Elo diff +112 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.7m**. Total available funds: **£99.0m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.2m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW13: 2, GW14: 10, GW15: 2, GW16: 3, GW17: 2 | ARS | Defender | £8.4m | 18.70 | GW19, GW20, GW21, GW22, GW23 | — | — |
| De Cuyper | GW14: 6, GW15: 2, GW16: 14, GW17: 10, GW18: 2 | BHA | Defender | £5.9m | 17.05 | GW20, GW21, GW23 | — | — |
| Hume | GW13: 4, GW14: 14, GW15: 4, GW16: 8, GW17: 5 | SUN | Defender | £4.2m | 17.02 | GW19, GW21, GW22, GW23 | GW22 | — |
| O'Nien | GW13: 3, GW14: 8, GW15: 8, GW16: 1, GW17: 10 | SUN | Defender | £3.9m | 15.45 | GW19, GW22 | — | — |
| O'Shea | GW13: 3, GW14: 3, GW15: -1, GW16: 2, GW17: 6 | IPS | Defender | £3.9m | 11.87 | GW20 | — | — |
| Haaland | GW14: 6, GW15: 6, GW16: 13, GW17: 12, GW18: 2 | MCI | Forward | £15.9m | 21.50 | GW19, GW20, GW21, GW22, GW23 | GW19, GW21 | GW20, GW22 |
| N.Jackson | GW13: 2, GW14: 1, GW15: 20, GW16: 2, GW17: 9 | AVL | Forward | £7.0m | 18.93 | GW19, GW20, GW21, GW22, GW23 | GW23 | — |
| Calvert-Lewin | GW14: 13, GW15: 2, GW16: 11, GW17: 2, GW18: 6 | LEE | Forward | £6.6m | 17.49 | GW19, GW21, GW23 | — | GW23 |
| Trafford | GW14: 2, GW15: 11, GW16: 6, GW17: 2, GW18: 6 | LEE | Goalkeeper | £5.2m | 14.19 | GW19, GW21, GW23 | — | — |
| Walton | GW13: 3, GW14: 1, GW15: 0, GW16: 0, GW17: 7 | IPS | Goalkeeper | £4.4m | 11.95 | GW20, GW22 | — | — |
| Gibbs-White | GW13: 8, GW14: 3, GW15: 2, GW16: 2, GW17: 2 | NFO | Midfielder | £7.9m | 19.87 | GW19, GW20, GW22, GW23 | GW20 | — |
| Szoboszlai | GW13: 2, GW14: 2, GW15: 3, GW16: 2, GW17: 10 | LIV | Midfielder | £6.9m | 19.05 | GW19, GW20, GW21, GW22, GW23 | — | GW19 |
| Neto | GW13: 4, GW14: 7, GW15: 9, GW16: 2, GW17: 2 | CHE | Midfielder | £6.6m | 18.76 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Ødegaard | GW13: 2, GW14: 2, GW15: 15, GW16: 2, GW17: 6 | ARS | Midfielder | £6.9m | 18.31 | GW19, GW20, GW21, GW22 | — | GW21 |
| McGinn | GW13: 2, GW14: 2, GW15: 6, GW16: 2, GW17: 3 | AVL | Midfielder | £5.3m | 17.04 | GW20, GW21, GW22, GW23 | — | — |

Squad cost: £99.0m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW13: 2, GW14: 10, GW15: 2, GW16: 3, GW17: 2 | ARS | Defender | £8.4m | 18.70 | GW19, GW20, GW21, GW22, GW23 | GW21 | GW19, GW22 |
| Branthwaite | GW14: 6, GW15: 3, GW16: 3, GW17: 3, GW18: 6 | EVE | Defender | £5.5m | 14.92 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Egan | GW14: 8, GW15: 7, GW16: 0, GW17: 8, GW18: 1 | HUL | Defender | £3.9m | 10.50 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Bassey | GW13: 2, GW14: 0, GW15: 0, GW16: 3, GW17: -1 | FUL | Defender | £4.5m | 9.67 | Bench | — | — |
| Furlong | GW13: 0, GW14: 0, GW15: 0, GW16: 0, GW17: 0 | IPS | Defender | £3.8m | 0.00 | Bench | — | — |
| Isak | GW13: 2, GW14: 2, GW15: 2, GW16: 2, GW17: 2 | LIV | Forward | £9.1m | 19.40 | GW19, GW20, GW21, GW22, GW23 | GW19 | GW20, GW21 |
| N.Jackson | GW13: 2, GW14: 1, GW15: 20, GW16: 2, GW17: 9 | AVL | Forward | £7.0m | 18.93 | GW19, GW20, GW21, GW22, GW23 | GW23 | — |
| Havertz | GW13: 1, GW14: 2, GW15: 6, GW16: 8, GW17: 9 | ARS | Forward | £7.6m | 18.20 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Horníček | GW13: 2, GW14: 2, GW15: 6, GW16: 2, GW17: 2 | NEW | Goalkeeper | £5.0m | 12.61 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Leno | GW13: 1, GW14: 2, GW15: 1, GW16: 7, GW17: 1 | FUL | Goalkeeper | £4.5m | 11.00 | Bench | — | — |
| Gibbs-White | GW13: 8, GW14: 3, GW15: 2, GW16: 2, GW17: 2 | NFO | Midfielder | £7.9m | 19.87 | GW19, GW20, GW21, GW22, GW23 | GW20, GW22 | GW23 |
| Rogers | GW13: 2, GW14: 3, GW15: 10, GW16: 2, GW17: 5 | CHE | Midfielder | £8.1m | 18.37 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Rice | GW13: 1, GW14: 7, GW15: 2, GW16: 4, GW17: 2 | ARS | Midfielder | £7.4m | 17.18 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Mbeumo | GW13: 4, GW14: 2, GW15: 6, GW16: 2, GW17: 3 | MUN | Midfielder | £7.5m | 16.17 | GW19, GW20, GW21, GW22, GW23 | — | — |
| Wirtz | GW13: 10, GW14: 2, GW15: 3, GW16: 6, GW17: 1 | LIV | Midfielder | £8.0m | 14.31 | Bench | — | — |

Squad cost: £98.2m.

## One-transfer recommendation

**Egan → Hume** (projected weighted XI+captain gain 6.89).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Egan | GW14: 8, GW15: 7, GW16: 0, GW17: 8, GW18: 1 | Hume | GW13: 4, GW14: 14, GW15: 4, GW16: 8, GW17: 5 | £3.9m | £4.2m | £1.0m | 6.89 |
| Furlong | GW13: 0, GW14: 0, GW15: 0, GW16: 0, GW17: 0 | Hume | GW13: 4, GW14: 14, GW15: 4, GW16: 8, GW17: 5 | £3.8m | £4.2m | £0.9m | 6.89 |
| Bassey | GW13: 2, GW14: 0, GW15: 0, GW16: 3, GW17: -1 | Hume | GW13: 4, GW14: 14, GW15: 4, GW16: 8, GW17: 5 | £4.5m | £4.2m | £1.6m | 6.89 |
| Bassey | GW13: 2, GW14: 0, GW15: 0, GW16: 3, GW17: -1 | Mukiele | GW13: 4, GW14: 8, GW15: 3, GW16: 7, GW17: 6 | £4.5m | £5.3m | £0.5m | 5.95 |
| Bassey | GW13: 2, GW14: 0, GW15: 0, GW16: 3, GW17: -1 | Silva | GW13: 9, GW14: 1, GW15: 2, GW16: 10, GW17: 2 | £4.5m | £5.3m | £0.5m | 5.65 |
| Bassey | GW13: 2, GW14: 0, GW15: 0, GW16: 3, GW17: -1 | Muharemović | GW14: 4, GW15: 8, GW16: 6, GW17: 1, GW18: 6 | £4.5m | £5.5m | £0.3m | 5.61 |
| Egan | GW14: 8, GW15: 7, GW16: 0, GW17: 8, GW18: 1 | O'Nien | GW13: 3, GW14: 8, GW15: 8, GW16: 1, GW17: 10 | £3.9m | £3.9m | £1.3m | 4.95 |
| Furlong | GW13: 0, GW14: 0, GW15: 0, GW16: 0, GW17: 0 | O'Nien | GW13: 3, GW14: 8, GW15: 8, GW16: 1, GW17: 10 | £3.8m | £3.9m | £1.2m | 4.95 |
| Bassey | GW13: 2, GW14: 0, GW15: 0, GW16: 3, GW17: -1 | O'Nien | GW13: 3, GW14: 8, GW15: 8, GW16: 1, GW17: 10 | £4.5m | £3.9m | £1.9m | 4.95 |
| Bassey | GW13: 2, GW14: 0, GW15: 0, GW16: 3, GW17: -1 | Jacquet | GW13: 4, GW14: 1, GW15: 8, GW16: 3, GW17: 2 | £4.5m | £5.3m | £0.5m | 4.95 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
