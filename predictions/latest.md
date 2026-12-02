# FPL predictions: 2026-2027, GW14

Last generated: 2026-12-02 06:03 UTC

Data commit: `96b1cca8dd72f31082c4bf43a8eb0e321be91fbb`

## Data freshness

**⚠️ Some relevant Premier League fixtures are not complete.**

- GW13: 1/10 fixtures finished. Completed clubs contribute current-season form; ARS, AVL, BHA, BOU, BRE, CHE, CRY, EVE, FUL, HUL, LEE, LIV, MCI, MUN, NEW, NFO, SUN, TOT are deferred.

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
| McBurnie | HUL | Forward | GW9: 12, GW10: 2, GW11: 13, GW12: 12 | 39 | 9.75 | 4 |
| Wirtz | LIV | Midfielder | GW9: 2, GW10: 13, GW11: 14, GW12: 7 | 36 | 9.00 | 4 |
| Van Hecke | TOT | Defender | GW9: 15, GW10: 4, GW11: 6, GW12: 7 | 32 | 8.00 | 4 |
| Rudoni | COV | Midfielder | GW9: 9, GW10: 2, GW11: 10, GW12: 2, GW13: 9 | 32 | 6.40 | 5 |
| Evanilson | BOU | Forward | GW9: 9, GW10: 9, GW11: 6, GW12: 7 | 31 | 7.75 | 4 |
| Ajer | BRE | Defender | GW9: 8, GW10: 2, GW11: 6, GW12: 14 | 30 | 7.50 | 4 |
| Barry | EVE | Forward | GW9: 9, GW10: 16, GW11: 2, GW12: 2 | 29 | 7.25 | 4 |
| Hill | BOU | Defender | GW9: 6, GW10: 4, GW11: 14, GW12: 4 | 28 | 7.00 | 4 |
| Alysson | AVL | Midfielder | GW9: 2, GW10: 16, GW11: 3, GW12: 7 | 28 | 7.00 | 4 |
| Szoboszlai | LIV | Midfielder | GW9: 1, GW10: 7, GW11: 9, GW12: 10 | 27 | 6.75 | 4 |
| Tavernier | BOU | Midfielder | GW9: 3, GW10: 3, GW11: 8, GW12: 10 | 24 | 6.00 | 4 |
| Havertz | ARS | Forward | GW9: 9, GW10: 2, GW11: 5, GW12: 8 | 24 | 6.00 | 4 |
| Van den Berg | BRE | Defender | GW9: 10, GW10: 1, GW11: 6, GW12: 7 | 24 | 6.00 | 4 |
| N.Jackson | AVL | Forward | GW9: 9, GW10: 11, GW11: 2, GW12: 2 | 24 | 6.00 | 4 |
| O.Dango | BRE | Midfielder | GW9: 6, GW10: 1, GW11: 3, GW12: 14 | 24 | 6.00 | 4 |
| Longstaff | LEE | Midfielder | GW9: 1, GW10: 2, GW11: 1, GW12: 19 | 23 | 5.75 | 4 |
| Lewis-Potter | BRE | Midfielder | GW9: 3, GW10: 1, GW11: 16, GW12: 3 | 23 | 5.75 | 4 |
| Okafor | LEE | Midfielder | GW9: 0, GW10: 5, GW11: 15, GW12: 3 | 23 | 5.75 | 4 |
| Silva | BOU | Defender | GW9: 8, GW10: 3, GW11: 8, GW12: 4 | 23 | 5.75 | 4 |
| E.Le Fée | SUN | Midfielder | GW9: 8, GW10: 11, GW11: 3, GW12: 1 | 23 | 5.75 | 4 |

Last 5 GW points are recorded current-season FPL totals, oldest to newest. Zero-point weeks are included. Double Gameweeks combine multiple matches; fewer entries mean fewer completed Gameweeks are available.

## Top GW14 player forecasts

| Player | Last 5 GW points | Club | Pos | GW14 | GW15 | GW16 | GW17 | GW18 | 5GW score | 5GW value | History coverage | Raw drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B.Fernandes | GW8: 0, GW9: 2, GW10: 10, GW11: 2, GW12: 4 | MUN | Midfielder | 5.37 | 4.80 | 3.24 | 4.85 | 5.24 | 18.82 | 1.62 | high | 5-GW avg pts 3.60; mins 72; xGI 0.59; current GWs 12; fixture Elo diff +98 |
| Gabriel | GW8: 17, GW9: 6, GW10: 8, GW11: 1, GW12: 1 | ARS | Defender | 5.32 | 5.08 | 5.52 | 5.22 | 5.24 | 21.11 | 2.61 | high | 5-GW avg pts 6.60; mins 90; xGI 0.12; current GWs 12; fixture Elo diff +228 |
| Calvert-Lewin | GW8: 2, GW9: 2, GW10: 2, GW11: 9, GW12: 7 | LEE | Forward | 5.24 | 3.17 | 3.74 | 3.73 | 5.01 | 16.70 | 2.74 | high | 5-GW avg pts 4.40; mins 86; xGI 0.63; current GWs 12; fixture Elo diff +34 |
| Muharemović | GW8: 9, GW9: 3, GW10: 10, GW11: 2, GW12: 8 | LEE | Defender | 5.15 | 3.06 | 4.27 | 3.14 | 4.83 | 16.40 | 3.15 | high | 5-GW avg pts 6.40; mins 90; xGI 0.04; current GWs 12; fixture Elo diff +34 |
| Tavernier | GW8: 10, GW9: 3, GW10: 3, GW11: 8, GW12: 10 | BOU | Midfielder | 5.08 | 3.17 | 5.04 | 4.15 | 4.08 | 17.31 | 2.51 | high | 5-GW avg pts 6.80; mins 89; xGI 0.64; current GWs 12; fixture Elo diff +104 |
| Ampadu | GW8: 2, GW9: 3, GW10: 3, GW11: 7, GW12: 6 | LEE | Midfielder | 4.88 | 3.45 | 4.37 | 3.86 | 4.68 | 16.99 | 3.21 | high | 5-GW avg pts 4.20; mins 90; xGI 0.18; current GWs 12; fixture Elo diff +34 |
| Haaland | GW8: 8, GW9: 2, GW10: 2, GW11: 2, GW12: 9 | MCI | Forward | 4.80 | 4.94 | 5.81 | 4.79 | 5.01 | 20.25 | 1.29 | high | 5-GW avg pts 4.60; mins 90; xGI 0.59; current GWs 12; fixture Elo diff +203 |
| Havertz | GW8: 1, GW9: 9, GW10: 2, GW11: 5, GW12: 8 | ARS | Forward | 4.80 | 4.99 | 5.43 | 4.73 | 4.75 | 19.79 | 2.67 | high | 5-GW avg pts 5.00; mins 69; xGI 0.33; current GWs 12; fixture Elo diff +228 |
| Wirtz | GW8: 6, GW9: 2, GW10: 13, GW11: 14, GW12: 7 | LIV | Midfielder | 4.79 | 5.32 | 5.38 | 5.55 | 5.11 | 20.83 | 2.71 | high | 5-GW avg pts 8.40; mins 82; xGI 0.62; current GWs 12; fixture Elo diff +139 |
| Justin | GW8: 6, GW9: 2, GW10: 9, GW11: 4, GW12: 6 | LEE | Defender | 4.70 | 2.98 | 3.83 | 3.47 | 4.36 | 15.49 | 3.37 | high | 5-GW avg pts 5.40; mins 89; xGI 0.23; current GWs 12; fixture Elo diff +34 |
| J.Timber | GW8: 0, GW9: 5, GW10: 6, GW11: 1, GW12: 6 | ARS | Defender | 4.68 | 4.21 | 4.65 | 4.60 | 4.62 | 18.17 | 2.80 | high | 5-GW avg pts 3.60; mins 72; xGI 0.20; current GWs 12; fixture Elo diff +228 |
| Groß | GW8: 0, GW9: 2, GW10: 10, GW11: 4, GW12: 2 | BHA | Midfielder | 4.62 | 4.41 | 5.24 | 4.42 | 4.37 | 18.49 | 2.89 | high | 5-GW avg pts 3.60; mins 90; xGI 0.60; current GWs 12; fixture Elo diff +71 |
| Isak | GW8: 9, GW9: 2, GW10: 8, GW11: 5, GW12: 2 | LIV | Forward | 4.60 | 5.42 | 5.67 | 5.73 | 5.18 | 21.14 | 2.23 | high | 5-GW avg pts 5.20; mins 86; xGI 0.69; current GWs 12; fixture Elo diff +139 |
| Evanilson | GW8: 6, GW9: 9, GW10: 9, GW11: 6, GW12: 7 | BOU | Forward | 4.58 | 2.83 | 4.63 | 3.99 | 4.00 | 16.02 | 2.39 | high | 5-GW avg pts 7.40; mins 84; xGI 0.66; current GWs 12; fixture Elo diff +104 |
| Elvedi | GW8: 0, GW9: 2, GW10: 8, GW11: 4, GW12: 8 | LEE | Defender | 4.57 | 2.81 | 3.81 | 2.89 | 4.02 | 14.59 | 3.24 | high | 5-GW avg pts 4.40; mins 72; xGI 0.12; current GWs 12; fixture Elo diff +34 |
| Konsa | GW8: 14, GW9: 10, GW10: 8, GW11: 1, GW12: 1 | ARS | Defender | 4.57 | 4.16 | 4.60 | 4.49 | 4.47 | 17.81 | 3.64 | high | 5-GW avg pts 6.80; mins 90; xGI 0.09; current GWs 12; fixture Elo diff +228 |
| Silva | GW8: 8, GW9: 8, GW10: 3, GW11: 8, GW12: 4 | BOU | Defender | 4.51 | 2.76 | 4.69 | 4.13 | 3.86 | 15.95 | 3.13 | high | 5-GW avg pts 6.20; mins 90; xGI 0.08; current GWs 12; fixture Elo diff +104 |
| Bogle | GW8: 5, GW9: 1, GW10: 7, GW11: 4, GW12: 5 | LEE | Defender | 4.50 | 3.10 | 4.04 | 3.59 | 4.22 | 15.57 | 3.18 | high | 5-GW avg pts 4.40; mins 89; xGI 0.29; current GWs 12; fixture Elo diff +34 |
| Szoboszlai | GW8: 0, GW9: 1, GW10: 7, GW11: 9, GW12: 10 | LIV | Midfielder | 4.45 | 5.15 | 5.18 | 5.10 | 4.80 | 19.69 | 2.89 | high | 5-GW avg pts 5.40; mins 56; xGI 0.27; current GWs 12; fixture Elo diff +139 |
| N.Jackson | GW8: 13, GW9: 9, GW10: 11, GW11: 2, GW12: 2 | AVL | Forward | 4.44 | 4.54 | 3.97 | 4.44 | 4.34 | 17.41 | 2.38 | high | 5-GW avg pts 7.40; mins 82; xGI 0.54; current GWs 12; fixture Elo diff +120 |

Raw drivers are descriptive inputs, not SHAP or causal attributions.
History coverage measures available rows, not calibrated prediction certainty. Missing match records do not prove that a player rested.

## Your budget

Bank: **£1.3m**. Current squad selling value: **£97.9m**. Total available funds: **£99.2m**.

A transfer can spend your bank plus the outgoing player's selling price. Keeping a player does not require buying them back at their current price.

The squad comparison below is affordable with **£0.1m** left in the bank. It may require multiple transfers; use the one-transfer recommendation for your next move.

## ML-optimal squad within your budget

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW8: 17, GW9: 6, GW10: 8, GW11: 1, GW12: 1 | ARS | Defender | £8.1m | 21.11 | GW14, GW15, GW16, GW17, GW18 | — | GW14, GW16, GW18 |
| De Cuyper | GW8: 1, GW9: 9, GW10: 6, GW11: 1, GW12: 2 | BHA | Defender | £5.6m | 17.92 | GW15, GW16, GW17 | — | — |
| Konsa | GW8: 14, GW9: 10, GW10: 8, GW11: 1, GW12: 1 | ARS | Defender | £4.9m | 17.81 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Muharemović | GW8: 9, GW9: 3, GW10: 10, GW11: 2, GW12: 8 | LEE | Defender | £5.2m | 16.40 | GW14, GW16, GW18 | — | — |
| Van Hecke | GW8: 7, GW9: 15, GW10: 4, GW11: 6, GW12: 7 | TOT | Defender | £5.3m | 14.31 | GW15 | — | — |
| Isak | GW8: 9, GW9: 2, GW10: 8, GW11: 5, GW12: 2 | LIV | Forward | £9.5m | 21.14 | GW14, GW15, GW16, GW17, GW18 | GW15, GW16, GW17 | — |
| Havertz | GW8: 1, GW9: 9, GW10: 2, GW11: 5, GW12: 8 | ARS | Forward | £7.4m | 19.79 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Calvert-Lewin | GW8: 2, GW9: 2, GW10: 2, GW11: 9, GW12: 7 | LEE | Forward | £6.1m | 16.70 | GW14, GW18 | — | — |
| Horníček | GW8: 8, GW9: 3, GW10: 3, GW11: 1, GW12: 11 | NEW | Goalkeeper | £5.0m | 14.59 | GW15, GW18 | — | — |
| Petrović | GW8: 7, GW9: 6, GW10: 2, GW11: 6, GW12: 2 | BOU | Goalkeeper | £4.5m | 14.06 | GW14, GW16, GW17 | — | — |
| Wirtz | GW8: 6, GW9: 2, GW10: 13, GW11: 14, GW12: 7 | LIV | Midfielder | £7.7m | 20.83 | GW14, GW15, GW16, GW17, GW18 | — | GW15, GW17 |
| Szoboszlai | GW8: 0, GW9: 1, GW10: 7, GW11: 9, GW12: 10 | LIV | Midfielder | £6.8m | 19.69 | GW15, GW16, GW17, GW18 | — | — |
| B.Fernandes | GW8: 0, GW9: 2, GW10: 10, GW11: 2, GW12: 4 | MUN | Midfielder | £11.6m | 18.82 | GW14, GW15, GW17, GW18 | GW14, GW18 | — |
| Groß | GW8: 0, GW9: 2, GW10: 10, GW11: 4, GW12: 2 | BHA | Midfielder | £6.4m | 18.49 | GW14, GW15, GW16, GW17 | — | — |
| Ampadu | GW8: 2, GW9: 3, GW10: 3, GW11: 7, GW12: 6 | LEE | Midfielder | £5.3m | 16.99 | GW14, GW16, GW17, GW18 | — | — |

Squad cost: £99.4m.

## Your current squad

| Player | Last 5 GW points | Club | Position | Cost | Weighted score | Starts | Captains | Vice-captains |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gabriel | GW8: 17, GW9: 6, GW10: 8, GW11: 1, GW12: 1 | ARS | Defender | £8.1m | 21.11 | GW14, GW15, GW16, GW17, GW18 | GW14, GW18 | GW16 |
| Branthwaite | GW8: 0, GW9: 9, GW10: 3, GW11: 2, GW12: 4 | EVE | Defender | £5.5m | 14.22 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Bassey | GW8: 8, GW9: 1, GW10: 2, GW11: 1, GW12: 3 | FUL | Defender | £4.5m | 12.91 | GW14, GW15, GW16, GW17 | — | — |
| Egan | GW8: 4, GW9: 1, GW10: 2, GW11: 0, GW12: 0 | HUL | Defender | £4.0m | 9.59 | GW18 | — | — |
| Furlong | GW9: 0, GW10: 0, GW11: 1, GW12: 0, GW13: 0 | IPS | Defender | £3.9m | 2.15 | Bench | — | — |
| Isak | GW8: 9, GW9: 2, GW10: 8, GW11: 5, GW12: 2 | LIV | Forward | £9.5m | 21.14 | GW14, GW15, GW16, GW17, GW18 | GW15, GW16, GW17 | GW18 |
| Havertz | GW8: 1, GW9: 9, GW10: 2, GW11: 5, GW12: 8 | ARS | Forward | £7.4m | 19.79 | GW14, GW15, GW16, GW17, GW18 | — | GW14 |
| N.Jackson | GW8: 13, GW9: 9, GW10: 11, GW11: 2, GW12: 2 | AVL | Forward | £7.3m | 17.41 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Horníček | GW8: 8, GW9: 3, GW10: 3, GW11: 1, GW12: 11 | NEW | Goalkeeper | £5.0m | 14.59 | GW14, GW15, GW16, GW18 | — | — |
| Leno | GW8: 8, GW9: 2, GW10: 3, GW11: 2, GW12: 2 | FUL | Goalkeeper | £4.5m | 12.30 | GW17 | — | — |
| Wirtz | GW8: 6, GW9: 2, GW10: 13, GW11: 14, GW12: 7 | LIV | Midfielder | £7.7m | 20.83 | GW14, GW15, GW16, GW17, GW18 | — | GW15, GW17 |
| Gibbs-White | GW8: 2, GW9: 2, GW10: 5, GW11: 2, GW12: 13 | NFO | Midfielder | £7.9m | 17.64 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Rogers | GW8: 1, GW9: 9, GW10: 2, GW11: 5, GW12: 2 | CHE | Midfielder | £8.2m | 17.59 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Mbeumo | GW8: 2, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | MUN | Midfielder | £7.7m | 12.95 | GW14, GW15, GW16, GW17, GW18 | — | — |
| Rice | GW8: 3, GW9: 8, GW10: 3, GW11: 3, GW12: 0 | ARS | Midfielder | £7.5m | 5.46 | Bench | — | — |

Squad cost: £98.7m.

## One-transfer recommendation

**Rice → Szoboszlai** (projected weighted XI+captain gain 6.82).

| Out | Last 5 GW points (out) | In | Last 5 GW points (in) | Sell | Buy | Bank after | XI+captain gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Rice | GW8: 3, GW9: 8, GW10: 3, GW11: 3, GW12: 0 | Szoboszlai | GW8: 0, GW9: 1, GW10: 7, GW11: 9, GW12: 10 | £7.4m | £6.8m | £1.9m | 6.82 |
| Mbeumo | GW8: 2, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | Szoboszlai | GW8: 0, GW9: 1, GW10: 7, GW11: 9, GW12: 10 | £7.7m | £6.8m | £2.2m | 6.73 |
| Rice | GW8: 3, GW9: 8, GW10: 3, GW11: 3, GW12: 0 | Groß | GW8: 0, GW9: 2, GW10: 10, GW11: 4, GW12: 2 | £7.4m | £6.4m | £2.3m | 5.62 |
| Mbeumo | GW8: 2, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | Groß | GW8: 0, GW9: 2, GW10: 10, GW11: 4, GW12: 2 | £7.7m | £6.4m | £2.6m | 5.54 |
| Bassey | GW8: 8, GW9: 1, GW10: 2, GW11: 1, GW12: 3 | De Cuyper | GW8: 1, GW9: 9, GW10: 6, GW11: 1, GW12: 2 | £4.5m | £5.6m | £0.2m | 4.94 |
| Rice | GW8: 3, GW9: 8, GW10: 3, GW11: 3, GW12: 0 | Tavernier | GW8: 10, GW9: 3, GW10: 3, GW11: 8, GW12: 10 | £7.4m | £6.9m | £1.8m | 4.44 |
| Mbeumo | GW8: 2, GW9: 1, GW10: 2, GW11: 1, GW12: 1 | Tavernier | GW8: 10, GW9: 3, GW10: 3, GW11: 8, GW12: 10 | £7.7m | £6.9m | £2.1m | 4.36 |
| Egan | GW8: 4, GW9: 1, GW10: 2, GW11: 0, GW12: 0 | Muharemović | GW8: 9, GW9: 3, GW10: 10, GW11: 2, GW12: 8 | £4.0m | £5.2m | £0.1m | 4.16 |
| Furlong | GW9: 0, GW10: 0, GW11: 1, GW12: 0, GW13: 0 | Muharemović | GW8: 9, GW9: 3, GW10: 10, GW11: 2, GW12: 8 | £3.9m | £5.2m | £0.0m | 4.16 |
| Rice | GW8: 3, GW9: 8, GW10: 3, GW11: 3, GW12: 0 | Ampadu | GW8: 2, GW9: 3, GW10: 3, GW11: 7, GW12: 6 | £7.4m | £5.3m | £3.4m | 4.12 |

## Limits

Predictions are estimates, not guarantees. The model does not use chips, transfer hits, price-change forecasts, or recursive future form.
