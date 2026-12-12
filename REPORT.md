# Kalshi weather paper-trading report
_Updated 2026-12-12 15:06 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Leader so far: `live_likely_yes`**, $0.71 on $9.29 put in across 3 settled bets (+7.6%). Live: after the afternoon peak (or morning low) looks done, buy YES on the bracket holding it if it's 90c or less.

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 34 | 25 | 74% | $245.08 | $250.00 | $4.92 | +2.0% | 112 ($703.67) |
| `market_safe_no` | 28 | 25 | 89% | $266.24 | $250.00 | -$16.24 | -6.1% | 88 ($834.79) |
| `nws_edge` | 42 | 7 | 17% | $96.16 | $70.00 | -$26.16 | -27.2% | 114 ($317.41) |
| `blend_edge` | 42 | 6 | 14% | $99.40 | $60.00 | -$39.40 | -39.6% | 114 ($310.93) |
| `blend_obs_edge` | 42 | 6 | 14% | $96.57 | $60.00 | -$36.57 | -37.9% | 111 ($303.20) |
| `blend_safe_no` | 5 | 4 | 80% | $44.57 | $40.00 | -$4.57 | -10.3% | 12 ($110.87) |
| `blend_maker` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 66 ($223.75) |
| `live_dead_no` | 0 | - | - | $0.00 | $0.00 | $0.00 | - | 0 |
| `live_likely_yes` | 3 | 1 | 33% | $9.29 | $10.00 | $0.71 | +7.6% | 0 ($0.00) |
| `ladder_arb` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 6 ($9.94) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 4 | 1 | 25% | $11.35 | $10.00 | -$1.35 | -11.9% | 57 ($163.89) |
| `blend_edge / D0_morning` | 38 | 5 | 13% | $88.05 | $50.00 | -$38.05 | -43.2% | 57 ($147.04) |
| `blend_maker / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 22 ($96.75) |
| `blend_maker / D0_morning` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 44 ($127.00) |
| `blend_obs_edge / D-1_evening` | 4 | 1 | 25% | $11.35 | $10.00 | -$1.35 | -11.9% | 57 ($163.89) |
| `blend_obs_edge / D0_morning` | 38 | 5 | 13% | $85.22 | $50.00 | -$35.22 | -41.3% | 54 ($139.31) |
| `blend_safe_no / D-1_evening` | 1 | 1 | 100% | $9.44 | $10.00 | $0.56 | +5.9% | 8 ($74.23) |
| `blend_safe_no / D0_morning` | 4 | 3 | 75% | $35.13 | $30.00 | -$5.13 | -14.6% | 4 ($36.64) |
| `ladder_arb / ladder` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 6 ($9.94) |
| `live_likely_yes / D0_live` | 3 | 1 | 33% | $9.29 | $10.00 | $0.71 | +7.6% | 0 ($0.00) |
| `market_favorite / D-1_evening` | 4 | 4 | 100% | $24.56 | $40.00 | $15.44 | +62.9% | 58 ($321.08) |
| `market_favorite / D0_morning` | 30 | 21 | 70% | $220.52 | $210.00 | -$10.52 | -4.8% | 54 ($382.59) |
| `market_safe_no / D-1_evening` | 4 | 4 | 100% | $37.87 | $40.00 | $2.13 | +5.6% | 49 ($465.24) |
| `market_safe_no / D0_morning` | 24 | 21 | 88% | $228.37 | $210.00 | -$18.37 | -8.0% | 39 ($369.55) |
| `nws_edge / D-1_evening` | 4 | 1 | 25% | $11.35 | $10.00 | -$1.35 | -11.9% | 57 ($184.55) |
| `nws_edge / D0_morning` | 38 | 6 | 16% | $84.81 | $60.00 | -$24.81 | -29.3% | 57 ($132.86) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAT | SDF | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $1.88 | -$6.07 | -$2.80 | $3.73 | -$7.84 | -$5.89 | $13.01 | $1.97 | $3.14 | -$4.10 | -$6.37 | $3.51 | $2.84 | $3.53 | -$3.62 | $6.04 | -$6.57 | $3.61 | $4.92 |
| `market_safe_no` | $0.27 | -$9.26 | $0.37 | $0.65 | $0.74 | -$9.26 | $2.50 | $1.29 | $0.74 | $0.37 | $0.37 | $0.46 | - | $0.46 | $0.46 | $0.92 | -$9.54 | $0.73 | $1.49 |
| `nws_edge` | -$2.75 | $5.31 | -$2.75 | -$4.28 | $6.61 | $4.87 | -$5.23 | -$3.17 | -$3.77 | $4.63 | $5.82 | -$7.83 | -$3.48 | -$4.08 | -$4.81 | -$7.72 | $5.51 | -$2.02 | -$7.02 |
| `blend_edge` | -$2.75 | -$0.44 | -$8.21 | -$4.28 | $6.61 | $4.87 | -$5.23 | -$3.17 | -$3.77 | $2.38 | $5.82 | -$3.77 | -$3.48 | -$4.08 | -$4.81 | -$7.72 | $5.51 | -$5.86 | -$7.02 |
| `blend_obs_edge` | -$2.75 | -$0.44 | -$8.11 | -$4.28 | $6.61 | $4.87 | -$5.23 | -$3.17 | -$3.77 | $5.11 | $5.82 | -$3.77 | -$3.48 | -$4.08 | -$4.81 | -$7.72 | $5.51 | -$5.86 | -$7.02 |
| `blend_safe_no` | - | - | - | - | -$8.78 | - | $4.21 | - | - | - | - | - | - | - | - | - | - | - | - |
| `blend_maker` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `live_dead_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `live_likely_yes` | - | -$0.11 | - | - | - | - | - | - | - | - | - | -$0.11 | $0.93 | - | - | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 146 | $927.40 | $21.35 | $26.65 (44 bets) | 65% | 74% | - | 5.2% |
| `market_safe_no` | 116 | $1,096.20 | $4.83 | $18.90 (33 bets) | 95% | 89% | - | 2.2% |
| `nws_edge` | 156 | $396.50 | $17.07 | $11.25 (47 bets) | 27% | 17% | 65% | 7.1% |
| `blend_edge` | 156 | $393.50 | $16.83 | $11.75 (47 bets) | 26% | 14% | 64% | 7.3% |
| `blend_obs_edge` | 153 | $383.20 | $16.57 | $11.65 (44 bets) | 26% | 14% | 61% | 7.4% |
| `blend_safe_no` | 17 | $154.40 | $1.04 | $0.80 (4 bets) | 91% | 80% | 98% | 1.2% |
| `blend_maker` | 40 | $156.20 | $1.77 | -$14.25 | 39% | - | 72% | -8.0% |
| `live_likely_yes` | 3 | $9.20 | $0.09 | not logged yet | 31% | 33% | - | 1.0% |
| `ladder_arb` | 6 | $9.50 | $0.44 | $1.95 | 17% | - | - | 25.2% |

Maker orders: 92 placed, 40 filled, 26 expired unfilled, 26 still resting (fill rate 61% of decided orders).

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

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 24 | 0.1312 | 0.0498 | market |
| `blend_edge` | D0_morning | 228 | 0.1278 | 0.0558 | market |
| `blend_obs_edge` | D-1_evening | 24 | 0.1312 | 0.0498 | market |
| `blend_obs_edge` | D0_morning | 228 | 0.1194 | 0.0558 | market |
| `blend_safe_no` | D-1_evening | 24 | 0.1312 | 0.0498 | market |
| `blend_safe_no` | D0_morning | 228 | 0.1194 | 0.0558 | market |
| `nws_edge` | D-1_evening | 24 | 0.1188 | 0.0498 | market |
| `nws_edge` | D0_morning | 228 | 0.1168 | 0.0558 | market |

## Recent settled bets

| Day | City | High/low | Strategy | Window | Bucket | Side | Price | In | Out | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-12-11 | DEN | high | `nws_edge` | D-1_evening | 63° or above | NO | 0.62 | $6.37 | $10.00 | won |
| 2026-12-11 | PHX | high | `nws_edge` | D-1_evening | 71° to 72° | NO | 0.25 | $2.64 | $0.00 | lost |
| 2026-12-11 | DEN | low | `nws_edge` | D-1_evening | 33° or above | YES | 0.06 | $0.64 | $0.00 | lost |
| 2026-12-11 | PHX | low | `nws_edge` | D-1_evening | 47° or above | NO | 0.16 | $1.70 | $0.00 | lost |
| 2026-12-11 | AUS | high | `nws_edge` | D0_morning | 69° to 70° | NO | 0.44 | $4.58 | $10.00 | won |
| 2026-12-11 | CHI | high | `nws_edge` | D0_morning | 43° to 44° | NO | 0.40 | $4.17 | $0.00 | lost |
| 2026-12-11 | DEN | high | `nws_edge` | D0_morning | 61° to 62° | NO | 0.54 | $5.58 | $0.00 | lost |
| 2026-12-11 | MIA | high | `nws_edge` | D0_morning | 71° to 72° | NO | 0.27 | $2.84 | $0.00 | lost |
| 2026-12-11 | NYC | high | `nws_edge` | D0_morning | 49° to 50° | NO | 0.30 | $3.15 | $0.00 | lost |
| 2026-12-11 | PHL | high | `nws_edge` | D0_morning | 49° to 50° | NO | 0.41 | $4.27 | $0.00 | lost |
| 2026-12-11 | ATL | high | `nws_edge` | D0_morning | 54° to 55° | NO | 0.24 | $2.53 | $0.00 | lost |
| 2026-12-11 | BOS | high | `nws_edge` | D0_morning | 48° to 49° | YES | 0.02 | $0.22 | $0.00 | lost |
| 2026-12-11 | DAL | high | `nws_edge` | D0_morning | 70° to 71° | NO | 0.24 | $2.53 | $10.00 | won |
| 2026-12-11 | DCA | high | `nws_edge` | D0_morning | 54° to 55° | NO | 0.42 | $4.38 | $0.00 | lost |
| 2026-12-11 | EWR | high | `nws_edge` | D0_morning | 52° to 53° | NO | 0.27 | $2.84 | $0.00 | lost |
| 2026-12-11 | HOU | high | `nws_edge` | D0_morning | 68° to 69° | NO | 0.35 | $3.66 | $0.00 | lost |
| 2026-12-11 | MSP | high | `nws_edge` | D0_morning | 49° to 50° | NO | 0.39 | $4.07 | $10.00 | won |
| 2026-12-11 | MSY | high | `nws_edge` | D0_morning | 61° to 62° | NO | 0.35 | $3.66 | $0.00 | lost |
| 2026-12-11 | OKC | high | `nws_edge` | D0_morning | 64° to 65° | NO | 0.38 | $3.97 | $0.00 | lost |
| 2026-12-11 | PHX | high | `nws_edge` | D0_morning | 71° to 72° | NO | 0.27 | $2.84 | $0.00 | lost |
| 2026-12-11 | SAT | high | `nws_edge` | D0_morning | 67° to 68° | NO | 0.42 | $4.38 | $10.00 | won |
| 2026-12-11 | SDF | high | `nws_edge` | D0_morning | 46° to 47° | YES | 0.06 | $0.64 | $0.00 | lost |
| 2026-12-11 | TTN | high | `nws_edge` | D0_morning | 49° to 50° | NO | 0.38 | $3.97 | $0.00 | lost |
| 2026-12-11 | ATL | low | `nws_edge` | D0_morning | 37° to 38° | NO | 0.02 | $0.22 | $0.00 | lost |
| 2026-12-11 | AUS | low | `nws_edge` | D0_morning | 30° to 31° | NO | 0.01 | $0.11 | $0.00 | lost |
| 2026-12-11 | BOS | low | `nws_edge` | D0_morning | 34° to 35° | NO | 0.24 | $2.53 | $0.00 | lost |
| 2026-12-11 | CHI | low | `nws_edge` | D0_morning | 27° to 28° | NO | 0.01 | $0.11 | $0.00 | lost |
| 2026-12-11 | DAL | low | `nws_edge` | D0_morning | 40° to 41° | NO | 0.08 | $0.86 | $0.00 | lost |
| 2026-12-11 | DCA | low | `nws_edge` | D0_morning | 41° to 42° | NO | 0.07 | $0.75 | $10.00 | won |
| 2026-12-11 | DEN | low | `nws_edge` | D0_morning | 33° or above | YES | 0.25 | $2.64 | $0.00 | lost |

## Open paper bets

| Day | City | High/low | Strategy | Window | Bucket | Side | Price | Model chance | In |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-12-11 | LAS | high | `blend_edge` | D-1_evening | 58° to 59° | NO | 0.36 | 74% | $3.77 |
| 2026-12-11 | LAS | low | `blend_edge` | D-1_evening | 36° or below | YES | 0.02 | 34% | $0.22 |
| 2026-12-11 | LAS | high | `blend_edge` | D0_morning | 57° or below | YES | 0.16 | 40% | $1.70 |
| 2026-12-11 | LAS | low | `blend_edge` | D0_morning | 39° to 40° | NO | 0.02 | 84% | $0.22 |
| 2026-12-11 | LAS | high | `blend_obs_edge` | D-1_evening | 58° to 59° | NO | 0.36 | 74% | $3.77 |
| 2026-12-11 | LAS | low | `blend_obs_edge` | D-1_evening | 36° or below | YES | 0.02 | 34% | $0.22 |
| 2026-12-11 | LAS | high | `blend_obs_edge` | D0_morning | 57° or below | YES | 0.16 | 40% | $1.70 |
| 2026-12-11 | LAS | low | `blend_obs_edge` | D0_morning | 39° to 40° | NO | 0.02 | 76% | $0.22 |
| 2026-12-11 | LAS | high | `market_favorite` | D-1_evening | 58° to 59° | YES | 0.65 | - | $6.66 |
| 2026-12-11 | LAS | low | `market_favorite` | D-1_evening | 41° to 42° | YES | 0.53 | - | $5.48 |
| 2026-12-11 | LAS | high | `market_favorite` | D0_morning | 58° to 59° | YES | 0.59 | - | $6.07 |
| 2026-12-11 | LAS | low | `market_favorite` | D0_morning | 39° to 40° | YES | 0.99 | - | $9.91 |
| 2026-12-11 | LAS | low | `market_safe_no` | D-1_evening | 43° to 44° | NO | 0.97 | - | $9.73 |
| 2026-12-11 | LAS | high | `nws_edge` | D-1_evening | 58° to 59° | NO | 0.36 | 74% | $3.77 |
| 2026-12-11 | LAS | low | `nws_edge` | D-1_evening | 39° to 40° | NO | 0.53 | 86% | $5.48 |
| 2026-12-11 | LAS | high | `nws_edge` | D0_morning | 58° to 59° | NO | 0.42 | 66% | $4.38 |
| 2026-12-11 | LAS | low | `nws_edge` | D0_morning | 39° to 40° | NO | 0.02 | 89% | $0.22 |
| 2026-12-11 | LAX | high | `blend_edge` | D-1_evening | 68° or below | YES | 0.03 | 25% | $0.33 |
| 2026-12-11 | LAX | low | `blend_edge` | D-1_evening | 46° or below | YES | 0.01 | 36% | $0.11 |
| 2026-12-11 | LAX | high | `blend_edge` | D0_morning | 68° or below | YES | 0.03 | 22% | $0.33 |
| 2026-12-11 | LAX | low | `blend_edge` | D0_morning | 51° to 52° | NO | 0.30 | 88% | $3.15 |
| 2026-12-11 | LAX | high | `blend_obs_edge` | D-1_evening | 68° or below | YES | 0.03 | 25% | $0.33 |
| 2026-12-11 | LAX | low | `blend_obs_edge` | D-1_evening | 46° or below | YES | 0.01 | 36% | $0.11 |
| 2026-12-11 | LAX | high | `blend_obs_edge` | D0_morning | 68° or below | YES | 0.03 | 22% | $0.33 |
| 2026-12-11 | LAX | low | `blend_obs_edge` | D0_morning | 51° to 52° | NO | 0.30 | 86% | $3.15 |
| 2026-12-11 | LAX | high | `market_favorite` | D-1_evening | 71° to 72° | YES | 0.48 | - | $4.98 |
| 2026-12-11 | LAX | low | `market_favorite` | D-1_evening | 51° to 52° | YES | 0.46 | - | $4.78 |
| 2026-12-11 | LAX | high | `market_favorite` | D0_morning | 71° to 72° | YES | 0.48 | - | $4.98 |
| 2026-12-11 | LAX | low | `market_favorite` | D0_morning | 51° to 52° | YES | 0.91 | - | $9.16 |
| 2026-12-11 | LAX | high | `market_safe_no` | D-1_evening | 73° to 74° | NO | 0.92 | - | $9.26 |
| 2026-12-11 | LAX | low | `market_safe_no` | D-1_evening | 53° to 54° | NO | 0.92 | - | $9.26 |
| 2026-12-11 | LAX | high | `market_safe_no` | D0_morning | 73° to 74° | NO | 0.92 | - | $9.26 |
| 2026-12-11 | LAX | low | `market_safe_no` | D0_morning | 49° to 50° | NO | 0.93 | - | $9.35 |
| 2026-12-11 | LAX | high | `nws_edge` | D-1_evening | 71° to 72° | NO | 0.53 | 74% | $5.48 |
| 2026-12-11 | LAX | low | `nws_edge` | D-1_evening | 55° or above | YES | 0.02 | 20% | $0.22 |
| 2026-12-11 | LAX | high | `nws_edge` | D0_morning | 69° to 70° | NO | 0.58 | 72% | $5.98 |
| 2026-12-11 | LAX | low | `nws_edge` | D0_morning | 51° to 52° | NO | 0.30 | 81% | $3.15 |
| 2026-12-11 | SAN | high | `blend_edge` | D-1_evening | 69° to 70° | NO | 0.57 | 79% | $5.88 |
| 2026-12-11 | SAN | low | `blend_edge` | D-1_evening | 47° to 48° | NO | 0.63 | 88% | $6.47 |
| 2026-12-11 | SAN | high | `blend_edge` | D0_morning | 73° to 74° | YES | 0.03 | 23% | $0.33 |
| 2026-12-11 | SAN | low | `blend_edge` | D0_morning | 51° to 52° | YES | 0.01 | 24% | $0.11 |
| 2026-12-11 | SAN | high | `blend_obs_edge` | D-1_evening | 69° to 70° | NO | 0.57 | 79% | $5.88 |
| 2026-12-11 | SAN | low | `blend_obs_edge` | D-1_evening | 47° to 48° | NO | 0.63 | 88% | $6.47 |
| 2026-12-11 | SAN | high | `blend_obs_edge` | D0_morning | 73° to 74° | YES | 0.03 | 23% | $0.33 |
| 2026-12-11 | SAN | low | `blend_obs_edge` | D0_morning | 46° or below | YES | 0.20 | 27% | $2.12 |
| 2026-12-11 | SAN | high | `market_favorite` | D-1_evening | 71° to 72° | YES | 0.51 | - | $5.28 |
| 2026-12-11 | SAN | low | `market_favorite` | D-1_evening | 47° to 48° | YES | 0.46 | - | $4.78 |
| 2026-12-11 | SAN | high | `market_favorite` | D0_morning | 69° to 70° | YES | 0.57 | - | $5.88 |
| 2026-12-11 | SAN | low | `market_favorite` | D0_morning | 47° to 48° | YES | 0.95 | - | $9.54 |
| 2026-12-11 | SAN | low | `market_safe_no` | D-1_evening | 46° or below | NO | 0.95 | - | $9.54 |
| 2026-12-11 | SAN | low | `market_safe_no` | D-1_evening | 51° to 52° | NO | 0.93 | - | $9.35 |
| 2026-12-11 | SAN | low | `market_safe_no` | D0_morning | 49° to 50° | NO | 0.93 | - | $9.35 |
| 2026-12-11 | SAN | high | `nws_edge` | D-1_evening | 69° to 70° | NO | 0.57 | 81% | $5.88 |
| 2026-12-11 | SAN | low | `nws_edge` | D-1_evening | 47° to 48° | NO | 0.63 | 95% | $6.47 |
| 2026-12-11 | SAN | high | `nws_edge` | D0_morning | 73° to 74° | YES | 0.03 | 28% | $0.33 |
| 2026-12-11 | SAN | low | `nws_edge` | D0_morning | 51° to 52° | YES | 0.01 | 34% | $0.11 |
| 2026-12-11 | SEA | high | `blend_edge` | D-1_evening | 46° to 47° | NO | 0.39 | 79% | $4.07 |
| 2026-12-11 | SEA | low | `blend_edge` | D-1_evening | 37° to 38° | NO | 0.55 | 74% | $5.68 |
| 2026-12-11 | SEA | high | `blend_edge` | D0_morning | 46° to 47° | NO | 0.40 | 76% | $4.17 |
| 2026-12-11 | SEA | low | `blend_edge` | D0_morning | 37° to 38° | NO | 0.53 | 66% | $5.48 |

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
| kalshi | 2 | 2026-12-12 | 40079 |
| forecasts | 2 | 2026-12-12 | 4583 |
| obs | 2 | 2026-12-12 | 385 |

Kalshi temperature series seen: 126. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

CLI reports stored: 8275. Settled Kalshi markets stored: 1668.
