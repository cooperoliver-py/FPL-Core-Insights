# FPL predictions: 2026-2027, GW14

Last generated: 2026-12-05 08:16 UTC

Data commit: `0d9099db555f0a9a95a7229e0b607f3ef66d7180`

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
| 13 | 1.089 | 1.917 | 0.757 | 3.80 | 1.84 | 38 | 43 |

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
| Gabriel | GW9: 6, GW10: 8, GW11: 1, GW12: 1, GW13: 2 | ARS | Defender | 5.60 | 5.19 | 5.26 | 5.59 | 5.50 | 21.70 | 2.65 | high | 5-GW avg pts 3.60; mins 90; xGI 0.12; current GWs 13; fixture Elo diff +228 |
| Silva | GW9: 8, GW10: 3, GW11: 8, GW12: 4, GW13: 9 | BOU | Defender | 5.58 | 2.70 | 5.69 | 4.54 | 4.56 | 18.48 | 3.55 | high | 5-GW avg pts 6.40; mins 90; xGI 0.09; current GWs 13; fixture Elo diff +104 |
| Muharemović | GW9: 3, GW10: 10, GW11: 2, GW12: 8, GW13: 1 | LEE | Defender | 5.29 | 3.29 | 4.56 | 3.36 | 4.77 | 17.12 | 3.23 | high | 5-GW avg pts 4.80; mins 90; xGI 0.05; current GWs 13; fixture Elo diff +34 |
| B.Fernandes | GW9: 2, GW10: 10, GW11: 2, GW12: 4, GW13: 1 | MUN | Midfielder | 5.24 | 3.81 | 2.61 | 4.13 | 4.78 | 16.51 | 1.42 | high | 5-GW avg pts 3.80; mins 90; xGI 0.62; current GWs 13; fixture Elo diff +98 |
| Hill | GW9: 6, GW10: 4, GW11: 14, GW12: 4, GW13: 8 | BOU | Defender | 5.12 | 2.97 | 5.14 | 4.32 | 4.27 | 17.49 | 3.02 | high | 5-GW avg pts 7.20; mins 90; xGI 0.09; current GWs 13; fixture Elo diff +104 |
| Gibbs-White | GW9: 2, GW10: 5, GW11: 2, GW12: 13, GW13: 8 | NFO | Midfielder | 4.94 | 5.00 | 5.10 | 4.82 | 5.00 | 19.89 | 2.52 | high | 5-GW avg pts 6.00; mins 90; xGI 0.55; current GWs 13; fixture Elo diff -5 |
| Haaland | GW9: 2, GW10: 2, GW11: 2, GW12: 9, GW13: 8 | MCI | Forward | 4.76 | 5.10 | 6.57 | 4.75 | 5.62 | 21.30 | 1.36 | high | 5-GW avg pts 4.60; mins 90; xGI 0.63; current GWs 13; fixture Elo diff +203 |
| Groß | GW9: 2, GW10: 10, GW11: 4, GW12: 2, GW13: 3 | BHA | Midfielder | 4.62 | 4.76 | 5.82 | 4.59 | 4.59 | 19.53 | 3.05 | high | 5-GW avg pts 4.20; mins 90; xGI 0.62; current GWs 13; fixture Elo diff +71 |
| Calvert-Lewin | GW9: 2, GW10: 2, GW11: 9, GW12: 7, GW13: 2 | LEE | Forward | 4.62 | 3.26 | 4.25 | 3.44 | 4.27 | 15.93 | 2.57 | high | 5-GW avg pts 4.40; mins 87; xGI 0.62; current GWs 13; fixture Elo diff +34 |
| Ampadu | GW9: 3, GW10: 3, GW11: 7, GW12: 6, GW13: 4 | LEE | Midfielder | 4.54 | 3.23 | 4.30 | 3.35 | 4.10 | 15.70 | 2.96 | high | 5-GW avg pts 4.60; mins 90; xGI 0.18; current GWs 13; fixture Elo diff +34 |
| Evanilson | GW9: 9, GW10: 9, GW11: 6, GW12: 7, GW13: 2 | BOU | Forward | 4.54 | 2.65 | 4.57 | 3.59 | 3.59 | 15.24 | 2.24 | high | 5-GW avg pts 6.60; mins 82; xGI 0.58; current GWs 13; fixture Elo diff +104 |
| Barnes | GW9: 2, GW10: 2, GW11: 7, GW12: 9, GW13: 15 | NEW | Midfielder | 4.42 | 4.77 | 3.56 | 3.14 | 4.05 | 16.19 | 2.57 | high | 5-GW avg pts 7.00; mins 90; xGI 0.68; current GWs 13; fixture Elo diff +36 |
| Isak | GW9: 2, GW10: 8, GW11: 5, GW12: 2, GW13: 2 | LIV | Forward | 4.25 | 4.95 | 5.14 | 5.10 | 4.52 | 19.10 | 2.01 | high | 5-GW avg pts 3.80; mins 89; xGI 0.72; current GWs 13; fixture Elo diff +139 |
| Garner | GW9: 3, GW10: 2, GW11: 4, GW12: 2, GW13: 3 | EVE | Midfielder | 4.23 | 3.56 | 4.08 | 4.20 | 3.24 | 15.58 | 2.60 | high | 5-GW avg pts 2.80; mins 89; xGI 0.21; current GWs 13; fixture Elo diff -33 |
| Manzambi | GW9: 7, GW10: 2, GW11: 1, GW12: 9, GW13: 2 | AVL | Midfielder | 4.22 | 4.06 | 3.33 | 4.23 | 3.77 | 15.76 | 2.50 | high | 5-GW avg pts 4.20; mins 75; xGI 0.33; current GWs 13; fixture Elo diff +120 |
| Ødegaard | GW9: 3, GW10: 11, GW11: 5, GW12: 1, GW13: 2 | ARS | Midfielder | 4.21 | 3.66 | 3.75 | 4.19 | 4.20 | 15.96 | 2.42 | high | 5-GW avg pts 4.40; mins 83; xGI 0.35; current GWs 13; fixture Elo diff +228 |
| Branthwaite | GW9: 9, GW10: 3, GW11: 2, GW12: 4, GW13: 3 | EVE | Defender | 4.14 | 3.42 | 3.96 | 4.20 | 3.13 | 15.21 | 2.76 | high | 5-GW avg pts 4.20; mins 88; xGI 0.18; current GWs 13; fixture Elo diff -33 |
| Dewsbury-Hall | GW9: 4, GW10: 9, GW11: 2, GW12: 6, GW13: 1 | EVE | Midfielder | 4.11 | 3.27 | 3.86 | 4.20 | 3.04 | 14.91 | 2.23 | high | 5-GW avg pts 4.40; mins 85; xGI 0.23; current GWs 13; fixture Elo diff -33 |
| Palmer | GW9: 8, GW10: 2, GW11: 2, GW12: 2, GW13: 2 | CHE | Midfielder | 4.09 | 2.88 | 4.20 | 4.15 | 3.97 | 15.33 | 1.60 | high | 5-GW avg pts 3.20; mins 90; xGI 0.37; current GWs 13; fixture Elo diff +10 |
| Thiaw | GW9: 0, GW10: 2, GW11: 7, GW12: 8, GW13: 5 | NEW | Defender | 4.06 | 4.13 | 3.20 | 2.78 | 3.78 | 14.55 | 2.97 | high | 5-GW avg pts 4.40; mins 71; xGI 0.24; current GWs 13; fixture Elo diff +36 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.9m**. Total available funds: **£99.2m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.0m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW9: 6, GW10: 8, GW11: 1, GW12: 1, GW13: 2 | ARS | Defender | £8.2m | 21.70 | GW14, GW15, GW16, GW17, GW18 | GW14, GW15, GW17 | GW18 |
| Silva | GW9: 8, GW10: 3, GW11: 8, GW12: 4, GW13: 9 | BOU | Defender | £5.2m | 18.48 | GW14, GW16, GW17, GW18 | — | GW14 |
| Hill | GW9: 6, GW10: 4, GW11: 14, GW12: 4, GW13: 8 | BOU | Defender | £5.8m | 17.49 | GW14, GW16, GW17, GW18 | — | — |
| Muharemović | GW9: 3, GW10: 10, GW11: 2, GW12: 8, GW13: 1 | LEE | Defender | £5.3m | 17.12 | GW14, GW15, GW16, GW18 | — | — |
| Jacquet | GW9: 2, GW10: 4, GW11: 6, GW12: 4, GW13: 4 | LIV | Defender | £5.2m | 16.66 | GW15, GW16, GW17 | — | — |
| Haaland | GW9: 2, GW10: 2, GW11: 2, GW12: 9, GW13: 8 | MCI | Forward | £15.7m | 21.30 | GW14, GW15, GW16, GW17, GW18 | GW16, GW18 | GW15 |
| Isak | GW9: 2, GW10: 8, GW11: 5, GW12: 2, GW13: 2 | LIV | Forward | £9.5m | 19.10 | GW14, GW15, GW16, GW17, GW18 | — | GW17 |
| Emegha | GW9: 0, GW10: 1, GW11: 8, GW12: 12, GW13: 2 | CHE | Forward | £4.9m | 14.45 | GW17, GW18 | — | — |
| Horníček | GW9: 3, GW10: 3, GW11: 1, GW12: 11, GW13: 2 | NEW | Goalkeeper | £5.0m | 13.90 | GW15, GW18 | — | — |
| Petrović | GW9: 6, GW10: 2, GW11: 6, GW12: 2, GW13: 7 | BOU | Goalkeeper | £4.5m | 13.45 | GW14, GW16, GW17 | — | — |
| Gibbs-White | GW9: 2, GW10: 5, GW11: 2, GW12: 13, GW13: 8 | NFO | Midfielder | £7.9m | 19.89 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Groß | GW9: 2, GW10: 10, GW11: 4, GW12: 2, GW13: 3 | BHA | Midfielder | £6.4m | 19.53 | GW14, GW15, GW16, GW17, GW18 | — | GW16 |
| Barnes | GW9: 2, GW10: 2, GW11: 7, GW12: 9, GW13: 15 | NEW | Midfielder | £6.3m | 16.19 | GW14, GW15, GW18 | — | — |
| Gomez | GW9: 3, GW10: 9, GW11: 3, GW12: 2, GW13: 3 | BHA | Midfielder | £5.1m | 15.67 | GW14, GW15, GW16, GW17 | — | — |
| Slater | GW9: 2, GW10: 2, GW11: 3, GW12: 13, GW13: 2 | HUL | Midfielder | £4.5m | 13.36 | GW15 | — | — |

Squad cost: £99.5m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW9: 6, GW10: 8, GW11: 1, GW12: 1, GW13: 2 | ARS | Defender | £8.2m | 21.70 | GW14, GW15, GW16, GW17, GW18 | GW14, GW15, GW16, GW17, GW18 | — |
| Branthwaite | GW9: 9, GW10: 3, GW11: 2, GW12: 4, GW13: 3 | EVE | Defender | £5.5m | 15.21 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Bassey | GW9: 1, GW10: 2, GW11: 1, GW12: 3, GW13: 2 | FUL | Defender | £4.5m | 12.82 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Egan | GW9: 1, GW10: 2, GW11: 0, GW12: 0, GW13: 0 | HUL | Defender | £3.9m | 5.79 | Bench | — | — |
| Furlong | GW9: 0, GW10: 0, GW11: 1, GW12: 0, GW13: 0 | IPS | Defender | £3.9m | 0.62 | Bench | — | — |
| Isak | GW9: 2, GW10: 8, GW11: 5, GW12: 2, GW13: 2 | LIV | Forward | £9.5m | 19.10 | GW14, GW15, GW16, GW17, GW18 | — | GW16, GW17 |
| N.Jackson | GW9: 9, GW10: 11, GW11: 2, GW12: 2, GW13: 2 | AVL | Forward | £7.2m | 14.48 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Havertz | GW9: 9, GW10: 2, GW11: 5, GW12: 8, GW13: 1 | ARS | Forward | £7.4m | 11.16 | GW15, GW16 | — | — |
| Horníček | GW9: 3, GW10: 3, GW11: 1, GW12: 11, GW13: 2 | NEW | Goalkeeper | £5.0m | 13.90 | GW14, GW15, GW16, GW18 | — | — |
| Leno | GW9: 2, GW10: 3, GW11: 2, GW12: 2, GW13: 1 | FUL | Goalkeeper | £4.5m | 11.58 | GW17 | — | — |
| Gibbs-White | GW9: 2, GW10: 5, GW11: 2, GW12: 13, GW13: 8 | NFO | Midfielder | £7.9m | 19.89 | GW14, GW15, GW16, GW17, GW18 | — | GW14, GW15, GW18 |
| Wirtz | GW9: 2, GW10: 13, GW11: 14, GW12: 7, GW13: 10 | LIV | Midfielder | £7.9m | 17.23 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Rogers | GW9: 9, GW10: 2, GW11: 5, GW12: 2, GW13: 2 | CHE | Midfielder | £8.1m | 15.80 | GW14, GW16, GW17, GW18 | — | — |
| Mbeumo | GW9: 1, GW10: 2, GW11: 1, GW12: 1, GW13: 4 | MUN | Midfielder | £7.7m | 13.01 | GW14, GW15, GW17, GW18 | — | — |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | ARS | Midfielder | £7.4m | 11.59 | GW14, GW15, GW16, GW17, GW18 | — | — |

Squad cost: £98.6m.

## One-transfer recommendation

**Rice → Groß** (projected weighted XI+captain gain 8.38).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | Groß | GW9: 2, GW10: 10, GW11: 4, GW12: 2, GW13: 3 | £7.4m | £6.4m | £2.3m | 8.38 |
| Egan | GW9: 1, GW10: 2, GW11: 0, GW12: 0, GW13: 0 | Silva | GW9: 8, GW10: 3, GW11: 8, GW12: 4, GW13: 9 | £3.9m | £5.2m | £0.0m | 7.61 |
| Furlong | GW9: 0, GW10: 0, GW11: 1, GW12: 0, GW13: 0 | Silva | GW9: 8, GW10: 3, GW11: 8, GW12: 4, GW13: 9 | £3.9m | £5.2m | £0.0m | 7.61 |
| Mbeumo | GW9: 1, GW10: 2, GW11: 1, GW12: 1, GW13: 4 | Groß | GW9: 2, GW10: 10, GW11: 4, GW12: 2, GW13: 3 | £7.7m | £6.4m | £2.6m | 6.74 |
| Bassey | GW9: 1, GW10: 2, GW11: 1, GW12: 3, GW13: 2 | Silva | GW9: 8, GW10: 3, GW11: 8, GW12: 4, GW13: 9 | £4.5m | £5.2m | £0.6m | 6.00 |
| Egan | GW9: 1, GW10: 2, GW11: 0, GW12: 0, GW13: 0 | Jacquet | GW9: 2, GW10: 4, GW11: 6, GW12: 4, GW13: 4 | £3.9m | £5.2m | £0.0m | 5.25 |
| Furlong | GW9: 0, GW10: 0, GW11: 1, GW12: 0, GW13: 0 | Jacquet | GW9: 2, GW10: 4, GW11: 6, GW12: 4, GW13: 4 | £3.9m | £5.2m | £0.0m | 5.25 |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | Neto | GW9: 3, GW10: 1, GW11: 1, GW12: 9, GW13: 4 | £7.4m | £6.5m | £2.2m | 4.71 |
| Bassey | GW9: 1, GW10: 2, GW11: 1, GW12: 3, GW13: 2 | Hill | GW9: 6, GW10: 4, GW11: 14, GW12: 4, GW13: 8 | £4.5m | £5.8m | £0.0m | 4.67 |
| Rice | GW9: 8, GW10: 3, GW11: 3, GW12: 0, GW13: 1 | Barnes | GW9: 2, GW10: 2, GW11: 7, GW12: 9, GW13: 15 | £7.4m | £6.3m | £2.4m | 4.60 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
