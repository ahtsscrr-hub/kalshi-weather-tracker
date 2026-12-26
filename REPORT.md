# Kalshi weather paper-trading report
_Updated 2026-12-26 13:27 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1311 | 800 | 61% | $8,338.02 | $8,000.00 | -$338.02 | -4.1% ± 2% | 130 ($801.90) |
| `market_safe_no` | 1063 | 979 | 92% | $10,071.20 | $9,790.00 | -$281.20 | -2.8% ± 1% | 113 ($1,070.33) |
| `market_safe_no_97` | 1234 | 1208 | 98% | $12,153.43 | $12,080.00 | -$73.43 | -0.6% ± 0% | 139 ($1,368.85) |
| `longshot_no` | 908 | 881 | 97% | $8,860.77 | $8,810.00 | -$50.77 | -0.6% ± 1% | 187 ($1,826.81) |
| `nws_edge` | 1333 | 357 | 27% | $4,372.80 | $3,570.00 | -$802.80 | -18.4% ± 4% | 132 ($460.89) |
| `blend_edge` | 1296 | 324 | 25% | $4,069.42 | $3,240.00 | -$829.42 | -20.4% ± 8% | 127 ($431.41) |
| `blend_obs_edge` | 1271 | 323 | 25% | $4,021.50 | $3,230.00 | -$791.50 | -19.7% ± 8% | 126 ($438.11) |
| `blend_safe_no` | 49 | 38 | 78% | $434.72 | $380.00 | -$54.72 | -12.6% ± 10% | 10 ($86.85) |
| `blend_maker` | 641 | 169 | 26% | $2,010.36 | $1,690.00 | -$320.36 | -15.9% ± 6% | 55 ($172.38) |
| `calib_edge` | 1074 | 232 | 22% | $2,887.32 | $2,320.00 | -$567.32 | -19.6% ± 10% | 108 ($325.62) |
| `fade_nws_edge` | 1054 | 719 | 68% | $7,422.51 | $7,190.00 | -$232.51 | -3.1% ± 2% | 111 ($757.39) |
| `fade_blend_edge` | 1065 | 762 | 72% | $7,762.53 | $7,620.00 | -$142.53 | -1.8% ± 2% | 115 ($818.86) |
| `live_dead_no` | 18 | 17 | 94% | $159.35 | $170.00 | $10.65 | +6.7% ± 124% | 1 ($9.73) |
| `live_likely_yes` | 37 | 15 | 41% | $150.05 | $150.00 | -$0.05 | -0.0% ± 62% | 0 ($0.00) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 624 | 191 | 31% | $2,370.07 | $1,910.00 | -$460.07 | -19.4% ± 6% | 69 ($276.15) |
| `blend_edge / D0_morning` | 672 | 133 | 20% | $1,699.35 | $1,330.00 | -$369.35 | -21.7% ± 15% | 58 ($155.26) |
| `blend_maker / D-1_evening` | 229 | 85 | 37% | $958.09 | $850.00 | -$108.09 | -11.3% ± 8% | 16 ($65.21) |
| `blend_maker / D0_morning` | 412 | 84 | 20% | $1,052.27 | $840.00 | -$212.27 | -20.2% ± 8% | 39 ($107.17) |
| `blend_obs_edge / D-1_evening` | 624 | 191 | 31% | $2,370.07 | $1,910.00 | -$460.07 | -19.4% ± 6% | 69 ($276.15) |
| `blend_obs_edge / D0_morning` | 647 | 132 | 20% | $1,651.43 | $1,320.00 | -$331.43 | -20.1% ± 15% | 57 ($161.96) |
| `blend_safe_no / D-1_evening` | 29 | 22 | 76% | $265.11 | $220.00 | -$45.11 | -17.0% ± 9% | 5 ($42.85) |
| `blend_safe_no / D0_morning` | 20 | 16 | 80% | $169.61 | $160.00 | -$9.61 | -5.7% ± 21% | 5 ($44.00) |
| `calib_edge / D-1_evening` | 503 | 129 | 26% | $1,642.00 | $1,290.00 | -$352.00 | -21.4% ± 8% | 56 ($196.77) |
| `calib_edge / D0_morning` | 571 | 103 | 18% | $1,245.32 | $1,030.00 | -$215.32 | -17.3% ± 17% | 52 ($128.85) |
| `fade_blend_edge / D-1_evening` | 547 | 370 | 68% | $3,691.33 | $3,700.00 | $8.67 | +0.2% ± 3% | 67 ($448.62) |
| `fade_blend_edge / D0_morning` | 518 | 392 | 76% | $4,071.20 | $3,920.00 | -$151.20 | -3.7% ± 3% | 48 ($370.24) |
| `fade_nws_edge / D-1_evening` | 540 | 349 | 65% | $3,531.01 | $3,490.00 | -$41.01 | -1.2% ± 4% | 63 ($404.87) |
| `fade_nws_edge / D0_morning` | 514 | 370 | 72% | $3,891.50 | $3,700.00 | -$191.50 | -4.9% ± 3% | 48 ($352.52) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 18 | 17 | 94% | $159.35 | $170.00 | $10.65 | +6.7% ± 124% | 1 ($9.73) |
| `live_likely_yes / D0_live` | 37 | 15 | 41% | $150.05 | $150.00 | -$0.05 | -0.0% ± 62% | 0 ($0.00) |
| `longshot_no / D-1_evening` | 527 | 512 | 97% | $5,142.90 | $5,120.00 | -$22.90 | -0.4% ± 1% | 126 ($1,231.75) |
| `longshot_no / D0_morning` | 381 | 369 | 97% | $3,717.87 | $3,690.00 | -$27.87 | -0.7% ± 1% | 61 ($595.06) |
| `market_favorite / D-1_evening` | 660 | 362 | 55% | $3,690.09 | $3,620.00 | -$70.09 | -1.9% ± 4% | 74 ($409.61) |
| `market_favorite / D0_morning` | 651 | 438 | 67% | $4,647.93 | $4,380.00 | -$267.93 | -5.8% ± 3% | 56 ($392.29) |
| `market_safe_no / D-1_evening` | 593 | 559 | 94% | $5,619.44 | $5,590.00 | -$29.44 | -0.5% ± 1% | 72 ($684.94) |
| `market_safe_no / D0_morning` | 470 | 420 | 89% | $4,451.76 | $4,200.00 | -$251.76 | -5.7% ± 2% | 41 ($385.39) |
| `market_safe_no_97 / D-1_evening` | 708 | 693 | 98% | $6,972.18 | $6,930.00 | -$42.18 | -0.6% ± 1% | 96 ($944.97) |
| `market_safe_no_97 / D0_morning` | 526 | 515 | 98% | $5,181.25 | $5,150.00 | -$31.25 | -0.6% ± 1% | 43 ($423.88) |
| `nws_edge / D-1_evening` | 651 | 208 | 32% | $2,486.49 | $2,080.00 | -$406.49 | -16.3% ± 7% | 73 ($280.18) |
| `nws_edge / D0_morning` | 682 | 149 | 22% | $1,886.31 | $1,490.00 | -$396.31 | -21.0% ± 5% | 59 ($180.71) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $37.68 | $5.15 | -$25.27 | -$43.84 | -$28.33 | $56.16 | -$5.52 | -$41.56 | $13.64 | - | - | - | - | - | - | - | $10.64 | -$1.25 | $2.37 | -$30.28 | -$49.31 | $52.27 | -$31.02 | -$74.98 | -$38.78 | -$11.64 | -$105.20 | -$20.48 | -$7.93 | -$7.18 | $6.64 |
| `market_safe_no` | $6.09 | -$91.70 | $3.28 | $1.57 | -$6.81 | $4.50 | $1.47 | -$35.61 | $13.05 | - | - | - | - | - | - | - | $3.77 | $12.55 | -$12.41 | -$5.37 | -$6.86 | $3.21 | -$51.27 | -$10.51 | -$12.09 | $8.80 | -$61.20 | -$49.20 | $2.43 | $20.91 | -$19.80 |
| `market_safe_no_97` | $7.47 | -$3.79 | -$10.46 | -$3.07 | -$2.44 | $8.28 | -$10.01 | -$0.10 | $7.02 | - | - | - | - | - | - | - | -$4.33 | $6.12 | -$32.17 | $6.39 | -$11.18 | -$11.27 | -$41.00 | $6.30 | $6.66 | $8.01 | -$11.18 | $0.17 | $6.84 | $5.40 | -$1.09 |
| `longshot_no` | $10.21 | -$19.27 | -$9.15 | $8.67 | -$18.26 | $10.90 | -$1.82 | $6.58 | $8.23 | - | - | - | - | - | - | - | $6.69 | $7.95 | -$26.97 | -$0.39 | $9.33 | $8.56 | -$48.84 | $8.15 | $7.58 | $5.09 | -$20.48 | -$0.79 | $0.16 | $8.06 | -$10.96 |
| `nws_edge` | -$71.27 | $28.15 | -$34.12 | -$10.20 | -$30.40 | -$54.74 | -$7.20 | -$11.20 | -$31.21 | - | - | - | - | - | - | - | -$78.40 | -$59.08 | $11.55 | -$11.99 | -$3.45 | -$81.12 | -$28.73 | $24.68 | -$40.07 | -$72.90 | $11.71 | -$83.32 | -$66.86 | -$15.73 | -$86.90 |
| `blend_edge` | -$57.29 | -$23.13 | -$52.70 | -$7.18 | $5.77 | -$54.67 | -$58.48 | -$2.19 | -$45.25 | - | - | - | - | - | - | - | -$71.76 | -$75.70 | -$7.21 | -$8.80 | $20.65 | -$94.71 | -$33.59 | $5.81 | -$9.24 | -$38.99 | $21.58 | -$96.86 | -$51.41 | -$9.18 | -$84.89 |
| `blend_obs_edge` | -$60.59 | -$22.91 | -$52.38 | -$8.77 | $11.92 | -$54.04 | -$61.40 | -$2.19 | -$45.14 | - | - | - | - | - | - | - | -$70.81 | -$76.12 | -$4.48 | -$4.02 | $22.20 | -$81.42 | -$34.47 | $4.15 | -$6.04 | -$30.88 | $30.29 | -$101.73 | -$56.20 | -$8.85 | -$77.62 |
| `blend_safe_no` | $1.03 | -$17.23 | $0.74 | - | -$7.95 | $0.27 | -$6.83 | -$4.39 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | -$6.73 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.46 | -$4.77 | $1.12 | - | - |
| `blend_maker` | -$35.40 | -$22.33 | $8.58 | $21.97 | -$29.96 | -$16.10 | -$32.52 | -$4.58 | $11.33 | - | - | - | - | - | - | - | -$10.01 | -$25.40 | -$28.71 | -$27.96 | $21.53 | -$55.81 | -$31.04 | -$7.26 | -$9.65 | -$17.12 | $4.98 | -$4.75 | -$20.75 | $3.32 | -$12.72 |
| `calib_edge` | -$54.82 | -$1.07 | -$46.07 | $5.25 | $12.23 | -$50.91 | -$58.47 | $9.47 | -$11.28 | - | - | - | - | - | - | - | -$46.02 | -$67.49 | -$29.44 | -$9.69 | $25.83 | -$55.38 | -$25.64 | -$10.04 | $19.10 | -$27.86 | $43.62 | -$72.04 | -$49.41 | $7.54 | -$74.73 |
| `fade_nws_edge` | $20.34 | -$58.05 | $2.21 | -$25.20 | -$3.45 | $13.96 | -$25.77 | -$33.37 | $0.90 | - | - | - | - | - | - | - | $13.82 | $35.26 | -$40.72 | -$15.72 | -$61.60 | $44.10 | -$15.38 | -$72.63 | -$7.86 | $12.25 | -$55.31 | $26.15 | $26.75 | -$28.49 | $15.30 |
| `fade_blend_edge` | $13.10 | -$12.03 | $17.25 | -$32.88 | -$32.18 | $17.19 | $8.49 | -$39.72 | $5.83 | - | - | - | - | - | - | - | $14.69 | $44.70 | -$24.13 | -$13.85 | -$66.24 | $59.13 | -$3.09 | -$50.53 | -$35.13 | -$16.53 | -$47.51 | $40.39 | $14.89 | -$33.52 | $29.15 |
| `live_dead_no` | $0.65 | - | - | - | - | - | $0.37 | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.73 | $1.41 | - | $1.10 | - | - | - | $0.55 | - |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | -$0.11 | - | $4.16 | $2.84 | $1.11 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | -$0.11 | $1.49 | $1.03 | $1.31 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1441 | $8,925.10 | $214.82 | $611.25 (1339 bets) | 63% | 61% | - | 9.3% |
| `market_safe_no` | 1176 | $11,091.00 | $50.53 | $378.80 (1093 bets) | 95% | 92% | - | 3.9% |
| `market_safe_no_97` | 1373 | $13,499.20 | $23.08 | $224.05 | 98% | 98% | - | 1.8% |
| `longshot_no` | 1095 | $10,662.80 | $24.78 | $173.60 | 98% | 97% | - | 1.9% |
| `nws_edge` | 1465 | $4,651.80 | $181.89 | $370.20 (1356 bets) | 33% | 27% | 69% | 11.9% |
| `blend_edge` | 1423 | $4,327.70 | $173.13 | $343.00 (1314 bets) | 32% | 25% | 60% | 11.9% |
| `blend_obs_edge` | 1397 | $4,287.80 | $171.81 | $340.75 (1288 bets) | 32% | 25% | 58% | 12.0% |
| `blend_safe_no` | 59 | $517.60 | $3.97 | $21.30 (46 bets) | 88% | 78% | 99% | 4.9% |
| `blend_maker` | 677 | $2,109.40 | $24.99 | -$241.20 | 32% | 26% | 66% | -10.2% |
| `calib_edge` | 1182 | $3,081.00 | $131.94 | $230.95 | 27% | 22% | 39% | 11.8% |
| `fade_nws_edge` | 1165 | $8,029.80 | $150.10 | $349.50 | 70% | 68% | 28% | 6.2% |
| `fade_blend_edge` | 1180 | $8,439.50 | $141.89 | $324.75 | 73% | 72% | 39% | 5.5% |
| `live_dead_no` | 19 | $168.20 | $0.88 | $14.90 | 89% | 94% | 100% | 9.4% |
| `live_likely_yes` | 37 | $147.90 | $2.15 | $8.20 (34 bets) | 41% | 41% | - | 7.0% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 1389 placed, 677 filled, 693 expired unfilled, 19 still resting (fill rate 49% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.3 | +1.5 | +2.1 | +1.6 |
| CHI | +1.1 | +0.8 | +0.0 | -0.5 |
| MIA | +1.5 | +0.9 | +0.9 | +0.3 |
| AUS | +1.7 | +1.6 | -3.0 | -3.5 |
| DEN | +1.3 | +1.7 | -1.6 | -2.8 |
| LAX | +0.7 | +0.9 | +2.7 | +2.8 |
| PHL | +1.9 | +1.1 | +0.9 | -0.1 |
| HOU | +1.2 | +0.7 | +0.0 | -0.3 |
| DAL | +2.3 | +1.9 | +0.1 | -0.4 |
| PHX | +1.3 | +0.8 | +4.1 | +3.8 |
| SAN | +0.2 | -0.0 | -0.2 | -0.9 |
| SEA | +1.5 | +1.3 | +0.2 | +0.3 |
| SFO | +0.8 | +0.3 | +0.5 | +0.3 |
| ATL | +1.8 | +1.8 | +0.3 | +0.0 |
| BOS | +1.5 | +1.3 | +1.1 | +1.0 |
| DCA | +1.5 | +1.2 | +0.8 | +0.1 |
| LAS | +0.4 | +0.3 | +2.1 | +1.4 |
| MSP | +1.6 | +1.0 | +0.3 | +0.2 |
| MSY | +1.4 | +1.5 | -0.8 | -1.0 |
| OKC | +1.0 | +0.9 | -2.1 | -2.6 |
| SAT | +1.4 | +1.2 | -0.8 | -1.5 |
| EWR | +1.9 | +1.4 | +0.5 | +0.2 |
| SDF | +1.5 | +1.3 | -0.1 | -0.9 |
| TTN | +1.7 | +1.0 | -0.7 | -0.5 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 684 | 1.15 | -0.08 | 55% |
| blend_edge (bias-corrected) | D-1_evening | 684 | 1.74 | -0.12 | 38% |
| nws_hourly | D-1_evening | 684 | 1.93 | -0.06 | 16% |
| om_nbm | D-1_evening | 684 | 2.04 | -0.07 | 31% |
| om_icon | D-1_evening | 684 | 2.40 | +0.24 | 26% |
| nws_grid | D-1_evening | 684 | 2.44 | -0.17 | 17% |
| nws_text | D-1_evening | 684 | 2.44 | -0.17 | 17% |
| nws_edge (bias-corrected) | D-1_evening | 684 | 2.51 | +0.19 | 30% |
| om_hrrr | D-1_evening | 684 | 2.74 | +0.94 | 23% |
| om_best | D-1_evening | 684 | 2.74 | +0.94 | 23% |
| om_gfs | D-1_evening | 684 | 2.74 | +0.94 | 23% |
| om_ecmwf | D-1_evening | 684 | 2.96 | +0.58 | 19% |
| om_gem | D-1_evening | 684 | 3.65 | +2.38 | 21% |
| market (price-implied) | D0_morning | 718 | 0.90 | +0.03 | 69% |
| blend_edge (bias-corrected) | D0_morning | 718 | 1.53 | +0.03 | 45% |
| om_nbm | D0_morning | 718 | 1.91 | -0.48 | 38% |
| om_icon | D0_morning | 718 | 2.12 | +0.20 | 29% |
| om_best | D0_morning | 718 | 2.17 | +0.69 | 29% |
| om_gfs | D0_morning | 718 | 2.17 | +0.69 | 29% |
| om_hrrr | D0_morning | 718 | 2.17 | +0.69 | 29% |
| nws_text | D0_morning | 718 | 2.31 | -0.26 | 19% |
| nws_grid | D0_morning | 718 | 2.32 | -0.27 | 19% |
| nws_edge (bias-corrected) | D0_morning | 718 | 2.33 | +0.03 | 31% |
| om_ecmwf | D0_morning | 718 | 2.81 | +0.31 | 22% |
| om_gem | D0_morning | 718 | 3.31 | +2.25 | 22% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 3960 | 0.1246 | 0.0945 | market |
| `blend_edge` | D0_morning | 4164 | 0.1172 | 0.0685 | market |
| `blend_maker` | D-1_evening | 3876 | 0.1227 | 0.0948 | market |
| `blend_maker` | D0_morning | 3876 | 0.1087 | 0.0693 | market |
| `blend_obs_edge` | D-1_evening | 3960 | 0.1246 | 0.0945 | market |
| `blend_obs_edge` | D0_morning | 4164 | 0.1093 | 0.0685 | market |
| `blend_safe_no` | D-1_evening | 3960 | 0.1246 | 0.0945 | market |
| `blend_safe_no` | D0_morning | 4164 | 0.1093 | 0.0685 | market |
| `calib_edge` | D-1_evening | 3594 | 0.1038 | 0.0950 | market |
| `calib_edge` | D0_morning | 3876 | 0.0801 | 0.0691 | market |
| `fade_blend_edge` | D-1_evening | 3594 | 0.1226 | 0.0950 | market |
| `fade_blend_edge` | D0_morning | 3876 | 0.1165 | 0.0691 | market |
| `fade_nws_edge` | D-1_evening | 3594 | 0.1410 | 0.0950 | market |
| `fade_nws_edge` | D0_morning | 3876 | 0.1366 | 0.0691 | market |
| `nws_edge` | D-1_evening | 3960 | 0.1411 | 0.0945 | market |
| `nws_edge` | D0_morning | 4164 | 0.1355 | 0.0685 | market |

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
| kalshi | 16 | 2026-12-26 | 34485 |
| forecasts | 16 | 2026-12-26 | 4795 |
| obs | 16 | 2026-12-26 | 316 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8608. Settled Kalshi markets stored: 6756.
