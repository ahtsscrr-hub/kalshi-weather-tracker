# Kalshi weather paper-trading report
_Updated 2026-12-21 15:20 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 889 | 555 | 62% | $5,737.92 | $5,550.00 | -$187.92 | -3.3% ± 3% | 102 ($627.71) |
| `market_safe_no` | 686 | 638 | 93% | $6,506.72 | $6,380.00 | -$126.72 | -1.9% ± 1% | 89 ($843.59) |
| `market_safe_no_97` | 793 | 778 | 98% | $7,809.31 | $7,780.00 | -$29.31 | -0.4% ± 0% | 113 ($1,112.90) |
| `longshot_no` | 318 | 309 | 97% | $3,107.67 | $3,090.00 | -$17.67 | -0.6% ± 1% | 148 ($1,444.44) |
| `nws_edge` | 904 | 239 | 26% | $2,967.64 | $2,390.00 | -$577.64 | -19.5% ± 5% | 104 ($359.17) |
| `blend_edge` | 883 | 214 | 24% | $2,800.73 | $2,140.00 | -$660.73 | -23.6% ± 11% | 97 ($325.14) |
| `blend_obs_edge` | 866 | 214 | 25% | $2,759.32 | $2,140.00 | -$619.32 | -22.4% ± 12% | 97 ($320.36) |
| `blend_safe_no` | 30 | 23 | 77% | $266.81 | $230.00 | -$36.81 | -13.8% ± 15% | 6 ($48.50) |
| `blend_maker` | 468 | 121 | 26% | $1,456.17 | $1,210.00 | -$246.17 | -16.9% ± 7% | 44 ($149.06) |
| `calib_edge` | 706 | 150 | 21% | $1,912.65 | $1,500.00 | -$412.65 | -21.6% ± 14% | 87 ($251.24) |
| `fade_nws_edge` | 693 | 476 | 69% | $4,895.78 | $4,760.00 | -$135.78 | -2.8% ± 3% | 94 ($666.46) |
| `fade_blend_edge` | 699 | 506 | 72% | $5,082.22 | $5,060.00 | -$22.22 | -0.4% ± 3% | 90 ($652.75) |
| `live_dead_no` | 14 | 13 | 93% | $122.24 | $130.00 | $7.76 | +6.3% ± 159% | 0 ($0.00) |
| `live_likely_yes` | 23 | 8 | 35% | $75.46 | $80.00 | $4.54 | +6.0% ± 100% | 1 ($7.05) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 422 | 126 | 30% | $1,611.82 | $1,260.00 | -$351.82 | -21.8% ± 7% | 47 ($179.25) |
| `blend_edge / D0_morning` | 461 | 88 | 19% | $1,188.91 | $880.00 | -$308.91 | -26.0% ± 21% | 50 ($145.89) |
| `blend_maker / D-1_evening` | 163 | 61 | 37% | $677.82 | $610.00 | -$67.82 | -10.0% ± 10% | 11 ($49.44) |
| `blend_maker / D0_morning` | 305 | 60 | 20% | $778.35 | $600.00 | -$178.35 | -22.9% ± 10% | 33 ($99.62) |
| `blend_obs_edge / D-1_evening` | 422 | 126 | 30% | $1,611.82 | $1,260.00 | -$351.82 | -21.8% ± 7% | 47 ($179.25) |
| `blend_obs_edge / D0_morning` | 444 | 88 | 20% | $1,147.50 | $880.00 | -$267.50 | -23.3% ± 22% | 50 ($141.11) |
| `blend_safe_no / D-1_evening` | 17 | 12 | 71% | $155.70 | $120.00 | -$35.70 | -22.9% ± 12% | 3 ($25.45) |
| `blend_safe_no / D0_morning` | 13 | 11 | 85% | $111.11 | $110.00 | -$1.11 | -1.0% ± 30% | 3 ($23.05) |
| `calib_edge / D-1_evening` | 327 | 84 | 26% | $1,080.69 | $840.00 | -$240.69 | -22.3% ± 9% | 39 ($127.23) |
| `calib_edge / D0_morning` | 379 | 66 | 17% | $831.96 | $660.00 | -$171.96 | -20.7% ± 25% | 48 ($124.01) |
| `fade_blend_edge / D-1_evening` | 350 | 238 | 68% | $2,335.29 | $2,380.00 | $44.71 | +1.9% ± 4% | 44 ($298.10) |
| `fade_blend_edge / D0_morning` | 349 | 268 | 77% | $2,746.93 | $2,680.00 | -$66.93 | -2.4% ± 3% | 46 ($354.65) |
| `fade_nws_edge / D-1_evening` | 343 | 224 | 65% | $2,221.69 | $2,240.00 | $18.31 | +0.8% ± 4% | 48 ($316.90) |
| `fade_nws_edge / D0_morning` | 350 | 252 | 72% | $2,674.09 | $2,520.00 | -$154.09 | -5.8% ± 3% | 46 ($349.56) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 14 | 13 | 93% | $122.24 | $130.00 | $7.76 | +6.3% ± 159% | 0 ($0.00) |
| `live_likely_yes / D0_live` | 23 | 8 | 35% | $75.46 | $80.00 | $4.54 | +6.0% ± 100% | 1 ($7.05) |
| `longshot_no / D-1_evening` | 166 | 161 | 97% | $1,622.03 | $1,610.00 | -$12.03 | -0.7% ± 1% | 82 ($798.67) |
| `longshot_no / D0_morning` | 152 | 148 | 97% | $1,485.64 | $1,480.00 | -$5.64 | -0.4% ± 1% | 66 ($645.77) |
| `market_favorite / D-1_evening` | 442 | 254 | 57% | $2,498.17 | $2,540.00 | $41.83 | +1.7% ± 4% | 52 ($288.92) |
| `market_favorite / D0_morning` | 447 | 301 | 67% | $3,239.75 | $3,010.00 | -$229.75 | -7.1% ± 3% | 50 ($338.79) |
| `market_safe_no / D-1_evening` | 373 | 356 | 95% | $3,537.23 | $3,560.00 | $22.77 | +0.6% ± 1% | 53 ($502.53) |
| `market_safe_no / D0_morning` | 313 | 282 | 90% | $2,969.49 | $2,820.00 | -$149.49 | -5.0% ± 2% | 36 ($341.06) |
| `market_safe_no_97 / D-1_evening` | 442 | 432 | 98% | $4,352.50 | $4,320.00 | -$32.50 | -0.7% ± 1% | 58 ($570.91) |
| `market_safe_no_97 / D0_morning` | 351 | 346 | 99% | $3,456.81 | $3,460.00 | $3.19 | +0.1% ± 1% | 55 ($541.99) |
| `nws_edge / D-1_evening` | 435 | 136 | 31% | $1,667.93 | $1,360.00 | -$307.93 | -18.5% ± 9% | 52 ($204.77) |
| `nws_edge / D0_morning` | 469 | 103 | 22% | $1,299.71 | $1,030.00 | -$269.71 | -20.8% ± 6% | 52 ($154.40) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $31.87 | $23.69 | -$19.41 | -$51.68 | -$6.40 | $45.55 | -$50.90 | -$42.31 | $11.16 | - | - | - | - | - | - | - | -$27.41 | -$20.97 | $27.88 | -$20.49 | -$39.57 | $32.58 | $8.15 | -$50.47 | -$20.12 | $8.19 | -$62.23 | -$17.10 | $14.80 | $9.80 | $27.47 |
| `market_safe_no` | $15.66 | -$52.89 | $14.41 | $1.39 | $4.58 | $5.23 | -$6.16 | -$16.69 | $5.36 | - | - | - | - | - | - | - | $0.25 | $6.55 | -$13.63 | $2.94 | -$14.37 | -$5.29 | -$10.31 | -$20.05 | -$17.73 | $3.25 | -$28.25 | -$23.71 | $14.20 | $15.36 | -$6.82 |
| `market_safe_no_97` | $3.69 | -$5.50 | $5.22 | -$6.04 | -$4.51 | $5.67 | -$13.25 | -$5.14 | $4.68 | - | - | - | - | - | - | - | -$5.77 | $4.05 | -$24.96 | $4.05 | -$14.06 | -$14.51 | $6.48 | $4.23 | $4.86 | $6.12 | $5.58 | -$4.42 | $4.23 | $3.87 | $6.12 |
| `longshot_no` | $4.39 | -$6.81 | $3.46 | $2.17 | -$6.26 | $2.36 | -$7.28 | $1.63 | $2.65 | - | - | - | - | - | - | - | $2.93 | $2.00 | -$25.13 | -$6.72 | $2.74 | $2.45 | -$6.63 | $2.08 | $2.82 | $3.10 | -$5.12 | $2.47 | $3.85 | $3.19 | $1.99 |
| `nws_edge` | -$69.75 | $14.48 | -$13.12 | -$9.27 | -$22.49 | -$44.42 | $18.69 | -$7.62 | $4.98 | - | - | - | - | - | - | - | -$27.19 | -$24.97 | -$11.70 | -$11.91 | $27.66 | -$73.29 | -$50.20 | $12.42 | -$39.30 | -$75.03 | $15.84 | -$41.91 | -$46.05 | -$22.98 | -$80.51 |
| `blend_edge` | -$58.27 | -$5.54 | -$37.10 | $3.52 | -$9.39 | -$41.43 | -$13.71 | -$8.95 | -$20.64 | - | - | - | - | - | - | - | -$18.56 | -$34.40 | -$30.03 | -$10.41 | $28.66 | -$76.77 | -$48.48 | -$7.39 | -$23.98 | -$41.87 | $9.11 | -$52.10 | -$50.50 | -$16.43 | -$96.07 |
| `blend_obs_edge` | -$61.57 | -$5.32 | -$36.89 | $3.52 | -$1.97 | -$46.33 | -$13.49 | -$9.59 | -$20.53 | - | - | - | - | - | - | - | -$17.50 | -$39.16 | -$28.68 | -$5.74 | $30.10 | -$66.93 | -$49.36 | -$7.39 | -$23.98 | -$33.76 | $17.71 | -$52.10 | -$45.24 | -$16.32 | -$88.80 |
| `blend_safe_no` | $1.03 | -$17.50 | $0.74 | - | -$8.41 | $0.27 | $4.48 | -$9.44 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | $0.37 | $0.27 | - | -$0.83 | $2.52 | $0.27 | - | - | - | $3.66 | - | - | - |
| `blend_maker` | -$28.99 | -$27.60 | $10.96 | $2.51 | -$18.81 | -$12.91 | $7.06 | -$3.44 | $4.99 | - | - | - | - | - | - | - | $8.81 | $7.74 | -$36.71 | -$19.35 | $23.40 | -$48.83 | -$30.83 | -$4.98 | -$15.96 | -$14.37 | $6.04 | $6.49 | -$29.52 | -$15.21 | -$16.66 |
| `calib_edge` | -$55.19 | $13.73 | -$30.57 | $11.71 | $3.50 | -$39.63 | -$11.57 | $2.17 | $7.65 | - | - | - | - | - | - | - | $6.48 | -$35.95 | -$34.45 | -$11.52 | $32.13 | -$52.77 | -$45.80 | -$16.84 | -$2.24 | -$33.53 | $32.57 | -$31.98 | -$34.65 | -$3.47 | -$82.43 |
| `fade_nws_edge` | $34.25 | -$30.62 | -$11.49 | -$16.77 | $0.31 | $19.70 | -$42.18 | -$22.17 | -$20.47 | - | - | - | - | - | - | - | -$23.85 | $13.66 | -$2.22 | -$7.54 | -$72.49 | $43.46 | $15.33 | -$46.56 | $4.74 | $26.43 | -$43.92 | $0.44 | $20.95 | -$5.95 | $31.18 |
| `fade_blend_edge` | $27.23 | -$15.81 | $14.60 | -$30.06 | -$7.25 | $19.87 | -$26.01 | -$20.18 | -$4.09 | - | - | - | - | - | - | - | -$26.67 | $16.18 | $12.02 | -$4.47 | -$62.39 | $48.92 | $20.09 | -$24.72 | -$9.75 | -$1.60 | -$23.23 | $7.83 | $24.32 | -$14.68 | $57.63 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.27 | - | - | $0.45 | - | - | - | $0.55 | - |
| `live_likely_yes` | - | -$3.38 | - | - | -$0.11 | - | $0.82 | -$0.11 | -$0.11 | - | - | - | - | - | - | - | -$6.42 | - | -$1.49 | - | $0.82 | $11.72 | - | $1.60 | - | $1.31 | -$0.11 | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 991 | $6,218.90 | $146.73 | $401.60 (889 bets) | 64% | 62% | - | 8.8% |
| `market_safe_no` | 775 | $7,317.50 | $32.81 | $214.70 (692 bets) | 95% | 93% | - | 3.4% |
| `market_safe_no_97` | 906 | $8,906.90 | $15.31 | $131.15 | 98% | 98% | - | 1.6% |
| `longshot_no` | 466 | $4,541.80 | $10.31 | $67.90 | 98% | 97% | - | 1.7% |
| `nws_edge` | 1008 | $3,200.40 | $126.41 | $250.40 (899 bets) | 33% | 26% | 68% | 11.8% |
| `blend_edge` | 980 | $3,004.70 | $121.17 | $236.15 (871 bets) | 32% | 24% | 61% | 11.9% |
| `blend_obs_edge` | 963 | $2,960.10 | $119.58 | $230.80 (854 bets) | 32% | 25% | 59% | 11.8% |
| `blend_safe_no` | 36 | $312.80 | $2.51 | $8.05 (23 bets) | 88% | 77% | 98% | 3.4% |
| `blend_maker` | 499 | $1,548.50 | $18.58 | -$183.80 | 31% | 26% | 66% | -10.7% |
| `calib_edge` | 793 | $2,074.70 | $89.19 | $149.85 | 27% | 21% | 39% | 11.5% |
| `fade_nws_edge` | 787 | $5,461.60 | $100.64 | $237.50 | 71% | 69% | 29% | 6.2% |
| `fade_blend_edge` | 789 | $5,638.80 | $96.17 | $224.00 | 73% | 72% | 38% | 5.7% |
| `live_dead_no` | 14 | $121.60 | $0.64 | $7.45 | 87% | 93% | 100% | 6.7% |
| `live_likely_yes` | 24 | $81.20 | $1.31 | $4.60 (21 bets) | 34% | 35% | - | 7.3% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 937 placed, 499 filled, 425 expired unfilled, 13 still resting (fill rate 54% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.1 | +1.5 | +2.1 | +1.4 |
| CHI | +1.1 | +0.8 | +0.2 | -0.2 |
| MIA | +1.4 | +0.6 | +1.1 | +0.9 |
| AUS | +1.6 | +1.4 | -2.9 | -3.4 |
| DEN | +1.4 | +1.9 | -1.4 | -2.4 |
| LAX | +0.7 | +0.8 | +2.6 | +2.5 |
| PHL | +1.7 | +0.8 | +0.9 | -0.2 |
| HOU | +1.2 | +0.4 | +0.0 | -0.3 |
| DAL | +2.2 | +1.8 | +0.1 | -0.5 |
| PHX | +1.2 | +0.7 | +4.0 | +3.6 |
| SAN | +0.2 | -0.1 | -0.4 | -1.2 |
| SEA | +1.2 | +0.8 | -0.1 | -0.1 |
| SFO | +0.8 | +0.3 | +0.5 | +0.1 |
| ATL | +1.7 | +1.6 | +0.3 | -0.1 |
| BOS | +1.5 | +1.2 | +1.1 | +0.8 |
| DCA | +1.4 | +1.1 | +1.0 | +0.5 |
| LAS | +0.5 | +0.5 | +2.0 | +1.0 |
| MSP | +1.7 | +0.8 | +0.3 | +0.2 |
| MSY | +1.3 | +1.3 | -0.9 | -1.0 |
| OKC | +1.0 | +0.8 | -1.7 | -1.6 |
| SAT | +1.3 | +0.8 | -0.8 | -1.5 |
| EWR | +1.7 | +1.2 | +0.6 | +0.5 |
| SDF | +1.4 | +1.1 | -0.0 | -0.7 |
| TTN | +1.5 | +0.8 | -0.7 | -0.4 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 446 | 1.10 | -0.16 | 56% |
| blend_edge (bias-corrected) | D-1_evening | 446 | 1.74 | -0.17 | 38% |
| nws_hourly | D-1_evening | 446 | 1.86 | -0.11 | 17% |
| om_nbm | D-1_evening | 446 | 1.97 | -0.03 | 33% |
| nws_grid | D-1_evening | 446 | 2.21 | -0.32 | 16% |
| nws_text | D-1_evening | 446 | 2.21 | -0.32 | 16% |
| nws_edge (bias-corrected) | D-1_evening | 446 | 2.31 | +0.11 | 29% |
| om_icon | D-1_evening | 446 | 2.40 | +0.28 | 26% |
| om_best | D-1_evening | 446 | 2.57 | +0.57 | 24% |
| om_gfs | D-1_evening | 446 | 2.57 | +0.57 | 24% |
| om_hrrr | D-1_evening | 446 | 2.57 | +0.57 | 24% |
| om_ecmwf | D-1_evening | 446 | 2.90 | +0.45 | 19% |
| om_gem | D-1_evening | 446 | 3.55 | +2.51 | 24% |
| market (price-implied) | D0_morning | 480 | 0.86 | -0.02 | 70% |
| blend_edge (bias-corrected) | D0_morning | 480 | 1.53 | -0.01 | 45% |
| om_nbm | D0_morning | 480 | 1.90 | -0.53 | 39% |
| nws_grid | D0_morning | 480 | 2.07 | -0.39 | 19% |
| nws_text | D0_morning | 480 | 2.07 | -0.39 | 19% |
| nws_edge (bias-corrected) | D0_morning | 480 | 2.08 | -0.10 | 32% |
| om_best | D0_morning | 480 | 2.09 | +0.59 | 30% |
| om_gfs | D0_morning | 480 | 2.09 | +0.59 | 30% |
| om_hrrr | D0_morning | 480 | 2.09 | +0.59 | 30% |
| om_icon | D0_morning | 480 | 2.12 | +0.24 | 29% |
| om_ecmwf | D0_morning | 480 | 2.80 | +0.14 | 22% |
| om_gem | D0_morning | 480 | 3.25 | +2.35 | 25% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 2652 | 0.1262 | 0.0934 | market |
| `blend_edge` | D0_morning | 2856 | 0.1183 | 0.0679 | market |
| `blend_maker` | D-1_evening | 2568 | 0.1234 | 0.0939 | market |
| `blend_maker` | D0_morning | 2568 | 0.1082 | 0.0691 | market |
| `blend_obs_edge` | D-1_evening | 2652 | 0.1262 | 0.0934 | market |
| `blend_obs_edge` | D0_morning | 2856 | 0.1091 | 0.0679 | market |
| `blend_safe_no` | D-1_evening | 2652 | 0.1262 | 0.0934 | market |
| `blend_safe_no` | D0_morning | 2856 | 0.1091 | 0.0679 | market |
| `calib_edge` | D-1_evening | 2286 | 0.1036 | 0.0942 | market |
| `calib_edge` | D0_morning | 2568 | 0.0797 | 0.0689 | market |
| `fade_blend_edge` | D-1_evening | 2286 | 0.1233 | 0.0942 | market |
| `fade_blend_edge` | D0_morning | 2568 | 0.1175 | 0.0689 | market |
| `fade_nws_edge` | D-1_evening | 2286 | 0.1375 | 0.0942 | market |
| `fade_nws_edge` | D0_morning | 2568 | 0.1333 | 0.0689 | market |
| `nws_edge` | D-1_evening | 2652 | 0.1382 | 0.0934 | market |
| `nws_edge` | D0_morning | 2856 | 0.1321 | 0.0679 | market |

## Recent settled bets

| Day | City | High/low | Strategy | Window | Bucket | Side | Price | In | Out | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 43° or below | NO | 0.45 | $4.68 | $10.00 | won |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 44° to 45° | NO | 0.71 | $7.25 | $0.00 | lost |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 46° to 47° | NO | 0.86 | $8.69 | $10.00 | won |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 48° to 49° | NO | 0.97 | $9.73 | $10.00 | won |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 50° to 51° | NO | 0.98 | $9.82 | $10.00 | won |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 52° or above | NO | 0.98 | $9.82 | $10.00 | won |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 43° or below | YES | 0.24 | $2.53 | $0.00 | lost |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 44° to 45° | YES | 0.25 | $2.64 | $10.00 | won |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 46° to 47° | YES | 0.32 | $3.36 | $0.00 | lost |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 48° to 49° | YES | 0.08 | $0.86 | $0.00 | lost |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 50° to 51° | YES | 0.04 | $0.43 | $0.00 | lost |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 52° or above | YES | 0.01 | $0.11 | $0.00 | lost |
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
| kalshi | 11 | 2026-12-21 | 32451 |
| forecasts | 11 | 2026-12-21 | 4987 |
| obs | 11 | 2026-12-21 | 446 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8491. Settled Kalshi markets stored: 4830.
