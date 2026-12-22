# Kalshi weather paper-trading report
_Updated 2026-12-22 14:07 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 962 | 593 | 62% | $6,205.23 | $5,930.00 | -$275.23 | -4.4% ± 3% | 114 ($690.45) |
| `market_safe_no` | 750 | 688 | 92% | $7,112.20 | $6,880.00 | -$232.20 | -3.3% ± 1% | 92 ($873.28) |
| `market_safe_no_97` | 876 | 857 | 98% | $8,626.89 | $8,570.00 | -$56.89 | -0.7% ± 1% | 122 ($1,201.46) |
| `longshot_no` | 426 | 409 | 96% | $4,161.78 | $4,090.00 | -$71.78 | -1.7% ± 1% | 161 ($1,570.16) |
| `nws_edge` | 978 | 265 | 27% | $3,232.67 | $2,650.00 | -$582.67 | -18.0% ± 5% | 116 ($406.86) |
| `blend_edge` | 950 | 240 | 25% | $3,034.50 | $2,400.00 | -$634.50 | -20.9% ± 11% | 112 ($388.13) |
| `blend_obs_edge` | 933 | 240 | 26% | $2,995.10 | $2,400.00 | -$595.10 | -19.9% ± 11% | 111 ($381.23) |
| `blend_safe_no` | 30 | 23 | 77% | $266.81 | $230.00 | -$36.81 | -13.8% ± 15% | 13 ($107.97) |
| `blend_maker` | 493 | 130 | 26% | $1,544.11 | $1,300.00 | -$244.11 | -15.8% ± 7% | 54 ($199.54) |
| `calib_edge` | 766 | 171 | 22% | $2,107.08 | $1,710.00 | -$397.08 | -18.8% ± 14% | 99 ($293.60) |
| `fade_nws_edge` | 761 | 518 | 68% | $5,372.06 | $5,180.00 | -$192.06 | -3.6% ± 3% | 104 ($724.03) |
| `fade_blend_edge` | 763 | 544 | 71% | $5,541.90 | $5,440.00 | -$101.90 | -1.8% ± 3% | 104 ($735.81) |
| `live_dead_no` | 14 | 13 | 93% | $122.24 | $130.00 | $7.76 | +6.3% ± 159% | 0 ($0.00) |
| `live_likely_yes` | 25 | 10 | 40% | $91.39 | $100.00 | $8.61 | +9.4% ± 92% | 1 ($0.11) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 454 | 140 | 31% | $1,738.61 | $1,400.00 | -$338.61 | -19.5% ± 7% | 61 ($245.45) |
| `blend_edge / D0_morning` | 496 | 100 | 20% | $1,295.89 | $1,000.00 | -$295.89 | -22.8% ± 20% | 51 ($142.68) |
| `blend_maker / D-1_evening` | 169 | 64 | 38% | $705.02 | $640.00 | -$65.02 | -9.2% ± 9% | 24 ($114.92) |
| `blend_maker / D0_morning` | 324 | 66 | 20% | $839.09 | $660.00 | -$179.09 | -21.3% ± 10% | 30 ($84.62) |
| `blend_obs_edge / D-1_evening` | 454 | 140 | 31% | $1,738.61 | $1,400.00 | -$338.61 | -19.5% ± 7% | 61 ($245.45) |
| `blend_obs_edge / D0_morning` | 479 | 100 | 21% | $1,256.49 | $1,000.00 | -$256.49 | -20.4% ± 20% | 50 ($135.78) |
| `blend_safe_no / D-1_evening` | 17 | 12 | 71% | $155.70 | $120.00 | -$35.70 | -22.9% ± 12% | 7 ($58.10) |
| `blend_safe_no / D0_morning` | 13 | 11 | 85% | $111.11 | $110.00 | -$1.11 | -1.0% ± 30% | 6 ($49.87) |
| `calib_edge / D-1_evening` | 353 | 94 | 27% | $1,174.93 | $940.00 | -$234.93 | -20.0% ± 11% | 52 ($189.21) |
| `calib_edge / D0_morning` | 413 | 77 | 19% | $932.15 | $770.00 | -$162.15 | -17.4% ± 24% | 47 ($104.39) |
| `fade_blend_edge / D-1_evening` | 381 | 255 | 67% | $2,544.89 | $2,550.00 | $5.11 | +0.2% ± 4% | 59 ($390.91) |
| `fade_blend_edge / D0_morning` | 382 | 289 | 76% | $2,997.01 | $2,890.00 | -$107.01 | -3.6% ± 3% | 45 ($344.90) |
| `fade_nws_edge / D-1_evening` | 377 | 243 | 64% | $2,443.97 | $2,430.00 | -$13.97 | -0.6% ± 4% | 59 ($378.19) |
| `fade_nws_edge / D0_morning` | 384 | 275 | 72% | $2,928.09 | $2,750.00 | -$178.09 | -6.1% ± 3% | 45 ($345.84) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 14 | 13 | 93% | $122.24 | $130.00 | $7.76 | +6.3% ± 159% | 0 ($0.00) |
| `live_likely_yes / D0_live` | 25 | 10 | 40% | $91.39 | $100.00 | $8.61 | +9.4% ± 92% | 1 ($0.11) |
| `longshot_no / D-1_evening` | 224 | 214 | 96% | $2,187.10 | $2,140.00 | -$47.10 | -2.2% ± 1% | 95 ($926.51) |
| `longshot_no / D0_morning` | 202 | 195 | 97% | $1,974.68 | $1,950.00 | -$24.68 | -1.2% ± 1% | 66 ($643.65) |
| `market_favorite / D-1_evening` | 479 | 270 | 56% | $2,708.81 | $2,700.00 | -$8.81 | -0.3% ± 4% | 63 ($346.51) |
| `market_favorite / D0_morning` | 483 | 323 | 67% | $3,496.42 | $3,230.00 | -$266.42 | -7.6% ± 3% | 51 ($343.94) |
| `market_safe_no / D-1_evening` | 410 | 385 | 94% | $3,887.32 | $3,850.00 | -$37.32 | -1.0% ± 1% | 56 ($531.83) |
| `market_safe_no / D0_morning` | 340 | 303 | 89% | $3,224.88 | $3,030.00 | -$194.88 | -6.0% ± 2% | 36 ($341.45) |
| `market_safe_no_97 / D-1_evening` | 483 | 471 | 98% | $4,756.11 | $4,710.00 | -$46.11 | -1.0% ± 1% | 70 ($689.38) |
| `market_safe_no_97 / D0_morning` | 393 | 386 | 98% | $3,870.78 | $3,860.00 | -$10.78 | -0.3% ± 1% | 52 ($512.08) |
| `nws_edge / D-1_evening` | 472 | 151 | 32% | $1,815.27 | $1,510.00 | -$305.27 | -16.8% ± 8% | 63 ($261.52) |
| `nws_edge / D0_morning` | 506 | 114 | 23% | $1,417.40 | $1,140.00 | -$277.40 | -19.6% ± 6% | 53 ($145.34) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $26.29 | $14.29 | -$24.29 | -$57.97 | -$12.45 | $28.81 | -$50.90 | -$37.26 | $18.09 | - | - | - | - | - | - | - | -$18.26 | -$13.61 | $10.81 | -$16.83 | -$54.26 | $40.86 | -$5.17 | -$55.55 | -$20.12 | $8.19 | -$72.04 | -$12.95 | $17.83 | $9.80 | $1.46 |
| `market_safe_no` | -$1.28 | -$61.32 | $6.36 | -$5.56 | -$14.12 | $6.53 | -$6.16 | -$13.84 | $7.12 | - | - | - | - | - | - | - | $1.37 | $6.55 | -$21.68 | $4.15 | -$13.64 | -$3.15 | -$39.13 | -$18.19 | -$17.73 | $3.25 | -$35.56 | -$21.77 | $15.03 | $15.36 | -$24.79 |
| `market_safe_no_97` | $4.14 | -$4.96 | $6.21 | -$5.23 | -$4.24 | $6.30 | -$13.25 | -$3.52 | $5.22 | - | - | - | - | - | - | - | -$5.77 | $4.23 | -$24.06 | $4.50 | -$12.98 | -$13.88 | -$22.71 | $4.50 | $4.86 | $6.12 | $6.30 | -$3.70 | $4.68 | $3.87 | -$3.52 |
| `longshot_no` | $5.21 | -$6.27 | -$4.53 | $3.72 | -$24.69 | $3.45 | -$7.28 | $3.25 | $3.75 | - | - | - | - | - | - | - | $4.05 | $2.18 | -$23.21 | -$5.06 | $4.28 | $4.29 | -$35.45 | $3.75 | $2.82 | $3.10 | -$4.03 | $3.19 | $4.86 | $3.19 | -$16.35 |
| `nws_edge` | -$67.34 | $20.18 | -$21.08 | -$7.37 | -$28.00 | -$32.43 | $18.69 | -$16.21 | -$8.61 | - | - | - | - | - | - | - | -$37.24 | -$33.22 | $2.09 | -$18.17 | $34.83 | -$78.75 | -$42.08 | $8.71 | -$39.30 | -$75.03 | $24.45 | -$52.61 | -$49.73 | -$22.98 | -$61.47 |
| `blend_edge` | -$55.86 | $0.16 | -$41.99 | $5.42 | $5.40 | -$32.68 | -$13.71 | -$14.56 | -$33.48 | - | - | - | - | - | - | - | -$28.61 | -$42.65 | -$11.88 | -$10.71 | $36.05 | -$78.18 | -$34.71 | -$16.38 | -$23.98 | -$41.87 | $16.24 | -$61.25 | -$54.18 | -$16.43 | -$84.66 |
| `blend_obs_edge` | -$59.16 | $0.38 | -$41.78 | $5.42 | $12.82 | -$36.10 | -$13.49 | -$15.09 | -$33.37 | - | - | - | - | - | - | - | -$27.55 | -$47.41 | -$9.15 | -$6.04 | $37.49 | -$68.34 | -$35.59 | -$16.38 | -$23.98 | -$33.76 | $24.84 | -$66.23 | -$48.92 | -$16.32 | -$77.39 |
| `blend_safe_no` | $1.03 | -$17.50 | $0.74 | - | -$8.41 | $0.27 | $4.48 | -$9.44 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | $0.37 | $0.27 | - | -$0.83 | $2.52 | $0.27 | - | - | - | $3.66 | - | - | - |
| `blend_maker` | -$36.08 | -$16.40 | $7.21 | $17.44 | -$18.81 | -$7.26 | $7.06 | -$6.98 | -$0.16 | - | - | - | - | - | - | - | $3.26 | -$0.06 | -$25.22 | -$24.30 | $28.13 | -$48.33 | -$30.83 | -$10.84 | -$15.96 | -$14.37 | $5.83 | $3.95 | -$29.52 | -$15.21 | -$16.66 |
| `calib_edge` | -$57.30 | $19.43 | -$39.48 | $18.06 | $18.29 | -$29.40 | -$11.57 | -$5.98 | $0.49 | - | - | - | - | - | - | - | -$3.57 | -$44.20 | -$29.79 | -$11.71 | $39.52 | -$54.18 | -$26.98 | -$25.83 | -$2.24 | -$33.53 | $41.82 | -$46.11 | -$38.33 | -$3.47 | -$71.02 |
| `fade_nws_edge` | $28.67 | -$40.02 | -$4.83 | -$23.06 | $3.88 | $2.96 | -$42.18 | -$16.38 | -$9.21 | - | - | - | - | - | - | - | -$14.70 | $21.02 | -$19.29 | -$3.88 | -$83.31 | $46.61 | $5.47 | -$46.47 | $4.74 | $26.43 | -$56.30 | $4.59 | $23.98 | -$5.95 | $5.17 |
| `fade_blend_edge` | $21.65 | -$25.21 | $15.97 | -$36.35 | -$24.26 | $7.81 | -$26.01 | -$18.34 | $6.61 | - | - | - | - | - | - | - | -$17.52 | $23.54 | -$9.04 | -$5.83 | -$73.21 | $47.60 | $4.88 | -$18.49 | -$9.75 | -$1.60 | -$35.23 | $14.90 | $27.35 | -$14.68 | $43.31 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.27 | - | - | $0.45 | - | - | - | $0.55 | - |
| `live_likely_yes` | $1.12 | -$3.38 | - | - | -$0.11 | - | $0.82 | $2.84 | -$0.11 | - | - | - | - | - | - | - | -$6.42 | - | -$1.49 | - | $0.82 | $11.72 | - | $1.60 | - | $1.31 | -$0.11 | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1076 | $6,736.20 | $159.48 | $437.25 (974 bets) | 64% | 62% | - | 8.9% |
| `market_safe_no` | 842 | $7,949.80 | $35.68 | $232.25 (759 bets) | 95% | 92% | - | 3.4% |
| `market_safe_no_97` | 998 | $9,811.50 | $16.85 | $145.45 | 98% | 98% | - | 1.7% |
| `longshot_no` | 587 | $5,718.80 | $13.14 | $84.90 | 98% | 96% | - | 1.7% |
| `nws_edge` | 1094 | $3,501.70 | $137.83 | $272.75 (985 bets) | 33% | 27% | 68% | 11.7% |
| `blend_edge` | 1062 | $3,290.60 | $132.03 | $255.60 (953 bets) | 32% | 25% | 61% | 11.8% |
| `blend_obs_edge` | 1044 | $3,245.90 | $130.43 | $250.20 (935 bets) | 32% | 26% | 59% | 11.7% |
| `blend_safe_no` | 43 | $371.70 | $3.08 | $11.55 (30 bets) | 87% | 77% | 99% | 3.9% |
| `blend_maker` | 539 | $1,697.80 | $20.14 | -$193.30 | 32% | 26% | 66% | -10.2% |
| `calib_edge` | 865 | $2,302.40 | $98.28 | $165.40 | 28% | 22% | 40% | 11.5% |
| `fade_nws_edge` | 865 | $5,985.00 | $111.09 | $259.35 | 70% | 68% | 29% | 6.2% |
| `fade_blend_edge` | 867 | $6,171.80 | $105.91 | $243.25 | 72% | 71% | 38% | 5.7% |
| `live_dead_no` | 14 | $121.60 | $0.64 | $7.45 | 87% | 93% | 100% | 6.7% |
| `live_likely_yes` | 26 | $90.10 | $1.40 | $5.55 (23 bets) | 35% | 40% | - | 7.7% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 1022 placed, 539 filled, 475 expired unfilled, 8 still resting (fill rate 53% of decided orders).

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
| `blend_edge` | D-1_evening | 2874 | 0.1258 | 0.0946 | market |
| `blend_edge` | D0_morning | 3078 | 0.1179 | 0.0689 | market |
| `blend_maker` | D-1_evening | 2790 | 0.1233 | 0.0951 | market |
| `blend_maker` | D0_morning | 2790 | 0.1084 | 0.0701 | market |
| `blend_obs_edge` | D-1_evening | 2874 | 0.1258 | 0.0946 | market |
| `blend_obs_edge` | D0_morning | 3078 | 0.1092 | 0.0689 | market |
| `blend_safe_no` | D-1_evening | 2874 | 0.1258 | 0.0946 | market |
| `blend_safe_no` | D0_morning | 3078 | 0.1092 | 0.0689 | market |
| `calib_edge` | D-1_evening | 2508 | 0.1042 | 0.0955 | market |
| `calib_edge` | D0_morning | 2790 | 0.0802 | 0.0698 | market |
| `fade_blend_edge` | D-1_evening | 2508 | 0.1232 | 0.0955 | market |
| `fade_blend_edge` | D0_morning | 2790 | 0.1171 | 0.0698 | market |
| `fade_nws_edge` | D-1_evening | 2508 | 0.1372 | 0.0955 | market |
| `fade_nws_edge` | D0_morning | 2790 | 0.1324 | 0.0698 | market |
| `nws_edge` | D-1_evening | 2874 | 0.1379 | 0.0946 | market |
| `nws_edge` | D0_morning | 3078 | 0.1314 | 0.0689 | market |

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
| kalshi | 12 | 2026-12-22 | 31034 |
| forecasts | 12 | 2026-12-22 | 5073 |
| obs | 12 | 2026-12-22 | 382 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8515. Settled Kalshi markets stored: 5184.
