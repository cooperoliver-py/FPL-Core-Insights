# FPL predictions: 2026-2027, GW16

Last generated: 2026-12-13 13:46 UTC

Data commit: `b70610887a48673ab5edddc305a43a9d0d29c458`

## Data freshness

**⚠️ Some relevant Premier League fixtures are not complete.**

- GW15: 4/10 fixtures finished. Completed clubs contribute current-season form; ARS, AVL, BHA, BOU, COV, CRY, EVE, HUL, MUN, NFO, SUN, TOT are deferred.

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
| O.Dango | BRE | Midfielder | GW11: 3, GW12: 14, GW13: 10, GW14: 2, GW15: 6 | 35 | 7.00 | 5 |
| Calvert-Lewin | LEE | Forward | GW11: 9, GW12: 7, GW13: 2, GW14: 13, GW15: 2 | 33 | 6.60 | 5 |
| Lewis-Potter | BRE | Midfielder | GW11: 16, GW12: 3, GW13: 2, GW14: 2, GW15: 10 | 33 | 6.60 | 5 |
| Kelleher | BRE | Goalkeeper | GW11: 6, GW12: 7, GW13: 3, GW14: 5, GW15: 11 | 32 | 6.40 | 5 |
| McBurnie | HUL | Forward | GW11: 13, GW12: 12, GW13: 6, GW14: 0 | 31 | 7.75 | 4 |
| Haaland | MCI | Forward | GW11: 2, GW12: 9, GW13: 8, GW14: 6, GW15: 6 | 31 | 6.20 | 5 |
| Neto | CHE | Midfielder | GW11: 1, GW12: 9, GW13: 4, GW14: 7, GW15: 9 | 30 | 6.00 | 5 |
| Thiaw | NEW | Defender | GW11: 7, GW12: 8, GW13: 5, GW14: 2, GW15: 8 | 30 | 6.00 | 5 |
| Rudoni | COV | Midfielder | GW11: 10, GW12: 2, GW13: 10, GW14: 8 | 30 | 7.50 | 4 |
| Muniz | FUL | Forward | GW11: 8, GW12: 6, GW13: 9, GW14: 4, GW15: 2 | 29 | 5.80 | 5 |
| Elvedi | LEE | Defender | GW11: 4, GW12: 8, GW13: 1, GW14: 8, GW15: 6 | 27 | 5.40 | 5 |
| Anthony | BRE | Midfielder | GW11: 10, GW12: 3, GW13: 2, GW14: 2, GW15: 10 | 27 | 5.40 | 5 |
| Hill | BOU | Defender | GW11: 14, GW12: 4, GW13: 8, GW14: 1 | 27 | 6.75 | 4 |
| Yeremy | CRY | Midfielder | GW11: 12, GW12: 0, GW13: 3, GW14: 12 | 27 | 6.75 | 4 |
| Emegha | CHE | Forward | GW11: 8, GW12: 12, GW13: 2, GW14: 4, GW15: 1 | 27 | 5.40 | 5 |
| Longstaff | LEE | Midfielder | GW11: 1, GW12: 19, GW13: 1, GW14: 3, GW15: 2 | 26 | 5.20 | 5 |
| Gibbs-White | NFO | Midfielder | GW11: 2, GW12: 13, GW13: 8, GW14: 3 | 26 | 6.50 | 4 |
| Szoboszlai | LIV | Midfielder | GW11: 9, GW12: 10, GW13: 2, GW14: 2, GW15: 3 | 26 | 5.20 | 5 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW16 player forecasts

| Player | Last 5 GW points | Club | Pos | GW16 | GW17 | GW18 | GW19 | GW20 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Haaland | GW11: 2, GW12: 9, GW13: 8, GW14: 6, GW15: 6 | MCI | Forward | 7.81 | 5.49 | 5.69 | 6.27 | 5.69 | 25.10 | 1.59 | high | 5-GW avg pts 6.20; mins 90; xGI 0.92; current GWs 15; fixture Elo diff +221 |
| Groß | GW10: 10, GW11: 4, GW12: 2, GW13: 3, GW14: 3 | BHA | Midfielder | 5.99 | 4.18 | 4.17 | 4.20 | 4.22 | 18.55 | 2.94 | high | 5-GW avg pts 4.40; mins 90; xGI 0.71; current GWs 14; fixture Elo diff +38 |
| Gabriel | GW10: 8, GW11: 1, GW12: 1, GW13: 2, GW14: 10 | ARS | Defender | 5.41 | 5.53 | 5.48 | 6.87 | 5.48 | 22.87 | 2.76 | high | 5-GW avg pts 4.40; mins 90; xGI 0.14; current GWs 14; fixture Elo diff +262 |
| Wirtz | GW11: 14, GW12: 7, GW13: 10, GW14: 2, GW15: 3 | LIV | Midfielder | 4.99 | 5.97 | 4.22 | 6.98 | 4.93 | 21.58 | 2.70 | high | 5-GW avg pts 7.20; mins 88; xGI 0.79; current GWs 15; fixture Elo diff +185 |
| Isak | GW11: 5, GW12: 2, GW13: 2, GW14: 2, GW15: 2 | LIV | Forward | 4.94 | 4.82 | 4.35 | 5.65 | 4.59 | 19.46 | 2.07 | high | 5-GW avg pts 2.60; mins 81; xGI 0.63; current GWs 15; fixture Elo diff +185 |
| Evanilson | GW10: 9, GW11: 6, GW12: 7, GW13: 2, GW14: 2 | BOU | Forward | 4.93 | 4.08 | 4.08 | 4.03 | 3.68 | 16.89 | 2.52 | high | 5-GW avg pts 5.20; mins 85; xGI 0.54; current GWs 14; fixture Elo diff +71 |
| Gibbs-White | GW10: 5, GW11: 2, GW12: 13, GW13: 8, GW14: 3 | NFO | Midfielder | 4.69 | 4.09 | 4.15 | 4.69 | 6.94 | 19.14 | 2.39 | high | 5-GW avg pts 6.20; mins 90; xGI 0.63; current GWs 14; fixture Elo diff +42 |
| Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | LIV | Defender | 4.67 | 4.29 | 3.68 | 4.33 | 4.67 | 17.30 | 3.33 | high | 5-GW avg pts 4.60; mins 90; xGI 0.13; current GWs 15; fixture Elo diff +185 |
| Hill | GW10: 4, GW11: 14, GW12: 4, GW13: 8, GW14: 1 | BOU | Defender | 4.60 | 4.17 | 4.11 | 3.80 | 3.66 | 16.50 | 2.85 | high | 5-GW avg pts 6.20; mins 90; xGI 0.11; current GWs 14; fixture Elo diff +71 |
| Szoboszlai | GW11: 9, GW12: 10, GW13: 2, GW14: 2, GW15: 3 | LIV | Midfielder | 4.50 | 5.25 | 3.92 | 5.53 | 4.46 | 18.92 | 2.74 | high | 5-GW avg pts 5.20; mins 90; xGI 0.45; current GWs 15; fixture Elo diff +185 |
| Anderson | GW11: 10, GW12: 2, GW13: 3, GW14: 1, GW15: 8 | MCI | Midfielder | 4.44 | 3.77 | 4.08 | 4.23 | 4.08 | 16.51 | 2.66 | high | 5-GW avg pts 4.80; mins 87; xGI 0.26; current GWs 15; fixture Elo diff +221 |
| Doku | GW11: 2, GW12: 2, GW13: 6, GW14: 1, GW15: 5 | MCI | Midfielder | 4.42 | 3.73 | 3.87 | 4.24 | 3.87 | 16.16 | 2.18 | high | 5-GW avg pts 3.20; mins 70; xGI 0.19; current GWs 15; fixture Elo diff +221 |
| Calvert-Lewin | GW11: 9, GW12: 7, GW13: 2, GW14: 13, GW15: 2 | LEE | Forward | 4.41 | 3.40 | 4.60 | 4.42 | 3.40 | 16.28 | 2.58 | high | 5-GW avg pts 6.60; mins 87; xGI 0.74; current GWs 15; fixture Elo diff -11 |
| Tavernier | GW10: 3, GW11: 8, GW12: 10, GW13: 1, GW14: 2 | BOU | Midfielder | 4.41 | 3.52 | 3.60 | 3.70 | 3.49 | 15.14 | 2.19 | high | 5-GW avg pts 4.80; mins 75; xGI 0.51; current GWs 14; fixture Elo diff +71 |
| Thiago | GW11: 0, GW12: 0, GW13: 0, GW14: 9, GW15: 2 | BRE | Forward | 4.40 | 4.63 | 4.66 | 4.55 | 2.96 | 17.26 | 2.24 | high | 5-GW avg pts 2.20; mins 36; xGI 0.37; current GWs 15; fixture Elo diff +35 |
| Silva | GW10: 3, GW11: 8, GW12: 4, GW13: 9, GW14: 1 | BOU | Defender | 4.35 | 3.91 | 4.00 | 3.87 | 3.51 | 15.89 | 3.06 | high | 5-GW avg pts 5.00; mins 90; xGI 0.18; current GWs 14; fixture Elo diff +71 |
| Gomez | GW10: 9, GW11: 3, GW12: 2, GW13: 3, GW14: 3 | BHA | Midfielder | 4.23 | 3.56 | 3.60 | 3.38 | 3.38 | 14.71 | 2.94 | high | 5-GW avg pts 4.00; mins 78; xGI 0.42; current GWs 14; fixture Elo diff +38 |
| Barry | GW10: 16, GW11: 2, GW12: 2, GW13: 5, GW14: 8 | EVE | Forward | 4.20 | 4.69 | 3.45 | 4.19 | 3.77 | 16.37 | 2.87 | high | 5-GW avg pts 6.60; mins 84; xGI 0.60; current GWs 14; fixture Elo diff -46 |
| Palmer | GW11: 2, GW12: 2, GW13: 2, GW14: 5, GW15: 7 | CHE | Midfielder | 4.18 | 4.71 | 4.71 | 4.24 | 3.86 | 17.48 | 1.84 | high | 5-GW avg pts 3.60; mins 88; xGI 0.31; current GWs 15; fixture Elo diff +58 |
| De Cuyper | GW10: 6, GW11: 1, GW12: 2, GW13: 5, GW14: 6 | BHA | Defender | 4.11 | 3.52 | 3.49 | 3.54 | 3.52 | 14.66 | 2.57 | high | 5-GW avg pts 4.00; mins 79; xGI 0.57; current GWs 14; fixture Elo diff +38 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.9m**. Total available funds: **£99.2m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.1m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW10: 8, GW11: 1, GW12: 1, GW13: 2, GW14: 10 | ARS | Defender | £8.3m | 22.87 | GW16, GW17, GW18, GW19, GW20 | — | GW17, GW18, GW19 |
| Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | LIV | Defender | £5.2m | 17.30 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Hill | GW10: 4, GW11: 14, GW12: 4, GW13: 8, GW14: 1 | BOU | Defender | £5.8m | 16.50 | GW16, GW17, GW18, GW20 | — | — |
| Hume | GW10: 6, GW11: 5, GW12: 0, GW13: 4, GW14: 14 | SUN | Defender | £4.1m | 14.65 | GW19 | — | — |
| Amenda | GW10: 0, GW11: 0, GW12: 0, GW13: 0, GW14: 0 | COV | Defender | £3.8m | 0.40 | Bench | — | — |
| Haaland | GW11: 2, GW12: 9, GW13: 8, GW14: 6, GW15: 6 | MCI | Forward | £15.8m | 25.10 | GW16, GW17, GW18, GW19, GW20 | GW16, GW18 | GW20 |
| Thiago | GW11: 0, GW12: 0, GW13: 0, GW14: 9, GW15: 2 | BRE | Forward | £7.7m | 17.26 | GW16, GW17, GW18, GW19 | — | — |
| Barry | GW10: 16, GW11: 2, GW12: 2, GW13: 5, GW14: 8 | EVE | Forward | £5.7m | 16.37 | GW16, GW17, GW19, GW20 | — | — |
| Verbruggen | GW10: 6, GW11: 2, GW12: 2, GW13: 10, GW14: 9 | BHA | Goalkeeper | £4.9m | 14.06 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Dubravka | GW10: 0, GW11: 0, GW12: 0, GW13: 0, GW14: 0 | TOT | Goalkeeper | £3.8m | 0.58 | Bench | — | — |
| Wirtz | GW11: 14, GW12: 7, GW13: 10, GW14: 2, GW15: 3 | LIV | Midfielder | £8.0m | 21.58 | GW16, GW17, GW18, GW19, GW20 | GW17, GW19 | — |
| Gibbs-White | GW10: 5, GW11: 2, GW12: 13, GW13: 8, GW14: 3 | NFO | Midfielder | £8.0m | 19.14 | GW16, GW17, GW18, GW19, GW20 | GW20 | — |
| Szoboszlai | GW11: 9, GW12: 10, GW13: 2, GW14: 2, GW15: 3 | LIV | Midfielder | £6.9m | 18.92 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Groß | GW10: 10, GW11: 4, GW12: 2, GW13: 3, GW14: 3 | BHA | Midfielder | £6.3m | 18.55 | GW16, GW17, GW18, GW19, GW20 | — | GW16 |
| Rudoni | GW10: 2, GW11: 10, GW12: 2, GW13: 10, GW14: 8 | COV | Midfielder | £5.1m | 16.39 | GW18, GW20 | — | — |

Squad cost: £99.4m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW10: 8, GW11: 1, GW12: 1, GW13: 2, GW14: 10 | ARS | Defender | £8.3m | 22.87 | GW16, GW17, GW18, GW19, GW20 | GW16, GW18 | GW17, GW19, GW20 |
| Branthwaite | GW10: 3, GW11: 2, GW12: 4, GW13: 3, GW14: 6 | EVE | Defender | £5.5m | 14.10 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Egan | GW10: 2, GW11: 0, GW12: 0, GW13: 0, GW14: 8 | HUL | Defender | £3.9m | 9.74 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | FUL | Defender | £4.5m | 7.98 | Bench | — | — |
| Furlong | GW11: 1, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | IPS | Defender | £3.9m | 0.00 | Bench | — | — |
| Isak | GW11: 5, GW12: 2, GW13: 2, GW14: 2, GW15: 2 | LIV | Forward | £9.4m | 19.46 | GW16, GW17, GW18, GW19, GW20 | — | — |
| N.Jackson | GW10: 11, GW11: 2, GW12: 2, GW13: 2, GW14: 1 | AVL | Forward | £7.1m | 13.80 | GW16, GW17, GW18 | — | — |
| Havertz | GW10: 2, GW11: 5, GW12: 8, GW13: 1, GW14: 2 | ARS | Forward | £7.4m | 13.40 | GW16, GW19, GW20 | — | — |
| Horníček | GW11: 1, GW12: 11, GW13: 2, GW14: 2, GW15: 6 | NEW | Goalkeeper | £5.0m | 12.48 | GW16, GW18, GW19, GW20 | — | — |
| Leno | GW11: 2, GW12: 2, GW13: 1, GW14: 2, GW15: 1 | FUL | Goalkeeper | £4.5m | 11.89 | GW17 | — | — |
| Wirtz | GW11: 14, GW12: 7, GW13: 10, GW14: 2, GW15: 3 | LIV | Midfielder | £8.0m | 21.58 | GW16, GW17, GW18, GW19, GW20 | GW17, GW19 | GW16 |
| Gibbs-White | GW10: 5, GW11: 2, GW12: 13, GW13: 8, GW14: 3 | NFO | Midfielder | £8.0m | 19.14 | GW16, GW17, GW18, GW19, GW20 | GW20 | — |
| Rogers | GW11: 5, GW12: 2, GW13: 2, GW14: 3, GW15: 10 | CHE | Midfielder | £8.0m | 18.15 | GW16, GW17, GW18, GW19, GW20 | — | GW18 |
| Rice | GW10: 3, GW11: 3, GW12: 0, GW13: 1, GW14: 7 | ARS | Midfielder | £7.4m | 15.76 | GW16, GW17, GW18, GW19, GW20 | — | — |
| Mbeumo | GW10: 2, GW11: 1, GW12: 1, GW13: 4, GW14: 2 | MUN | Midfielder | £7.6m | 13.46 | GW17, GW18, GW19, GW20 | — | — |

Squad cost: £98.5m.

## One-transfer recommendation

**Egan → Jacquet** (projected weighted XI+captain gain 7.56).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Egan | GW10: 2, GW11: 0, GW12: 0, GW13: 0, GW14: 8 | Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | £3.9m | £5.2m | £0.0m | 7.56 |
| Furlong | GW11: 1, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | £3.9m | £5.2m | £0.0m | 7.56 |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | Jacquet | GW11: 6, GW12: 4, GW13: 4, GW14: 1, GW15: 8 | £4.5m | £5.2m | £0.6m | 7.56 |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | Hill | GW10: 4, GW11: 14, GW12: 4, GW13: 8, GW14: 1 | £4.5m | £5.8m | £0.0m | 6.76 |
| Egan | GW10: 2, GW11: 0, GW12: 0, GW13: 0, GW14: 8 | Silva | GW10: 3, GW11: 8, GW12: 4, GW13: 9, GW14: 1 | £3.9m | £5.2m | £0.0m | 6.15 |
| Furlong | GW11: 1, GW12: 0, GW13: 0, GW14: 0, GW15: 0 | Silva | GW10: 3, GW11: 8, GW12: 4, GW13: 9, GW14: 1 | £3.9m | £5.2m | £0.0m | 6.15 |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | Silva | GW10: 3, GW11: 8, GW12: 4, GW13: 9, GW14: 1 | £4.5m | £5.2m | £0.6m | 6.15 |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | Muharemović | GW11: 2, GW12: 8, GW13: 1, GW14: 4, GW15: 8 | £4.5m | £5.3m | £0.5m | 5.11 |
| Mbeumo | GW10: 2, GW11: 1, GW12: 1, GW13: 4, GW14: 2 | Groß | GW10: 10, GW11: 4, GW12: 2, GW13: 3, GW14: 3 | £7.6m | £6.3m | £2.6m | 4.96 |
| Bassey | GW11: 1, GW12: 3, GW13: 2, GW14: 0, GW15: 0 | De Cuyper | GW10: 6, GW11: 1, GW12: 2, GW13: 5, GW14: 6 | £4.5m | £5.7m | £0.1m | 4.91 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
