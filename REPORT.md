# Kalshi weather paper-trading report
_Updated 2026-12-19 13:22 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.36 on $69.64 put in across 42 settled bets (+0.5% ± 22%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 613 | 388 | 63% | $3,938.07 | $3,880.00 | -$58.07 | -1.5% ± 3% | 174 ($1,091.20) |
| `market_safe_no` | 479 | 448 | 94% | $4,540.53 | $4,480.00 | -$60.53 | -1.3% ± 1% | 136 ($1,290.33) |
| `market_safe_no_97` | 488 | 479 | 98% | $4,806.47 | $4,790.00 | -$16.47 | -0.3% ± 1% | 203 ($1,998.95) |
| `longshot_no` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 189 ($1,846.93) |
| `nws_edge` | 625 | 159 | 25% | $1,994.32 | $1,590.00 | -$404.32 | -20.3% ± 7% | 178 ($614.86) |
| `blend_edge` | 617 | 145 | 24% | $1,938.81 | $1,450.00 | -$488.81 | -25.2% ± 5% | 170 ($564.99) |
| `blend_obs_edge` | 606 | 146 | 24% | $1,910.47 | $1,460.00 | -$450.47 | -23.6% ± 5% | 168 ($557.75) |
| `blend_safe_no` | 24 | 19 | 79% | $213.76 | $190.00 | -$23.76 | -11.1% ± 18% | 7 ($64.12) |
| `blend_maker` | 311 | 85 | 27% | $970.59 | $850.00 | -$120.59 | -12.4% ± 10% | 100 ($321.45) |
| `calib_edge` | 472 | 102 | 22% | $1,251.62 | $1,020.00 | -$231.62 | -18.5% ± 7% | 152 ($435.79) |
| `fade_nws_edge` | 441 | 304 | 69% | $3,132.68 | $3,040.00 | -$92.68 | -3.0% ± 3% | 158 ($1,092.77) |
| `fade_blend_edge` | 458 | 333 | 73% | $3,342.02 | $3,330.00 | -$12.02 | -0.4% ± 3% | 153 ($1,088.37) |
| `live_dead_no` | 12 | 11 | 92% | $103.07 | $110.00 | $6.93 | +6.7% ± 186% | 0 ($0.00) |
| `live_likely_yes` | 15 | 6 | 40% | $57.66 | $60.00 | $2.34 | +4.1% ± 153% | 4 ($8.73) |
| `ladder_arb` | 42 | 7 | 17% | $69.64 | $70.00 | $0.36 | +0.5% ± 22% | 12 ($59.92) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 289 | 83 | 29% | $1,071.26 | $830.00 | -$241.26 | -22.5% ± 6% | 91 ($371.25) |
| `blend_edge / D0_morning` | 328 | 62 | 19% | $867.55 | $620.00 | -$247.55 | -28.5% ± 8% | 79 ($193.74) |
| `blend_maker / D-1_evening` | 114 | 46 | 40% | $470.90 | $460.00 | -$10.90 | -2.3% ± 12% | 31 ($139.26) |
| `blend_maker / D0_morning` | 197 | 39 | 20% | $499.69 | $390.00 | -$109.69 | -22.0% ± 14% | 69 ($182.19) |
| `blend_obs_edge / D-1_evening` | 289 | 83 | 29% | $1,071.26 | $830.00 | -$241.26 | -22.5% ± 6% | 91 ($371.25) |
| `blend_obs_edge / D0_morning` | 317 | 63 | 20% | $839.21 | $630.00 | -$209.21 | -24.9% ± 8% | 77 ($186.50) |
| `blend_safe_no / D-1_evening` | 13 | 10 | 77% | $120.49 | $100.00 | -$20.49 | -17.0% ± 13% | 5 ($46.75) |
| `blend_safe_no / D0_morning` | 11 | 9 | 82% | $93.27 | $90.00 | -$3.27 | -3.5% ± 36% | 2 ($17.37) |
| `calib_edge / D-1_evening` | 213 | 52 | 24% | $663.58 | $520.00 | -$143.58 | -21.6% ± 7% | 79 ($290.01) |
| `calib_edge / D0_morning` | 259 | 50 | 19% | $588.04 | $500.00 | -$88.04 | -15.0% ± 10% | 73 ($145.78) |
| `fade_blend_edge / D-1_evening` | 220 | 151 | 69% | $1,480.85 | $1,510.00 | $29.15 | +2.0% ± 5% | 89 ($586.52) |
| `fade_blend_edge / D0_morning` | 238 | 182 | 76% | $1,861.17 | $1,820.00 | -$41.17 | -2.2% ± 4% | 64 ($501.85) |
| `fade_nws_edge / D-1_evening` | 210 | 140 | 67% | $1,365.43 | $1,400.00 | $34.57 | +2.5% ± 6% | 91 ($591.07) |
| `fade_nws_edge / D0_morning` | 231 | 164 | 71% | $1,767.25 | $1,640.00 | -$127.25 | -7.2% ± 4% | 67 ($501.70) |
| `ladder_arb / ladder` | 42 | 7 | 17% | $69.64 | $70.00 | $0.36 | +0.5% ± 22% | 12 ($59.92) |
| `live_dead_no / D0_live` | 12 | 11 | 92% | $103.07 | $110.00 | $6.93 | +6.7% ± 186% | 0 ($0.00) |
| `live_likely_yes / D0_live` | 15 | 6 | 40% | $57.66 | $60.00 | $2.34 | +4.1% ± 153% | 4 ($8.73) |
| `longshot_no / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 99 ($967.93) |
| `longshot_no / D0_morning` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 90 ($879.00) |
| `market_favorite / D-1_evening` | 301 | 177 | 59% | $1,698.35 | $1,770.00 | $71.65 | +4.2% ± 5% | 97 ($544.03) |
| `market_favorite / D0_morning` | 312 | 211 | 68% | $2,239.72 | $2,110.00 | -$129.72 | -5.8% ± 4% | 77 ($547.17) |
| `market_safe_no / D-1_evening` | 251 | 241 | 96% | $2,380.37 | $2,410.00 | $29.63 | +1.2% ± 1% | 87 ($824.90) |
| `market_safe_no / D0_morning` | 228 | 207 | 91% | $2,160.16 | $2,070.00 | -$90.16 | -4.2% ± 2% | 49 ($465.43) |
| `market_safe_no_97 / D-1_evening` | 261 | 256 | 98% | $2,570.22 | $2,560.00 | -$10.22 | -0.4% ± 1% | 132 ($1,299.57) |
| `market_safe_no_97 / D0_morning` | 227 | 223 | 98% | $2,236.25 | $2,230.00 | -$6.25 | -0.3% ± 1% | 71 ($699.38) |
| `nws_edge / D-1_evening` | 296 | 87 | 29% | $1,098.16 | $870.00 | -$228.16 | -20.8% ± 12% | 96 ($382.55) |
| `nws_edge / D0_morning` | 329 | 72 | 22% | $896.16 | $720.00 | -$176.16 | -19.7% ± 8% | 82 ($232.31) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $19.79 | $33.45 | -$0.69 | -$50.78 | $5.07 | $47.98 | -$35.57 | -$31.82 | $29.59 | - | - | - | - | - | - | - | -$2.24 | $2.77 | $41.60 | -$9.01 | -$26.38 | $22.48 | -$11.83 | -$32.51 | -$36.40 | -$1.04 | -$60.01 | -$6.85 | $3.53 | $10.05 | $30.75 |
| `market_safe_no` | $11.13 | -$28.72 | $9.51 | -$0.63 | $8.75 | $0.23 | -$8.82 | -$1.40 | $0.93 | - | - | - | - | - | - | - | -$2.79 | $3.49 | $11.28 | $8.81 | -$19.00 | -$8.79 | $1.73 | -$12.72 | -$22.16 | $0.22 | -$16.13 | -$18.72 | $10.51 | $12.89 | -$0.13 |
| `market_safe_no_97` | $1.89 | $2.43 | $2.79 | -$8.11 | $3.06 | $4.05 | -$5.68 | -$6.58 | $3.24 | - | - | - | - | - | - | - | -$7.21 | $2.97 | $2.97 | $1.98 | -$16.58 | -$17.03 | $3.96 | $2.16 | $2.52 | $4.32 | $3.96 | -$6.04 | $2.70 | $1.98 | $3.78 |
| `longshot_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `nws_edge` | -$41.64 | $1.36 | -$11.99 | $25.79 | -$29.24 | -$35.80 | $7.01 | $9.15 | -$14.43 | - | - | - | - | - | - | - | -$33.23 | -$23.98 | -$29.24 | -$18.96 | $20.01 | -$50.83 | -$23.35 | $6.88 | -$28.28 | -$24.83 | $33.21 | -$31.60 | -$30.12 | -$21.16 | -$59.05 |
| `blend_edge` | -$25.02 | -$9.48 | -$25.74 | $18.29 | -$16.14 | -$32.81 | -$7.66 | $8.54 | -$34.87 | - | - | - | - | - | - | - | -$24.60 | -$30.35 | -$54.52 | -$15.54 | $31.81 | -$54.85 | -$27.30 | $1.87 | -$12.96 | -$17.93 | $8.23 | -$36.15 | -$30.40 | -$26.41 | -$74.82 |
| `blend_obs_edge` | -$29.76 | -$9.26 | -$25.53 | $18.29 | -$10.31 | -$37.71 | -$7.55 | $7.90 | -$34.76 | - | - | - | - | - | - | - | -$24.60 | -$30.35 | -$51.79 | -$10.87 | $33.25 | -$48.28 | -$23.31 | $1.87 | -$12.96 | -$10.04 | $15.48 | -$36.15 | -$25.14 | -$26.30 | -$72.59 |
| `blend_safe_no` | - | -$8.53 | $0.74 | - | -$8.41 | $0.27 | $4.21 | -$9.44 | -$7.44 | - | - | - | - | - | - | - | - | $0.74 | - | $0.27 | - | -$0.83 | $2.52 | $0.27 | - | - | - | $1.87 | - | - | - |
| `blend_maker` | -$8.03 | -$28.19 | $18.89 | $11.76 | -$20.18 | -$22.07 | $12.75 | $14.28 | -$5.79 | - | - | - | - | - | - | - | -$1.14 | -$5.84 | -$37.05 | -$8.25 | $22.83 | -$39.88 | -$5.85 | $0.32 | -$0.13 | $4.85 | $18.19 | $4.50 | -$25.76 | -$15.20 | -$5.60 |
| `calib_edge` | -$23.38 | $2.06 | -$20.80 | $26.48 | -$4.12 | -$29.90 | -$6.73 | $21.89 | -$3.00 | - | - | - | - | - | - | - | -$0.62 | -$33.68 | -$56.16 | -$10.92 | $39.98 | -$37.18 | -$18.57 | $3.49 | $8.78 | -$10.02 | $23.55 | -$11.15 | -$23.58 | -$10.27 | -$57.77 |
| `fade_nws_edge` | $17.91 | -$8.34 | -$5.09 | -$44.68 | $16.13 | $23.06 | -$22.73 | -$30.94 | $5.12 | - | - | - | - | - | - | - | -$9.87 | $16.64 | $22.95 | $7.00 | -$53.21 | $27.45 | -$0.10 | -$28.60 | -$0.10 | -$10.75 | -$48.57 | -$1.75 | $12.08 | $4.18 | $19.53 |
| `fade_blend_edge` | $2.18 | -$3.28 | $10.10 | -$37.82 | $8.57 | $23.23 | -$24.20 | -$31.24 | $15.88 | - | - | - | - | - | - | - | -$12.69 | $20.02 | $42.76 | $6.21 | -$54.80 | $33.09 | $9.93 | -$22.75 | -$14.59 | -$15.86 | -$23.28 | -$1.26 | $12.59 | $4.11 | $41.08 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $12.55 | - | - | - | $0.45 | - | - | - | $0.55 | - |
| `live_likely_yes` | - | -$3.27 | - | - | - | - | -$0.22 | - | - | - | - | - | - | - | - | - | -$6.42 | - | -$1.49 | - | $0.82 | $11.72 | - | - | - | $1.31 | -$0.11 | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.12 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 787 | $4,911.70 | $117.57 | $307.75 (685 bets) | 64% | 63% | - | 8.7% |
| `market_safe_no` | 615 | $5,804.70 | $26.16 | $161.80 (532 bets) | 95% | 94% | - | 3.2% |
| `market_safe_no_97` | 691 | $6,793.80 | $11.62 | $94.85 | 98% | 98% | - | 1.6% |
| `longshot_no` | 189 | $1,842.80 | $4.13 | $24.25 | 98% | - | - | 1.5% |
| `nws_edge` | 803 | $2,509.70 | $99.48 | $188.50 (694 bets) | 32% | 25% | 68% | 11.5% |
| `blend_edge` | 787 | $2,406.90 | $96.90 | $185.55 (678 bets) | 32% | 24% | 61% | 11.7% |
| `blend_obs_edge` | 774 | $2,372.50 | $95.72 | $181.50 (665 bets) | 32% | 24% | 59% | 11.7% |
| `blend_safe_no` | 31 | $276.00 | $1.88 | $6.90 (18 bets) | 90% | 79% | 98% | 3.2% |
| `blend_maker` | 388 | $1,215.00 | $14.50 | -$141.30 | 32% | 27% | 66% | -10.4% |
| `calib_edge` | 624 | $1,618.00 | $69.41 | $114.35 | 27% | 22% | 39% | 11.4% |
| `fade_nws_edge` | 599 | $4,148.50 | $76.95 | $177.40 | 71% | 69% | 30% | 6.1% |
| `fade_blend_edge` | 611 | $4,355.40 | $74.99 | $174.65 | 73% | 73% | 38% | 5.7% |
| `live_dead_no` | 12 | $102.50 | $0.57 | $7.30 | 86% | 92% | 100% | 7.7% |
| `live_likely_yes` | 19 | $65.40 | $0.99 | $3.55 (16 bets) | 35% | 40% | - | 6.9% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 17% | - | 11.2% |

Maker orders: 733 placed, 388 filled, 322 expired unfilled, 23 still resting (fill rate 55% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.1 | +1.5 | +2.1 | +1.4 |
| CHI | +1.0 | +0.4 | +0.2 | -0.4 |
| MIA | +1.5 | +0.8 | +1.0 | +0.7 |
| AUS | +1.6 | +1.4 | -2.9 | -3.3 |
| DEN | +1.4 | +2.0 | -1.3 | -2.0 |
| LAX | +0.8 | +0.9 | +2.7 | +2.5 |
| PHL | +1.7 | +0.8 | +0.8 | -0.2 |
| HOU | +1.3 | +0.9 | -0.1 | -0.5 |
| DAL | +2.2 | +1.8 | +0.2 | -0.1 |
| PHX | +1.2 | +0.5 | +4.0 | +3.4 |
| SAN | +0.2 | -0.2 | -0.2 | -0.9 |
| SEA | +1.2 | +0.7 | +0.0 | +0.1 |
| SFO | +0.8 | +0.3 | +0.5 | +0.1 |
| ATL | +1.5 | +1.3 | +0.3 | -0.1 |
| BOS | +1.4 | +1.1 | +0.9 | +0.6 |
| DCA | +1.3 | +1.1 | +0.9 | +0.4 |
| LAS | +0.6 | +0.5 | +2.2 | +1.1 |
| MSP | +1.6 | +0.7 | +0.2 | +0.0 |
| MSY | +1.4 | +1.6 | -0.9 | -1.0 |
| OKC | +1.0 | +0.6 | -1.4 | -1.0 |
| SAT | +1.3 | +1.1 | -0.9 | -1.6 |
| EWR | +1.7 | +1.1 | +0.5 | +0.2 |
| SDF | +1.2 | +0.7 | -0.0 | -0.6 |
| TTN | +1.5 | +0.9 | -0.8 | -0.5 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 350 | 1.13 | -0.16 | 55% |
| blend_edge (bias-corrected) | D-1_evening | 350 | 1.77 | -0.14 | 37% |
| nws_hourly | D-1_evening | 350 | 1.84 | -0.14 | 19% |
| om_nbm | D-1_evening | 350 | 1.95 | -0.07 | 34% |
| nws_grid | D-1_evening | 350 | 2.30 | -0.39 | 17% |
| nws_text | D-1_evening | 350 | 2.30 | -0.39 | 17% |
| nws_edge (bias-corrected) | D-1_evening | 350 | 2.38 | +0.04 | 29% |
| om_icon | D-1_evening | 350 | 2.40 | +0.26 | 25% |
| om_best | D-1_evening | 350 | 2.54 | +0.66 | 25% |
| om_gfs | D-1_evening | 350 | 2.54 | +0.66 | 25% |
| om_hrrr | D-1_evening | 350 | 2.54 | +0.66 | 25% |
| om_ecmwf | D-1_evening | 350 | 2.86 | +0.44 | 19% |
| om_gem | D-1_evening | 350 | 3.52 | +2.40 | 24% |
| market (price-implied) | D0_morning | 384 | 0.87 | -0.03 | 70% |
| blend_edge (bias-corrected) | D0_morning | 384 | 1.56 | -0.00 | 44% |
| om_nbm | D0_morning | 384 | 1.91 | -0.48 | 37% |
| om_best | D0_morning | 384 | 2.07 | +0.61 | 30% |
| om_gfs | D0_morning | 384 | 2.07 | +0.61 | 30% |
| om_hrrr | D0_morning | 384 | 2.07 | +0.61 | 30% |
| nws_grid | D0_morning | 384 | 2.10 | -0.40 | 18% |
| nws_text | D0_morning | 384 | 2.10 | -0.41 | 18% |
| nws_edge (bias-corrected) | D0_morning | 384 | 2.11 | -0.15 | 32% |
| om_icon | D0_morning | 384 | 2.15 | +0.22 | 27% |
| om_ecmwf | D0_morning | 384 | 2.78 | +0.19 | 21% |
| om_gem | D0_morning | 384 | 3.25 | +2.34 | 24% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 1806 | 0.1275 | 0.0923 | market |
| `blend_edge` | D0_morning | 2010 | 0.1195 | 0.0681 | market |
| `blend_maker` | D-1_evening | 1722 | 0.1235 | 0.0929 | market |
| `blend_maker` | D0_morning | 1722 | 0.1091 | 0.0698 | market |
| `blend_obs_edge` | D-1_evening | 1806 | 0.1275 | 0.0923 | market |
| `blend_obs_edge` | D0_morning | 2010 | 0.1104 | 0.0681 | market |
| `blend_safe_no` | D-1_evening | 1806 | 0.1275 | 0.0923 | market |
| `blend_safe_no` | D0_morning | 2010 | 0.1104 | 0.0681 | market |
| `calib_edge` | D-1_evening | 1440 | 0.1028 | 0.0931 | market |
| `calib_edge` | D0_morning | 1722 | 0.0801 | 0.0694 | market |
| `fade_blend_edge` | D-1_evening | 1440 | 0.1234 | 0.0931 | market |
| `fade_blend_edge` | D0_morning | 1722 | 0.1184 | 0.0694 | market |
| `fade_nws_edge` | D-1_evening | 1440 | 0.1397 | 0.0931 | market |
| `fade_nws_edge` | D0_morning | 1722 | 0.1349 | 0.0694 | market |
| `nws_edge` | D-1_evening | 1806 | 0.1403 | 0.0923 | market |
| `nws_edge` | D0_morning | 2010 | 0.1329 | 0.0681 | market |

## Recent settled bets

| Day | City | High/low | Strategy | Window | Bucket | Side | Price | In | Out | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 26DEC17 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 43° or below | YES | 0.11 | $1.17 | $0.00 | lost |
| 26DEC17 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 44° to 45° | YES | 0.11 | $1.17 | $10.00 | won |
| 26DEC17 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 46° to 47° | YES | 0.47 | $4.88 | $0.00 | lost |
| 26DEC17 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 48° to 49° | YES | 0.15 | $1.59 | $0.00 | lost |
| 26DEC17 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 50° to 51° | YES | 0.04 | $0.43 | $0.00 | lost |
| 26DEC17 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 52° or above | YES | 0.06 | $0.64 | $0.00 | lost |
| 26DEC17 | KXHIGHTSATX | ladder | `ladder_arb` | ladder | 60° or below | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC17 | KXHIGHTSATX | ladder | `ladder_arb` | ladder | 61° to 62° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC17 | KXHIGHTSATX | ladder | `ladder_arb` | ladder | 63° to 64° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC17 | KXHIGHTSATX | ladder | `ladder_arb` | ladder | 65° to 66° | YES | 0.94 | $9.44 | $10.00 | won |
| 26DEC17 | KXHIGHTSATX | ladder | `ladder_arb` | ladder | 67° to 68° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC17 | KXHIGHTSATX | ladder | `ladder_arb` | ladder | 69° or above | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 31° or below | YES | 0.03 | $0.33 | $0.00 | lost |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 32° to 33° | YES | 0.06 | $0.64 | $0.00 | lost |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 34° to 35° | YES | 0.86 | $8.69 | $10.00 | won |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 36° to 37° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 38° to 39° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 40° or above | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC14 | KXHIGHTTTN | ladder | `ladder_arb` | ladder | 60° or below | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC14 | KXHIGHTTTN | ladder | `ladder_arb` | ladder | 61° to 62° | YES | 0.25 | $2.64 | $0.00 | lost |
| 26DEC14 | KXHIGHTTTN | ladder | `ladder_arb` | ladder | 63° to 64° | YES | 0.64 | $6.57 | $10.00 | won |
| 26DEC14 | KXHIGHTTTN | ladder | `ladder_arb` | ladder | 65° to 66° | YES | 0.03 | $0.33 | $0.00 | lost |
| 26DEC14 | KXHIGHTTTN | ladder | `ladder_arb` | ladder | 67° to 68° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC14 | KXHIGHTTTN | ladder | `ladder_arb` | ladder | 69° or above | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC12 | KXLOWTATL | ladder | `ladder_arb` | ladder | 28° or below | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC12 | KXLOWTATL | ladder | `ladder_arb` | ladder | 29° to 30° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC12 | KXLOWTATL | ladder | `ladder_arb` | ladder | 31° to 32° | YES | 0.07 | $0.75 | $0.00 | lost |
| 26DEC12 | KXLOWTATL | ladder | `ladder_arb` | ladder | 33° to 34° | YES | 0.14 | $1.49 | $0.00 | lost |
| 26DEC12 | KXLOWTATL | ladder | `ladder_arb` | ladder | 35° to 36° | YES | 0.55 | $5.68 | $10.00 | won |
| 26DEC12 | KXLOWTATL | ladder | `ladder_arb` | ladder | 37° or above | YES | 0.17 | $1.80 | $0.00 | lost |

## Open paper bets

| Day | City | High/low | Strategy | Window | Bucket | Side | Price | Model chance | In |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-12-12 | ATL | low | `blend_maker` | D-1_evening | 35° to 36° | NO | 0.39 | 74% | $0.00 |
| 2026-12-12 | AUS | low | `blend_maker` | D-1_evening | 47° to 48° | YES | 0.01 | 10% | $0.00 |
| 2026-12-12 | BOS | high | `blend_maker` | D0_morning | 48° to 49° | NO | 0.25 | 69% | $0.00 |
| 2026-12-12 | BOS | low | `blend_maker` | D0_morning | 36° to 37° | NO | 0.21 | 89% | $0.00 |
| 2026-12-12 | CHI | high | `blend_maker` | D-1_evening | 55° to 56° | NO | 0.43 | 74% | $0.00 |
| 2026-12-12 | DAL | low | `blend_maker` | D-1_evening | 49° to 50° | NO | 0.53 | 77% | $0.00 |
| 2026-12-12 | DAL | low | `blend_maker` | D0_morning | 49° to 50° | NO | 0.52 | 79% | $0.00 |
| 2026-12-12 | DCA | high | `blend_maker` | D-1_evening | 51° to 52° | NO | 0.22 | 75% | $0.00 |
| 2026-12-12 | DEN | low | `blend_edge` | D-1_evening | 24° or above | YES | 0.14 | 44% | $1.49 |
| 2026-12-12 | DEN | low | `blend_edge` | D0_morning | 22° to 23° | YES | 0.17 | 35% | $1.80 |
| 2026-12-12 | DEN | low | `blend_maker` | D-1_evening | 15° or below | NO | 0.69 | 99% | $0.00 |
| 2026-12-12 | DEN | low | `blend_maker` | D0_morning | 22° to 23° | YES | 0.12 | 36% | $0.00 |
| 2026-12-12 | DEN | low | `blend_obs_edge` | D-1_evening | 24° or above | YES | 0.14 | 44% | $1.49 |
| 2026-12-12 | DEN | low | `blend_obs_edge` | D0_morning | 22° to 23° | YES | 0.17 | 36% | $1.80 |
| 2026-12-12 | DEN | low | `blend_safe_no` | D-1_evening | 15° or below | NO | 0.95 | 99% | $9.54 |
| 2026-12-12 | DEN | low | `blend_safe_no` | D-1_evening | 16° to 17° | NO | 0.95 | 97% | $9.54 |
| 2026-12-12 | DEN | low | `blend_safe_no` | D0_morning | 15° or below | NO | 0.87 | 100% | $8.78 |
| 2026-12-12 | DEN | low | `blend_safe_no` | D0_morning | 16° to 17° | NO | 0.85 | 98% | $8.59 |
| 2026-12-12 | DEN | low | `calib_edge` | D0_morning | 22° to 23° | YES | 0.17 | 26% | $1.80 |
| 2026-12-12 | DEN | low | `fade_blend_edge` | D0_morning | 22° to 23° | NO | 0.88 | 36% | $8.88 |
| 2026-12-12 | DEN | low | `fade_nws_edge` | D0_morning | 24° or above | NO | 0.95 | 51% | $9.54 |
| 2026-12-12 | DEN | low | `market_favorite` | D-1_evening | 20° to 21° | YES | 0.28 | - | $2.95 |
| 2026-12-12 | DEN | low | `market_favorite` | D0_morning | 20° to 21° | YES | 0.31 | - | $3.25 |
| 2026-12-12 | DEN | low | `market_safe_no` | D-1_evening | 15° or below | NO | 0.95 | - | $9.54 |
| 2026-12-12 | DEN | low | `market_safe_no` | D-1_evening | 16° to 17° | NO | 0.95 | - | $9.54 |
| 2026-12-12 | DEN | low | `market_safe_no` | D0_morning | 24° or above | NO | 0.94 | - | $9.44 |
| 2026-12-12 | DEN | low | `nws_edge` | D-1_evening | 24° or above | YES | 0.14 | 72% | $1.49 |
| 2026-12-12 | DEN | low | `nws_edge` | D0_morning | 24° or above | YES | 0.15 | 51% | $1.59 |
| 2026-12-12 | EWR | low | `blend_maker` | D-1_evening | 36° to 37° | NO | 0.49 | 74% | $0.00 |
| 2026-12-12 | EWR | high | `blend_maker` | D0_morning | 49° to 50° | NO | 0.18 | 64% | $0.00 |
| 2026-12-12 | EWR | low | `blend_maker` | D0_morning | 38° or above | NO | 0.07 | 84% | $0.00 |
| 2026-12-12 | LAS | high | `blend_maker` | D-1_evening | 53° to 54° | NO | 0.33 | 77% | $0.00 |
| 2026-12-12 | LAS | low | `blend_maker` | D-1_evening | 40° to 41° | NO | 0.46 | 74% | $0.00 |
| 2026-12-12 | LAX | low | `blend_maker` | D-1_evening | 51° to 52° | NO | 0.45 | 74% | $0.00 |
| 2026-12-12 | LAX | high | `blend_maker` | D0_morning | 69° to 70° | NO | 0.36 | 65% | $0.00 |
| 2026-12-12 | LAX | low | `blend_maker` | D0_morning | 51° to 52° | NO | 0.05 | 84% | $0.00 |
| 2026-12-12 | MIA | high | `blend_maker` | D-1_evening | 79° to 80° | NO | 0.50 | 75% | $0.00 |
| 2026-12-12 | MSP | low | `blend_maker` | D0_morning | 25° to 26° | NO | 0.54 | 92% | $0.00 |
| 2026-12-12 | MSY | high | `blend_maker` | D-1_evening | 66° to 67° | NO | 0.63 | 79% | $0.00 |
| 2026-12-12 | MSY | low | `blend_maker` | D-1_evening | 42° to 43° | YES | 0.01 | 10% | $0.00 |
| 2026-12-12 | NYC | low | `blend_maker` | D-1_evening | 38° to 39° | NO | 0.47 | 74% | $0.00 |
| 2026-12-12 | OKC | low | `blend_maker` | D-1_evening | 38° to 39° | NO | 0.61 | 85% | $0.00 |
| 2026-12-12 | OKC | low | `blend_maker` | D0_morning | 40° to 41° | NO | 0.49 | 82% | $0.00 |
| 2026-12-12 | PHL | high | `blend_maker` | D-1_evening | 48° to 49° | NO | 0.38 | 74% | $0.00 |
| 2026-12-12 | PHL | low | `blend_maker` | D-1_evening | 35° to 36° | NO | 0.46 | 74% | $0.00 |
| 2026-12-12 | PHX | low | `blend_maker` | D-1_evening | 45° to 46° | NO | 0.37 | 74% | $0.00 |
| 2026-12-12 | PHX | high | `blend_maker` | D0_morning | 68° to 69° | NO | 0.22 | 64% | $0.00 |
| 2026-12-12 | SAN | high | `blend_maker` | D-1_evening | 69° to 70° | NO | 0.37 | 74% | $0.00 |
| 2026-12-12 | SAN | low | `blend_maker` | D-1_evening | 54° to 55° | NO | 0.54 | 74% | $0.00 |
| 2026-12-12 | SAN | low | `blend_maker` | D0_morning | 56° to 57° | NO | 0.50 | 83% | $0.00 |
| 2026-12-12 | SAT | high | `blend_maker` | D-1_evening | 74° to 75° | NO | 0.53 | 78% | $0.00 |
| 2026-12-12 | SAT | low | `blend_maker` | D-1_evening | 55° or above | YES | 0.03 | 28% | $0.00 |
| 2026-12-12 | SAT | low | `blend_maker` | D0_morning | 49° to 50° | NO | 0.01 | 19% | $0.00 |
| 2026-12-12 | SDF | high | `blend_maker` | D-1_evening | 58° to 59° | NO | 0.43 | 81% | $0.00 |
| 2026-12-12 | SDF | low | `blend_maker` | D-1_evening | 36° to 37° | NO | 0.50 | 74% | $0.00 |
| 2026-12-12 | TTN | high | `blend_maker` | D-1_evening | 48° to 49° | NO | 0.23 | 76% | $0.00 |
| 2026-12-12 | TTN | low | `blend_maker` | D-1_evening | 32° to 33° | NO | 0.54 | 75% | $0.00 |
| 2026-12-12 | TTN | low | `blend_maker` | D0_morning | 30° to 31° | NO | 0.19 | 90% | $0.00 |
| 2026-12-13 | ATL | high | `blend_maker` | D-1_evening | 56° or below | NO | 0.28 | 77% | $0.00 |
| 2026-12-13 | ATL | low | `blend_maker` | D-1_evening | 45° or above | NO | 0.42 | 64% | $0.00 |

## Strategies

- `market_favorite`: Buy YES on the bucket the market likes most (baseline: trust the crowd).
- `market_safe_no`: Buy NO on every bucket priced 90-97c, no model (baseline for high-probability bets).
- `market_safe_no_97`: Stricter safe NO: buy NO only on buckets priced 97-99c (no model).
- `longshot_no`: Long-shot fade: buy NO on every bracket whose YES midpoint is under 10c (no model), at up to 99c.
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
| kalshi | 9 | 2026-12-19 | 27359 |
| forecasts | 9 | 2026-12-19 | 4215 |
| obs | 9 | 2026-12-19 | 324 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8440. Settled Kalshi markets stored: 3630.
