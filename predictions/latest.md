# FPL predictions: 2026-2027, GW18

Last generated: 2026-12-26 15:07 UTC

Data commit: `85dc589fc7e87d126bdb4f6c34c9208aa82052a4`

## Data freshness

**⚠️ Some relevant Premier League fixtures are not complete.**

- GW17: 0/10 fixtures finished. Completed clubs contribute current-season form; ARS, AVL, BHA, BOU, BRE, CHE, COV, CRY, EVE, FUL, HUL, IPS, LEE, LIV, MCI, MUN, NEW, NFO, SUN, TOT are deferred.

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

XI + captain is measured before autosubs; archived exclusions are omitted from forecast-skill metrics. These frozen forecasts may come from earlier model versions.

## Top 20 players over the last 5 Gameweeks

Ranked by recorded FPL points in GW13–GW17. Average is total divided by recorded Gameweeks, including zero-point weeks. Missing Gameweeks are not treated as zero. Injured and excluded players are included.

| Player | Club | Pos | GW points (oldest to newest) | Total | Average | GWs recorded |
| --- | --- | --- | --- | --- | --- | --- |
| Barnes | NEW | Midfielder | GW13: 15, GW14: 2, GW15: 3, GW16: 18 | 38 | 9.50 | 4 |
| B.Fernandes | MUN | Midfielder | GW13: 1, GW14: 16, GW15: 3, GW16: 15 | 35 | 8.75 | 4 |
| Mateta | CRY | Forward | GW13: 7, GW14: 13, GW15: 13, GW16: 2 | 35 | 8.75 | 4 |
| Alysson | AVL | Midfielder | GW13: 1, GW14: 6, GW15: 13, GW16: 15 | 35 | 8.75 | 4 |
| Haaland | MCI | Forward | GW13: 8, GW14: 6, GW15: 6, GW16: 13 | 33 | 8.25 | 4 |
| Gomez | BHA | Midfielder | GW13: 3, GW14: 3, GW15: 11, GW16: 16 | 33 | 8.25 | 4 |
| Hume | SUN | Defender | GW13: 4, GW14: 14, GW15: 4, GW16: 8 | 30 | 7.50 | 4 |
| Verbruggen | BHA | Goalkeeper | GW13: 10, GW14: 9, GW15: 2, GW16: 8 | 29 | 7.25 | 4 |
| Osorio | CRY | Midfielder | GW13: 0, GW14: 5, GW15: 11, GW16: 13 | 29 | 7.25 | 4 |
| Calvert-Lewin | LEE | Forward | GW13: 2, GW14: 13, GW15: 2, GW16: 11 | 28 | 7.00 | 4 |
| De Cuyper | BHA | Defender | GW13: 5, GW14: 6, GW15: 2, GW16: 14 | 27 | 6.75 | 4 |
| N.Jackson | AVL | Forward | GW13: 2, GW14: 1, GW15: 20, GW16: 2 | 25 | 6.25 | 4 |
| O.Dango | BRE | Midfielder | GW13: 10, GW14: 2, GW15: 6, GW16: 7 | 25 | 6.25 | 4 |
| Mendy | HUL | Defender | GW13: 6, GW14: 8, GW15: 8, GW16: 3 | 25 | 6.25 | 4 |
| Manzambi | AVL | Midfielder | GW13: 2, GW14: 1, GW15: 11, GW16: 11 | 25 | 6.25 | 4 |
| Groß | BHA | Midfielder | GW13: 3, GW14: 3, GW15: 10, GW16: 8 | 24 | 6.00 | 4 |
| F.Kadıoğlu | BHA | Defender | GW13: 10, GW14: 6, GW15: 2, GW16: 6 | 24 | 6.00 | 4 |
| Enzo | MCI | Midfielder | GW13: 11, GW14: 3, GW15: 4, GW16: 6 | 24 | 6.00 | 4 |
| Tzolakis | HUL | Goalkeeper | GW13: 3, GW14: 11, GW15: 10, GW16: 0 | 24 | 6.00 | 4 |
| Caicedo | CHE | Midfielder | GW13: 3, GW14: 16, GW15: 1, GW16: 4 | 24 | 6.00 | 4 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW18 player forecasts

| Player | Last 5 GW points | Club | Pos | GW18 | GW19 | GW20 | GW21 | GW22 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Rogers | GW12: 2, GW13: 2, GW14: 3, GW15: 10, GW16: 2 | CHE | Midfielder | 6.23 | 4.99 | 5.02 | 5.58 | 5.02 | 21.67 | 2.71 | high | 5-GW avg pts 3.80; mins 90; xGI 0.29; current GWs 16; fixture Elo diff +68 |
| Neto | GW12: 9, GW13: 4, GW14: 7, GW15: 9, GW16: 2 | CHE | Midfielder | 5.82 | 4.07 | 4.09 | 4.50 | 4.09 | 18.37 | 2.78 | high | 5-GW avg pts 6.20; mins 88; xGI 0.44; current GWs 16; fixture Elo diff +68 |
| B.Fernandes | GW12: 4, GW13: 1, GW14: 16, GW15: 3, GW16: 15 | MUN | Midfielder | 5.71 | 4.58 | 5.03 | 4.65 | 5.03 | 20.13 | 1.72 | high | 5-GW avg pts 7.80; mins 90; xGI 0.80; current GWs 16; fixture Elo diff +66 |
| Calvert-Lewin | GW12: 7, GW13: 2, GW14: 13, GW15: 2, GW16: 11 | LEE | Forward | 5.49 | 5.80 | 3.93 | 4.45 | 5.08 | 20.01 | 3.08 | high | 5-GW avg pts 7.00; mins 87; xGI 0.96; current GWs 16; fixture Elo diff +14 |
| Haaland | GW12: 9, GW13: 8, GW14: 6, GW15: 6, GW16: 13 | MCI | Forward | 5.11 | 5.74 | 5.11 | 5.62 | 4.83 | 21.20 | 1.33 | high | 5-GW avg pts 8.40; mins 90; xGI 0.95; current GWs 16; fixture Elo diff +162 |
| Barnes | GW12: 9, GW13: 15, GW14: 2, GW15: 3, GW16: 18 | NEW | Midfielder | 5.00 | 4.03 | 3.83 | 4.98 | 3.04 | 17.01 | 2.58 | high | 5-GW avg pts 9.40; mins 87; xGI 0.72; current GWs 16; fixture Elo diff -52 |
| Gabriel | GW12: 1, GW13: 2, GW14: 10, GW15: 2, GW16: 3 | ARS | Defender | 4.95 | 5.71 | 4.55 | 5.38 | 4.55 | 20.22 | 2.44 | high | 5-GW avg pts 3.60; mins 90; xGI 0.14; current GWs 16; fixture Elo diff +332 |
| Havertz | GW12: 8, GW13: 1, GW14: 2, GW15: 6, GW16: 8 | ARS | Forward | 4.71 | 5.23 | 4.67 | 4.84 | 4.67 | 19.35 | 2.58 | high | 5-GW avg pts 5.00; mins 65; xGI 0.41; current GWs 16; fixture Elo diff +332 |
| De Cuyper | GW12: 2, GW13: 5, GW14: 6, GW15: 2, GW16: 14 | BHA | Defender | 4.63 | 4.68 | 4.93 | 4.58 | 4.15 | 18.48 | 3.19 | high | 5-GW avg pts 5.80; mins 80; xGI 0.57; current GWs 16; fixture Elo diff -32 |
| Groß | GW12: 2, GW13: 3, GW14: 3, GW15: 10, GW16: 8 | BHA | Midfielder | 4.52 | 3.88 | 4.28 | 3.94 | 3.38 | 16.22 | 2.53 | high | 5-GW avg pts 5.20; mins 90; xGI 0.63; current GWs 16; fixture Elo diff -32 |
| Mbeumo | GW12: 1, GW13: 4, GW14: 2, GW15: 6, GW16: 2 | MUN | Midfielder | 4.49 | 4.17 | 4.28 | 4.15 | 4.22 | 17.11 | 2.28 | high | 5-GW avg pts 3.00; mins 67; xGI 0.67; current GWs 16; fixture Elo diff +66 |
| L.Miley | GW12: 4, GW13: 2, GW14: 2, GW15: 2, GW16: 4 | NEW | Midfielder | 4.47 | 3.43 | 3.36 | 4.38 | 2.62 | 14.88 | 2.71 | high | 5-GW avg pts 2.80; mins 90; xGI 0.11; current GWs 16; fixture Elo diff -52 |
| Muharemović | GW12: 8, GW13: 1, GW14: 4, GW15: 8, GW16: 6 | LEE | Defender | 4.39 | 4.13 | 2.88 | 3.99 | 3.61 | 15.37 | 2.79 | high | 5-GW avg pts 5.40; mins 90; xGI 0.14; current GWs 16; fixture Elo diff +14 |
| Gomez | GW12: 2, GW13: 3, GW14: 3, GW15: 11, GW16: 16 | BHA | Midfielder | 4.36 | 3.80 | 3.90 | 3.85 | 3.27 | 15.55 | 3.05 | high | 5-GW avg pts 7.00; mins 78; xGI 0.46; current GWs 16; fixture Elo diff -32 |
| Doku | GW12: 2, GW13: 6, GW14: 1, GW15: 5, GW16: 3 | MCI | Midfielder | 4.31 | 4.87 | 4.31 | 4.78 | 3.96 | 17.86 | 2.41 | high | 5-GW avg pts 3.40; mins 70; xGI 0.25; current GWs 16; fixture Elo diff +162 |
| Rice | GW12: 0, GW13: 1, GW14: 7, GW15: 2, GW16: 4 | ARS | Midfielder | 4.28 | 4.96 | 3.98 | 4.52 | 3.98 | 17.48 | 2.36 | high | 5-GW avg pts 2.80; mins 60; xGI 0.16; current GWs 16; fixture Elo diff +332 |
| Thiago | GW12: 0, GW13: 0, GW14: 9, GW15: 2, GW16: 5 | BRE | Forward | 4.23 | 3.77 | 2.61 | 3.69 | 3.70 | 14.51 | 1.84 | high | 5-GW avg pts 3.20; mins 52; xGI 0.48; current GWs 16; fixture Elo diff +2 |
| Thiaw | GW12: 8, GW13: 5, GW14: 2, GW15: 8, GW16: 2 | NEW | Defender | 4.23 | 3.37 | 3.25 | 4.14 | 2.45 | 14.23 | 2.90 | high | 5-GW avg pts 5.00; mins 90; xGI 0.26; current GWs 16; fixture Elo diff -52 |
| N.Jackson | GW12: 2, GW13: 2, GW14: 1, GW15: 20, GW16: 2 | AVL | Forward | 4.23 | 3.96 | 4.13 | 4.23 | 4.14 | 16.55 | 2.36 | high | 5-GW avg pts 5.40; mins 78; xGI 0.66; current GWs 16; fixture Elo diff +58 |
| Wirtz | GW12: 7, GW13: 10, GW14: 2, GW15: 3, GW16: 6 | LIV | Midfielder | 4.21 | 7.35 | 4.92 | 4.61 | 4.21 | 20.51 | 2.53 | high | 5-GW avg pts 5.60; mins 88; xGI 0.58; current GWs 16; fixture Elo diff +103 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.7m**. Total available funds: **£99.0m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.1m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW12: 1, GW13: 2, GW14: 10, GW15: 2, GW16: 3 | ARS | Defender | £8.3m | 20.22 | GW18, GW19, GW20, GW21, GW22 | — | — |
| De Cuyper | GW12: 2, GW13: 5, GW14: 6, GW15: 2, GW16: 14 | BHA | Defender | £5.8m | 18.48 | GW18, GW19, GW20, GW21, GW22 | — | — |
| Hume | GW12: 0, GW13: 4, GW14: 14, GW15: 4, GW16: 8 | SUN | Defender | £4.1m | 16.95 | GW19, GW21, GW22 | GW22 | — |
| Silva | GW12: 4, GW13: 9, GW14: 1, GW15: 2, GW16: 10 | BOU | Defender | £5.3m | 16.17 | GW18, GW20, GW21 | GW21 | — |
| Mukiele | GW12: 1, GW13: 4, GW14: 8, GW15: 3, GW16: 7 | SUN | Defender | £5.3m | 15.74 | GW19, GW22 | — | — |
| Calvert-Lewin | GW12: 7, GW13: 2, GW14: 13, GW15: 2, GW16: 11 | LEE | Forward | £6.5m | 20.01 | GW18, GW19, GW20, GW21, GW22 | — | GW19, GW22 |
| Havertz | GW12: 8, GW13: 1, GW14: 2, GW15: 6, GW16: 8 | ARS | Forward | £7.5m | 19.35 | GW18, GW19, GW20, GW21, GW22 | — | — |
| Kusi-Asare | GW12: 0, GW13: 0, GW14: 0, GW15: 0, GW16: 0 | FUL | Forward | £4.2m | 0.32 | Bench | — | — |
| Trafford | GW12: 7, GW13: 1, GW14: 2, GW15: 11, GW16: 6 | LEE | Goalkeeper | £5.2m | 14.01 | GW18, GW19, GW21, GW22 | — | — |
| Sels | GW12: 1, GW13: 3, GW14: 6, GW15: 1, GW16: 2 | NFO | Goalkeeper | £4.9m | 12.67 | GW20 | — | — |
| Rogers | GW12: 2, GW13: 2, GW14: 3, GW15: 10, GW16: 2 | CHE | Midfielder | £8.0m | 21.67 | GW18, GW19, GW20, GW21, GW22 | GW18 | GW21 |
| Wirtz | GW12: 7, GW13: 10, GW14: 2, GW15: 3, GW16: 6 | LIV | Midfielder | £8.1m | 20.51 | GW18, GW19, GW20, GW21, GW22 | GW19 | — |
| B.Fernandes | GW12: 4, GW13: 1, GW14: 16, GW15: 3, GW16: 15 | MUN | Midfielder | £11.7m | 20.13 | GW18, GW19, GW20, GW21, GW22 | — | GW20 |
| Gibbs-White | GW12: 13, GW13: 8, GW14: 3, GW15: 2, GW16: 2 | NFO | Midfielder | £8.0m | 19.31 | GW18, GW19, GW20, GW22 | GW20 | — |
| Neto | GW12: 9, GW13: 4, GW14: 7, GW15: 9, GW16: 2 | CHE | Midfielder | £6.6m | 18.37 | GW18, GW20, GW21 | — | GW18 |

Squad cost: £99.5m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW12: 1, GW13: 2, GW14: 10, GW15: 2, GW16: 3 | ARS | Defender | £8.3m | 20.22 | GW18, GW19, GW20, GW21, GW22 | — | GW18, GW19, GW21 |
| Branthwaite | GW12: 4, GW13: 3, GW14: 6, GW15: 3, GW16: 3 | EVE | Defender | £5.5m | 12.60 | GW18, GW19, GW20, GW21, GW22 | — | — |
| Egan | GW12: 0, GW13: 0, GW14: 8, GW15: 7, GW16: 0 | HUL | Defender | £3.9m | 10.93 | GW18, GW19, GW20, GW22 | — | — |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | FUL | Defender | £4.5m | 9.77 | GW21 | — | — |
| Furlong | GW12: 0, GW13: 0, GW14: 0, GW15: 0, GW16: 0 | IPS | Defender | £3.9m | 0.00 | Bench | — | — |
| Havertz | GW12: 8, GW13: 1, GW14: 2, GW15: 6, GW16: 8 | ARS | Forward | £7.5m | 19.35 | GW18, GW19, GW20, GW21, GW22 | — | GW22 |
| N.Jackson | GW12: 2, GW13: 2, GW14: 1, GW15: 20, GW16: 2 | AVL | Forward | £7.0m | 16.55 | GW18, GW19, GW20, GW21, GW22 | — | — |
| Isak | GW12: 2, GW13: 2, GW14: 2, GW15: 2, GW16: 2 | LIV | Forward | £9.2m | 13.72 | GW21 | — | — |
| Horníček | GW12: 11, GW13: 2, GW14: 2, GW15: 6, GW16: 2 | NEW | Goalkeeper | £5.0m | 13.25 | GW18, GW19, GW20, GW21 | — | — |
| Leno | GW12: 2, GW13: 1, GW14: 2, GW15: 1, GW16: 7 | FUL | Goalkeeper | £4.5m | 10.52 | GW22 | — | — |
| Rogers | GW12: 2, GW13: 2, GW14: 3, GW15: 10, GW16: 2 | CHE | Midfielder | £8.0m | 21.67 | GW18, GW19, GW20, GW21, GW22 | GW18, GW21, GW22 | GW20 |
| Wirtz | GW12: 7, GW13: 10, GW14: 2, GW15: 3, GW16: 6 | LIV | Midfielder | £8.1m | 20.51 | GW18, GW19, GW20, GW21, GW22 | GW19 | — |
| Gibbs-White | GW12: 13, GW13: 8, GW14: 3, GW15: 2, GW16: 2 | NFO | Midfielder | £8.0m | 19.31 | GW18, GW19, GW20, GW22 | GW20 | — |
| Rice | GW12: 0, GW13: 1, GW14: 7, GW15: 2, GW16: 4 | ARS | Midfielder | £7.4m | 17.48 | GW18, GW19, GW20, GW21, GW22 | — | — |
| Mbeumo | GW12: 1, GW13: 4, GW14: 2, GW15: 6, GW16: 2 | MUN | Midfielder | £7.5m | 17.11 | GW18, GW19, GW20, GW21, GW22 | — | — |

Squad cost: £98.3m.

## One-transfer recommendation

**Bassey → De Cuyper** (projected weighted XI+captain gain 7.64).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | De Cuyper | GW12: 2, GW13: 5, GW14: 6, GW15: 2, GW16: 14 | £4.5m | £5.8m | £0.0m | 7.64 |
| Furlong | GW12: 0, GW13: 0, GW14: 0, GW15: 0, GW16: 0 | Hume | GW12: 0, GW13: 4, GW14: 14, GW15: 4, GW16: 8 | £3.9m | £4.1m | £1.1m | 6.61 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Hume | GW12: 0, GW13: 4, GW14: 14, GW15: 4, GW16: 8 | £4.5m | £4.1m | £1.7m | 6.61 |
| Egan | GW12: 0, GW13: 0, GW14: 8, GW15: 7, GW16: 0 | Hume | GW12: 0, GW13: 4, GW14: 14, GW15: 4, GW16: 8 | £3.9m | £4.1m | £1.1m | 6.34 |
| Branthwaite | GW12: 4, GW13: 3, GW14: 6, GW15: 3, GW16: 3 | De Cuyper | GW12: 2, GW13: 5, GW14: 6, GW15: 2, GW16: 14 | £5.5m | £5.8m | £1.0m | 5.88 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Silva | GW12: 4, GW13: 9, GW14: 1, GW15: 2, GW16: 10 | £4.5m | £5.3m | £0.5m | 5.40 |
| Furlong | GW12: 0, GW13: 0, GW14: 0, GW15: 0, GW16: 0 | F.Kadıoğlu | GW12: 2, GW13: 10, GW14: 6, GW15: 2, GW16: 6 | £3.9m | £4.3m | £0.9m | 4.97 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | F.Kadıoğlu | GW12: 2, GW13: 10, GW14: 6, GW15: 2, GW16: 6 | £4.5m | £4.3m | £1.5m | 4.97 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Mukiele | GW12: 1, GW13: 4, GW14: 8, GW15: 3, GW16: 7 | £4.5m | £5.3m | £0.5m | 4.92 |
| Bassey | GW12: 3, GW13: 2, GW14: 0, GW15: 0, GW16: 3 | Gvardiol | GW12: 4, GW13: 8, GW14: 1, GW15: 3, GW16: 5 | £4.5m | £5.5m | £0.3m | 4.92 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
