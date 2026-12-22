# Kalshi weather paper-trading report
_Updated 2026-12-22 13:36 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 958 | 593 | 62% | $6,182.22 | $5,930.00 | -$252.22 | -4.1% ± 3% | 114 ($686.33) |
| `market_safe_no` | 749 | 688 | 92% | $7,102.57 | $6,880.00 | -$222.57 | -3.1% ± 1% | 92 ($873.18) |
| `market_safe_no_97` | 868 | 849 | 98% | $8,547.97 | $8,490.00 | -$57.97 | -0.7% ± 1% | 126 ($1,241.01) |
| `longshot_no` | 417 | 401 | 96% | $4,073.23 | $4,010.00 | -$63.23 | -1.6% ± 1% | 166 ($1,619.34) |
| `nws_edge` | 974 | 263 | 27% | $3,222.98 | $2,630.00 | -$592.98 | -18.4% ± 5% | 116 ($400.89) |
| `blend_edge` | 946 | 237 | 25% | $3,017.88 | $2,370.00 | -$647.88 | -21.5% ± 11% | 112 ($392.12) |
| `blend_obs_edge` | 929 | 237 | 26% | $2,978.48 | $2,370.00 | -$608.48 | -20.4% ± 11% | 111 ($385.22) |
| `blend_safe_no` | 30 | 23 | 77% | $266.81 | $230.00 | -$36.81 | -13.8% ± 15% | 13 ($107.97) |
| `blend_maker` | 492 | 129 | 26% | $1,539.66 | $1,290.00 | -$249.66 | -16.2% ± 7% | 57 ($212.27) |
| `calib_edge` | 763 | 169 | 22% | $2,096.44 | $1,690.00 | -$406.44 | -19.4% ± 14% | 98 ($291.61) |
| `fade_nws_edge` | 758 | 517 | 68% | $5,350.59 | $5,170.00 | -$180.59 | -3.4% ± 3% | 103 ($718.37) |
| `fade_blend_edge` | 759 | 543 | 72% | $5,515.14 | $5,430.00 | -$85.14 | -1.5% ± 3% | 104 ($733.46) |
| `live_dead_no` | 14 | 13 | 93% | $122.24 | $130.00 | $7.76 | +6.3% ± 159% | 0 ($0.00) |
| `live_likely_yes` | 25 | 10 | 40% | $91.39 | $100.00 | $8.61 | +9.4% ± 92% | 1 ($0.11) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 452 | 138 | 31% | $1,727.95 | $1,380.00 | -$347.95 | -20.1% ± 8% | 63 ($256.11) |
| `blend_edge / D0_morning` | 494 | 99 | 20% | $1,289.93 | $990.00 | -$299.93 | -23.3% ± 20% | 49 ($136.01) |
| `blend_maker / D-1_evening` | 169 | 64 | 38% | $705.02 | $640.00 | -$65.02 | -9.2% ± 9% | 24 ($114.92) |
| `blend_maker / D0_morning` | 323 | 65 | 20% | $834.64 | $650.00 | -$184.64 | -22.1% ± 10% | 33 ($97.35) |
| `blend_obs_edge / D-1_evening` | 452 | 138 | 31% | $1,727.95 | $1,380.00 | -$347.95 | -20.1% ± 8% | 63 ($256.11) |
| `blend_obs_edge / D0_morning` | 477 | 99 | 21% | $1,250.53 | $990.00 | -$260.53 | -20.8% ± 20% | 48 ($129.11) |
| `blend_safe_no / D-1_evening` | 17 | 12 | 71% | $155.70 | $120.00 | -$35.70 | -22.9% ± 12% | 7 ($58.10) |
| `blend_safe_no / D0_morning` | 13 | 11 | 85% | $111.11 | $110.00 | -$1.11 | -1.0% ± 30% | 6 ($49.87) |
| `calib_edge / D-1_evening` | 352 | 93 | 26% | $1,170.25 | $930.00 | -$240.25 | -20.5% ± 11% | 53 ($193.89) |
| `calib_edge / D0_morning` | 411 | 76 | 18% | $926.19 | $760.00 | -$166.19 | -17.9% ± 24% | 45 ($97.72) |
| `fade_blend_edge / D-1_evening` | 379 | 255 | 67% | $2,533.73 | $2,550.00 | $16.27 | +0.6% ± 4% | 61 ($402.07) |
| `fade_blend_edge / D0_morning` | 380 | 288 | 76% | $2,981.41 | $2,880.00 | -$101.41 | -3.4% ± 3% | 43 ($331.39) |
| `fade_nws_edge / D-1_evening` | 375 | 242 | 65% | $2,428.28 | $2,420.00 | -$8.28 | -0.3% ± 4% | 61 ($393.88) |
| `fade_nws_edge / D0_morning` | 383 | 275 | 72% | $2,922.31 | $2,750.00 | -$172.31 | -5.9% ± 3% | 42 ($324.49) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 14 | 13 | 93% | $122.24 | $130.00 | $7.76 | +6.3% ± 159% | 0 ($0.00) |
| `live_likely_yes / D0_live` | 25 | 10 | 40% | $91.39 | $100.00 | $8.61 | +9.4% ± 92% | 1 ($0.11) |
| `longshot_no / D-1_evening` | 219 | 210 | 96% | $2,138.01 | $2,100.00 | -$38.01 | -1.8% ± 1% | 100 ($975.60) |
| `longshot_no / D0_morning` | 198 | 191 | 96% | $1,935.22 | $1,910.00 | -$25.22 | -1.3% ± 1% | 66 ($643.74) |
| `market_favorite / D-1_evening` | 477 | 270 | 57% | $2,697.65 | $2,700.00 | $2.35 | +0.1% ± 4% | 65 ($357.67) |
| `market_favorite / D0_morning` | 481 | 323 | 67% | $3,484.57 | $3,230.00 | -$254.57 | -7.3% ± 3% | 49 ($328.66) |
| `market_safe_no / D-1_evening` | 409 | 385 | 94% | $3,877.69 | $3,850.00 | -$27.69 | -0.7% ± 1% | 57 ($541.46) |
| `market_safe_no / D0_morning` | 340 | 303 | 89% | $3,224.88 | $3,030.00 | -$194.88 | -6.0% ± 2% | 35 ($331.72) |
| `market_safe_no_97 / D-1_evening` | 479 | 467 | 97% | $4,716.65 | $4,670.00 | -$46.65 | -1.0% ± 1% | 74 ($728.84) |
| `market_safe_no_97 / D0_morning` | 389 | 382 | 98% | $3,831.32 | $3,820.00 | -$11.32 | -0.3% ± 1% | 52 ($512.17) |
| `nws_edge / D-1_evening` | 470 | 150 | 32% | $1,810.37 | $1,500.00 | -$310.37 | -17.1% ± 8% | 65 ($266.42) |
| `nws_edge / D0_morning` | 504 | 113 | 22% | $1,412.61 | $1,130.00 | -$282.61 | -20.0% ± 6% | 51 ($134.47) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $26.29 | $14.29 | -$12.84 | -$57.97 | -$12.45 | $28.81 | -$50.90 | -$37.26 | $18.09 | - | - | - | - | - | - | - | -$18.26 | -$13.61 | $10.81 | -$16.83 | -$42.70 | $40.86 | -$5.17 | -$55.55 | -$20.12 | $8.19 | -$72.04 | -$12.95 | $17.83 | $9.80 | $1.46 |
| `market_safe_no` | -$1.28 | -$61.32 | $15.99 | -$5.56 | -$14.12 | $6.53 | -$6.16 | -$13.84 | $7.12 | - | - | - | - | - | - | - | $1.37 | $6.55 | -$21.68 | $4.15 | -$13.64 | -$3.15 | -$39.13 | -$18.19 | -$17.73 | $3.25 | -$35.56 | -$21.77 | $15.03 | $15.36 | -$24.79 |
| `market_safe_no_97` | $4.14 | -$4.96 | $5.67 | -$5.23 | -$4.24 | $6.30 | -$13.25 | -$3.52 | $5.22 | - | - | - | - | - | - | - | -$5.77 | $4.23 | -$24.06 | $4.50 | -$13.52 | -$13.88 | -$22.71 | $4.50 | $4.86 | $6.12 | $6.30 | -$3.70 | $4.68 | $3.87 | -$3.52 |
| `longshot_no` | $5.21 | -$6.27 | $4.56 | $3.72 | -$24.69 | $3.45 | -$7.28 | $3.25 | $3.75 | - | - | - | - | - | - | - | $4.05 | $2.18 | -$23.21 | -$5.06 | $3.74 | $4.29 | -$35.45 | $3.75 | $2.82 | $3.10 | -$4.03 | $3.19 | $4.86 | $3.19 | -$16.35 |
| `nws_edge` | -$67.34 | $20.18 | -$20.75 | -$7.37 | -$28.00 | -$32.43 | $18.69 | -$16.21 | -$8.61 | - | - | - | - | - | - | - | -$37.24 | -$33.22 | $2.09 | -$18.17 | $24.19 | -$78.75 | -$42.08 | $8.71 | -$39.30 | -$75.03 | $24.45 | -$52.61 | -$49.73 | -$22.98 | -$61.47 |
| `blend_edge` | -$55.86 | $0.16 | -$44.73 | $5.42 | $5.40 | -$32.68 | -$13.71 | -$14.56 | -$33.48 | - | - | - | - | - | - | - | -$28.61 | -$42.65 | -$11.88 | -$10.71 | $25.41 | -$78.18 | -$34.71 | -$16.38 | -$23.98 | -$41.87 | $16.24 | -$61.25 | -$54.18 | -$16.43 | -$84.66 |
| `blend_obs_edge` | -$59.16 | $0.38 | -$44.52 | $5.42 | $12.82 | -$36.10 | -$13.49 | -$15.09 | -$33.37 | - | - | - | - | - | - | - | -$27.55 | -$47.41 | -$9.15 | -$6.04 | $26.85 | -$68.34 | -$35.59 | -$16.38 | -$23.98 | -$33.76 | $24.84 | -$66.23 | -$48.92 | -$16.32 | -$77.39 |
| `blend_safe_no` | $1.03 | -$17.50 | $0.74 | - | -$8.41 | $0.27 | $4.48 | -$9.44 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | $0.37 | $0.27 | - | -$0.83 | $2.52 | $0.27 | - | - | - | $3.66 | - | - | - |
| `blend_maker` | -$36.08 | -$16.40 | $7.21 | $17.44 | -$18.81 | -$7.26 | $7.06 | -$6.98 | -$0.16 | - | - | - | - | - | - | - | $3.26 | -$0.06 | -$25.22 | -$24.30 | $22.58 | -$48.33 | -$30.83 | -$10.84 | -$15.96 | -$14.37 | $5.83 | $3.95 | -$29.52 | -$15.21 | -$16.66 |
| `calib_edge` | -$57.30 | $19.43 | -$38.20 | $18.06 | $18.29 | -$29.40 | -$11.57 | -$5.98 | $0.49 | - | - | - | - | - | - | - | -$3.57 | -$44.20 | -$29.79 | -$11.71 | $28.88 | -$54.18 | -$26.98 | -$25.83 | -$2.24 | -$33.53 | $41.82 | -$46.11 | -$38.33 | -$3.47 | -$71.02 |
| `fade_nws_edge` | $28.67 | -$40.02 | -$4.92 | -$23.06 | $3.88 | $2.96 | -$42.18 | -$16.38 | -$9.21 | - | - | - | - | - | - | - | -$14.70 | $21.02 | -$19.29 | -$3.88 | -$71.75 | $46.61 | $5.47 | -$46.47 | $4.74 | $26.43 | -$56.30 | $4.59 | $23.98 | -$5.95 | $5.17 |
| `fade_blend_edge` | $21.65 | -$25.21 | $21.17 | -$36.35 | -$24.26 | $7.81 | -$26.01 | -$18.34 | $6.61 | - | - | - | - | - | - | - | -$17.52 | $23.54 | -$9.04 | -$5.83 | -$61.65 | $47.60 | $4.88 | -$18.49 | -$9.75 | -$1.60 | -$35.23 | $14.90 | $27.35 | -$14.68 | $43.31 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.27 | - | - | $0.45 | - | - | - | $0.55 | - |
| `live_likely_yes` | $1.12 | -$3.38 | - | - | -$0.11 | - | $0.82 | $2.84 | -$0.11 | - | - | - | - | - | - | - | -$6.42 | - | -$1.49 | - | $0.82 | $11.72 | - | $1.60 | - | $1.31 | -$0.11 | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1072 | $6,709.70 | $158.85 | $436.50 (970 bets) | 64% | 62% | - | 8.9% |
| `market_safe_no` | 841 | $7,940.10 | $35.65 | $232.20 (758 bets) | 95% | 92% | - | 3.4% |
| `market_safe_no_97` | 994 | $9,772.20 | $16.78 | $145.20 | 98% | 98% | - | 1.7% |
| `longshot_no` | 583 | $5,679.50 | $13.07 | $84.65 | 98% | 96% | - | 1.7% |
| `nws_edge` | 1090 | $3,486.70 | $137.17 | $272.00 (981 bets) | 33% | 27% | 68% | 11.7% |
| `blend_edge` | 1058 | $3,278.50 | $131.50 | $255.25 (949 bets) | 32% | 25% | 61% | 11.8% |
| `blend_obs_edge` | 1040 | $3,233.80 | $129.90 | $249.85 (931 bets) | 32% | 26% | 59% | 11.7% |
| `blend_safe_no` | 43 | $371.70 | $3.08 | $11.55 (30 bets) | 87% | 77% | 99% | 3.9% |
| `blend_maker` | 533 | $1,675.40 | $19.93 | -$192.05 | 32% | 26% | 66% | -10.3% |
| `calib_edge` | 861 | $2,290.30 | $97.75 | $165.05 | 28% | 22% | 40% | 11.5% |
| `fade_nws_edge` | 861 | $5,958.50 | $110.46 | $258.60 | 70% | 68% | 29% | 6.2% |
| `fade_blend_edge` | 863 | $6,143.20 | $105.40 | $242.90 | 72% | 72% | 38% | 5.7% |
| `live_dead_no` | 14 | $121.60 | $0.64 | $7.45 | 87% | 93% | 100% | 6.7% |
| `live_likely_yes` | 26 | $90.10 | $1.40 | $5.55 (23 bets) | 35% | 40% | - | 7.7% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 1018 placed, 533 filled, 469 expired unfilled, 16 still resting (fill rate 53% of decided orders).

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
| `blend_edge` | D-1_evening | 2862 | 0.1258 | 0.0943 | market |
| `blend_edge` | D0_morning | 3066 | 0.1178 | 0.0686 | market |
| `blend_maker` | D-1_evening | 2778 | 0.1233 | 0.0948 | market |
| `blend_maker` | D0_morning | 2778 | 0.1082 | 0.0698 | market |
| `blend_obs_edge` | D-1_evening | 2862 | 0.1258 | 0.0943 | market |
| `blend_obs_edge` | D0_morning | 3066 | 0.1091 | 0.0686 | market |
| `blend_safe_no` | D-1_evening | 2862 | 0.1258 | 0.0943 | market |
| `blend_safe_no` | D0_morning | 3066 | 0.1091 | 0.0686 | market |
| `calib_edge` | D-1_evening | 2496 | 0.1040 | 0.0951 | market |
| `calib_edge` | D0_morning | 2778 | 0.0800 | 0.0695 | market |
| `fade_blend_edge` | D-1_evening | 2496 | 0.1232 | 0.0951 | market |
| `fade_blend_edge` | D0_morning | 2778 | 0.1169 | 0.0695 | market |
| `fade_nws_edge` | D-1_evening | 2496 | 0.1372 | 0.0951 | market |
| `fade_nws_edge` | D0_morning | 2778 | 0.1324 | 0.0695 | market |
| `nws_edge` | D-1_evening | 2862 | 0.1379 | 0.0943 | market |
| `nws_edge` | D0_morning | 3066 | 0.1313 | 0.0686 | market |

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
| kalshi | 12 | 2026-12-22 | 30147 |
| forecasts | 12 | 2026-12-22 | 4772 |
| obs | 12 | 2026-12-22 | 355 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8512. Settled Kalshi markets stored: 5172.
