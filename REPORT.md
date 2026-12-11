# Kalshi weather paper-trading report
_Updated 2026-12-11 22:04 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**No settled bets yet.** Bets settle the morning after each market's day.

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 88 ($554.64) |
| `market_safe_no` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 70 ($664.70) |
| `nws_edge` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 95 ($262.86) |
| `blend_edge` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 95 ($236.76) |
| `blend_obs_edge` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 95 ($230.68) |
| `blend_safe_no` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 11 ($99.72) |
| `live_dead_no` | 0 | - | - | $0.00 | $0.00 | $0.00 | - | 0 |
| `live_likely_yes` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 1 ($0.11) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 47 ($123.57) |
| `blend_edge / D0_morning` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 48 ($113.19) |
| `blend_obs_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 47 ($123.57) |
| `blend_obs_edge / D0_morning` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 48 ($107.11) |
| `blend_safe_no / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 7 ($64.59) |
| `blend_safe_no / D0_morning` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 4 ($35.13) |
| `live_likely_yes / D0_live` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 1 ($0.11) |
| `market_favorite / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 48 ($262.22) |
| `market_favorite / D0_morning` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 40 ($292.42) |
| `market_safe_no / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 40 ($379.38) |
| `market_safe_no / D0_morning` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 30 ($285.32) |
| `nws_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 47 ($150.05) |
| `nws_edge / D0_morning` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 48 ($112.81) |

## Net by city

_Nothing settled yet._

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| om_ecmwf | D-1_evening | 2 | 8.10 | -5.10 | 0% |
| om_nbm | D-1_evening | 2 | 8.20 | -5.90 | 0% |
| om_gem | D-1_evening | 2 | 8.95 | -5.85 | 0% |
| nws_hourly | D-1_evening | 2 | 9.50 | -6.50 | 0% |
| blend_edge (bias-corrected) | D-1_evening | 2 | 9.54 | -6.46 | 0% |
| om_icon | D-1_evening | 2 | 9.55 | -8.15 | 0% |
| nws_grid | D-1_evening | 2 | 10.00 | -7.00 | 0% |
| nws_text | D-1_evening | 2 | 10.00 | -7.00 | 0% |
| nws_edge (bias-corrected) | D-1_evening | 2 | 10.00 | -7.00 | 0% |
| om_best | D-1_evening | 2 | 11.00 | -6.60 | 0% |
| om_gfs | D-1_evening | 2 | 11.00 | -6.60 | 0% |
| om_hrrr | D-1_evening | 2 | 11.00 | -6.60 | 0% |
| market (price-implied) | D-1_evening | 2 | 12.69 | -6.81 | 0% |
| om_gem | D0_morning | 6 | 12.57 | -11.47 | 17% |
| nws_grid | D0_morning | 6 | 12.83 | -11.83 | 33% |
| nws_edge (bias-corrected) | D0_morning | 6 | 12.83 | -11.83 | 33% |
| nws_text | D0_morning | 6 | 13.17 | -12.17 | 17% |
| blend_edge (bias-corrected) | D0_morning | 6 | 13.37 | -12.59 | 0% |
| om_best | D0_morning | 6 | 13.48 | -12.52 | 17% |
| om_gfs | D0_morning | 6 | 13.48 | -12.52 | 17% |
| om_hrrr | D0_morning | 6 | 13.48 | -12.52 | 17% |
| market (price-implied) | D0_morning | 6 | 13.60 | -11.73 | 33% |
| om_icon | D0_morning | 6 | 13.65 | -13.05 | 0% |
| om_ecmwf | D0_morning | 6 | 13.88 | -13.38 | 0% |
| om_nbm | D0_morning | 6 | 14.10 | -13.40 | 0% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

_No settled days yet._

## Recent settled bets

_None yet._

## Open paper bets

| Day | City | High/low | Strategy | Window | Bucket | Side | Price | Model chance | In |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-12-11 | ATL | high | `blend_edge` | D0_morning | 54° to 55° | NO | 0.24 | 83% | $2.53 |
| 2026-12-11 | ATL | low | `blend_edge` | D0_morning | 37° to 38° | NO | 0.02 | 66% | $0.22 |
| 2026-12-11 | ATL | high | `blend_obs_edge` | D0_morning | 54° to 55° | NO | 0.24 | 83% | $2.53 |
| 2026-12-11 | ATL | low | `blend_obs_edge` | D0_morning | 37° to 38° | NO | 0.02 | 41% | $0.22 |
| 2026-12-11 | ATL | high | `market_favorite` | D0_morning | 54° to 55° | YES | 0.80 | - | $8.12 |
| 2026-12-11 | ATL | high | `market_safe_no` | D0_morning | 56° or above | NO | 0.97 | - | $9.73 |
| 2026-12-11 | ATL | high | `nws_edge` | D0_morning | 54° to 55° | NO | 0.24 | 81% | $2.53 |
| 2026-12-11 | ATL | low | `nws_edge` | D0_morning | 37° to 38° | NO | 0.02 | 72% | $0.22 |
| 2026-12-11 | AUS | high | `blend_edge` | D0_morning | 66° or below | YES | 0.03 | 35% | $0.33 |
| 2026-12-11 | AUS | low | `blend_edge` | D0_morning | 30° to 31° | NO | 0.01 | 90% | $0.11 |
| 2026-12-11 | AUS | high | `blend_obs_edge` | D0_morning | 66° or below | YES | 0.03 | 35% | $0.33 |
| 2026-12-11 | AUS | low | `blend_obs_edge` | D0_morning | 30° to 31° | NO | 0.01 | 58% | $0.11 |
| 2026-12-11 | AUS | high | `market_favorite` | D0_morning | 69° to 70° | YES | 0.59 | - | $6.07 |
| 2026-12-11 | AUS | high | `market_safe_no` | D0_morning | 71° to 72° | NO | 0.92 | - | $9.26 |
| 2026-12-11 | AUS | high | `nws_edge` | D0_morning | 69° to 70° | NO | 0.44 | 66% | $4.58 |
| 2026-12-11 | AUS | low | `nws_edge` | D0_morning | 30° to 31° | NO | 0.01 | 66% | $0.11 |
| 2026-12-11 | BOS | high | `blend_edge` | D0_morning | 46° to 47° | NO | 0.55 | 72% | $5.68 |
| 2026-12-11 | BOS | low | `blend_edge` | D0_morning | 34° to 35° | NO | 0.24 | 70% | $2.53 |
| 2026-12-11 | BOS | high | `blend_obs_edge` | D0_morning | 46° to 47° | NO | 0.55 | 72% | $5.68 |
| 2026-12-11 | BOS | low | `blend_obs_edge` | D0_morning | 33° or below | YES | 0.23 | 76% | $2.43 |
| 2026-12-11 | BOS | high | `market_favorite` | D0_morning | 44° to 45° | YES | 0.46 | - | $4.78 |
| 2026-12-11 | BOS | low | `market_favorite` | D0_morning | 34° to 35° | YES | 0.79 | - | $8.02 |
| 2026-12-11 | BOS | high | `market_safe_no` | D0_morning | 42° to 43° | NO | 0.96 | - | $9.63 |
| 2026-12-11 | BOS | high | `nws_edge` | D0_morning | 48° to 49° | YES | 0.02 | 28% | $0.22 |
| 2026-12-11 | BOS | low | `nws_edge` | D0_morning | 34° to 35° | NO | 0.24 | 72% | $2.53 |
| 2026-12-11 | CHI | high | `blend_edge` | D0_morning | 43° to 44° | NO | 0.40 | 77% | $4.17 |
| 2026-12-11 | CHI | low | `blend_edge` | D0_morning | 27° to 28° | NO | 0.01 | 69% | $0.11 |
| 2026-12-11 | CHI | high | `blend_obs_edge` | D0_morning | 43° to 44° | NO | 0.40 | 77% | $4.17 |
| 2026-12-11 | CHI | low | `blend_obs_edge` | D0_morning | 27° to 28° | NO | 0.01 | 34% | $0.11 |
| 2026-12-11 | CHI | high | `market_favorite` | D0_morning | 43° to 44° | YES | 0.61 | - | $6.27 |
| 2026-12-11 | CHI | high | `market_safe_no` | D0_morning | 45° to 46° | NO | 0.93 | - | $9.35 |
| 2026-12-11 | CHI | high | `nws_edge` | D0_morning | 43° to 44° | NO | 0.40 | 72% | $4.17 |
| 2026-12-11 | CHI | low | `nws_edge` | D0_morning | 27° to 28° | NO | 0.01 | 81% | $0.11 |
| 2026-12-11 | DAL | high | `blend_edge` | D0_morning | 70° to 71° | NO | 0.24 | 86% | $2.53 |
| 2026-12-11 | DAL | low | `blend_edge` | D0_morning | 40° to 41° | NO | 0.08 | 81% | $0.86 |
| 2026-12-11 | DAL | high | `blend_obs_edge` | D0_morning | 70° to 71° | NO | 0.24 | 86% | $2.53 |
| 2026-12-11 | DAL | low | `blend_obs_edge` | D0_morning | 40° to 41° | NO | 0.08 | 84% | $0.86 |
| 2026-12-11 | DAL | high | `blend_safe_no` | D0_morning | 72° to 73° | NO | 0.87 | 97% | $8.78 |
| 2026-12-11 | DAL | high | `market_favorite` | D0_morning | 70° to 71° | YES | 0.79 | - | $8.02 |
| 2026-12-11 | DAL | low | `market_favorite` | D0_morning | 40° to 41° | YES | 0.98 | - | $9.82 |
| 2026-12-11 | DAL | high | `market_safe_no` | D0_morning | 68° to 69° | NO | 0.92 | - | $9.26 |
| 2026-12-11 | DAL | high | `nws_edge` | D0_morning | 70° to 71° | NO | 0.24 | 89% | $2.53 |
| 2026-12-11 | DAL | low | `nws_edge` | D0_morning | 40° to 41° | NO | 0.08 | 81% | $0.86 |
| 2026-12-11 | DCA | high | `blend_edge` | D0_morning | 54° to 55° | NO | 0.42 | 79% | $4.38 |
| 2026-12-11 | DCA | low | `blend_edge` | D0_morning | 41° to 42° | NO | 0.07 | 76% | $0.75 |
| 2026-12-11 | DCA | high | `blend_obs_edge` | D0_morning | 54° to 55° | NO | 0.42 | 79% | $4.38 |
| 2026-12-11 | DCA | low | `blend_obs_edge` | D0_morning | 41° to 42° | NO | 0.07 | 75% | $0.75 |
| 2026-12-11 | DCA | high | `market_favorite` | D0_morning | 54° to 55° | YES | 0.59 | - | $6.07 |
| 2026-12-11 | DCA | low | `market_favorite` | D0_morning | 41° to 42° | YES | 0.98 | - | $9.82 |
| 2026-12-11 | DCA | high | `market_safe_no` | D0_morning | 50° to 51° | NO | 0.96 | - | $9.63 |
| 2026-12-11 | DCA | low | `market_safe_no` | D0_morning | 39° to 40° | NO | 0.96 | - | $9.63 |
| 2026-12-11 | DCA | high | `nws_edge` | D0_morning | 54° to 55° | NO | 0.42 | 72% | $4.38 |
| 2026-12-11 | DCA | low | `nws_edge` | D0_morning | 41° to 42° | NO | 0.07 | 66% | $0.75 |
| 2026-12-11 | DEN | high | `blend_edge` | D-1_evening | 63° or above | NO | 0.62 | 93% | $6.37 |
| 2026-12-11 | DEN | low | `blend_edge` | D-1_evening | 33° or above | YES | 0.06 | 42% | $0.64 |
| 2026-12-11 | DEN | high | `blend_edge` | D0_morning | 61° to 62° | NO | 0.54 | 89% | $5.58 |
| 2026-12-11 | DEN | low | `blend_edge` | D0_morning | 33° or above | YES | 0.25 | 53% | $2.64 |
| 2026-12-11 | DEN | high | `blend_obs_edge` | D-1_evening | 63° or above | NO | 0.62 | 93% | $6.37 |
| 2026-12-11 | DEN | low | `blend_obs_edge` | D-1_evening | 33° or above | YES | 0.06 | 42% | $0.64 |
| 2026-12-11 | DEN | high | `blend_obs_edge` | D0_morning | 61° to 62° | NO | 0.54 | 89% | $5.58 |

## Strategies

- `market_favorite`: Buy YES on the bucket the market likes most (baseline: trust the crowd).
- `market_safe_no`: Buy NO on every bucket priced 90-97c, no model (baseline for high-probability bets).
- `nws_edge`: NWS forecast high/low as a bell curve; take the single best bet with at least 5c expected edge after fees.
- `blend_edge`: Same, but the forecast is an average of NWS + GFS/HRRR/NBM/ECMWF/ICON/GEM, each corrected for its learned bias.
- `blend_obs_edge`: Blend, plus today's observed max/min so far (the high can't finish below what's already happened).
- `blend_safe_no`: Buy NO at 97c or less only where the blend+obs model says YES has a 3% chance or less.
- `live_dead_no`: Live: buy NO on a bracket the observed high/low has already passed (or YES on one already won), whenever it's under 99c.
- `live_likely_yes`: Live: after the afternoon peak (or morning low) looks done, buy YES on the bracket holding it if it's 90c or less.

## Data collected

| Feed | Days stored | Latest file | Rows in latest file |
| :--- | ---: | ---: | ---: |
| kalshi | 1 | 2026-12-11 | 48414 |
| forecasts | 1 | 2026-12-11 | 6497 |
| obs | 1 | 2026-12-11 | 943 |

Kalshi temperature series seen: 126. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHHOU, KXHIGHOU, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTSDF, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWNYC, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTKSAN, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTSDF, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

CLI reports stored: 8251. Settled Kalshi markets stored: 1440.
