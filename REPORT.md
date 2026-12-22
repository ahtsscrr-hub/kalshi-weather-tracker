# Kalshi weather paper-trading report
_Updated 2026-12-22 13:24 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 895 | 561 | 63% | $5,778.38 | $5,610.00 | -$168.38 | -2.9% ± 3% | 177 ($1,090.17) |
| `market_safe_no` | 690 | 642 | 93% | $6,544.77 | $6,420.00 | -$124.77 | -1.9% ± 1% | 151 ($1,430.98) |
| `market_safe_no_97` | 797 | 782 | 98% | $7,848.68 | $7,820.00 | -$28.68 | -0.4% ± 0% | 197 ($1,940.30) |
| `longshot_no` | 325 | 316 | 97% | $3,175.36 | $3,160.00 | -$15.36 | -0.5% ± 1% | 258 ($2,517.21) |
| `nws_edge` | 910 | 239 | 26% | $2,989.62 | $2,390.00 | -$599.62 | -20.1% ± 5% | 180 ($634.25) |
| `blend_edge` | 889 | 214 | 24% | $2,822.71 | $2,140.00 | -$682.71 | -24.2% ± 11% | 169 ($587.29) |
| `blend_obs_edge` | 872 | 214 | 25% | $2,781.30 | $2,140.00 | -$641.30 | -23.1% ± 12% | 168 ($582.40) |
| `blend_safe_no` | 30 | 23 | 77% | $266.81 | $230.00 | -$36.81 | -13.8% ± 15% | 13 ($107.97) |
| `blend_maker` | 471 | 121 | 26% | $1,469.52 | $1,210.00 | -$259.52 | -17.7% ± 7% | 80 ($285.96) |
| `calib_edge` | 712 | 150 | 21% | $1,934.63 | $1,500.00 | -$434.63 | -22.5% ± 14% | 149 ($453.42) |
| `fade_nws_edge` | 699 | 482 | 69% | $4,936.24 | $4,820.00 | -$116.24 | -2.4% ± 3% | 162 ($1,132.72) |
| `fade_blend_edge` | 705 | 512 | 73% | $5,122.68 | $5,120.00 | -$2.68 | -0.1% ± 3% | 158 ($1,125.92) |
| `live_dead_no` | 14 | 13 | 93% | $122.24 | $130.00 | $7.76 | +6.3% ± 159% | 0 ($0.00) |
| `live_likely_yes` | 23 | 8 | 35% | $75.46 | $80.00 | $4.54 | +6.0% ± 100% | 3 ($16.04) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 425 | 126 | 30% | $1,625.23 | $1,260.00 | -$365.23 | -22.5% ± 7% | 90 ($358.83) |
| `blend_edge / D0_morning` | 464 | 88 | 19% | $1,197.48 | $880.00 | -$317.48 | -26.5% ± 21% | 79 ($228.46) |
| `blend_maker / D-1_evening` | 165 | 61 | 37% | $687.52 | $610.00 | -$77.52 | -11.3% ± 10% | 28 ($132.42) |
| `blend_maker / D0_morning` | 306 | 60 | 20% | $782.00 | $600.00 | -$182.00 | -23.3% ± 10% | 52 ($153.54) |
| `blend_obs_edge / D-1_evening` | 425 | 126 | 30% | $1,625.23 | $1,260.00 | -$365.23 | -22.5% ± 7% | 90 ($358.83) |
| `blend_obs_edge / D0_morning` | 447 | 88 | 20% | $1,156.07 | $880.00 | -$276.07 | -23.9% ± 21% | 78 ($223.57) |
| `blend_safe_no / D-1_evening` | 17 | 12 | 71% | $155.70 | $120.00 | -$35.70 | -22.9% ± 12% | 7 ($58.10) |
| `blend_safe_no / D0_morning` | 13 | 11 | 85% | $111.11 | $110.00 | -$1.11 | -1.0% ± 30% | 6 ($49.87) |
| `calib_edge / D-1_evening` | 330 | 84 | 25% | $1,094.10 | $840.00 | -$254.10 | -23.2% ± 9% | 75 ($270.04) |
| `calib_edge / D0_morning` | 382 | 66 | 17% | $840.53 | $660.00 | -$180.53 | -21.5% ± 25% | 74 ($183.38) |
| `fade_blend_edge / D-1_evening` | 353 | 241 | 68% | $2,353.19 | $2,410.00 | $56.81 | +2.4% ± 4% | 87 ($582.61) |
| `fade_blend_edge / D0_morning` | 352 | 271 | 77% | $2,769.49 | $2,710.00 | -$59.49 | -2.1% ± 3% | 71 ($543.31) |
| `fade_nws_edge / D-1_evening` | 346 | 227 | 66% | $2,239.59 | $2,270.00 | $30.41 | +1.4% ± 4% | 90 ($582.57) |
| `fade_nws_edge / D0_morning` | 353 | 255 | 72% | $2,696.65 | $2,550.00 | -$146.65 | -5.4% ± 3% | 72 ($550.15) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 14 | 13 | 93% | $122.24 | $130.00 | $7.76 | +6.3% ± 159% | 0 ($0.00) |
| `live_likely_yes / D0_live` | 23 | 8 | 35% | $75.46 | $80.00 | $4.54 | +6.0% ± 100% | 3 ($16.04) |
| `longshot_no / D-1_evening` | 171 | 166 | 97% | $1,670.08 | $1,660.00 | -$10.08 | -0.6% ± 1% | 148 ($1,443.53) |
| `longshot_no / D0_morning` | 154 | 150 | 97% | $1,505.28 | $1,500.00 | -$5.28 | -0.4% ± 1% | 110 ($1,073.68) |
| `market_favorite / D-1_evening` | 445 | 257 | 58% | $2,516.07 | $2,570.00 | $53.93 | +2.1% ± 4% | 97 ($539.25) |
| `market_favorite / D0_morning` | 450 | 304 | 68% | $3,262.31 | $3,040.00 | -$222.31 | -6.8% ± 3% | 80 ($550.92) |
| `market_safe_no / D-1_evening` | 376 | 359 | 95% | $3,565.55 | $3,590.00 | $24.45 | +0.7% ± 1% | 90 ($853.60) |
| `market_safe_no / D0_morning` | 314 | 283 | 90% | $2,979.22 | $2,830.00 | -$149.22 | -5.0% ± 2% | 61 ($577.38) |
| `market_safe_no_97 / D-1_evening` | 444 | 434 | 98% | $4,372.23 | $4,340.00 | -$32.23 | -0.7% ± 1% | 109 ($1,073.26) |
| `market_safe_no_97 / D0_morning` | 353 | 348 | 99% | $3,476.45 | $3,480.00 | $3.55 | +0.1% ± 1% | 88 ($867.04) |
| `nws_edge / D-1_evening` | 438 | 136 | 31% | $1,681.34 | $1,360.00 | -$321.34 | -19.1% ± 9% | 97 ($395.45) |
| `nws_edge / D0_morning` | 472 | 103 | 22% | $1,308.28 | $1,030.00 | -$278.28 | -21.3% ± 6% | 83 ($238.80) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $31.87 | $23.69 | -$19.41 | -$51.68 | -$6.40 | $45.55 | -$50.90 | -$42.31 | $11.16 | - | - | - | - | - | - | - | -$18.26 | -$13.61 | $27.88 | -$20.49 | -$39.57 | $32.58 | $8.15 | -$50.47 | -$20.12 | $8.19 | -$62.23 | -$17.10 | $17.83 | $9.80 | $27.47 |
| `market_safe_no` | $15.66 | -$52.89 | $14.41 | $1.39 | $4.58 | $5.23 | -$6.16 | -$16.69 | $5.36 | - | - | - | - | - | - | - | $1.37 | $6.55 | -$13.63 | $2.94 | -$14.37 | -$5.29 | -$10.31 | -$20.05 | -$17.73 | $3.25 | -$28.25 | -$23.71 | $15.03 | $15.36 | -$6.82 |
| `market_safe_no_97` | $3.69 | -$5.50 | $5.22 | -$6.04 | -$4.51 | $5.67 | -$13.25 | -$5.14 | $4.68 | - | - | - | - | - | - | - | -$5.77 | $4.23 | -$24.96 | $4.05 | -$14.06 | -$14.51 | $6.48 | $4.23 | $4.86 | $6.12 | $5.58 | -$4.42 | $4.68 | $3.87 | $6.12 |
| `longshot_no` | $4.39 | -$6.81 | $3.46 | $2.17 | -$6.26 | $2.36 | -$7.28 | $1.63 | $2.65 | - | - | - | - | - | - | - | $4.05 | $2.18 | -$25.13 | -$6.72 | $2.74 | $2.45 | -$6.63 | $2.08 | $2.82 | $3.10 | -$5.12 | $2.47 | $4.86 | $3.19 | $1.99 |
| `nws_edge` | -$69.75 | $14.48 | -$13.12 | -$9.27 | -$22.49 | -$44.42 | $18.69 | -$7.62 | $4.98 | - | - | - | - | - | - | - | -$37.24 | -$33.22 | -$11.70 | -$11.91 | $27.66 | -$73.29 | -$50.20 | $12.42 | -$39.30 | -$75.03 | $15.84 | -$41.91 | -$49.73 | -$22.98 | -$80.51 |
| `blend_edge` | -$58.27 | -$5.54 | -$37.10 | $3.52 | -$9.39 | -$41.43 | -$13.71 | -$8.95 | -$20.64 | - | - | - | - | - | - | - | -$28.61 | -$42.65 | -$30.03 | -$10.41 | $28.66 | -$76.77 | -$48.48 | -$7.39 | -$23.98 | -$41.87 | $9.11 | -$52.10 | -$54.18 | -$16.43 | -$96.07 |
| `blend_obs_edge` | -$61.57 | -$5.32 | -$36.89 | $3.52 | -$1.97 | -$46.33 | -$13.49 | -$9.59 | -$20.53 | - | - | - | - | - | - | - | -$27.55 | -$47.41 | -$28.68 | -$5.74 | $30.10 | -$66.93 | -$49.36 | -$7.39 | -$23.98 | -$33.76 | $17.71 | -$52.10 | -$48.92 | -$16.32 | -$88.80 |
| `blend_safe_no` | $1.03 | -$17.50 | $0.74 | - | -$8.41 | $0.27 | $4.48 | -$9.44 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | $0.37 | $0.27 | - | -$0.83 | $2.52 | $0.27 | - | - | - | $3.66 | - | - | - |
| `blend_maker` | -$28.99 | -$27.60 | $10.96 | $2.51 | -$18.81 | -$12.91 | $7.06 | -$3.44 | $4.99 | - | - | - | - | - | - | - | $3.26 | -$0.06 | -$36.71 | -$19.35 | $23.40 | -$48.83 | -$30.83 | -$4.98 | -$15.96 | -$14.37 | $6.04 | $6.49 | -$29.52 | -$15.21 | -$16.66 |
| `calib_edge` | -$55.19 | $13.73 | -$30.57 | $11.71 | $3.50 | -$39.63 | -$11.57 | $2.17 | $7.65 | - | - | - | - | - | - | - | -$3.57 | -$44.20 | -$34.45 | -$11.52 | $32.13 | -$52.77 | -$45.80 | -$16.84 | -$2.24 | -$33.53 | $32.57 | -$31.98 | -$38.33 | -$3.47 | -$82.43 |
| `fade_nws_edge` | $34.25 | -$30.62 | -$11.49 | -$16.77 | $0.31 | $19.70 | -$42.18 | -$22.17 | -$20.47 | - | - | - | - | - | - | - | -$14.70 | $21.02 | -$2.22 | -$7.54 | -$72.49 | $43.46 | $15.33 | -$46.56 | $4.74 | $26.43 | -$43.92 | $0.44 | $23.98 | -$5.95 | $31.18 |
| `fade_blend_edge` | $27.23 | -$15.81 | $14.60 | -$30.06 | -$7.25 | $19.87 | -$26.01 | -$20.18 | -$4.09 | - | - | - | - | - | - | - | -$17.52 | $23.54 | $12.02 | -$4.47 | -$62.39 | $48.92 | $20.09 | -$24.72 | -$9.75 | -$1.60 | -$23.23 | $7.83 | $27.35 | -$14.68 | $57.63 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.27 | - | - | $0.45 | - | - | - | $0.55 | - |
| `live_likely_yes` | - | -$3.38 | - | - | -$0.11 | - | $0.82 | -$0.11 | -$0.11 | - | - | - | - | - | - | - | -$6.42 | - | -$1.49 | - | $0.82 | $11.72 | - | $1.60 | - | $1.31 | -$0.11 | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1072 | $6,709.70 | $158.85 | $436.50 (970 bets) | 64% | 63% | - | 8.9% |
| `market_safe_no` | 841 | $7,940.10 | $35.65 | $232.20 (758 bets) | 95% | 93% | - | 3.4% |
| `market_safe_no_97` | 994 | $9,772.20 | $16.78 | $145.20 | 98% | 98% | - | 1.7% |
| `longshot_no` | 583 | $5,679.50 | $13.07 | $84.65 | 98% | 97% | - | 1.7% |
| `nws_edge` | 1090 | $3,486.70 | $137.17 | $272.00 (981 bets) | 33% | 26% | 68% | 11.7% |
| `blend_edge` | 1058 | $3,278.50 | $131.50 | $255.25 (949 bets) | 32% | 24% | 61% | 11.8% |
| `blend_obs_edge` | 1040 | $3,233.80 | $129.90 | $249.85 (931 bets) | 32% | 25% | 59% | 11.7% |
| `blend_safe_no` | 43 | $371.70 | $3.08 | $11.55 (30 bets) | 87% | 77% | 99% | 3.9% |
| `blend_maker` | 533 | $1,675.40 | $19.93 | -$192.05 | 32% | 26% | 66% | -10.3% |
| `calib_edge` | 861 | $2,290.30 | $97.75 | $165.05 | 28% | 21% | 40% | 11.5% |
| `fade_nws_edge` | 861 | $5,958.50 | $110.46 | $258.60 | 70% | 69% | 29% | 6.2% |
| `fade_blend_edge` | 863 | $6,143.20 | $105.40 | $242.90 | 72% | 73% | 38% | 5.7% |
| `live_dead_no` | 14 | $121.60 | $0.64 | $7.45 | 87% | 93% | 100% | 6.7% |
| `live_likely_yes` | 26 | $90.10 | $1.40 | $5.55 (23 bets) | 35% | 35% | - | 7.7% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 1018 placed, 533 filled, 467 expired unfilled, 18 still resting (fill rate 53% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.2 | +1.6 | +2.1 | +1.5 |
| CHI | +1.1 | +0.8 | +0.2 | -0.2 |
| MIA | +1.5 | +0.9 | +1.1 | +0.9 |
| AUS | +1.6 | +1.4 | -2.8 | -3.1 |
| DEN | +1.4 | +1.9 | -1.6 | -2.9 |
| LAX | +0.7 | +0.9 | +2.7 | +2.5 |
| PHL | +1.8 | +1.0 | +0.9 | -0.2 |
| HOU | +1.2 | +0.5 | +0.0 | -0.3 |
| DAL | +2.3 | +1.9 | +0.1 | -0.3 |
| PHX | +1.2 | +0.8 | +4.0 | +3.7 |
| SAN | +0.2 | -0.0 | -0.3 | -1.1 |
| SEA | +1.3 | +0.9 | +0.0 | +0.2 |
| SFO | +0.9 | +0.5 | +0.5 | +0.3 |
| ATL | +1.7 | +1.7 | +0.3 | -0.1 |
| BOS | +1.5 | +1.3 | +1.2 | +1.0 |
| DCA | +1.5 | +1.2 | +1.0 | +0.4 |
| LAS | +0.6 | +0.6 | +2.1 | +1.2 |
| MSP | +1.7 | +0.9 | +0.5 | +0.4 |
| MSY | +1.3 | +1.4 | -0.8 | -0.8 |
| OKC | +1.1 | +1.0 | -1.8 | -1.9 |
| SAT | +1.3 | +0.8 | -0.7 | -1.4 |
| EWR | +1.8 | +1.3 | +0.6 | +0.5 |
| SDF | +1.5 | +1.2 | +0.0 | -0.6 |
| TTN | +1.6 | +1.0 | -0.6 | -0.3 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 494 | 1.14 | -0.08 | 54% |
| blend_edge (bias-corrected) | D-1_evening | 494 | 1.75 | -0.05 | 38% |
| nws_hourly | D-1_evening | 494 | 1.91 | +0.02 | 16% |
| om_nbm | D-1_evening | 494 | 2.01 | +0.07 | 31% |
| nws_grid | D-1_evening | 494 | 2.21 | -0.18 | 16% |
| nws_text | D-1_evening | 494 | 2.21 | -0.18 | 16% |
| nws_edge (bias-corrected) | D-1_evening | 494 | 2.31 | +0.24 | 30% |
| om_icon | D-1_evening | 494 | 2.42 | +0.36 | 26% |
| om_best | D-1_evening | 494 | 2.71 | +0.81 | 23% |
| om_gfs | D-1_evening | 494 | 2.71 | +0.81 | 23% |
| om_hrrr | D-1_evening | 494 | 2.71 | +0.81 | 23% |
| om_ecmwf | D-1_evening | 494 | 2.93 | +0.59 | 19% |
| om_gem | D-1_evening | 494 | 3.55 | +2.51 | 24% |
| market (price-implied) | D0_morning | 528 | 0.88 | +0.05 | 69% |
| blend_edge (bias-corrected) | D0_morning | 528 | 1.55 | +0.08 | 45% |
| om_nbm | D0_morning | 528 | 1.93 | -0.44 | 38% |
| nws_grid | D0_morning | 528 | 2.04 | -0.29 | 19% |
| nws_text | D0_morning | 528 | 2.04 | -0.29 | 19% |
| nws_edge (bias-corrected) | D0_morning | 528 | 2.05 | +0.00 | 33% |
| om_icon | D0_morning | 528 | 2.14 | +0.28 | 29% |
| om_best | D0_morning | 528 | 2.15 | +0.72 | 30% |
| om_gfs | D0_morning | 528 | 2.15 | +0.72 | 30% |
| om_hrrr | D0_morning | 528 | 2.15 | +0.72 | 30% |
| om_ecmwf | D0_morning | 528 | 2.82 | +0.27 | 22% |
| om_gem | D0_morning | 528 | 3.28 | +2.37 | 23% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 2670 | 0.1261 | 0.0931 | market |
| `blend_edge` | D0_morning | 2874 | 0.1182 | 0.0677 | market |
| `blend_maker` | D-1_evening | 2586 | 0.1233 | 0.0936 | market |
| `blend_maker` | D0_morning | 2586 | 0.1079 | 0.0688 | market |
| `blend_obs_edge` | D-1_evening | 2670 | 0.1261 | 0.0931 | market |
| `blend_obs_edge` | D0_morning | 2874 | 0.1089 | 0.0677 | market |
| `blend_safe_no` | D-1_evening | 2670 | 0.1261 | 0.0931 | market |
| `blend_safe_no` | D0_morning | 2874 | 0.1089 | 0.0677 | market |
| `calib_edge` | D-1_evening | 2304 | 0.1034 | 0.0938 | market |
| `calib_edge` | D0_morning | 2586 | 0.0795 | 0.0686 | market |
| `fade_blend_edge` | D-1_evening | 2304 | 0.1232 | 0.0938 | market |
| `fade_blend_edge` | D0_morning | 2586 | 0.1173 | 0.0686 | market |
| `fade_nws_edge` | D-1_evening | 2304 | 0.1375 | 0.0938 | market |
| `fade_nws_edge` | D0_morning | 2586 | 0.1332 | 0.0686 | market |
| `nws_edge` | D-1_evening | 2670 | 0.1382 | 0.0931 | market |
| `nws_edge` | D0_morning | 2874 | 0.1320 | 0.0677 | market |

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
| kalshi | 12 | 2026-12-22 | 29845 |
| forecasts | 12 | 2026-12-22 | 4632 |
| obs | 12 | 2026-12-22 | 354 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8512. Settled Kalshi markets stored: 4884.
