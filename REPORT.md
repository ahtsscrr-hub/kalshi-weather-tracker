# Kalshi weather paper-trading report
_Updated 2026-12-13 13:16 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `market_favorite`**, $2.02 on $427.98 put in across 62 settled bets (+0.5% ± 10%), not yet distinguishable from breaking even. Buy YES on the bucket the market likes most (baseline: trust the crowd).

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 62 | 43 | 69% | $427.98 | $430.00 | $2.02 | +0.5% ± 10% | 165 ($1,027.67) |
| `market_safe_no` | 47 | 44 | 94% | $446.35 | $440.00 | -$6.35 | -1.4% ± 4% | 135 ($1,278.40) |
| `market_safe_no_97` | 1 | 1 | 100% | $9.91 | $10.00 | $0.09 | +0.9% | 98 ($965.42) |
| `nws_edge` | 70 | 14 | 20% | $184.72 | $140.00 | -$44.72 | -24.2% ± 22% | 164 ($470.57) |
| `blend_edge` | 70 | 13 | 19% | $192.54 | $130.00 | -$62.54 | -32.5% ± 21% | 166 ($505.81) |
| `blend_obs_edge` | 70 | 13 | 19% | $181.37 | $130.00 | -$51.37 | -28.3% ± 21% | 162 ($510.25) |
| `blend_safe_no` | 5 | 4 | 80% | $44.57 | $40.00 | -$4.57 | -10.3% ± 23% | 14 ($120.53) |
| `blend_maker` | 6 | 0 | 0% | $15.28 | $0.00 | -$15.28 | -100.0% ± 0% | 92 ($314.95) |
| `calib_edge` | 4 | 0 | 0% | $1.30 | $0.00 | -$1.30 | -100.0% ± 0% | 114 ($314.63) |
| `fade_nws_edge` | 1 | 1 | 100% | $9.91 | $10.00 | $0.09 | +0.9% | 97 ($705.38) |
| `fade_blend_edge` | 2 | 2 | 100% | $19.35 | $20.00 | $0.65 | +3.4% ± 3% | 105 ($743.88) |
| `live_dead_no` | 0 | - | - | $0.00 | $0.00 | $0.00 | - | 0 |
| `live_likely_yes` | 3 | 1 | 33% | $9.29 | $10.00 | $0.71 | +7.6% ± 37% | 1 ($8.69) |
| `ladder_arb` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 18 ($29.91) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 18 | 6 | 33% | $70.43 | $60.00 | -$10.43 | -14.8% ± 23% | 90 ($300.60) |
| `blend_edge / D0_morning` | 52 | 7 | 13% | $122.11 | $70.00 | -$52.11 | -42.7% ± 28% | 76 ($205.21) |
| `blend_maker / D-1_evening` | 2 | 0 | 0% | $9.60 | $0.00 | -$9.60 | -100.0% ± 0% | 33 ($145.54) |
| `blend_maker / D0_morning` | 4 | 0 | 0% | $5.68 | $0.00 | -$5.68 | -100.0% ± 0% | 59 ($169.41) |
| `blend_obs_edge / D-1_evening` | 18 | 6 | 33% | $70.43 | $60.00 | -$10.43 | -14.8% ± 23% | 90 ($300.60) |
| `blend_obs_edge / D0_morning` | 52 | 7 | 13% | $110.94 | $70.00 | -$40.94 | -36.9% ± 28% | 72 ($209.65) |
| `blend_safe_no / D-1_evening` | 1 | 1 | 100% | $9.44 | $10.00 | $0.56 | +5.9% | 9 ($81.67) |
| `blend_safe_no / D0_morning` | 4 | 3 | 75% | $35.13 | $30.00 | -$5.13 | -14.6% ± 29% | 5 ($38.86) |
| `calib_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 43 ($138.45) |
| `calib_edge / D0_morning` | 4 | 0 | 0% | $1.30 | $0.00 | -$1.30 | -100.0% ± 0% | 71 ($176.18) |
| `fade_blend_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 43 ($273.44) |
| `fade_blend_edge / D0_morning` | 2 | 2 | 100% | $19.35 | $20.00 | $0.65 | +3.4% ± 3% | 62 ($470.44) |
| `fade_nws_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 39 ($255.08) |
| `fade_nws_edge / D0_morning` | 1 | 1 | 100% | $9.91 | $10.00 | $0.09 | +0.9% | 58 ($450.30) |
| `ladder_arb / ladder` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 18 ($29.91) |
| `live_likely_yes / D0_live` | 3 | 1 | 33% | $9.29 | $10.00 | $0.71 | +7.6% ± 37% | 1 ($8.69) |
| `market_favorite / D-1_evening` | 18 | 12 | 67% | $100.93 | $120.00 | $19.07 | +18.9% ± 23% | 92 ($514.93) |
| `market_favorite / D0_morning` | 44 | 31 | 70% | $327.05 | $310.00 | -$17.05 | -5.2% ± 10% | 73 ($512.74) |
| `market_safe_no / D-1_evening` | 15 | 15 | 100% | $142.05 | $150.00 | $7.95 | +5.6% ± 1% | 77 ($729.69) |
| `market_safe_no / D0_morning` | 32 | 29 | 91% | $304.30 | $290.00 | -$14.30 | -4.7% ± 6% | 58 ($548.71) |
| `market_safe_no_97 / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 43 ($423.61) |
| `market_safe_no_97 / D0_morning` | 1 | 1 | 100% | $9.91 | $10.00 | $0.09 | +0.9% | 55 ($541.81) |
| `nws_edge / D-1_evening` | 18 | 6 | 33% | $69.35 | $60.00 | -$9.35 | -13.5% ± 23% | 89 ($291.51) |
| `nws_edge / D0_morning` | 52 | 8 | 15% | $115.37 | $80.00 | -$35.37 | -30.7% ± 29% | 75 ($179.06) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $1.88 | -$6.07 | -$2.80 | $8.34 | -$7.84 | -$5.89 | $13.01 | $1.97 | $3.14 | $1.88 | -$3.90 | $0.81 | -$6.37 | $3.51 | $2.78 | $3.53 | -$8.13 | $6.04 | $4.52 | -$6.57 | $3.61 | -$4.39 | -$5.96 | $4.92 |
| `market_safe_no` | $0.27 | -$9.26 | $0.37 | $1.02 | $0.74 | -$9.26 | $2.50 | $1.29 | $0.74 | $0.27 | $2.87 | $0.37 | $0.37 | $0.46 | $1.02 | $0.46 | $1.75 | $0.92 | $1.76 | -$9.54 | $0.73 | $1.01 | $1.30 | $1.49 |
| `market_safe_no_97` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | $0.09 | - | - | - | - | - | - | - | - | - |
| `nws_edge` | -$2.75 | $5.31 | -$2.75 | -$9.89 | $6.61 | $4.87 | -$5.23 | -$3.17 | -$3.77 | -$13.85 | -$4.83 | $4.19 | $5.82 | -$7.83 | -$3.92 | -$4.08 | -$2.98 | -$7.72 | -$2.79 | $5.51 | -$2.02 | $0.60 | $6.97 | -$7.02 |
| `blend_edge` | -$2.75 | -$0.44 | -$8.21 | -$9.89 | $6.61 | $4.87 | -$5.23 | -$3.17 | -$3.77 | -$5.91 | -$3.92 | -$3.82 | $5.82 | -$3.77 | -$6.12 | -$4.08 | -$2.98 | -$7.72 | -$2.79 | $5.51 | -$5.86 | $0.60 | $1.50 | -$7.02 |
| `blend_obs_edge` | -$2.75 | -$0.44 | -$8.11 | -$9.89 | $6.61 | $4.87 | -$5.23 | -$3.17 | -$3.77 | -$5.91 | -$3.92 | -$1.09 | $5.82 | -$3.77 | -$1.03 | -$4.08 | -$2.98 | -$7.72 | -$4.80 | $5.51 | -$5.86 | $5.86 | $1.50 | -$7.02 |
| `blend_safe_no` | - | - | - | - | -$8.78 | - | $4.21 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `blend_maker` | - | - | - | -$4.66 | - | - | - | - | - | - | - | -$5.16 | - | - | -$5.15 | - | -$0.31 | - | - | - | - | - | - | - |
| `calib_edge` | - | - | - | -$0.22 | - | - | - | - | - | - | - | -$0.11 | - | - | -$0.86 | - | -$0.11 | - | - | - | - | - | - | - |
| `fade_nws_edge` | - | - | - | $0.09 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `fade_blend_edge` | - | - | - | $0.09 | - | - | - | - | - | - | - | - | - | - | $0.56 | - | - | - | - | - | - | - | - | - |
| `live_dead_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `live_likely_yes` | - | -$0.11 | - | - | - | - | - | - | - | - | - | - | - | -$0.11 | $0.93 | - | - | - | - | - | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 227 | $1,422.10 | $33.55 | $64.10 (125 bets) | 64% | 69% | - | 6.9% |
| `market_safe_no` | 182 | $1,717.00 | $7.75 | $37.55 (99 bets) | 95% | 94% | - | 2.6% |
| `market_safe_no_97` | 99 | $973.70 | $1.63 | $13.70 | 99% | 100% | - | 1.6% |
| `nws_edge` | 234 | $629.20 | $26.09 | $30.75 (125 bets) | 28% | 20% | 65% | 9.0% |
| `blend_edge` | 236 | $671.30 | $27.05 | $35.00 (127 bets) | 30% | 19% | 64% | 9.2% |
| `blend_obs_edge` | 232 | $664.70 | $26.92 | $35.65 (123 bets) | 30% | 19% | 62% | 9.4% |
| `blend_safe_no` | 19 | $163.80 | $1.30 | $3.25 (6 bets) | 87% | 80% | 98% | 2.8% |
| `blend_maker` | 78 | $266.90 | $3.13 | -$29.65 | 35% | 0% | 70% | -9.9% |
| `calib_edge` | 118 | $303.10 | $12.83 | $20.35 | 27% | 0% | 41% | 10.9% |
| `fade_nws_edge` | 98 | $703.50 | $11.79 | $25.45 | 73% | 100% | 44% | 5.3% |
| `fade_blend_edge` | 107 | $749.90 | $13.33 | $28.95 | 71% | 100% | 43% | 5.6% |
| `live_likely_yes` | 4 | $17.80 | $0.18 | $0.15 (1 bets) | 45% | 33% | - | 1.9% |
| `ladder_arb` | 18 | $28.80 | $1.11 | $2.95 | 17% | - | - | 14.1% |

Maker orders: 173 placed, 78 filled, 75 expired unfilled, 20 still resting (fill rate 51% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +0.8 | +1.0 | +2.2 | +1.0 |
| CHI | +1.3 | +1.3 | +0.6 | +0.4 |
| MIA | +1.7 | +1.0 | +1.0 | +1.0 |
| AUS | +1.4 | +1.5 | -2.6 | -1.6 |
| DEN | +1.2 | +1.5 | -0.8 | -0.1 |
| LAX | +0.7 | +0.7 | +2.6 | +1.1 |
| PHL | +1.8 | +1.0 | +1.3 | +0.4 |
| HOU | +1.2 | +1.0 | +0.1 | +0.0 |
| DAL | +2.1 | +1.7 | +0.2 | +0.3 |
| PHX | +1.5 | +0.8 | +3.6 | +1.8 |
| SAN | +0.5 | +0.8 | +0.5 | +0.3 |
| SEA | +1.3 | +0.8 | -0.1 | +0.2 |
| SFO | +1.0 | +1.0 | +0.6 | +0.1 |
| ATL | +1.5 | +1.3 | +0.7 | +0.4 |
| BOS | +1.5 | +1.4 | +1.4 | +1.0 |
| DCA | +1.4 | +1.3 | +1.2 | +0.6 |
| LAS | +0.6 | +0.7 | +2.4 | +0.6 |
| MSP | +1.5 | +0.8 | +0.0 | -0.1 |
| MSY | +1.1 | +1.2 | -0.5 | +0.2 |
| OKC | +1.0 | +1.0 | -1.3 | -0.2 |
| SAT | +1.0 | +0.6 | -0.7 | -0.8 |
| EWR | +1.7 | +1.3 | +0.7 | +0.8 |
| SDF | +1.8 | +1.9 | +0.3 | +0.2 |
| TTN | +1.5 | +0.9 | -0.6 | +0.3 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 62 | 1.12 | -0.01 | 61% |
| nws_hourly | D-1_evening | 62 | 1.68 | +0.13 | 21% |
| om_nbm | D-1_evening | 62 | 1.86 | +0.22 | 34% |
| nws_grid | D-1_evening | 62 | 1.98 | -0.11 | 16% |
| nws_text | D-1_evening | 62 | 1.98 | -0.11 | 16% |
| nws_edge (bias-corrected) | D-1_evening | 62 | 2.25 | +0.24 | 27% |
| blend_edge (bias-corrected) | D-1_evening | 62 | 2.27 | +1.29 | 32% |
| om_best | D-1_evening | 62 | 2.43 | +1.40 | 24% |
| om_gfs | D-1_evening | 62 | 2.43 | +1.40 | 24% |
| om_hrrr | D-1_evening | 62 | 2.43 | +1.40 | 24% |
| om_icon | D-1_evening | 62 | 2.47 | +0.93 | 23% |
| om_ecmwf | D-1_evening | 62 | 2.52 | +0.97 | 26% |
| om_gem | D-1_evening | 62 | 3.97 | +2.85 | 23% |
| market (price-implied) | D0_morning | 96 | 0.74 | +0.14 | 78% |
| nws_grid | D0_morning | 96 | 1.61 | +0.01 | 23% |
| nws_text | D0_morning | 96 | 1.62 | -0.02 | 23% |
| blend_edge (bias-corrected) | D0_morning | 96 | 1.63 | +0.48 | 45% |
| nws_edge (bias-corrected) | D0_morning | 96 | 1.63 | -0.07 | 30% |
| om_nbm | D0_morning | 96 | 1.76 | -0.03 | 41% |
| om_best | D0_morning | 96 | 1.91 | +0.96 | 30% |
| om_gfs | D0_morning | 96 | 1.91 | +0.96 | 30% |
| om_hrrr | D0_morning | 96 | 1.91 | +0.96 | 30% |
| om_icon | D0_morning | 96 | 1.99 | +0.52 | 27% |
| om_ecmwf | D0_morning | 96 | 2.76 | +0.89 | 22% |
| om_gem | D0_morning | 96 | 3.43 | +2.44 | 23% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 108 | 0.1313 | 0.0771 | market |
| `blend_edge` | D0_morning | 312 | 0.1239 | 0.0549 | market |
| `blend_maker` | D-1_evening | 24 | 0.1199 | 0.0744 | market |
| `blend_maker` | D0_morning | 24 | 0.0916 | 0.0228 | market |
| `blend_obs_edge` | D-1_evening | 108 | 0.1313 | 0.0771 | market |
| `blend_obs_edge` | D0_morning | 312 | 0.1157 | 0.0549 | market |
| `blend_safe_no` | D-1_evening | 108 | 0.1313 | 0.0771 | market |
| `blend_safe_no` | D0_morning | 312 | 0.1157 | 0.0549 | market |
| `calib_edge` | D0_morning | 24 | 0.0412 | 0.0199 | market |
| `fade_blend_edge` | D0_morning | 24 | 0.1097 | 0.0199 | market |
| `fade_nws_edge` | D0_morning | 24 | 0.0890 | 0.0199 | market |
| `nws_edge` | D-1_evening | 108 | 0.1252 | 0.0771 | market |
| `nws_edge` | D0_morning | 312 | 0.1163 | 0.0549 | market |

## Recent settled bets

| Day | City | High/low | Strategy | Window | Bucket | Side | Price | In | Out | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-12-12 | MIA | low | `nws_edge` | D-1_evening | 61° or above | YES | 0.02 | $0.22 | $0.00 | lost |
| 2026-12-12 | NYC | low | `nws_edge` | D-1_evening | 42° or above | YES | 0.03 | $0.33 | $0.00 | lost |
| 2026-12-12 | PHL | low | `nws_edge` | D-1_evening | 37° to 38° | NO | 0.62 | $6.37 | $10.00 | won |
| 2026-12-12 | CHI | low | `nws_edge` | D-1_evening | 38° to 39° | NO | 0.50 | $5.18 | $0.00 | lost |
| 2026-12-12 | MIA | low | `nws_edge` | D0_morning | 57° to 58° | NO | 0.02 | $0.22 | $0.00 | lost |
| 2026-12-12 | NYC | low | `nws_edge` | D0_morning | 42° or above | YES | 0.01 | $0.11 | $0.00 | lost |
| 2026-12-12 | PHL | low | `nws_edge` | D0_morning | 35° to 36° | NO | 0.17 | $1.80 | $0.00 | lost |
| 2026-12-12 | CHI | low | `nws_edge` | D0_morning | 38° to 39° | NO | 0.04 | $0.43 | $0.00 | lost |
| 2026-12-12 | NYC | low | `market_safe_no_97` | D0_morning | 34° to 35° | NO | 0.99 | $9.91 | $10.00 | won |
| 2026-12-12 | NYC | low | `market_safe_no` | D-1_evening | 36° to 37° | NO | 0.96 | $9.63 | $10.00 | won |
| 2026-12-12 | PHL | low | `market_safe_no` | D-1_evening | 33° to 34° | NO | 0.95 | $9.54 | $10.00 | won |
| 2026-12-12 | PHL | low | `market_safe_no` | D-1_evening | 39° or above | NO | 0.95 | $9.54 | $10.00 | won |
| 2026-12-12 | CHI | low | `market_safe_no` | D-1_evening | 34° to 35° | NO | 0.96 | $9.63 | $10.00 | won |
| 2026-12-12 | NYC | low | `market_safe_no` | D0_morning | 36° to 37° | NO | 0.93 | $9.35 | $10.00 | won |
| 2026-12-12 | PHL | low | `market_safe_no` | D0_morning | 33° to 34° | NO | 0.96 | $9.63 | $10.00 | won |
| 2026-12-12 | MIA | low | `market_favorite` | D-1_evening | 57° to 58° | YES | 0.50 | $5.18 | $10.00 | won |
| 2026-12-12 | NYC | low | `market_favorite` | D-1_evening | 38° to 39° | YES | 0.48 | $4.98 | $0.00 | lost |
| 2026-12-12 | PHL | low | `market_favorite` | D-1_evening | 37° to 38° | YES | 0.46 | $4.78 | $0.00 | lost |
| 2026-12-12 | CHI | low | `market_favorite` | D-1_evening | 38° to 39° | YES | 0.53 | $5.48 | $10.00 | won |
| 2026-12-12 | MIA | low | `market_favorite` | D0_morning | 57° to 58° | YES | 0.99 | $9.91 | $10.00 | won |
| 2026-12-12 | NYC | low | `market_favorite` | D0_morning | 40° to 41° | YES | 0.49 | $5.08 | $10.00 | won |
| 2026-12-12 | PHL | low | `market_favorite` | D0_morning | 35° to 36° | YES | 0.97 | $9.73 | $10.00 | won |
| 2026-12-12 | CHI | low | `market_favorite` | D0_morning | 38° to 39° | YES | 0.99 | $9.91 | $10.00 | won |
| 2026-12-12 | CHI | low | `fade_nws_edge` | D0_morning | 38° to 39° | YES | 0.99 | $9.91 | $10.00 | won |
| 2026-12-12 | CHI | low | `fade_blend_edge` | D0_morning | 38° to 39° | YES | 0.99 | $9.91 | $10.00 | won |
| 2026-12-12 | NYC | low | `fade_blend_edge` | D0_morning | 36° to 37° | NO | 0.94 | $9.44 | $10.00 | won |
| 2026-12-12 | CHI | low | `calib_edge` | D0_morning | 38° to 39° | NO | 0.02 | $0.22 | $0.00 | lost |
| 2026-12-12 | MIA | low | `calib_edge` | D0_morning | 57° to 58° | NO | 0.01 | $0.11 | $0.00 | lost |
| 2026-12-12 | NYC | low | `calib_edge` | D0_morning | 36° to 37° | YES | 0.08 | $0.86 | $0.00 | lost |
| 2026-12-12 | PHL | low | `calib_edge` | D0_morning | 35° to 36° | NO | 0.01 | $0.11 | $0.00 | lost |

## Open paper bets

| Day | City | High/low | Strategy | Window | Bucket | Side | Price | Model chance | In |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-12-12 | ATL | high | `blend_edge` | D-1_evening | 52° or below | YES | 0.02 | 43% | $0.22 |
| 2026-12-12 | ATL | low | `blend_edge` | D-1_evening | 33° to 34° | NO | 0.54 | 76% | $5.58 |
| 2026-12-12 | ATL | high | `blend_edge` | D0_morning | 55° to 56° | NO | 0.44 | 63% | $4.58 |
| 2026-12-12 | ATL | low | `blend_edge` | D0_morning | 35° to 36° | NO | 0.34 | 73% | $3.56 |
| 2026-12-12 | ATL | high | `blend_maker` | D-1_evening | 55° to 56° | NO | 0.38 | 74% | $3.85 |
| 2026-12-12 | ATL | low | `blend_maker` | D-1_evening | 35° to 36° | NO | 0.39 | 74% | $0.00 |
| 2026-12-12 | ATL | high | `blend_maker` | D0_morning | 55° to 56° | NO | 0.43 | 63% | $4.35 |
| 2026-12-12 | ATL | low | `blend_maker` | D0_morning | 35° to 36° | NO | 0.13 | 79% | $1.32 |
| 2026-12-12 | ATL | high | `blend_obs_edge` | D-1_evening | 52° or below | YES | 0.02 | 43% | $0.22 |
| 2026-12-12 | ATL | low | `blend_obs_edge` | D-1_evening | 33° to 34° | NO | 0.54 | 76% | $5.58 |
| 2026-12-12 | ATL | high | `blend_obs_edge` | D0_morning | 55° to 56° | NO | 0.44 | 63% | $4.58 |
| 2026-12-12 | ATL | low | `blend_obs_edge` | D0_morning | 35° to 36° | NO | 0.34 | 79% | $3.56 |
| 2026-12-12 | ATL | high | `calib_edge` | D0_morning | 53° to 54° | NO | 0.64 | 69% | $6.57 |
| 2026-12-12 | ATL | low | `calib_edge` | D0_morning | 35° to 36° | NO | 0.01 | 41% | $0.11 |
| 2026-12-12 | ATL | high | `fade_blend_edge` | D0_morning | 53° to 54° | YES | 0.40 | 76% | $4.17 |
| 2026-12-12 | ATL | high | `fade_nws_edge` | D0_morning | 53° to 54° | YES | 0.40 | 96% | $4.17 |
| 2026-12-12 | ATL | high | `market_favorite` | D-1_evening | 55° to 56° | YES | 0.49 | - | $5.08 |
| 2026-12-12 | ATL | low | `market_favorite` | D-1_evening | 33° to 34° | YES | 0.51 | - | $5.28 |
| 2026-12-12 | ATL | high | `market_favorite` | D0_morning | 55° to 56° | YES | 0.57 | - | $5.88 |
| 2026-12-12 | ATL | low | `market_favorite` | D0_morning | 35° to 36° | YES | 0.87 | - | $8.78 |
| 2026-12-12 | ATL | low | `market_safe_no` | D-1_evening | 31° to 32° | NO | 0.92 | - | $9.26 |
| 2026-12-12 | ATL | low | `market_safe_no` | D-1_evening | 37° or above | NO | 0.96 | - | $9.63 |
| 2026-12-12 | ATL | high | `market_safe_no_97` | D0_morning | 52° or below | NO | 0.98 | - | $9.82 |
| 2026-12-12 | ATL | high | `nws_edge` | D-1_evening | 52° or below | YES | 0.02 | 26% | $0.22 |
| 2026-12-12 | ATL | low | `nws_edge` | D-1_evening | 33° to 34° | NO | 0.54 | 74% | $5.58 |
| 2026-12-12 | ATL | high | `nws_edge` | D0_morning | 55° to 56° | NO | 0.44 | 80% | $4.58 |
| 2026-12-12 | ATL | low | `nws_edge` | D0_morning | 35° to 36° | NO | 0.34 | 85% | $3.56 |
| 2026-12-12 | AUS | high | `blend_edge` | D-1_evening | 75° or below | YES | 0.02 | 48% | $0.22 |
| 2026-12-12 | AUS | low | `blend_edge` | D-1_evening | 55° or above | YES | 0.22 | 43% | $2.33 |
| 2026-12-12 | AUS | high | `blend_edge` | D0_morning | 78° to 79° | NO | 0.42 | 63% | $4.38 |
| 2026-12-12 | AUS | low | `blend_edge` | D0_morning | 46° or below | NO | 0.01 | 100% | $0.11 |
| 2026-12-12 | AUS | high | `blend_maker` | D-1_evening | 78° to 79° | NO | 0.40 | 74% | $4.05 |
| 2026-12-12 | AUS | low | `blend_maker` | D-1_evening | 47° to 48° | YES | 0.01 | 10% | $0.00 |
| 2026-12-12 | AUS | high | `blend_maker` | D0_morning | 78° to 79° | NO | 0.38 | 63% | $3.85 |
| 2026-12-12 | AUS | high | `blend_obs_edge` | D-1_evening | 75° or below | YES | 0.02 | 48% | $0.22 |
| 2026-12-12 | AUS | low | `blend_obs_edge` | D-1_evening | 55° or above | YES | 0.22 | 43% | $2.33 |
| 2026-12-12 | AUS | high | `blend_obs_edge` | D0_morning | 78° to 79° | NO | 0.42 | 63% | $4.38 |
| 2026-12-12 | AUS | low | `blend_safe_no` | D-1_evening | 46° or below | NO | 0.97 | 99% | $9.73 |
| 2026-12-12 | AUS | high | `calib_edge` | D0_morning | 78° to 79° | NO | 0.39 | 50% | $4.07 |
| 2026-12-12 | AUS | high | `fade_blend_edge` | D0_morning | 78° to 79° | YES | 0.64 | 63% | $6.57 |
| 2026-12-12 | AUS | high | `fade_nws_edge` | D0_morning | 78° to 79° | YES | 0.64 | 61% | $6.57 |
| 2026-12-12 | AUS | high | `market_favorite` | D-1_evening | 78° to 79° | YES | 0.59 | - | $6.07 |
| 2026-12-12 | AUS | low | `market_favorite` | D-1_evening | 51° to 52° | YES | 0.29 | - | $3.05 |
| 2026-12-12 | AUS | high | `market_favorite` | D0_morning | 78° to 79° | YES | 0.62 | - | $6.37 |
| 2026-12-12 | AUS | low | `market_safe_no` | D-1_evening | 46° or below | NO | 0.97 | - | $9.73 |
| 2026-12-12 | AUS | high | `market_safe_no_97` | D0_morning | 75° or below | NO | 0.99 | - | $9.91 |
| 2026-12-12 | AUS | high | `market_safe_no_97` | D0_morning | 82° to 83° | NO | 0.99 | - | $9.91 |
| 2026-12-12 | AUS | high | `nws_edge` | D-1_evening | 78° to 79° | NO | 0.42 | 75% | $4.38 |
| 2026-12-12 | AUS | low | `nws_edge` | D-1_evening | 47° to 48° | YES | 0.03 | 12% | $0.33 |
| 2026-12-12 | AUS | high | `nws_edge` | D0_morning | 78° to 79° | NO | 0.42 | 61% | $4.38 |
| 2026-12-12 | AUS | low | `nws_edge` | D0_morning | 46° or below | NO | 0.01 | 100% | $0.11 |
| 2026-12-12 | BOS | high | `blend_edge` | D-1_evening | 48° to 49° | NO | 0.27 | 91% | $2.84 |
| 2026-12-12 | BOS | low | `blend_edge` | D-1_evening | 34° to 35° | NO | 0.49 | 77% | $5.08 |
| 2026-12-12 | BOS | high | `blend_edge` | D0_morning | 48° to 49° | NO | 0.26 | 69% | $2.74 |
| 2026-12-12 | BOS | low | `blend_edge` | D0_morning | 36° to 37° | NO | 0.23 | 89% | $2.43 |
| 2026-12-12 | BOS | high | `blend_maker` | D-1_evening | 48° to 49° | NO | 0.24 | 78% | $2.44 |
| 2026-12-12 | BOS | low | `blend_maker` | D-1_evening | 34° to 35° | NO | 0.48 | 74% | $4.85 |
| 2026-12-12 | BOS | high | `blend_maker` | D0_morning | 48° to 49° | NO | 0.25 | 69% | $0.00 |
| 2026-12-12 | BOS | low | `blend_maker` | D0_morning | 36° to 37° | NO | 0.21 | 89% | $0.00 |
| 2026-12-12 | BOS | high | `blend_obs_edge` | D-1_evening | 48° to 49° | NO | 0.27 | 91% | $2.84 |

## Strategies

- `market_favorite`: Buy YES on the bucket the market likes most (baseline: trust the crowd).
- `market_safe_no`: Buy NO on every bucket priced 90-97c, no model (baseline for high-probability bets).
- `market_safe_no_97`: Stricter safe NO: buy NO only on buckets priced 97-99c (no model).
- `nws_edge`: NWS forecast high/low as a bell curve; take the single best bet with at least 5c expected edge after fees.
- `blend_edge`: Same, but the forecast is an average of NWS + GFS/HRRR/NBM/ECMWF/ICON/GEM, each corrected for its learned bias.
- `blend_obs_edge`: Blend, plus today's observed max/min so far (the high can't finish below what's already happened).
- `blend_safe_no`: Buy NO at 97c or less only where the blend+obs model says YES has a 3% chance or less.
- `blend_maker`: Same model as blend_obs_edge, but a resting buy at the bid (3c edge needed). Counts only if a later price snapshot trades through it within 6 hours; unfilled orders cost nothing.
- `calib_edge`: Blend+obs model odds averaged 50/50 with the market's midpoint (the raw model has been overconfident); bet only where a 3c edge remains after fees.
- `fade_nws_edge`: Take the opposite side of every nws_edge bet, at the ask.
- `fade_blend_edge`: Take the opposite side of every blend_edge bet, at the ask.
- `live_dead_no`: Live: buy NO on a bracket the observed high/low has already passed (or YES on one already won), whenever it's under 99c.
- `live_likely_yes`: Live: after the afternoon peak (or morning low) looks done, buy YES on the bracket holding it if it's 90c or less.
- `ladder_arb`: Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

## Data collected

| Feed | Days stored | Latest file | Rows in latest file |
| :--- | ---: | ---: | ---: |
| kalshi | 3 | 2026-12-13 | 36365 |
| forecasts | 3 | 2026-12-13 | 4172 |
| obs | 3 | 2026-12-13 | 351 |

Kalshi temperature series seen: 126. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8296. Settled Kalshi markets stored: 1752.
