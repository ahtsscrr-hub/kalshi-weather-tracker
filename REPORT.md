# Kalshi weather paper-trading report
_Updated 2026-12-24 13:48 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1130 | 690 | 61% | $7,222.76 | $6,900.00 | -$322.76 | -4.5% ± 2% | 126 ($745.22) |
| `market_safe_no` | 899 | 828 | 92% | $8,522.24 | $8,280.00 | -$242.24 | -2.8% ± 1% | 131 ($1,238.54) |
| `market_safe_no_97` | 1047 | 1024 | 98% | $10,310.97 | $10,240.00 | -$70.97 | -0.7% ± 0% | 131 ($1,289.03) |
| `longshot_no` | 660 | 638 | 97% | $6,441.11 | $6,380.00 | -$61.11 | -0.9% ± 1% | 173 ($1,686.43) |
| `nws_edge` | 1153 | 316 | 27% | $3,829.66 | $3,160.00 | -$669.66 | -17.5% ± 5% | 123 ($385.42) |
| `blend_edge` | 1116 | 289 | 26% | $3,586.18 | $2,890.00 | -$696.18 | -19.4% ± 9% | 124 ($336.03) |
| `blend_obs_edge` | 1097 | 289 | 26% | $3,543.91 | $2,890.00 | -$653.91 | -18.5% ± 10% | 119 ($348.42) |
| `blend_safe_no` | 37 | 28 | 76% | $326.09 | $280.00 | -$46.09 | -14.1% ± 13% | 19 ($167.14) |
| `blend_maker` | 572 | 157 | 27% | $1,803.66 | $1,570.00 | -$233.66 | -13.0% ± 7% | 50 ($162.58) |
| `calib_edge` | 912 | 204 | 22% | $2,508.54 | $2,040.00 | -$468.54 | -18.7% ± 12% | 110 ($279.67) |
| `fade_nws_edge` | 909 | 615 | 68% | $6,385.69 | $6,150.00 | -$235.69 | -3.7% ± 2% | 106 ($765.01) |
| `fade_blend_edge` | 912 | 644 | 71% | $6,604.16 | $6,440.00 | -$164.16 | -2.5% ± 2% | 106 ($801.75) |
| `live_dead_no` | 15 | 14 | 93% | $131.59 | $140.00 | $8.41 | +6.4% ± 149% | 3 ($28.90) |
| `live_likely_yes` | 31 | 12 | 39% | $125.31 | $120.00 | -$5.31 | -4.2% ± 74% | 3 ($15.74) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 535 | 171 | 32% | $2,066.04 | $1,710.00 | -$356.04 | -17.2% ± 7% | 68 ($227.27) |
| `blend_edge / D0_morning` | 581 | 118 | 20% | $1,520.14 | $1,180.00 | -$340.14 | -22.4% ± 17% | 56 ($108.76) |
| `blend_maker / D-1_evening` | 203 | 79 | 39% | $852.69 | $790.00 | -$62.69 | -7.4% ± 8% | 19 ($73.99) |
| `blend_maker / D0_morning` | 369 | 78 | 21% | $950.97 | $780.00 | -$170.97 | -18.0% ± 9% | 31 ($88.59) |
| `blend_obs_edge / D-1_evening` | 535 | 171 | 32% | $2,066.04 | $1,710.00 | -$356.04 | -17.2% ± 7% | 68 ($227.27) |
| `blend_obs_edge / D0_morning` | 562 | 118 | 21% | $1,477.87 | $1,180.00 | -$297.87 | -20.2% ± 17% | 51 ($121.15) |
| `blend_safe_no / D-1_evening` | 22 | 16 | 73% | $199.57 | $160.00 | -$39.57 | -19.8% ± 10% | 10 ($89.12) |
| `blend_safe_no / D0_morning` | 15 | 12 | 80% | $126.52 | $120.00 | -$6.52 | -5.2% ± 27% | 9 ($78.02) |
| `calib_edge / D-1_evening` | 421 | 114 | 27% | $1,402.99 | $1,140.00 | -$262.99 | -18.7% ± 9% | 63 ($192.09) |
| `calib_edge / D0_morning` | 491 | 90 | 18% | $1,105.55 | $900.00 | -$205.55 | -18.6% ± 20% | 47 ($87.58) |
| `fade_blend_edge / D-1_evening` | 461 | 304 | 66% | $3,074.35 | $3,040.00 | -$34.35 | -1.1% ± 4% | 66 ($479.94) |
| `fade_blend_edge / D0_morning` | 451 | 340 | 75% | $3,529.81 | $3,400.00 | -$129.81 | -3.7% ± 3% | 40 ($321.81) |
| `fade_nws_edge / D-1_evening` | 457 | 291 | 64% | $2,959.42 | $2,910.00 | -$49.42 | -1.7% ± 4% | 66 ($461.94) |
| `fade_nws_edge / D0_morning` | 452 | 324 | 72% | $3,426.27 | $3,240.00 | -$186.27 | -5.4% ± 3% | 40 ($303.07) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 15 | 14 | 93% | $131.59 | $140.00 | $8.41 | +6.4% ± 149% | 3 ($28.90) |
| `live_likely_yes / D0_live` | 31 | 12 | 39% | $125.31 | $120.00 | -$5.31 | -4.2% ± 74% | 3 ($15.74) |
| `longshot_no / D-1_evening` | 363 | 350 | 96% | $3,541.79 | $3,500.00 | -$41.79 | -1.2% ± 1% | 117 ($1,142.21) |
| `longshot_no / D0_morning` | 297 | 288 | 97% | $2,899.32 | $2,880.00 | -$19.32 | -0.7% ± 1% | 56 ($544.22) |
| `market_favorite / D-1_evening` | 567 | 311 | 55% | $3,181.73 | $3,110.00 | -$71.73 | -2.3% ± 4% | 71 ($388.72) |
| `market_favorite / D0_morning` | 563 | 379 | 67% | $4,041.03 | $3,790.00 | -$251.03 | -6.2% ± 3% | 55 ($356.50) |
| `market_safe_no / D-1_evening` | 496 | 466 | 94% | $4,701.27 | $4,660.00 | -$41.27 | -0.9% ± 1% | 78 ($739.03) |
| `market_safe_no / D0_morning` | 403 | 362 | 90% | $3,820.97 | $3,620.00 | -$200.97 | -5.3% ± 2% | 53 ($499.51) |
| `market_safe_no_97 / D-1_evening` | 584 | 570 | 98% | $5,750.90 | $5,700.00 | -$50.90 | -0.9% ± 1% | 91 ($895.15) |
| `market_safe_no_97 / D0_morning` | 463 | 454 | 98% | $4,560.07 | $4,540.00 | -$20.07 | -0.4% ± 1% | 40 ($393.88) |
| `nws_edge / D-1_evening` | 560 | 183 | 33% | $2,160.69 | $1,830.00 | -$330.69 | -15.3% ± 7% | 69 ($249.60) |
| `nws_edge / D0_morning` | 593 | 133 | 22% | $1,668.97 | $1,330.00 | -$338.97 | -20.3% ± 5% | 54 ($135.82) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $38.14 | -$5.29 | -$21.01 | -$52.20 | -$38.91 | $36.03 | -$26.46 | -$30.24 | $18.79 | - | - | - | - | - | - | - | -$7.43 | -$8.93 | $18.31 | -$15.91 | -$66.84 | $43.16 | -$19.74 | -$85.44 | -$24.77 | -$1.25 | -$85.59 | -$6.95 | $17.52 | -$14.10 | $16.35 |
| `market_safe_no` | $2.77 | -$95.40 | $0.32 | $0.37 | -$10.50 | $1.35 | -$4.06 | -$20.69 | $10.27 | - | - | - | - | - | - | - | $1.74 | $9.41 | -$18.62 | $6.28 | -$10.02 | $1.55 | -$45.90 | -$16.05 | -$14.40 | $6.48 | -$44.73 | -$17.33 | $19.09 | $18.40 | -$22.57 |
| `market_safe_no_97` | $5.76 | -$4.15 | -$11.90 | -$4.15 | -$3.79 | $6.84 | -$11.45 | -$2.08 | $5.85 | - | - | - | - | - | - | - | -$4.96 | $5.04 | -$22.98 | $5.31 | -$11.99 | -$11.90 | -$21.90 | $4.77 | $6.03 | $7.56 | -$12.89 | -$2.44 | $5.85 | $4.86 | -$2.26 |
| `longshot_no` | $7.57 | -$22.59 | -$11.61 | $7.03 | -$20.99 | $7.23 | -$4.46 | $4.60 | $5.95 | - | - | - | - | - | - | - | $5.23 | $4.93 | -$20.00 | -$2.86 | $7.22 | $7.47 | -$32.61 | $4.86 | $5.47 | $4.64 | -$22.66 | $4.91 | $8.25 | $5.94 | -$14.63 |
| `nws_edge` | -$71.66 | $32.86 | -$27.79 | -$4.36 | -$17.77 | -$39.53 | $3.85 | -$29.56 | -$19.36 | - | - | - | - | - | - | - | -$46.12 | -$54.64 | -$3.83 | -$8.72 | $33.91 | -$79.72 | -$36.20 | $33.91 | -$36.76 | -$81.20 | $21.65 | -$63.38 | -$83.26 | -$10.55 | -$81.43 |
| `blend_edge` | -$47.41 | -$1.88 | -$52.53 | $6.36 | $13.67 | -$33.09 | -$51.78 | -$25.28 | -$33.40 | - | - | - | - | - | - | - | -$44.85 | -$67.15 | -$16.59 | -$5.31 | $42.00 | -$83.62 | -$35.51 | $11.66 | -$13.89 | -$47.51 | $33.10 | -$72.02 | -$68.32 | -$4.13 | -$98.70 |
| `blend_obs_edge` | -$50.71 | -$1.66 | -$52.32 | $6.36 | $21.09 | -$36.51 | -$51.56 | -$25.28 | -$33.29 | - | - | - | - | - | - | - | -$43.79 | -$67.57 | -$13.86 | -$0.64 | $43.44 | -$73.78 | -$36.39 | $11.66 | -$10.69 | -$39.40 | $41.70 | -$76.89 | -$68.48 | -$3.91 | -$91.43 |
| `blend_safe_no` | $1.03 | -$17.23 | $0.74 | - | -$8.41 | $0.27 | -$7.57 | -$9.44 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | $0.37 | $0.27 | - | -$0.56 | $2.52 | $0.27 | - | - | - | $4.77 | $1.12 | - | - |
| `blend_maker` | -$30.14 | -$13.02 | $3.84 | $29.37 | -$14.48 | -$14.97 | -$14.74 | -$11.34 | $8.33 | - | - | - | - | - | - | - | -$5.86 | -$20.35 | -$32.11 | -$24.30 | $32.27 | -$45.82 | -$30.12 | $0.35 | -$5.09 | -$16.51 | $15.29 | -$1.51 | -$36.29 | $6.26 | -$12.72 |
| `calib_edge` | -$50.00 | $14.20 | -$47.07 | $19.00 | $20.02 | -$38.95 | -$49.64 | -$13.62 | $0.57 | - | - | - | - | - | - | - | -$23.74 | -$58.94 | -$38.82 | -$6.31 | $45.47 | -$53.98 | -$27.56 | -$2.53 | $13.38 | -$41.96 | $50.17 | -$54.11 | -$66.64 | $18.36 | -$75.84 |
| `fade_nws_edge` | $25.39 | -$57.12 | -$2.81 | -$30.00 | -$11.43 | $4.45 | -$31.53 | -$9.05 | -$2.16 | - | - | - | - | - | - | - | -$12.65 | $36.23 | -$21.69 | -$15.27 | -$85.98 | $43.98 | -$1.83 | -$76.36 | -$4.06 | $23.20 | -$59.10 | $11.10 | $52.20 | -$25.86 | $14.66 |
| `fade_blend_edge` | $6.37 | -$28.01 | $21.07 | -$44.07 | -$35.70 | $1.79 | $5.84 | -$10.48 | $2.77 | - | - | - | - | - | - | - | -$7.46 | $41.56 | -$10.81 | -$13.58 | -$82.53 | $50.02 | $4.04 | -$51.00 | -$24.20 | -$5.58 | -$56.50 | $21.41 | $36.39 | -$34.52 | $49.02 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.27 | - | - | $1.10 | - | - | - | $0.55 | - |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | -$0.11 | - | $0.82 | $2.84 | -$0.11 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | - | $1.60 | - | $1.31 | -$7.76 | - | - | $1.88 | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1256 | $7,780.80 | $187.18 | $526.00 (1154 bets) | 63% | 61% | - | 9.2% |
| `market_safe_no` | 1030 | $9,716.60 | $44.18 | $323.35 (947 bets) | 95% | 92% | - | 3.8% |
| `market_safe_no_97` | 1178 | $11,580.00 | $20.00 | $190.70 | 98% | 98% | - | 1.8% |
| `longshot_no` | 833 | $8,108.40 | $19.14 | $128.50 | 98% | 97% | - | 1.8% |
| `nws_edge` | 1276 | $4,056.20 | $158.88 | $318.05 (1167 bets) | 33% | 27% | 69% | 11.8% |
| `blend_edge` | 1240 | $3,770.90 | $151.31 | $296.55 (1131 bets) | 32% | 26% | 60% | 11.9% |
| `blend_obs_edge` | 1216 | $3,742.10 | $150.23 | $293.55 (1107 bets) | 32% | 26% | 59% | 11.9% |
| `blend_safe_no` | 56 | $489.40 | $3.83 | $20.65 (43 bets) | 88% | 76% | 99% | 5.0% |
| `blend_maker` | 612 | $1,913.70 | $22.67 | -$219.45 | 32% | 27% | 66% | -10.3% |
| `calib_edge` | 1022 | $2,673.50 | $114.71 | $197.80 | 27% | 22% | 39% | 11.7% |
| `fade_nws_edge` | 1015 | $7,021.10 | $129.60 | $300.40 | 70% | 68% | 28% | 6.1% |
| `fade_blend_edge` | 1018 | $7,283.40 | $122.51 | $279.85 | 73% | 71% | 39% | 5.5% |
| `live_dead_no` | 18 | $159.70 | $0.79 | $14.50 | 89% | 93% | 100% | 9.6% |
| `live_likely_yes` | 34 | $139.00 | $2.05 | $7.90 (31 bets) | 41% | 39% | - | 7.2% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 1204 placed, 612 filled, 582 expired unfilled, 10 still resting (fill rate 51% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.2 | +1.6 | +2.3 | +1.8 |
| CHI | +1.2 | +0.8 | +0.0 | -0.5 |
| MIA | +1.6 | +1.1 | +1.2 | +1.0 |
| AUS | +1.8 | +1.6 | -2.9 | -3.3 |
| DEN | +1.2 | +1.6 | -1.7 | -3.1 |
| LAX | +0.7 | +0.8 | +2.7 | +2.6 |
| PHL | +1.8 | +1.1 | +0.9 | -0.1 |
| HOU | +1.3 | +0.7 | -0.0 | -0.3 |
| DAL | +2.4 | +1.9 | +0.1 | -0.3 |
| PHX | +1.2 | +0.8 | +4.1 | +3.6 |
| SAN | +0.2 | -0.1 | -0.1 | -0.8 |
| SEA | +1.4 | +1.1 | +0.2 | +0.3 |
| SFO | +0.9 | +0.5 | +0.5 | +0.2 |
| ATL | +1.7 | +1.6 | +0.3 | +0.1 |
| BOS | +1.5 | +1.3 | +1.2 | +1.1 |
| DCA | +1.5 | +1.2 | +0.9 | +0.3 |
| LAS | +0.5 | +0.5 | +2.2 | +1.4 |
| MSP | +1.7 | +0.8 | +0.3 | +0.2 |
| MSY | +1.3 | +1.3 | -0.9 | -0.9 |
| OKC | +1.0 | +0.7 | -2.0 | -2.4 |
| SAT | +1.4 | +1.0 | -0.7 | -1.4 |
| EWR | +1.8 | +1.4 | +0.6 | +0.5 |
| SDF | +1.5 | +1.3 | -0.1 | -1.0 |
| TTN | +1.6 | +1.0 | -0.6 | -0.3 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 590 | 1.16 | -0.05 | 54% |
| blend_edge (bias-corrected) | D-1_evening | 590 | 1.76 | -0.03 | 38% |
| nws_hourly | D-1_evening | 590 | 1.95 | +0.02 | 16% |
| om_nbm | D-1_evening | 590 | 2.03 | +0.04 | 31% |
| nws_grid | D-1_evening | 590 | 2.36 | -0.20 | 17% |
| nws_text | D-1_evening | 590 | 2.36 | -0.20 | 17% |
| om_icon | D-1_evening | 590 | 2.40 | +0.32 | 26% |
| nws_edge (bias-corrected) | D-1_evening | 590 | 2.45 | +0.19 | 29% |
| om_hrrr | D-1_evening | 590 | 2.79 | +1.03 | 22% |
| om_best | D-1_evening | 590 | 2.79 | +1.03 | 22% |
| om_gfs | D-1_evening | 590 | 2.79 | +1.03 | 22% |
| om_ecmwf | D-1_evening | 590 | 2.95 | +0.68 | 19% |
| om_gem | D-1_evening | 590 | 3.58 | +2.40 | 22% |
| market (price-implied) | D0_morning | 624 | 0.90 | +0.03 | 69% |
| blend_edge (bias-corrected) | D0_morning | 624 | 1.56 | +0.06 | 45% |
| om_nbm | D0_morning | 624 | 1.92 | -0.43 | 38% |
| om_icon | D0_morning | 624 | 2.10 | +0.23 | 29% |
| om_best | D0_morning | 624 | 2.18 | +0.75 | 28% |
| om_gfs | D0_morning | 624 | 2.18 | +0.75 | 28% |
| om_hrrr | D0_morning | 624 | 2.18 | +0.75 | 28% |
| nws_grid | D0_morning | 624 | 2.21 | -0.33 | 19% |
| nws_text | D0_morning | 624 | 2.21 | -0.33 | 19% |
| nws_edge (bias-corrected) | D0_morning | 624 | 2.23 | -0.04 | 31% |
| om_ecmwf | D0_morning | 624 | 2.81 | +0.38 | 22% |
| om_gem | D0_morning | 624 | 3.26 | +2.25 | 23% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 3402 | 0.1250 | 0.0949 | market |
| `blend_edge` | D0_morning | 3606 | 0.1174 | 0.0679 | market |
| `blend_maker` | D-1_evening | 3318 | 0.1228 | 0.0953 | market |
| `blend_maker` | D0_morning | 3318 | 0.1084 | 0.0688 | market |
| `blend_obs_edge` | D-1_evening | 3402 | 0.1250 | 0.0949 | market |
| `blend_obs_edge` | D0_morning | 3606 | 0.1092 | 0.0679 | market |
| `blend_safe_no` | D-1_evening | 3402 | 0.1250 | 0.0949 | market |
| `blend_safe_no` | D0_morning | 3606 | 0.1092 | 0.0679 | market |
| `calib_edge` | D-1_evening | 3036 | 0.1041 | 0.0956 | market |
| `calib_edge` | D0_morning | 3318 | 0.0796 | 0.0686 | market |
| `fade_blend_edge` | D-1_evening | 3036 | 0.1227 | 0.0956 | market |
| `fade_blend_edge` | D0_morning | 3318 | 0.1167 | 0.0686 | market |
| `fade_nws_edge` | D-1_evening | 3036 | 0.1381 | 0.0956 | market |
| `fade_nws_edge` | D0_morning | 3318 | 0.1338 | 0.0686 | market |
| `nws_edge` | D-1_evening | 3402 | 0.1386 | 0.0949 | market |
| `nws_edge` | D0_morning | 3606 | 0.1327 | 0.0679 | market |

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
| kalshi | 14 | 2026-12-24 | 30716 |
| forecasts | 14 | 2026-12-24 | 4298 |
| obs | 14 | 2026-12-24 | 438 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8560. Settled Kalshi markets stored: 5976.
