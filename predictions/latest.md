# FPL predictions: 2026-2027, GW14

Last generated: 2026-12-03 10:33 UTC

Data commit: `ee86c9377be73bd822451a022dc50d04b0e83e75`

## Data freshness

**⚠️ Some relevant Premier League fixtures are not complete.**

- GW13: 9/10 fixtures finished. Completed clubs contribute current-season form; FUL, TOT are deferred.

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

XI + captain is measured before autosubs; archived exclusions are omitted from forecast-skill metrics. These frozen forecasts may come from earlier model versions.

## Top 20 players over the last 5 Gameweeks

Ranked by recorded FPL points in GW9–GW13. Average is total divided by recorded Gameweeks, including zero-point weeks. Missing Gameweeks are not treated as zero. Injured and excluded players are included.

| Player | Club | Pos | GW points (oldest to newest) | Total | Average | GWs recorded |
| --- | --- | --- | --- | --- | --- | --- |
| Wirtz | LIV | Midfielder | GW9: 2, GW10: 13, GW11: 14, GW12: 7, GW13: 10 | 46 | 9.20 | 5 |
| McBurnie | HUL | Forward | GW9: 12, GW10: 2, GW11: 13, GW12: 12, GW13: 6 | 45 | 9.00 | 5 |
| Hill | BOU | Defender | GW9: 6, GW10: 4, GW11: 14, GW12: 4, GW13: 8 | 36 | 7.20 | 5 |
| Barnes | NEW | Midfielder | GW9: 2, GW10: 2, GW11: 7, GW12: 9, GW13: 15 | 35 | 7.00 | 5 |
| O.Dango | BRE | Midfielder | GW9: 6, GW10: 1, GW11: 3, GW12: 14, GW13: 10 | 34 | 6.80 | 5 |
| Barry | EVE | Forward | GW9: 9, GW10: 16, GW11: 2, GW12: 2, GW13: 5 | 34 | 6.80 | 5 |
| Evanilson | BOU | Forward | GW9: 9, GW10: 9, GW11: 6, GW12: 7, GW13: 2 | 33 | 6.60 | 5 |
| Rudoni | COV | Midfielder | GW9: 9, GW10: 2, GW11: 10, GW12: 2, GW13: 10 | 33 | 6.60 | 5 |
| Ajer | BRE | Defender | GW9: 8, GW10: 2, GW11: 6, GW12: 14, GW13: 2 | 32 | 6.40 | 5 |
| Van Hecke | TOT | Defender | GW9: 15, GW10: 4, GW11: 6, GW12: 7 | 32 | 8.00 | 4 |
| Silva | BOU | Defender | GW9: 8, GW10: 3, GW11: 8, GW12: 4, GW13: 9 | 32 | 6.40 | 5 |
| Verbruggen | BHA | Goalkeeper | GW9: 11, GW10: 6, GW11: 2, GW12: 2, GW13: 10 | 31 | 6.20 | 5 |
| Gibbs-White | NFO | Midfielder | GW9: 2, GW10: 5, GW11: 2, GW12: 13, GW13: 8 | 30 | 6.00 | 5 |
| Szoboszlai | LIV | Midfielder | GW9: 1, GW10: 7, GW11: 9, GW12: 10, GW13: 2 | 29 | 5.80 | 5 |
| Alysson | AVL | Midfielder | GW9: 2, GW10: 16, GW11: 3, GW12: 7, GW13: 1 | 29 | 5.80 | 5 |
| Van den Berg | BRE | Defender | GW9: 10, GW10: 1, GW11: 6, GW12: 7, GW13: 2 | 26 | 5.20 | 5 |
| N.Jackson | AVL | Forward | GW9: 9, GW10: 11, GW11: 2, GW12: 2, GW13: 2 | 26 | 5.20 | 5 |
| Kelleher | BRE | Goalkeeper | GW9: 7, GW10: 2, GW11: 6, GW12: 7, GW13: 3 | 25 | 5.00 | 5 |
| Tavernier | BOU | Midfielder | GW9: 3, GW10: 3, GW11: 8, GW12: 10, GW13: 1 | 25 | 5.00 | 5 |
| Havertz | ARS | Forward | GW9: 9, GW10: 2, GW11: 5, GW12: 8, GW13: 1 | 25 | 5.00 | 5 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW14 player forecasts

| Player | Last 5 GW points | Club | Pos | GW14 | GW15 | GW16 | GW17 | GW18 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B.Fernandes | GW9: 2, GW10: 10, GW11: 2, GW12: 4, GW13: 1 | MUN | Midfielder | 5.18 | 4.38 | 2.78 | 4.41 | 4.91 | 17.38 | 1.50 | high | 5-GW avg pts 3.80; mins 90; xGI 0.62; current GWs 13; fixture Elo diff +98 |
| Barnes | GW9: 2, GW10: 2, GW11: 7, GW12: 9, GW13: 15 | NEW | Midfielder | 5.00 | 5.75 | 4.12 | 3.28 | 4.63 | 18.55 | 2.99 | high | 5-GW avg pts 7.00; mins 90; xGI 0.68; current GWs 13; fixture Elo diff +36 |
| Muharemović | GW9: 3, GW10: 10, GW11: 2, GW12: 8, GW13: 1 | LEE | Defender | 5.00 | 3.07 | 4.19 | 3.15 | 4.68 | 16.13 | 3.10 | high | 5-GW avg pts 4.80; mins 90; xGI 0.05; current GWs 13; fixture Elo diff +34 |
| Ampadu | GW9: 3, GW10: 3, GW11: 7, GW12: 6, GW13: 4 | LEE | Midfielder | 4.99 | 3.37 | 4.22 | 3.78 | 4.80 | 16.92 | 3.19 | high | 5-GW avg pts 4.60; mins 90; xGI 0.18; current GWs 13; fixture Elo diff +34 |
| Haaland | GW9: 2, GW10: 2, GW11: 2, GW12: 9, GW13: 8 | MCI | Forward | 4.87 | 5.06 | 5.95 | 4.86 | 5.06 | 20.62 | 1.31 | high | 5-GW avg pts 4.60; mins 90; xGI 0.63; current GWs 13; fixture Elo diff +203 |
| Calvert-Lewin | GW9: 2, GW10: 2, GW11: 9, GW12: 7, GW13: 2 | LEE | Forward | 4.82 | 3.47 | 4.35 | 4.03 | 4.51 | 16.96 | 2.78 | high | 5-GW avg pts 4.40; mins 87; xGI 0.62; current GWs 13; fixture Elo diff +34 |
| Gabriel | GW9: 6, GW10: 8, GW11: 1, GW12: 1, GW13: 2 | ARS | Defender | 4.74 | 4.63 | 5.01 | 4.62 | 4.64 | 18.93 | 2.34 | high | 5-GW avg pts 3.60; mins 90; xGI 0.12; current GWs 13; fixture Elo diff +228 |
| Isak | GW9: 2, GW10: 8, GW11: 5, GW12: 2, GW13: 2 | LIV | Forward | 4.64 | 5.62 | 5.87 | 5.70 | 5.12 | 21.46 | 2.26 | high | 5-GW avg pts 3.80; mins 89; xGI 0.72; current GWs 13; fixture Elo diff +139 |
| Wirtz | GW9: 2, GW10: 13, GW11: 14, GW12: 7, GW13: 10 | LIV | Midfielder | 4.61 | 5.49 | 5.55 | 5.49 | 4.93 | 20.80 | 2.67 | high | 5-GW avg pts 9.20; mins 88; xGI 0.64; current GWs 13; fixture Elo diff +139 |
| McGinn | GW9: 0, GW10: 10, GW11: 1, GW12: 1, GW13: 2 | AVL | Midfielder | 4.60 | 4.82 | 4.10 | 4.60 | 4.16 | 17.93 | 3.26 | high | 5-GW avg pts 2.80; mins 71; xGI 0.55; current GWs 13; fixture Elo diff +120 |
| Silva | GW9: 8, GW10: 3, GW11: 8, GW12: 4, GW13: 9 | BOU | Defender | 4.52 | 2.74 | 4.71 | 4.09 | 3.85 | 15.92 | 3.12 | high | 5-GW avg pts 6.40; mins 90; xGI 0.09; current GWs 13; fixture Elo diff +104 |
| Groß | GW9: 2, GW10: 10, GW11: 4, GW12: 2, GW13: 3 | BHA | Midfielder | 4.47 | 4.20 | 4.78 | 4.27 | 4.36 | 17.68 | 2.76 | high | 5-GW avg pts 4.20; mins 90; xGI 0.62; current GWs 13; fixture Elo diff +71 |
| Gibbs-White | GW9: 2, GW10: 5, GW11: 2, GW12: 13, GW13: 8 | NFO | Midfielder | 4.39 | 4.44 | 4.77 | 4.39 | 4.20 | 17.78 | 2.25 | high | 5-GW avg pts 6.00; mins 90; xGI 0.55; current GWs 13; fixture Elo diff -5 |
| Manzambi | GW9: 7, GW10: 2, GW11: 1, GW12: 9, GW13: 2 | AVL | Midfielder | 4.35 | 4.24 | 3.70 | 4.35 | 3.97 | 16.55 | 2.63 | high | 5-GW avg pts 4.20; mins 75; xGI 0.32; current GWs 13; fixture Elo diff +120 |
| Palmer | GW9: 8, GW10: 2, GW11: 2, GW12: 2, GW13: 2 | CHE | Midfielder | 4.34 | 3.25 | 4.48 | 5.19 | 4.85 | 17.38 | 1.81 | high | 5-GW avg pts 3.20; mins 90; xGI 0.37; current GWs 13; fixture Elo diff +10 |
| Evanilson | GW9: 9, GW10: 9, GW11: 6, GW12: 7, GW13: 2 | BOU | Forward | 4.29 | 2.95 | 4.52 | 3.97 | 3.94 | 15.69 | 2.34 | high | 5-GW avg pts 6.60; mins 82; xGI 0.58; current GWs 13; fixture Elo diff +104 |
| Trafford | GW9: 2, GW10: 10, GW11: 2, GW12: 7, GW13: 1 | LEE | Goalkeeper | 4.25 | 2.86 | 3.55 | 3.35 | 3.98 | 14.39 | 2.82 | high | 5-GW avg pts 4.40; mins 90; xGI 0.00; current GWs 13; fixture Elo diff +34 |
| Barry | GW9: 9, GW10: 16, GW11: 2, GW12: 2, GW13: 5 | EVE | Forward | 4.23 | 3.84 | 4.05 | 4.30 | 3.19 | 15.85 | 2.78 | high | 5-GW avg pts 6.80; mins 82; xGI 0.75; current GWs 13; fixture Elo diff -33 |
| Branthwaite | GW9: 9, GW10: 3, GW11: 2, GW12: 4, GW13: 3 | EVE | Defender | 4.13 | 3.57 | 4.00 | 4.21 | 2.96 | 15.26 | 2.77 | high | 5-GW avg pts 4.20; mins 88; xGI 0.18; current GWs 13; fixture Elo diff -33 |
| Rogers | GW9: 9, GW10: 2, GW11: 5, GW12: 2, GW13: 2 | CHE | Midfielder | 4.12 | 2.96 | 4.55 | 5.18 | 4.74 | 16.90 | 2.09 | high | 5-GW avg pts 4.00; mins 90; xGI 0.38; current GWs 13; fixture Elo diff +10 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.9m**. Total available funds: **£99.2m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.0m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW9: 6, GW10: 8, GW11: 1, GW12: 1, GW13: 2 | ARS | Defender | £8.1m | 18.93 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Muharemović | GW9: 3, GW10: 10, GW11: 2, GW12: 8, GW13: 1 | LEE | Defender | £5.2m | 16.13 | GW14, GW16, GW18 | — | GW14 |
| Jacquet | GW9: 2, GW10: 4, GW11: 6, GW12: 4, GW13: 4 | LIV | Defender | £5.2m | 16.12 | GW15, GW16, GW17 | — | — |
| Silva | GW9: 8, GW10: 3, GW11: 8, GW12: 4, GW13: 9 | BOU | Defender | £5.1m | 15.92 | GW14, GW16, GW17 | — | — |
| Ajer | GW9: 8, GW10: 2, GW11: 6, GW12: 14, GW13: 2 | BRE | Defender | £4.6m | 14.64 | GW15, GW17, GW18 | — | — |
| Isak | GW9: 2, GW10: 8, GW11: 5, GW12: 2, GW13: 2 | LIV | Forward | £9.5m | 21.46 | GW14, GW15, GW16, GW17, GW18 | GW17, GW18 | GW15, GW16 |
| Haaland | GW9: 2, GW10: 2, GW11: 2, GW12: 9, GW13: 8 | MCI | Forward | £15.7m | 20.62 | GW14, GW15, GW16, GW17, GW18 | GW16 | GW18 |
| McBurnie | GW9: 12, GW10: 2, GW11: 13, GW12: 12, GW13: 6 | HUL | Forward | £5.6m | 11.55 | GW15, GW17, GW18 | — | — |
| Verbruggen | GW9: 11, GW10: 6, GW11: 2, GW12: 2, GW13: 10 | BHA | Goalkeeper | £4.8m | 14.35 | GW15, GW16, GW18 | — | — |
| Petrović | GW9: 6, GW10: 2, GW11: 6, GW12: 2, GW13: 7 | BOU | Goalkeeper | £4.5m | 13.75 | GW14, GW17 | — | — |
| Wirtz | GW9: 2, GW10: 13, GW11: 14, GW12: 7, GW13: 10 | LIV | Midfielder | £7.8m | 20.80 | GW14, GW15, GW16, GW17, GW18 | — | GW17 |
| Barnes | GW9: 2, GW10: 2, GW11: 7, GW12: 9, GW13: 15 | NEW | Midfielder | £6.2m | 18.55 | GW14, GW15, GW16, GW18 | GW14, GW15 | — |
| McGinn | GW9: 0, GW10: 10, GW11: 1, GW12: 1, GW13: 2 | AVL | Midfielder | £5.5m | 17.93 | GW14, GW15, GW17 | — | — |
| Groß | GW9: 2, GW10: 10, GW11: 4, GW12: 2, GW13: 3 | BHA | Midfielder | £6.4m | 17.68 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Ampadu | GW9: 3, GW10: 3, GW11: 7, GW12: 6, GW13: 4 | LEE | Midfielder | £5.3m | 16.92 | GW14, GW16, GW18 | — | — |

Squad cost: £99.5m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW9: 6, GW10: 8, GW11: 1, GW12: 1, GW13: 2 | ARS | Defender | £8.1m | 18.93 | GW14, GW15, GW16, GW17, GW18 | GW14 | — |
| Branthwaite | GW9: 9, GW10: 3, GW11: 2, GW12: 4, GW13: 3 | EVE | Defender | £5.5m | 15.26 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Bassey | GW8: 8, GW9: 1, GW10: 2, GW11: 1, GW12: 3 | FUL | Defender | £4.5m | 12.91 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Egan | GW9: 1, GW10: 2, GW11: 0, GW12: 0, GW13: 0 | HUL | Defender | £4.0m | 6.30 | Bench | — | — |
| Furlong | GW9: 0, GW10: 0, GW11: 1, GW12: 0, GW13: 0 | IPS | Defender | £3.9m | 2.15 | Bench | — | — |
| Isak | GW9: 2, GW10: 8, GW11: 5, GW12: 2, GW13: 2 | LIV | Forward | £9.5m | 21.46 | GW14, GW15, GW16, GW17, GW18 | GW15, GW16, GW17, GW18 | GW14 |
| N.Jackson | GW9: 9, GW10: 11, GW11: 2, GW12: 2, GW13: 2 | AVL | Forward | £7.2m | 15.29 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Havertz | GW9: 9, GW10: 2, GW11: 5, GW12: 8, GW13: 1 | ARS | Forward | £7.4m | 13.59 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Horníček | GW9: 3, GW10: 3, GW11: 1, GW12: 11, GW13: 2 | NEW | Goalkeeper | £5.0m | 14.00 | GW14, GW15, GW18 | — | — |
| Leno | GW8: 8, GW9: 2, GW10: 3, GW11: 2, GW12: 2 | FUL | Goalkeeper | £4.5m | 12.30 | GW16, GW17 | — | — |
| Wirtz | GW9: 2, GW10: 13, GW11: 14, GW12: 7, GW13: 10 | LIV | Midfielder | £7.8m | 20.80 | GW14, GW15, GW16, GW17, GW18 | — | GW15, GW16, GW17, GW18 |
| Gibbs-White | GW9: 2, GW10: 5, GW11: 2, GW12: 13, GW13: 8 | NFO | Midfielder | £7.9m | 17.78 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Rogers | GW9: 9, GW10: 2, GW11: 5, GW12: 2, GW13: 2 | CHE | Midfielder | £8.1m | 16.90 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Mbeumo | GW9: 1, GW10: 2, GW11: 1, GW12: 1, GW13: 4 | MUN | Midfielder | £7.7m | 12.77 | GW14, GW15, GW17, GW18 | — | — |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | ARS | Midfielder | £7.4m | 10.69 | GW16 | — | — |

Squad cost: £98.5m.

## One-transfer recommendation

**Rice → Barnes** (projected weighted XI+captain gain 6.74).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | Barnes | GW9: 2, GW10: 2, GW11: 7, GW12: 9, GW13: 15 | £7.4m | £6.2m | £2.5m | 6.74 |
| Mbeumo | GW9: 1, GW10: 2, GW11: 1, GW12: 1, GW13: 4 | Barnes | GW9: 2, GW10: 2, GW11: 7, GW12: 9, GW13: 15 | £7.7m | £6.2m | £2.8m | 6.13 |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | Szoboszlai | GW9: 1, GW10: 7, GW11: 9, GW12: 10, GW13: 2 | £7.4m | £6.8m | £1.9m | 6.02 |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | McGinn | GW9: 0, GW10: 10, GW11: 1, GW12: 1, GW13: 2 | £7.4m | £5.5m | £3.2m | 5.76 |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | Groß | GW9: 2, GW10: 10, GW11: 4, GW12: 2, GW13: 3 | £7.4m | £6.4m | £2.3m | 5.50 |
| Mbeumo | GW9: 1, GW10: 2, GW11: 1, GW12: 1, GW13: 4 | Szoboszlai | GW9: 1, GW10: 7, GW11: 9, GW12: 10, GW13: 2 | £7.7m | £6.8m | £2.2m | 5.41 |
| Mbeumo | GW9: 1, GW10: 2, GW11: 1, GW12: 1, GW13: 4 | McGinn | GW9: 0, GW10: 10, GW11: 1, GW12: 1, GW13: 2 | £7.7m | £5.5m | £3.5m | 5.15 |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | Ampadu | GW9: 3, GW10: 3, GW11: 7, GW12: 6, GW13: 4 | £7.4m | £5.3m | £3.4m | 4.99 |
| Mbeumo | GW9: 1, GW10: 2, GW11: 1, GW12: 1, GW13: 4 | Groß | GW9: 2, GW10: 10, GW11: 4, GW12: 2, GW13: 3 | £7.7m | £6.4m | £2.6m | 4.89 |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | Doku | GW9: 2, GW10: 2, GW11: 2, GW12: 2, GW13: 6 | £7.4m | £7.5m | £1.2m | 4.75 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
