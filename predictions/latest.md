# FPL predictions: 2026-2027, GW20

Last generated: 2027-01-02 06:58 UTC

Data commit: `1b3d103a150f4937f17a6058a2b70b02e20e478a`

## Data freshness

**⚠️ Some relevant Premier League fixtures are not complete.**

- GW19: 1/10 fixtures finished. Completed clubs contribute current-season form; ARS, AVL, BHA, BOU, BRE, CHE, COV, CRY, FUL, HUL, IPS, LIV, MCI, MUN, NEW, NFO, SUN, TOT are deferred.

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
| 18 | 1.205 | 2.280 | 0.710 | 5.35 | 1.89 | 84 | 56 |

XI + captain is measured before autosubs; archived exclusions are omitted from forecast-skill metrics. These frozen forecasts may come from earlier model versions.

## Top 20 players over the last 5 Gameweeks

Ranked by recorded FPL points in GW15–GW19. Average is total divided by recorded Gameweeks, including zero-point weeks. Missing Gameweeks are not treated as zero. Injured and excluded players are included.

| Player | Club | Pos | GW points (oldest to newest) | Total | Average | GWs recorded |
| --- | --- | --- | --- | --- | --- | --- |
| Barnes | NEW | Midfielder | GW15: 3, GW16: 18, GW17: 2, GW18: 15 | 38 | 9.50 | 4 |
| Manzambi | AVL | Midfielder | GW15: 11, GW16: 11, GW17: 8, GW18: 4 | 34 | 8.50 | 4 |
| Rashford | MUN | Midfielder | GW15: 4, GW16: 4, GW17: 11, GW18: 14 | 33 | 8.25 | 4 |
| Calvert-Lewin | LEE | Forward | GW15: 2, GW16: 11, GW17: 2, GW18: 6, GW19: 12 | 33 | 6.60 | 5 |
| Haaland | MCI | Forward | GW15: 6, GW16: 13, GW17: 12, GW18: 2 | 33 | 8.25 | 4 |
| Rogers | CHE | Midfielder | GW15: 10, GW16: 2, GW17: 5, GW18: 16 | 33 | 8.25 | 4 |
| N.Jackson | AVL | Forward | GW15: 20, GW16: 2, GW17: 9, GW18: 2 | 33 | 8.25 | 4 |
| B.Fernandes | MUN | Midfielder | GW15: 3, GW16: 15, GW17: 6, GW18: 8 | 32 | 8.00 | 4 |
| Gomez | BHA | Midfielder | GW15: 11, GW16: 16, GW17: 2, GW18: 3 | 32 | 8.00 | 4 |
| Elvedi | LEE | Defender | GW15: 6, GW16: 5, GW17: 3, GW18: 14, GW19: 2 | 30 | 6.00 | 5 |
| Kostoulas | BHA | Forward | GW15: 8, GW16: 2, GW17: 11, GW18: 8 | 29 | 7.25 | 4 |
| Alysson | AVL | Midfielder | GW15: 13, GW16: 15, GW17: 0, GW18: 1 | 29 | 7.25 | 4 |
| Havertz | ARS | Forward | GW15: 6, GW16: 8, GW17: 9, GW18: 5 | 28 | 7.00 | 4 |
| Tzolis | ARS | Midfielder | GW15: 9, GW16: 6, GW17: 3, GW18: 10 | 28 | 7.00 | 4 |
| Delap | NFO | Forward | GW15: 11, GW16: 9, GW17: 1, GW18: 7 | 28 | 7.00 | 4 |
| De Cuyper | BHA | Defender | GW15: 2, GW16: 14, GW17: 10, GW18: 2 | 28 | 7.00 | 4 |
| Osorio | CRY | Midfielder | GW15: 11, GW16: 13, GW17: 1, GW18: 3 | 28 | 7.00 | 4 |
| J.Murphy | NEW | Midfielder | GW15: 11, GW16: 5, GW17: 9, GW18: 2 | 27 | 6.75 | 4 |
| Longstaff | LEE | Midfielder | GW15: 2, GW16: 2, GW17: 2, GW18: 11, GW19: 10 | 27 | 5.40 | 5 |
| Ødegaard | ARS | Midfielder | GW15: 15, GW16: 2, GW17: 6, GW18: 4 | 27 | 6.75 | 4 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW20 player forecasts

| Player | Last 5 GW points | Club | Pos | GW20 | GW21 | GW22 | GW23 | GW24 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gibbs-White | GW14: 3, GW15: 2, GW16: 2, GW17: 2, GW18: 9 | NFO | Midfielder | 7.54 | 4.37 | 5.43 | 5.26 | 5.68 | 22.90 | 2.90 | high | 5-GW avg pts 3.60; mins 90; xGI 0.64; current GWs 18; fixture Elo diff +13 |
| Wirtz | GW14: 2, GW15: 3, GW16: 6, GW17: 1, GW18: 16 | LIV | Midfielder | 6.04 | 6.25 | 5.78 | 6.25 | 4.70 | 23.47 | 2.86 | high | 5-GW avg pts 5.60; mins 74; xGI 0.67; current GWs 18; fixture Elo diff +46 |
| B.Fernandes | GW14: 16, GW15: 3, GW16: 15, GW17: 6, GW18: 8 | MUN | Midfielder | 5.56 | 5.01 | 5.75 | 4.80 | 5.58 | 21.38 | 1.81 | high | 5-GW avg pts 9.60; mins 90; xGI 0.99; current GWs 18; fixture Elo diff +48 |
| Haaland | GW14: 6, GW15: 6, GW16: 13, GW17: 12, GW18: 2 | MCI | Forward | 5.43 | 5.63 | 5.05 | 3.76 | 5.35 | 20.37 | 1.28 | high | 5-GW avg pts 7.80; mins 90; xGI 0.98; current GWs 18; fixture Elo diff +103 |
| Szoboszlai | GW14: 2, GW15: 3, GW16: 2, GW17: 10, GW18: 11 | LIV | Midfielder | 5.11 | 5.22 | 5.31 | 5.22 | 4.50 | 20.41 | 2.96 | high | 5-GW avg pts 5.60; mins 87; xGI 0.56; current GWs 18; fixture Elo diff +46 |
| Neto | GW14: 7, GW15: 9, GW16: 2, GW17: 2, GW18: 3 | CHE | Midfielder | 4.69 | 4.94 | 4.67 | 5.34 | 4.41 | 19.25 | 2.92 | high | 5-GW avg pts 4.60; mins 87; xGI 0.49; current GWs 18; fixture Elo diff +16 |
| Rogers | GW14: 3, GW15: 10, GW16: 2, GW17: 5, GW18: 16 | CHE | Midfielder | 4.60 | 5.87 | 4.60 | 5.81 | 4.21 | 20.16 | 2.46 | high | 5-GW avg pts 7.20; mins 90; xGI 0.26; current GWs 18; fixture Elo diff +16 |
| De Cuyper | GW14: 6, GW15: 2, GW16: 14, GW17: 10, GW18: 2 | BHA | Defender | 4.57 | 4.23 | 4.38 | 4.23 | 5.50 | 18.14 | 3.07 | high | 5-GW avg pts 6.80; mins 78; xGI 0.50; current GWs 18; fixture Elo diff +32 |
| Delap | GW14: 0, GW15: 11, GW16: 9, GW17: 1, GW18: 7 | NFO | Forward | 4.56 | 2.90 | 3.72 | 3.57 | 3.84 | 14.95 | 2.77 | high | 5-GW avg pts 5.60; mins 66; xGI 0.47; current GWs 18; fixture Elo diff +13 |
| Gabriel | GW14: 10, GW15: 2, GW16: 3, GW17: 2, GW18: 2 | ARS | Defender | 4.55 | 5.05 | 4.57 | 3.78 | 4.56 | 18.13 | 2.16 | high | 5-GW avg pts 3.80; mins 90; xGI 0.06; current GWs 18; fixture Elo diff +246 |
| Groß | GW14: 3, GW15: 10, GW16: 8, GW17: 3, GW18: 5 | BHA | Midfielder | 4.50 | 4.08 | 3.84 | 4.08 | 6.57 | 18.05 | 2.82 | high | 5-GW avg pts 5.80; mins 90; xGI 0.70; current GWs 18; fixture Elo diff +32 |
| Isak | GW14: 2, GW15: 2, GW16: 2, GW17: 2, GW18: 2 | LIV | Forward | 4.47 | 3.60 | 3.47 | 3.60 | 2.81 | 14.69 | 1.63 | high | 5-GW avg pts 2.00; mins 78; xGI 0.61; current GWs 18; fixture Elo diff +46 |
| Havertz | GW14: 2, GW15: 6, GW16: 8, GW17: 9, GW18: 5 | ARS | Forward | 4.38 | 5.12 | 4.38 | 3.96 | 4.33 | 17.86 | 2.35 | high | 5-GW avg pts 6.00; mins 78; xGI 0.51; current GWs 18; fixture Elo diff +246 |
| McGinn | GW14: 2, GW15: 6, GW16: 2, GW17: 3, GW18: 14 | AVL | Midfielder | 4.37 | 4.71 | 4.68 | 5.70 | 5.03 | 19.35 | 3.65 | high | 5-GW avg pts 5.40; mins 87; xGI 0.47; current GWs 18; fixture Elo diff +139 |
| Gomez | GW14: 3, GW15: 11, GW16: 16, GW17: 2, GW18: 3 | BHA | Midfielder | 4.33 | 3.99 | 3.90 | 3.99 | 5.66 | 17.23 | 3.38 | high | 5-GW avg pts 7.00; mins 79; xGI 0.44; current GWs 18; fixture Elo diff +32 |
| Palmer | GW14: 5, GW15: 7, GW16: 1, GW17: 6, GW18: 3 | CHE | Midfielder | 4.30 | 4.87 | 4.30 | 5.06 | 4.30 | 18.25 | 1.92 | high | 5-GW avg pts 4.40; mins 74; xGI 0.39; current GWs 18; fixture Elo diff +16 |
| Kluivert | GW14: 2, GW15: 5, GW16: 2, GW17: 2, GW18: 14 | BOU | Midfielder | 4.27 | 4.76 | 4.42 | 4.63 | 4.22 | 17.86 | 3.03 | high | 5-GW avg pts 5.00; mins 79; xGI 0.57; current GWs 18; fixture Elo diff +89 |
| Anderson | GW14: 1, GW15: 8, GW16: 5, GW17: 4, GW18: 3 | MCI | Midfielder | 4.24 | 4.83 | 4.18 | 3.84 | 4.52 | 17.33 | 2.79 | high | 5-GW avg pts 4.20; mins 88; xGI 0.22; current GWs 18; fixture Elo diff +103 |
| Ødegaard | GW14: 2, GW15: 15, GW16: 2, GW17: 6, GW18: 4 | ARS | Midfielder | 4.20 | 4.46 | 4.20 | 3.77 | 4.14 | 16.70 | 2.42 | high | 5-GW avg pts 5.80; mins 83; xGI 0.46; current GWs 18; fixture Elo diff +246 |
| Rice | GW14: 7, GW15: 2, GW16: 4, GW17: 2, GW18: 2 | ARS | Midfielder | 4.19 | 4.56 | 4.21 | 3.51 | 4.17 | 16.61 | 2.24 | high | 5-GW avg pts 3.40; mins 89; xGI 0.18; current GWs 18; fixture Elo diff +246 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.7m**. Total available funds: **£99.0m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.2m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| De Cuyper | GW14: 6, GW15: 2, GW16: 14, GW17: 10, GW18: 2 | BHA | Defender | £5.9m | 18.14 | GW20, GW21, GW22, GW23, GW24 | — | — |
| Gabriel | GW14: 10, GW15: 2, GW16: 3, GW17: 2, GW18: 2 | ARS | Defender | £8.4m | 18.13 | GW20, GW21, GW22, GW24 | — | — |
| Silva | GW14: 1, GW15: 2, GW16: 10, GW17: 2, GW18: 9 | BOU | Defender | £5.3m | 16.45 | GW21, GW23 | — | — |
| Hume | GW14: 14, GW15: 4, GW16: 8, GW17: 5, GW18: 1 | SUN | Defender | £4.2m | 16.31 | GW22, GW23 | — | — |
| Pedro Porro | GW14: 2, GW15: 0, GW16: 1, GW17: 5, GW18: 1 | TOT | Defender | £5.3m | 15.80 | GW20, GW23, GW24 | — | — |
| Thiago | GW14: 9, GW15: 2, GW16: 5, GW17: 2, GW18: 15 | BRE | Forward | £8.0m | 19.19 | GW21, GW22, GW23, GW24 | — | GW21 |
| Havertz | GW14: 2, GW15: 6, GW16: 8, GW17: 9, GW18: 5 | ARS | Forward | £7.6m | 17.86 | GW20, GW21, GW22, GW24 | — | — |
| Delap | GW14: 0, GW15: 11, GW16: 9, GW17: 1, GW18: 7 | NFO | Forward | £5.4m | 14.95 | GW20 | — | — |
| Kinsky | GW14: 3, GW15: 0, GW16: 2, GW17: 10, GW18: 3 | TOT | Goalkeeper | £4.5m | 14.62 | GW20, GW22, GW23, GW24 | — | — |
| Petrović | GW14: 1, GW15: 1, GW16: 2, GW17: 3, GW18: 6 | BOU | Goalkeeper | £4.5m | 13.40 | GW21 | — | — |
| Wirtz | GW14: 2, GW15: 3, GW16: 6, GW17: 1, GW18: 16 | LIV | Midfielder | £8.2m | 23.47 | GW20, GW21, GW22, GW23, GW24 | GW21, GW22, GW23 | GW20 |
| Gibbs-White | GW14: 3, GW15: 2, GW16: 2, GW17: 2, GW18: 9 | NFO | Midfielder | £7.9m | 22.90 | GW20, GW21, GW22, GW23, GW24 | GW20, GW24 | — |
| B.Fernandes | GW14: 16, GW15: 3, GW16: 15, GW17: 6, GW18: 8 | MUN | Midfielder | £11.8m | 21.38 | GW20, GW21, GW22, GW23, GW24 | — | GW22, GW24 |
| Szoboszlai | GW14: 2, GW15: 3, GW16: 2, GW17: 10, GW18: 11 | LIV | Midfielder | £6.9m | 20.41 | GW20, GW21, GW22, GW23, GW24 | — | — |
| McGinn | GW14: 2, GW15: 6, GW16: 2, GW17: 3, GW18: 14 | AVL | Midfielder | £5.3m | 19.35 | GW20, GW21, GW22, GW23, GW24 | — | GW23 |

Squad cost: £99.2m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW14: 10, GW15: 2, GW16: 3, GW17: 2, GW18: 2 | ARS | Defender | £8.4m | 18.13 | GW20, GW21, GW22, GW23, GW24 | — | — |
| Egan | GW14: 8, GW15: 7, GW16: 0, GW17: 8, GW18: 1 | HUL | Defender | £3.9m | 11.17 | GW20, GW21, GW22, GW23, GW24 | — | — |
| Bassey | GW14: 0, GW15: 0, GW16: 3, GW17: -1, GW18: 7 | FUL | Defender | £4.5m | 9.46 | GW20, GW21, GW22, GW23, GW24 | — | — |
| Branthwaite | GW15: 3, GW16: 3, GW17: 3, GW18: 6, GW19: 0 | EVE | Defender | £5.5m | 4.28 | Bench | — | — |
| Furlong | GW14: 0, GW15: 0, GW16: 0, GW17: 0, GW18: 0 | IPS | Defender | £3.8m | 0.00 | Bench | — | — |
| Havertz | GW14: 2, GW15: 6, GW16: 8, GW17: 9, GW18: 5 | ARS | Forward | £7.6m | 17.86 | GW20, GW21, GW22, GW23, GW24 | — | — |
| N.Jackson | GW14: 1, GW15: 20, GW16: 2, GW17: 9, GW18: 2 | AVL | Forward | £7.0m | 15.68 | GW21, GW22, GW23, GW24 | — | — |
| Isak | GW14: 2, GW15: 2, GW16: 2, GW17: 2, GW18: 2 | LIV | Forward | £9.0m | 14.69 | GW20, GW23 | — | — |
| Horníček | GW14: 2, GW15: 6, GW16: 2, GW17: 2, GW18: 3 | NEW | Goalkeeper | £5.0m | 12.43 | GW20, GW21, GW22, GW23, GW24 | — | — |
| Leno | GW14: 2, GW15: 1, GW16: 7, GW17: 1, GW18: 2 | FUL | Goalkeeper | £4.5m | 9.65 | Bench | — | — |
| Wirtz | GW14: 2, GW15: 3, GW16: 6, GW17: 1, GW18: 16 | LIV | Midfielder | £8.2m | 23.47 | GW20, GW21, GW22, GW23, GW24 | GW21, GW22, GW23 | GW20, GW24 |
| Gibbs-White | GW14: 3, GW15: 2, GW16: 2, GW17: 2, GW18: 9 | NFO | Midfielder | £7.9m | 22.90 | GW20, GW21, GW22, GW23, GW24 | GW20, GW24 | GW22 |
| Rogers | GW14: 3, GW15: 10, GW16: 2, GW17: 5, GW18: 16 | CHE | Midfielder | £8.2m | 20.16 | GW20, GW21, GW22, GW23, GW24 | — | GW21, GW23 |
| Rice | GW14: 7, GW15: 2, GW16: 4, GW17: 2, GW18: 2 | ARS | Midfielder | £7.4m | 16.61 | GW20, GW21, GW22, GW24 | — | — |
| Mbeumo | GW14: 2, GW15: 6, GW16: 2, GW17: 3, GW18: 5 | MUN | Midfielder | £7.5m | 14.57 | GW20, GW21, GW22, GW23, GW24 | — | — |

Squad cost: £98.4m.

## One-transfer recommendation

**Branthwaite → De Cuyper** (projected weighted XI+captain gain 8.83).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Branthwaite | GW15: 3, GW16: 3, GW17: 3, GW18: 6, GW19: 0 | De Cuyper | GW14: 6, GW15: 2, GW16: 14, GW17: 10, GW18: 2 | £5.5m | £5.9m | £0.9m | 8.83 |
| Branthwaite | GW15: 3, GW16: 3, GW17: 3, GW18: 6, GW19: 0 | Silva | GW14: 1, GW15: 2, GW16: 10, GW17: 2, GW18: 9 | £5.5m | £5.3m | £1.5m | 7.14 |
| Furlong | GW14: 0, GW15: 0, GW16: 0, GW17: 0, GW18: 0 | Hume | GW14: 14, GW15: 4, GW16: 8, GW17: 5, GW18: 1 | £3.8m | £4.2m | £0.9m | 7.00 |
| Branthwaite | GW15: 3, GW16: 3, GW17: 3, GW18: 6, GW19: 0 | Hume | GW14: 14, GW15: 4, GW16: 8, GW17: 5, GW18: 1 | £5.5m | £4.2m | £2.6m | 7.00 |
| Bassey | GW14: 0, GW15: 0, GW16: 3, GW17: -1, GW18: 7 | Silva | GW14: 1, GW15: 2, GW16: 10, GW17: 2, GW18: 9 | £4.5m | £5.3m | £0.5m | 6.99 |
| Bassey | GW14: 0, GW15: 0, GW16: 3, GW17: -1, GW18: 7 | Hume | GW14: 14, GW15: 4, GW16: 8, GW17: 5, GW18: 1 | £4.5m | £4.2m | £1.6m | 6.85 |
| Branthwaite | GW15: 3, GW16: 3, GW17: 3, GW18: 6, GW19: 0 | Pedro Porro | GW14: 2, GW15: 0, GW16: 1, GW17: 5, GW18: 1 | £5.5m | £5.3m | £1.5m | 6.49 |
| Bassey | GW14: 0, GW15: 0, GW16: 3, GW17: -1, GW18: 7 | Pedro Porro | GW14: 2, GW15: 0, GW16: 1, GW17: 5, GW18: 1 | £4.5m | £5.3m | £0.5m | 6.34 |
| Mbeumo | GW14: 2, GW15: 6, GW16: 2, GW17: 3, GW18: 5 | Szoboszlai | GW14: 2, GW15: 3, GW16: 2, GW17: 10, GW18: 11 | £7.5m | £6.9m | £1.9m | 5.84 |
| Branthwaite | GW15: 3, GW16: 3, GW17: 3, GW18: 6, GW19: 0 | Vuskovic | GW14: 9, GW15: 4, GW16: 6, GW17: 8, GW18: 4 | £5.5m | £5.7m | £1.1m | 5.78 |

## GW20 decision review

Raw forecasts remain unchanged. Close calls are review candidates, not validated overrides.
Projected bench: 7.47; gross Bench Boost total: 63.00 (before autosubs).
Bench order (reserve keeper first): Leno, N.Jackson, Branthwaite, Furlong

Check minutes/availability: Branthwaite, Furlong

- Start N.Jackson instead of Mbeumo: 0.01 projected XI cost. Close forecast; check team news and role.
- Start Leno instead of Horníček: 0.26 projected XI cost. Close forecast; check team news and role.
- Captain alternative Wirtz: 1.50 projected points behind. Close forecast; compare role and news.
- Captain alternative Rogers: 2.93 projected points behind. Close forecast; compare role and news.
- Captain alternative Gabriel: 2.99 projected points behind. Close forecast; compare role and news.
- Captain alternative Isak: 3.07 projected points behind. Close forecast; compare role and news.

Funding option: Branthwaite → Hume, £2.6m bank, +7.00 weighted XI gain.

Bench Boost option: Furlong → Hume, +3.74 projected full-15 plus captain gain.

Conditional two-week route: GW20 Branthwaite → De Cuyper; GW21 Isak → Thiago. +13.41 weighted XI gain, £1.9m bank. Bounded shortlist, fixed prices, before hits.

Check free transfers, chip availability, fixtures and late team news before confirming. Rolling is an option; gains are before hits.

## Limits

Predictions are estimates, not guarantees. Bench Boost totals are illustrative; other chips, transfer hits, price-change forecasts, or recursive future form.
