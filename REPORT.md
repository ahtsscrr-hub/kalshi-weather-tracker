# Kalshi weather paper-trading report
_Updated 2026-12-12 13:05 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**No settled bets yet.** Bets settle the morning after each market's day.

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 133 ($856.71) |
| `market_safe_no` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 106 ($1,005.84) |
| `nws_edge` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 142 ($369.18) |
| `blend_edge` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 142 ($365.73) |
| `blend_obs_edge` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 140 ($355.28) |
| `blend_safe_no` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 15 ($138.07) |
| `blend_maker` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 53 ($189.28) |
| `live_dead_no` | 0 | - | - | $0.00 | $0.00 | $0.00 | - | 0 |
| `live_likely_yes` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 3 ($9.29) |
| `ladder_arb` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 6 ($9.94) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 61 ($175.24) |
| `blend_edge / D0_morning` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 81 ($190.49) |
| `blend_maker / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 22 ($96.75) |
| `blend_maker / D0_morning` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 31 ($92.53) |
| `blend_obs_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 61 ($175.24) |
| `blend_obs_edge / D0_morning` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 79 ($180.04) |
| `blend_safe_no / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 9 ($83.67) |
| `blend_safe_no / D0_morning` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 6 ($54.40) |
| `ladder_arb / ladder` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 6 ($9.94) |
| `live_likely_yes / D0_live` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 3 ($9.29) |
| `market_favorite / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 62 ($345.64) |
| `market_favorite / D0_morning` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 71 ($511.07) |
| `market_safe_no / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 53 ($503.11) |
| `market_safe_no / D0_morning` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 53 ($502.73) |
| `nws_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 61 ($195.90) |
| `nws_edge / D0_morning` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 81 ($173.28) |

## Net by city

_Nothing settled yet._

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 133 | $837.10 | $19.61 | $20.10 (31 bets) | 64% | - | - | 4.7% |
| `market_safe_no` | 106 | $1,001.40 | $4.44 | $14.50 (23 bets) | 95% | - | - | 1.9% |
| `nws_edge` | 142 | $354.00 | $15.18 | $5.90 (33 bets) | 26% | - | 64% | 6.0% |
| `blend_edge` | 142 | $350.80 | $14.93 | $6.60 (33 bets) | 26% | - | 64% | 6.1% |
| `blend_obs_edge` | 140 | $340.60 | $14.68 | $6.55 (31 bets) | 25% | - | 61% | 6.2% |
| `blend_safe_no` | 15 | $137.20 | $0.87 | $0.25 (2 bets) | 92% | - | 98% | 0.8% |
| `blend_maker` | 33 | $123.50 | $1.43 | -$12.40 | 38% | - | 72% | -8.9% |
| `live_likely_yes` | 3 | $9.20 | $0.09 | not logged yet | 31% | - | - | 1.0% |
| `ladder_arb` | 6 | $9.50 | $0.44 | $1.95 | 17% | - | - | 25.2% |

Maker orders: 79 placed, 33 filled, 26 expired unfilled, 20 still resting (fill rate 56% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +0.7 | +0.8 | +2.1 | +0.7 |
| CHI | +1.1 | +1.0 | +0.5 | +0.2 |
| MIA | +1.6 | +0.8 | +1.0 | +1.0 |
| AUS | +1.2 | +1.4 | -2.3 | -0.4 |
| DEN | +1.0 | +1.3 | -0.8 | -0.1 |
| LAX | +0.6 | +0.7 | +2.6 | +0.8 |
| PHL | +1.6 | +0.7 | +1.2 | +0.6 |
| HOU | +1.0 | +1.0 | +0.1 | +0.3 |
| DAL | +1.8 | +1.5 | +0.2 | +0.4 |
| PHX | +1.5 | +0.9 | +3.5 | +1.4 |
| SAN | +0.4 | +0.7 | +0.3 | -0.1 |
| SEA | +1.2 | +0.7 | -0.1 | +0.3 |
| SFO | +0.9 | +0.9 | +0.6 | +0.4 |
| ATL | +1.4 | +1.3 | +0.6 | +0.3 |
| BOS | +1.3 | +1.1 | +1.3 | +0.4 |
| DCA | +1.2 | +1.1 | +1.0 | +0.4 |
| LAS | +0.6 | +0.9 | +2.2 | +0.5 |
| MSP | +1.5 | +1.0 | +0.3 | +0.6 |
| MSY | +0.9 | +1.0 | -0.5 | +0.3 |
| OKC | +1.0 | +1.2 | -1.3 | -0.1 |
| SAT | +0.9 | +0.7 | -0.5 | -0.3 |
| EWR | +1.5 | +1.0 | +0.6 | +0.6 |
| SDF | +1.3 | +1.2 | +0.3 | +0.4 |
| TTN | +1.3 | +0.8 | -0.6 | +0.7 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 14 | 0.85 | -0.21 | 71% |
| blend_edge (bias-corrected) | D-1_evening | 14 | 1.60 | +0.62 | 57% |
| nws_hourly | D-1_evening | 14 | 1.64 | -0.64 | 21% |
| nws_grid | D-1_evening | 14 | 1.71 | -0.86 | 14% |
| nws_text | D-1_evening | 14 | 1.71 | -0.86 | 14% |
| nws_edge (bias-corrected) | D-1_evening | 14 | 1.71 | -0.86 | 14% |
| om_nbm | D-1_evening | 14 | 1.84 | -0.15 | 50% |
| om_ecmwf | D-1_evening | 14 | 2.03 | +0.14 | 36% |
| om_best | D-1_evening | 14 | 2.15 | +0.56 | 29% |
| om_gfs | D-1_evening | 14 | 2.15 | +0.56 | 29% |
| om_hrrr | D-1_evening | 14 | 2.15 | +0.56 | 29% |
| om_icon | D-1_evening | 14 | 2.16 | +0.84 | 43% |
| om_gem | D-1_evening | 14 | 5.06 | +4.46 | 21% |
| market (price-implied) | D0_morning | 48 | 0.70 | +0.12 | 79% |
| nws_grid | D0_morning | 48 | 1.42 | +0.21 | 25% |
| nws_edge (bias-corrected) | D0_morning | 48 | 1.42 | +0.21 | 25% |
| nws_text | D0_morning | 48 | 1.44 | +0.15 | 25% |
| blend_edge (bias-corrected) | D0_morning | 48 | 1.70 | +0.92 | 44% |
| om_icon | D0_morning | 48 | 1.85 | +0.66 | 29% |
| om_best | D0_morning | 48 | 1.86 | +0.93 | 33% |
| om_gfs | D0_morning | 48 | 1.86 | +0.93 | 33% |
| om_hrrr | D0_morning | 48 | 1.86 | +0.93 | 33% |
| om_nbm | D0_morning | 48 | 1.94 | +0.10 | 40% |
| om_ecmwf | D0_morning | 48 | 2.79 | +0.59 | 23% |
| om_gem | D0_morning | 48 | 3.58 | +3.01 | 17% |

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
| 2026-12-11 | AUS | high | `live_likely_yes` | D0_live | 69° to 70° | YES | 0.01 | - | $0.11 |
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

## Strategies

- `market_favorite`: Buy YES on the bucket the market likes most (baseline: trust the crowd).
- `market_safe_no`: Buy NO on every bucket priced 90-97c, no model (baseline for high-probability bets).
- `nws_edge`: NWS forecast high/low as a bell curve; take the single best bet with at least 5c expected edge after fees.
- `blend_edge`: Same, but the forecast is an average of NWS + GFS/HRRR/NBM/ECMWF/ICON/GEM, each corrected for its learned bias.
- `blend_obs_edge`: Blend, plus today's observed max/min so far (the high can't finish below what's already happened).
- `blend_safe_no`: Buy NO at 97c or less only where the blend+obs model says YES has a 3% chance or less.
- `blend_maker`: Same model as blend_obs_edge, but a resting buy at the bid (3c edge needed). Counts only if a later price snapshot trades through it within 6 hours; unfilled orders cost nothing.
- `live_dead_no`: Live: buy NO on a bracket the observed high/low has already passed (or YES on one already won), whenever it's under 99c.
- `live_likely_yes`: Live: after the afternoon peak (or morning low) looks done, buy YES on the bracket holding it if it's 90c or less.
- `ladder_arb`: Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

## Data collected

| Feed | Days stored | Latest file | Rows in latest file |
| :--- | ---: | ---: | ---: |
| kalshi | 2 | 2026-12-12 | 34685 |
| forecasts | 2 | 2026-12-12 | 3908 |
| obs | 2 | 2026-12-12 | 327 |

Kalshi temperature series seen: 126. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

CLI reports stored: 8272. Settled Kalshi markets stored: 1440.
