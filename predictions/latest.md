# FPL predictions: 2026-2027, GW16

Last generated: 2026-12-14 06:40 UTC

Data commit: `3ff2ce7bc4f59ed552f15d42a21f26323cd33102`

## Data freshness

**⚠️ Some relevant Premier League fixtures are not complete.**

- GW15: 9/10 fixtures finished. Completed clubs contribute current-season form; HUL, TOT are deferred.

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

XI + captain is measured before autosubs; archived exclusions are omitted from forecast-skill metrics. These frozen forecasts may come from earlier model versions.

## Top 20 players over the last 5 Gameweeks

Ranked by recorded FPL points in GW11–GW15. Average is total divided by recorded Gameweeks, including zero-point weeks. Missing Gameweeks are not treated as zero. Injured and excluded players are included.

| Player | Club | Pos | GW points (oldest to newest) | Total | Average | GWs recorded |
| --- | --- | --- | --- | --- | --- | --- |
| Barnes | NEW | Midfielder | GW11: 7, GW12: 9, GW13: 15, GW14: 2, GW15: 3 | 36 | 7.20 | 5 |
| Wirtz | LIV | Midfielder | GW11: 14, GW12: 7, GW13: 10, GW14: 2, GW15: 3 | 36 | 7.20 | 5 |
| Hill | BOU | Defender | GW11: 14, GW12: 4, GW13: 8, GW14: 1, GW15: 8 | 35 | 7.00 | 5 |
| O.Dango | BRE | Midfielder | GW11: 3, GW12: 14, GW13: 10, GW14: 2, GW15: 6 | 35 | 7.00 | 5 |
| Calvert-Lewin | LEE | Forward | GW11: 9, GW12: 7, GW13: 2, GW14: 13, GW15: 2 | 33 | 6.60 | 5 |
| Mateta | CRY | Forward | GW11: 0, GW12: 0, GW13: 7, GW14: 13, GW15: 13 | 33 | 6.60 | 5 |
| Kelleher | BRE | Goalkeeper | GW11: 6, GW12: 7, GW13: 3, GW14: 5, GW15: 11 | 32 | 6.40 | 5 |
| Lewis-Potter | BRE | Midfielder | GW11: 16, GW12: 3, GW13: 2, GW14: 2, GW15: 9 | 32 | 6.40 | 5 |
| Rudoni | COV | Midfielder | GW11: 10, GW12: 2, GW13: 10, GW14: 8, GW15: 2 | 32 | 6.40 | 5 |
| McBurnie | HUL | Forward | GW11: 13, GW12: 12, GW13: 6, GW14: 0 | 31 | 7.75 | 4 |
| Haaland | MCI | Forward | GW11: 2, GW12: 9, GW13: 8, GW14: 6, GW15: 6 | 31 | 6.20 | 5 |
| Neto | CHE | Midfielder | GW11: 1, GW12: 9, GW13: 4, GW14: 7, GW15: 9 | 30 | 6.00 | 5 |
| Thiaw | NEW | Defender | GW11: 7, GW12: 8, GW13: 5, GW14: 2, GW15: 8 | 30 | 6.00 | 5 |
| Yeremy | CRY | Midfielder | GW11: 12, GW12: 0, GW13: 3, GW14: 12, GW15: 3 | 30 | 6.00 | 5 |
| Alysson | AVL | Midfielder | GW11: 3, GW12: 7, GW13: 1, GW14: 6, GW15: 13 | 30 | 6.00 | 5 |
| Muniz | FUL | Forward | GW11: 8, GW12: 6, GW13: 9, GW14: 4, GW15: 2 | 29 | 5.80 | 5 |
| O'Nien | SUN | Defender | GW11: 6, GW12: 3, GW13: 3, GW14: 8, GW15: 8 | 28 | 5.60 | 5 |
| Gibbs-White | NFO | Midfielder | GW11: 2, GW12: 13, GW13: 8, GW14: 3, GW15: 2 | 28 | 5.60 | 5 |
| Elvedi | LEE | Defender | GW11: 4, GW12: 8, GW13: 1, GW14: 8, GW15: 6 | 27 | 5.40 | 5 |
| Anthony | BRE | Midfielder | GW11: 10, GW12: 3, GW13: 2, GW14: 2, GW15: 10 | 27 | 5.40 | 5 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW16 player forecasts

| Player | Last 5 GW points | Club | Pos | GW16 | GW17 | GW18 | GW19 | GW20 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Haaland | GW11: 2, GW12: 9, GW13: 8, GW14: 6, GW15: 6 | MCI | Forward | 7.81 | 5.49 | 5.69 | 6.27 | 5.69 | 25.10 | 1.59 | high | 5-GW avg pts 6.20; mins 90; xGI 0.92; current GWs 15; fixture Elo diff +221 |
| Groß | GW11: 4, GW12: 2, GW13: 3, GW14: 3, GW15: 10 | BHA | Midfielder | 5.96 | 4.05 | 4.01 | 4.04 | 4.06 | 18.08 | 2.87 | high | 5-GW avg pts 4.40; mins 90; xGI 0.58; current GWs 15; fixture Elo diff +38 |
| Gomez | GW11: 3, GW12: 2, GW13: 3, GW14: 3, GW15: 11 | BHA | Midfielder | 5.23 | 4.12 | 4.24 | 4.12 | 4.13 | 17.69 | 3.54 | high | 5-GW avg pts 4.40; mins 78; xGI 0.50; current GWs 15; fixture Elo diff +38 |
| Gabriel | GW11: 1, GW12: 1, GW13: 2, GW14: 10, GW15: 2 | ARS | Defender | 5.02 | 5.14 | 5.09 | 6.37 | 5.05 | 21.22 | 2.56 | high | 5-GW avg pts 3.20; mins 90; xGI 0.14; current GWs 15; fixture Elo diff +262 |
| Wirtz | GW11: 14, GW12: 7, GW13: 10, GW14: 2, GW15: 3 | LIV | Midfielder | 4.99 | 5.97 | 4.22 | 6.98 | 4.93 | 21.58 | 2.70 | high | 5-GW avg pts 7.20; mins 88; xGI 0.79; current GWs 15; fixture Elo diff +185 |
| Isak | GW11: 5, GW12: 2, GW13: 2, GW14: 2, GW15: 2 | LIV | Forward | 4.94 | 4.82 | 4.35 | 5.65 | 4.59 | 19.46 | 2.09 | high | 5-GW avg pts 2.60; mins 81; xGI 0.63; current GWs 15; fixture Elo diff +185 |
| Gibbs-White | GW11: 2, GW12: 13, GW13: 8, GW14: 3, GW15: 2 | NFO | Midfielder | 4.61 | 3.94 | 3.99 | 4.61 | 7.12 | 18.84 | 2.36 | high | 5-GW avg pts 5.60; mins 90; xGI 0.70; current GWs 15; fixture Elo diff +42 |
| Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | LIV | Defender | 4.57 | 4.29 | 3.51 | 4.33 | 4.57 | 17.01 | 3.27 | high | 5-GW avg pts 4.60; mins 90; xGI 0.13; current GWs 15; fixture Elo diff +185 |
| Szoboszlai | GW11: 9, GW12: 10, GW13: 2, GW14: 2, GW15: 3 | LIV | Midfielder | 4.50 | 5.25 | 3.92 | 5.53 | 4.46 | 18.92 | 2.74 | high | 5-GW avg pts 5.20; mins 90; xGI 0.45; current GWs 15; fixture Elo diff +185 |
| Anderson | GW11: 10, GW12: 2, GW13: 3, GW14: 1, GW15: 8 | MCI | Midfielder | 4.44 | 3.77 | 4.08 | 4.23 | 4.08 | 16.51 | 2.66 | high | 5-GW avg pts 4.80; mins 87; xGI 0.26; current GWs 15; fixture Elo diff +221 |
| Doku | GW11: 2, GW12: 2, GW13: 6, GW14: 1, GW15: 5 | MCI | Midfielder | 4.42 | 3.73 | 3.87 | 4.24 | 3.87 | 16.16 | 2.18 | high | 5-GW avg pts 3.20; mins 70; xGI 0.19; current GWs 15; fixture Elo diff +221 |
| Calvert-Lewin | GW11: 9, GW12: 7, GW13: 2, GW14: 13, GW15: 2 | LEE | Forward | 4.41 | 3.40 | 4.60 | 4.42 | 3.40 | 16.28 | 2.54 | high | 5-GW avg pts 6.60; mins 87; xGI 0.74; current GWs 15; fixture Elo diff -11 |
| Thiago | GW11: 0, GW12: 0, GW13: 0, GW14: 9, GW15: 2 | BRE | Forward | 4.40 | 4.63 | 4.66 | 4.55 | 2.96 | 17.26 | 2.24 | high | 5-GW avg pts 2.20; mins 36; xGI 0.36; current GWs 15; fixture Elo diff +35 |
| Mateta | GW11: 0, GW12: 0, GW13: 7, GW14: 13, GW15: 13 | CRY | Forward | 4.30 | 3.33 | 4.16 | 3.70 | 4.14 | 15.70 | 2.45 | high | 5-GW avg pts 6.60; mins 47; xGI 0.59; current GWs 15; fixture Elo diff -64 |
| Havertz | GW11: 5, GW12: 8, GW13: 1, GW14: 2, GW15: 6 | ARS | Forward | 4.18 | 3.97 | 3.97 | 4.36 | 4.12 | 16.45 | 2.22 | high | 5-GW avg pts 4.40; mins 65; xGI 0.38; current GWs 15; fixture Elo diff +262 |
| Hill | GW11: 14, GW12: 4, GW13: 8, GW14: 1, GW15: 8 | BOU | Defender | 4.18 | 3.99 | 3.99 | 3.74 | 3.57 | 15.72 | 2.66 | high | 5-GW avg pts 7.00; mins 90; xGI 0.16; current GWs 15; fixture Elo diff +71 |
| Palmer | GW11: 2, GW12: 2, GW13: 2, GW14: 5, GW15: 7 | CHE | Midfielder | 4.18 | 4.71 | 4.71 | 4.24 | 3.86 | 17.48 | 1.84 | high | 5-GW avg pts 3.60; mins 88; xGI 0.31; current GWs 15; fixture Elo diff +58 |
| Evanilson | GW11: 6, GW12: 7, GW13: 2, GW14: 2, GW15: 2 | BOU | Forward | 4.10 | 3.58 | 3.61 | 3.51 | 3.38 | 14.70 | 2.19 | high | 5-GW avg pts 3.80; mins 83; xGI 0.39; current GWs 15; fixture Elo diff +71 |
| Dewsbury-Hall | GW11: 2, GW12: 6, GW13: 1, GW14: 10, GW15: 2 | EVE | Midfielder | 4.06 | 4.41 | 3.25 | 4.04 | 3.60 | 15.62 | 2.33 | high | 5-GW avg pts 4.20; mins 85; xGI 0.34; current GWs 15; fixture Elo diff -46 |
| Ødegaard | GW11: 5, GW12: 1, GW13: 2, GW14: 2, GW15: 15 | ARS | Midfielder | 4.05 | 4.05 | 4.00 | 4.68 | 4.08 | 16.62 | 2.52 | high | 5-GW avg pts 5.00; mins 78; xGI 0.50; current GWs 15; fixture Elo diff +262 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.8m**. Total available funds: **£99.1m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.0m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW11: 1, GW12: 1, GW13: 2, GW14: 10, GW15: 2 | ARS | Defender | £8.3m | 21.22 | GW16, GW17, GW18, GW19, GW20 | — | GW19 |
| Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | LIV | Defender | £5.2m | 17.01 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Ajayi | GW10: 6, GW11: 6, GW12: 3, GW13: 4, GW14: 8 | HUL | Defender | £4.2m | 14.54 | GW17, GW18, GW20 | — | — |
| O'Nien | GW11: 6, GW12: 3, GW13: 3, GW14: 8, GW15: 8 | SUN | Defender | £3.9m | 14.28 | GW16, GW19 | — | — |
| Amenda | GW11: 0, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | COV | Defender | £3.8m | 0.84 | Bench | — | — |
| Haaland | GW11: 2, GW12: 9, GW13: 8, GW14: 6, GW15: 6 | MCI | Forward | £15.8m | 25.10 | GW16, GW17, GW18, GW19, GW20 | GW16, GW18 | GW17, GW20 |
| Isak | GW11: 5, GW12: 2, GW13: 2, GW14: 2, GW15: 2 | LIV | Forward | £9.3m | 19.46 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Kusi-Asare | GW11: 0, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | FUL | Forward | £4.2m | 0.35 | Bench | — | — |
| Verbruggen | GW11: 2, GW12: 2, GW13: 10, GW14: 9, GW15: 2 | BHA | Goalkeeper | £4.9m | 14.05 | GW16, GW18, GW20 | — | — |
| Roefs | GW11: 11, GW12: 1, GW13: 2, GW14: 9, GW15: 1 | SUN | Goalkeeper | £4.8m | 13.82 | GW17, GW19 | — | — |
| Wirtz | GW11: 14, GW12: 7, GW13: 10, GW14: 2, GW15: 3 | LIV | Midfielder | £8.0m | 21.58 | GW16, GW17, GW18, GW19, GW20 | GW17, GW19 | — |
| Gibbs-White | GW11: 2, GW12: 13, GW13: 8, GW14: 3, GW15: 2 | NFO | Midfielder | £8.0m | 18.84 | GW16, GW17, GW18, GW19, GW20 | GW20 | — |
| Rogers | GW11: 5, GW12: 2, GW13: 2, GW14: 3, GW15: 10 | CHE | Midfielder | £8.0m | 18.15 | GW16, GW17, GW18, GW19, GW20 | — | GW18 |
| Groß | GW11: 4, GW12: 2, GW13: 3, GW14: 3, GW15: 10 | BHA | Midfielder | £6.3m | 18.08 | GW16, GW17, GW18, GW19, GW20 | — | GW16 |
| Gomez | GW11: 3, GW12: 2, GW13: 3, GW14: 3, GW15: 11 | BHA | Midfielder | £5.0m | 17.69 | GW16, GW17, GW18, GW19, GW20 | — | — |

Squad cost: £99.7m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW11: 1, GW12: 1, GW13: 2, GW14: 10, GW15: 2 | ARS | Defender | £8.3m | 21.22 | GW16, GW17, GW18, GW19, GW20 | GW16 | GW18, GW19, GW20 |
| Branthwaite | GW11: 2, GW12: 4, GW13: 3, GW14: 6, GW15: 3 | EVE | Defender | £5.5m | 13.64 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Egan | GW10: 2, GW11: 0, GW12: 0, GW13: 0, GW14: 8 | HUL | Defender | £3.9m | 9.65 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | FUL | Defender | £4.5m | 7.86 | Bench | — | — |
| Furlong | GW11: 1, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | IPS | Defender | £3.9m | 0.00 | Bench | — | — |
| Isak | GW11: 5, GW12: 2, GW13: 2, GW14: 2, GW15: 2 | LIV | Forward | £9.3m | 19.46 | GW16, GW17, GW18, GW19, GW20 | — | — |
| N.Jackson | GW11: 2, GW12: 2, GW13: 2, GW14: 1, GW15: 20 | AVL | Forward | £7.1m | 16.95 | GW16, GW17, GW18, GW20 | — | — |
| Havertz | GW11: 5, GW12: 8, GW13: 1, GW14: 2, GW15: 6 | ARS | Forward | £7.4m | 16.45 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Horníček | GW11: 1, GW12: 11, GW13: 2, GW14: 2, GW15: 6 | NEW | Goalkeeper | £5.0m | 12.12 | GW16, GW18, GW19, GW20 | — | — |
| Leno | GW11: 2, GW12: 2, GW13: 1, GW14: 2, GW15: 1 | FUL | Goalkeeper | £4.5m | 11.50 | GW17 | — | — |
| Wirtz | GW11: 14, GW12: 7, GW13: 10, GW14: 2, GW15: 3 | LIV | Midfielder | £8.0m | 21.58 | GW16, GW17, GW18, GW19, GW20 | GW17, GW19 | GW16 |
| Gibbs-White | GW11: 2, GW12: 13, GW13: 8, GW14: 3, GW15: 2 | NFO | Midfielder | £8.0m | 18.84 | GW16, GW18, GW19, GW20 | GW20 | — |
| Rogers | GW11: 5, GW12: 2, GW13: 2, GW14: 3, GW15: 10 | CHE | Midfielder | £8.0m | 18.15 | GW16, GW17, GW18, GW19 | GW18 | GW17 |
| Rice | GW11: 3, GW12: 0, GW13: 1, GW14: 7, GW15: 2 | ARS | Midfielder | £7.4m | 16.17 | GW16, GW17, GW19, GW20 | — | — |
| Mbeumo | GW11: 1, GW12: 1, GW13: 4, GW14: 2, GW15: 6 | MUN | Midfielder | £7.6m | 15.64 | GW17, GW18, GW19, GW20 | — | — |

Squad cost: £98.4m.

## One-transfer recommendation

**Egan → Jacquet** (projected weighted XI+captain gain 7.37).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Egan | GW10: 2, GW11: 0, GW12: 0, GW13: 0, GW14: 8 | Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | £3.9m | £5.2m | £0.0m | 7.37 |
| Furlong | GW11: 1, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | £3.9m | £5.2m | £0.0m | 7.37 |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | £4.5m | £5.2m | £0.6m | 7.37 |
| Egan | GW10: 2, GW11: 0, GW12: 0, GW13: 0, GW14: 8 | Silva | GW11: 8, GW12: 4, GW13: 9, GW14: 1, GW15: 2 | £3.9m | £5.2m | £0.0m | 5.25 |
| Furlong | GW11: 1, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | Silva | GW11: 8, GW12: 4, GW13: 9, GW14: 1, GW15: 2 | £3.9m | £5.2m | £0.0m | 5.25 |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | Silva | GW11: 8, GW12: 4, GW13: 9, GW14: 1, GW15: 2 | £4.5m | £5.2m | £0.6m | 5.25 |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | Mukiele | GW11: 8, GW12: 1, GW13: 4, GW14: 8, GW15: 3 | £4.5m | £5.3m | £0.5m | 5.22 |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | Muharemović | GW11: 2, GW12: 8, GW13: 1, GW14: 4, GW15: 8 | £4.5m | £5.3m | £0.5m | 5.15 |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | De Cuyper | GW11: 1, GW12: 2, GW13: 5, GW14: 6, GW15: 2 | £4.5m | £5.7m | £0.1m | 4.93 |
| Egan | GW10: 2, GW11: 0, GW12: 0, GW13: 0, GW14: 8 | Ajayi | GW10: 6, GW11: 6, GW12: 3, GW13: 4, GW14: 8 | £3.9m | £4.2m | £1.0m | 4.90 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
