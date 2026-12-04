# FPL predictions: 2026-2027, GW14

Last generated: 2026-12-04 09:00 UTC

Data commit: `0709e1e0e016cf76d7c78a8495854e74630d7d48`

## Data freshness

All scheduled Premier League fixtures before GW14 are complete.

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
| Van Hecke | TOT | Defender | GW9: 15, GW10: 4, GW11: 6, GW12: 7, GW13: 0 | 32 | 6.40 | 5 |
| Silva | BOU | Defender | GW9: 8, GW10: 3, GW11: 8, GW12: 4, GW13: 9 | 32 | 6.40 | 5 |
| Muniz | FUL | Forward | GW9: 1, GW10: 7, GW11: 8, GW12: 6, GW13: 9 | 31 | 6.20 | 5 |
| Verbruggen | BHA | Goalkeeper | GW9: 11, GW10: 6, GW11: 2, GW12: 2, GW13: 10 | 31 | 6.20 | 5 |
| Gibbs-White | NFO | Midfielder | GW9: 2, GW10: 5, GW11: 2, GW12: 13, GW13: 8 | 30 | 6.00 | 5 |
| Szoboszlai | LIV | Midfielder | GW9: 1, GW10: 7, GW11: 9, GW12: 10, GW13: 2 | 29 | 5.80 | 5 |
| Alysson | AVL | Midfielder | GW9: 2, GW10: 16, GW11: 3, GW12: 7, GW13: 1 | 29 | 5.80 | 5 |
| Van den Berg | BRE | Defender | GW9: 10, GW10: 1, GW11: 6, GW12: 7, GW13: 2 | 26 | 5.20 | 5 |
| N.Jackson | AVL | Forward | GW9: 9, GW10: 11, GW11: 2, GW12: 2, GW13: 2 | 26 | 5.20 | 5 |
| Kelleher | BRE | Goalkeeper | GW9: 7, GW10: 2, GW11: 6, GW12: 7, GW13: 3 | 25 | 5.00 | 5 |
| Tavernier | BOU | Midfielder | GW9: 3, GW10: 3, GW11: 8, GW12: 10, GW13: 1 | 25 | 5.00 | 5 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW14 player forecasts

| Player | Last 5 GW points | Club | Pos | GW14 | GW15 | GW16 | GW17 | GW18 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B.Fernandes | GW9: 2, GW10: 10, GW11: 2, GW12: 4, GW13: 1 | MUN | Midfielder | 5.24 | 4.45 | 2.91 | 4.46 | 4.96 | 17.67 | 1.52 | high | 5-GW avg pts 3.80; mins 90; xGI 0.62; current GWs 13; fixture Elo diff +98 |
| Barnes | GW9: 2, GW10: 2, GW11: 7, GW12: 9, GW13: 15 | NEW | Midfielder | 5.06 | 5.80 | 4.22 | 3.32 | 4.68 | 18.78 | 3.03 | high | 5-GW avg pts 7.00; mins 90; xGI 0.68; current GWs 13; fixture Elo diff +36 |
| Muharemović | GW9: 3, GW10: 10, GW11: 2, GW12: 8, GW13: 1 | LEE | Defender | 5.04 | 3.14 | 4.24 | 3.22 | 4.72 | 16.34 | 3.14 | high | 5-GW avg pts 4.80; mins 90; xGI 0.05; current GWs 13; fixture Elo diff +34 |
| Ampadu | GW9: 3, GW10: 3, GW11: 7, GW12: 6, GW13: 4 | LEE | Midfielder | 5.03 | 3.43 | 4.27 | 3.84 | 4.85 | 17.13 | 3.23 | high | 5-GW avg pts 4.60; mins 90; xGI 0.18; current GWs 13; fixture Elo diff +34 |
| Haaland | GW9: 2, GW10: 2, GW11: 2, GW12: 9, GW13: 8 | MCI | Forward | 4.97 | 5.12 | 6.00 | 4.96 | 5.13 | 20.92 | 1.33 | high | 5-GW avg pts 4.60; mins 90; xGI 0.63; current GWs 13; fixture Elo diff +203 |
| Calvert-Lewin | GW9: 2, GW10: 2, GW11: 9, GW12: 7, GW13: 2 | LEE | Forward | 4.83 | 3.50 | 4.35 | 4.05 | 4.51 | 17.00 | 2.79 | high | 5-GW avg pts 4.40; mins 87; xGI 0.62; current GWs 13; fixture Elo diff +34 |
| Gabriel | GW9: 6, GW10: 8, GW11: 1, GW12: 1, GW13: 2 | ARS | Defender | 4.74 | 4.66 | 5.04 | 4.64 | 4.66 | 19.01 | 2.35 | high | 5-GW avg pts 3.60; mins 90; xGI 0.12; current GWs 13; fixture Elo diff +228 |
| Silva | GW9: 8, GW10: 3, GW11: 8, GW12: 4, GW13: 9 | BOU | Defender | 4.67 | 2.73 | 4.85 | 4.23 | 4.01 | 16.37 | 3.21 | high | 5-GW avg pts 6.40; mins 90; xGI 0.09; current GWs 13; fixture Elo diff +104 |
| Isak | GW9: 2, GW10: 8, GW11: 5, GW12: 2, GW13: 2 | LIV | Forward | 4.66 | 5.62 | 5.87 | 5.70 | 5.17 | 21.51 | 2.26 | high | 5-GW avg pts 3.80; mins 89; xGI 0.72; current GWs 13; fixture Elo diff +139 |
| Wirtz | GW9: 2, GW10: 13, GW11: 14, GW12: 7, GW13: 10 | LIV | Midfielder | 4.63 | 5.49 | 5.55 | 5.49 | 4.95 | 20.83 | 2.67 | high | 5-GW avg pts 9.20; mins 88; xGI 0.64; current GWs 13; fixture Elo diff +139 |
| McGinn | GW9: 0, GW10: 10, GW11: 1, GW12: 1, GW13: 2 | AVL | Midfielder | 4.53 | 4.73 | 4.03 | 4.53 | 4.09 | 17.63 | 3.21 | high | 5-GW avg pts 2.80; mins 71; xGI 0.54; current GWs 13; fixture Elo diff +120 |
| Gibbs-White | GW9: 2, GW10: 5, GW11: 2, GW12: 13, GW13: 8 | NFO | Midfielder | 4.47 | 4.49 | 4.82 | 4.49 | 4.30 | 18.08 | 2.29 | high | 5-GW avg pts 6.00; mins 90; xGI 0.55; current GWs 13; fixture Elo diff -5 |
| Groß | GW9: 2, GW10: 10, GW11: 4, GW12: 2, GW13: 3 | BHA | Midfielder | 4.45 | 4.28 | 5.14 | 4.25 | 4.44 | 18.05 | 2.82 | high | 5-GW avg pts 4.20; mins 90; xGI 0.62; current GWs 13; fixture Elo diff +71 |
| Manzambi | GW9: 7, GW10: 2, GW11: 1, GW12: 9, GW13: 2 | AVL | Midfielder | 4.37 | 4.28 | 3.77 | 4.37 | 3.99 | 16.69 | 2.65 | high | 5-GW avg pts 4.20; mins 75; xGI 0.33; current GWs 13; fixture Elo diff +120 |
| Palmer | GW9: 8, GW10: 2, GW11: 2, GW12: 2, GW13: 2 | CHE | Midfielder | 4.36 | 3.31 | 4.50 | 5.19 | 4.85 | 17.49 | 1.82 | high | 5-GW avg pts 3.20; mins 90; xGI 0.37; current GWs 13; fixture Elo diff +10 |
| Hill | GW9: 6, GW10: 4, GW11: 14, GW12: 4, GW13: 8 | BOU | Defender | 4.35 | 2.83 | 4.51 | 3.88 | 3.66 | 15.41 | 2.66 | high | 5-GW avg pts 7.20; mins 90; xGI 0.09; current GWs 13; fixture Elo diff +104 |
| Evanilson | GW9: 9, GW10: 9, GW11: 6, GW12: 7, GW13: 2 | BOU | Forward | 4.29 | 3.04 | 4.52 | 3.97 | 3.96 | 15.80 | 2.36 | high | 5-GW avg pts 6.60; mins 82; xGI 0.58; current GWs 13; fixture Elo diff +104 |
| Barry | GW9: 9, GW10: 16, GW11: 2, GW12: 2, GW13: 5 | EVE | Forward | 4.25 | 3.88 | 4.09 | 4.33 | 3.22 | 15.99 | 2.80 | high | 5-GW avg pts 6.80; mins 82; xGI 0.74; current GWs 13; fixture Elo diff -33 |
| Trafford | GW9: 2, GW10: 10, GW11: 2, GW12: 7, GW13: 1 | LEE | Goalkeeper | 4.25 | 2.88 | 3.55 | 3.37 | 3.98 | 14.42 | 2.83 | high | 5-GW avg pts 4.40; mins 90; xGI 0.00; current GWs 13; fixture Elo diff +34 |
| Rogers | GW9: 9, GW10: 2, GW11: 5, GW12: 2, GW13: 2 | CHE | Midfielder | 4.21 | 3.02 | 4.63 | 5.24 | 4.79 | 17.17 | 2.12 | high | 5-GW avg pts 4.00; mins 90; xGI 0.38; current GWs 13; fixture Elo diff +10 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.9m**. Total available funds: **£99.2m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.0m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW9: 6, GW10: 8, GW11: 1, GW12: 1, GW13: 2 | ARS | Defender | £8.1m | 19.01 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Silva | GW9: 8, GW10: 3, GW11: 8, GW12: 4, GW13: 9 | BOU | Defender | £5.1m | 16.37 | GW14, GW16, GW17 | — | — |
| Muharemović | GW9: 3, GW10: 10, GW11: 2, GW12: 8, GW13: 1 | LEE | Defender | £5.2m | 16.34 | GW14, GW16, GW18 | — | GW14 |
| Jacquet | GW9: 2, GW10: 4, GW11: 6, GW12: 4, GW13: 4 | LIV | Defender | £5.2m | 16.15 | GW15, GW16, GW17 | — | — |
| Ajer | GW9: 8, GW10: 2, GW11: 6, GW12: 14, GW13: 2 | BRE | Defender | £4.6m | 14.82 | GW15, GW17, GW18 | — | — |
| Isak | GW9: 2, GW10: 8, GW11: 5, GW12: 2, GW13: 2 | LIV | Forward | £9.5m | 21.51 | GW14, GW15, GW16, GW17, GW18 | GW17, GW18 | GW15, GW16 |
| Haaland | GW9: 2, GW10: 2, GW11: 2, GW12: 9, GW13: 8 | MCI | Forward | £15.7m | 20.92 | GW14, GW15, GW16, GW17, GW18 | GW16 | GW18 |
| McBurnie | GW9: 12, GW10: 2, GW11: 13, GW12: 12, GW13: 6 | HUL | Forward | £5.6m | 11.65 | GW15, GW17, GW18 | — | — |
| Verbruggen | GW9: 11, GW10: 6, GW11: 2, GW12: 2, GW13: 10 | BHA | Goalkeeper | £4.8m | 14.38 | GW15, GW16, GW18 | — | — |
| Petrović | GW9: 6, GW10: 2, GW11: 6, GW12: 2, GW13: 7 | BOU | Goalkeeper | £4.5m | 13.84 | GW14, GW17 | — | — |
| Wirtz | GW9: 2, GW10: 13, GW11: 14, GW12: 7, GW13: 10 | LIV | Midfielder | £7.8m | 20.83 | GW14, GW15, GW16, GW17, GW18 | — | GW17 |
| Barnes | GW9: 2, GW10: 2, GW11: 7, GW12: 9, GW13: 15 | NEW | Midfielder | £6.2m | 18.78 | GW14, GW15, GW16, GW18 | GW14, GW15 | — |
| Groß | GW9: 2, GW10: 10, GW11: 4, GW12: 2, GW13: 3 | BHA | Midfielder | £6.4m | 18.05 | GW14, GW15, GW16, GW17, GW18 | — | — |
| McGinn | GW9: 0, GW10: 10, GW11: 1, GW12: 1, GW13: 2 | AVL | Midfielder | £5.5m | 17.63 | GW14, GW15, GW17 | — | — |
| Ampadu | GW9: 3, GW10: 3, GW11: 7, GW12: 6, GW13: 4 | LEE | Midfielder | £5.3m | 17.13 | GW14, GW16, GW18 | — | — |

Squad cost: £99.5m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW9: 6, GW10: 8, GW11: 1, GW12: 1, GW13: 2 | ARS | Defender | £8.1m | 19.01 | GW14, GW15, GW16, GW17, GW18 | GW14 | — |
| Branthwaite | GW9: 9, GW10: 3, GW11: 2, GW12: 4, GW13: 3 | EVE | Defender | £5.5m | 15.48 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Bassey | GW9: 1, GW10: 2, GW11: 1, GW12: 3, GW13: 2 | FUL | Defender | £4.5m | 10.18 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Egan | GW9: 1, GW10: 2, GW11: 0, GW12: 0, GW13: 0 | HUL | Defender | £4.0m | 6.30 | Bench | — | — |
| Furlong | GW9: 0, GW10: 0, GW11: 1, GW12: 0, GW13: 0 | IPS | Defender | £3.9m | 2.15 | Bench | — | — |
| Isak | GW9: 2, GW10: 8, GW11: 5, GW12: 2, GW13: 2 | LIV | Forward | £9.5m | 21.51 | GW14, GW15, GW16, GW17, GW18 | GW15, GW16, GW17, GW18 | GW14 |
| N.Jackson | GW9: 9, GW10: 11, GW11: 2, GW12: 2, GW13: 2 | AVL | Forward | £7.2m | 15.65 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Havertz | GW9: 9, GW10: 2, GW11: 5, GW12: 8, GW13: 1 | ARS | Forward | £7.4m | 13.59 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Horníček | GW9: 3, GW10: 3, GW11: 1, GW12: 11, GW13: 2 | NEW | Goalkeeper | £5.0m | 14.02 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Leno | GW9: 2, GW10: 3, GW11: 2, GW12: 2, GW13: 2 | FUL | Goalkeeper | £4.5m | 9.31 | Bench | — | — |
| Wirtz | GW9: 2, GW10: 13, GW11: 14, GW12: 7, GW13: 10 | LIV | Midfielder | £7.8m | 20.83 | GW14, GW15, GW16, GW17, GW18 | — | GW15, GW16, GW17, GW18 |
| Gibbs-White | GW9: 2, GW10: 5, GW11: 2, GW12: 13, GW13: 8 | NFO | Midfielder | £7.9m | 18.08 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Rogers | GW9: 9, GW10: 2, GW11: 5, GW12: 2, GW13: 2 | CHE | Midfielder | £8.1m | 17.17 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Mbeumo | GW9: 1, GW10: 2, GW11: 1, GW12: 1, GW13: 4 | MUN | Midfielder | £7.7m | 13.16 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | ARS | Midfielder | £7.4m | 11.01 | Bench | — | — |

Squad cost: £98.5m.

## One-transfer recommendation

**Rice → Barnes** (projected weighted XI+captain gain 6.87).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | Barnes | GW9: 2, GW10: 2, GW11: 7, GW12: 9, GW13: 15 | £7.4m | £6.2m | £2.5m | 6.87 |
| Egan | GW9: 1, GW10: 2, GW11: 0, GW12: 0, GW13: 0 | Muharemović | GW9: 3, GW10: 10, GW11: 2, GW12: 8, GW13: 1 | £4.0m | £5.2m | £0.1m | 6.47 |
| Furlong | GW9: 0, GW10: 0, GW11: 1, GW12: 0, GW13: 0 | Muharemović | GW9: 3, GW10: 10, GW11: 2, GW12: 8, GW13: 1 | £3.9m | £5.2m | £0.0m | 6.47 |
| Bassey | GW9: 1, GW10: 2, GW11: 1, GW12: 3, GW13: 2 | Muharemović | GW9: 3, GW10: 10, GW11: 2, GW12: 8, GW13: 1 | £4.5m | £5.2m | £0.6m | 6.47 |
| Egan | GW9: 1, GW10: 2, GW11: 0, GW12: 0, GW13: 0 | Silva | GW9: 8, GW10: 3, GW11: 8, GW12: 4, GW13: 9 | £4.0m | £5.1m | £0.2m | 6.19 |
| Furlong | GW9: 0, GW10: 0, GW11: 1, GW12: 0, GW13: 0 | Silva | GW9: 8, GW10: 3, GW11: 8, GW12: 4, GW13: 9 | £3.9m | £5.1m | £0.1m | 6.19 |
| Bassey | GW9: 1, GW10: 2, GW11: 1, GW12: 3, GW13: 2 | Silva | GW9: 8, GW10: 3, GW11: 8, GW12: 4, GW13: 9 | £4.5m | £5.1m | £0.7m | 6.19 |
| Mbeumo | GW9: 1, GW10: 2, GW11: 1, GW12: 1, GW13: 4 | Barnes | GW9: 2, GW10: 2, GW11: 7, GW12: 9, GW13: 15 | £7.7m | £6.2m | £2.8m | 6.09 |
| Egan | GW9: 1, GW10: 2, GW11: 0, GW12: 0, GW13: 0 | Jacquet | GW9: 2, GW10: 4, GW11: 6, GW12: 4, GW13: 4 | £4.0m | £5.2m | £0.1m | 5.98 |
| Furlong | GW9: 0, GW10: 0, GW11: 1, GW12: 0, GW13: 0 | Jacquet | GW9: 2, GW10: 4, GW11: 6, GW12: 4, GW13: 4 | £3.9m | £5.2m | £0.0m | 5.98 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
