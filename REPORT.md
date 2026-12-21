# Kalshi weather paper-trading report
_Updated 2026-12-21 13:35 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `longshot_no`**, $5.23 on $1,964.77 put in across 201 settled bets (+0.3% ± 1%), not yet distinguishable from breaking even. Long-shot fade: buy NO on every bracket whose YES midpoint is under 10c (no model), at up to 99c.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 799 | 503 | 63% | $5,133.56 | $5,030.00 | -$103.56 | -2.0% ± 3% | 179 ($1,153.20) |
| `market_safe_no` | 620 | 580 | 94% | $5,879.70 | $5,800.00 | -$79.70 | -1.4% ± 1% | 147 ($1,394.38) |
| `market_safe_no_97` | 703 | 692 | 98% | $6,923.26 | $6,920.00 | -$3.26 | -0.0% ± 0% | 190 ($1,870.93) |
| `longshot_no` | 201 | 197 | 98% | $1,964.77 | $1,970.00 | $5.23 | +0.3% ± 1% | 249 ($2,430.61) |
| `nws_edge` | 815 | 211 | 26% | $2,651.74 | $2,110.00 | -$541.74 | -20.4% ± 6% | 179 ($639.95) |
| `blend_edge` | 799 | 193 | 24% | $2,542.92 | $1,930.00 | -$612.92 | -24.1% ± 13% | 167 ($545.84) |
| `blend_obs_edge` | 785 | 193 | 25% | $2,501.99 | $1,930.00 | -$571.99 | -22.9% ± 13% | 164 ($547.37) |
| `blend_safe_no` | 27 | 21 | 78% | $241.43 | $210.00 | -$31.43 | -13.0% ± 16% | 8 ($68.20) |
| `blend_maker` | 414 | 109 | 26% | $1,301.82 | $1,090.00 | -$211.82 | -16.3% ± 8% | 90 ($280.82) |
| `calib_edge` | 635 | 137 | 22% | $1,717.51 | $1,370.00 | -$347.51 | -20.2% ± 16% | 145 ($424.36) |
| `fade_nws_edge` | 611 | 422 | 69% | $4,318.96 | $4,220.00 | -$98.96 | -2.3% ± 3% | 165 ($1,157.26) |
| `fade_blend_edge` | 622 | 450 | 72% | $4,511.51 | $4,500.00 | -$11.51 | -0.3% ± 3% | 155 ($1,127.77) |
| `live_dead_no` | 12 | 11 | 92% | $103.07 | $110.00 | $6.93 | +6.7% ± 186% | 2 ($19.17) |
| `live_likely_yes` | 21 | 7 | 33% | $67.04 | $70.00 | $2.96 | +4.4% ± 110% | 2 ($8.42) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 379 | 112 | 30% | $1,441.02 | $1,120.00 | -$321.02 | -22.3% ± 8% | 90 ($350.05) |
| `blend_edge / D0_morning` | 420 | 81 | 19% | $1,101.90 | $810.00 | -$291.90 | -26.5% ± 23% | 77 ($195.79) |
| `blend_maker / D-1_evening` | 145 | 55 | 38% | $610.16 | $550.00 | -$60.16 | -9.9% ± 10% | 29 ($117.10) |
| `blend_maker / D0_morning` | 269 | 54 | 20% | $691.66 | $540.00 | -$151.66 | -21.9% ± 11% | 61 ($163.72) |
| `blend_obs_edge / D-1_evening` | 379 | 112 | 30% | $1,441.02 | $1,120.00 | -$321.02 | -22.3% ± 8% | 90 ($350.05) |
| `blend_obs_edge / D0_morning` | 406 | 81 | 20% | $1,060.97 | $810.00 | -$250.97 | -23.7% ± 24% | 74 ($197.32) |
| `blend_safe_no / D-1_evening` | 16 | 12 | 75% | $148.16 | $120.00 | -$28.16 | -19.0% ± 12% | 4 ($32.99) |
| `blend_safe_no / D0_morning` | 11 | 9 | 82% | $93.27 | $90.00 | -$3.27 | -3.5% ± 36% | 4 ($35.21) |
| `calib_edge / D-1_evening` | 292 | 75 | 26% | $953.59 | $750.00 | -$203.59 | -21.3% ± 10% | 74 ($254.33) |
| `calib_edge / D0_morning` | 343 | 62 | 18% | $763.92 | $620.00 | -$143.92 | -18.8% ± 28% | 71 ($170.03) |
| `fade_blend_edge / D-1_evening` | 309 | 211 | 68% | $2,067.37 | $2,110.00 | $42.63 | +2.1% ± 4% | 85 ($566.02) |
| `fade_blend_edge / D0_morning` | 313 | 239 | 76% | $2,444.14 | $2,390.00 | -$54.14 | -2.2% ± 3% | 70 ($561.75) |
| `fade_nws_edge / D-1_evening` | 301 | 198 | 66% | $1,956.50 | $1,980.00 | $23.50 | +1.2% ± 5% | 90 ($582.09) |
| `fade_nws_edge / D0_morning` | 310 | 224 | 72% | $2,362.46 | $2,240.00 | -$122.46 | -5.2% ± 4% | 75 ($575.17) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 12 | 11 | 92% | $103.07 | $110.00 | $6.93 | +6.7% ± 186% | 2 ($19.17) |
| `live_likely_yes / D0_live` | 21 | 7 | 33% | $67.04 | $70.00 | $2.96 | +4.4% ± 110% | 2 ($8.42) |
| `longshot_no / D-1_evening` | 99 | 98 | 99% | $967.93 | $980.00 | $12.07 | +1.2% ± 1% | 149 ($1,452.77) |
| `longshot_no / D0_morning` | 102 | 99 | 97% | $996.84 | $990.00 | -$6.84 | -0.7% ± 2% | 100 ($977.84) |
| `market_favorite / D-1_evening` | 397 | 232 | 58% | $2,239.43 | $2,320.00 | $80.57 | +3.6% ± 5% | 97 ($547.66) |
| `market_favorite / D0_morning` | 402 | 271 | 67% | $2,894.13 | $2,710.00 | -$184.13 | -6.4% ± 4% | 82 ($605.54) |
| `market_safe_no / D-1_evening` | 336 | 323 | 96% | $3,186.19 | $3,230.00 | $43.81 | +1.4% ± 1% | 90 ($853.57) |
| `market_safe_no / D0_morning` | 284 | 257 | 90% | $2,693.51 | $2,570.00 | -$123.51 | -4.6% ± 2% | 57 ($540.81) |
| `market_safe_no_97 / D-1_evening` | 393 | 386 | 98% | $3,869.79 | $3,860.00 | -$9.79 | -0.3% ± 1% | 107 ($1,053.62) |
| `market_safe_no_97 / D0_morning` | 310 | 306 | 99% | $3,053.47 | $3,060.00 | $6.53 | +0.2% ± 1% | 83 ($817.31) |
| `nws_edge / D-1_evening` | 391 | 120 | 31% | $1,479.22 | $1,200.00 | -$279.22 | -18.9% ± 10% | 96 ($393.48) |
| `nws_edge / D0_morning` | 424 | 91 | 21% | $1,172.52 | $910.00 | -$262.52 | -22.4% ± 7% | 83 ($246.47) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $30.64 | $14.61 | -$22.20 | -$46.99 | $10.26 | $52.80 | -$28.16 | -$36.76 | $18.85 | - | - | - | - | - | - | - | -$20.73 | -$16.58 | $41.09 | -$23.08 | -$24.32 | $32.77 | $14.64 | -$59.51 | -$32.79 | $5.77 | -$59.79 | -$20.06 | $15.36 | $15.07 | $35.55 |
| `market_safe_no` | $14.46 | -$53.53 | $13.21 | $0.29 | $12.09 | $4.40 | -$6.90 | -$8.64 | $4.53 | - | - | - | - | - | - | - | $0.25 | $6.28 | $4.25 | $1.56 | -$16.05 | -$5.93 | $6.54 | -$20.42 | -$19.77 | $2.15 | -$21.68 | -$24.83 | $12.81 | $14.08 | $1.15 |
| `market_safe_no_97` | $3.15 | -$6.40 | $4.23 | -$6.85 | $4.41 | $4.95 | -$13.79 | -$5.41 | $4.59 | - | - | - | - | - | - | - | -$5.86 | $3.78 | $4.23 | $3.33 | -$14.42 | -$15.23 | $5.85 | $3.78 | $4.32 | $5.49 | $4.86 | -$4.87 | $4.05 | $2.88 | $5.67 |
| `longshot_no` | $2.65 | -$8.08 | $2.47 | $0.90 | $1.55 | $1.64 | -$8.56 | $0.99 | $1.73 | - | - | - | - | - | - | - | $2.84 | $1.73 | $2.48 | -$7.44 | $2.38 | $1.36 | $2.37 | $1.26 | $1.82 | $1.82 | -$7.23 | $1.46 | $2.28 | $1.46 | $1.35 |
| `nws_edge` | -$51.29 | $19.74 | -$1.10 | -$11.33 | -$31.61 | -$49.45 | -$0.78 | -$2.45 | -$0.71 | - | - | - | - | - | - | - | -$31.64 | -$24.42 | -$25.56 | -$9.69 | $17.43 | -$69.90 | -$51.27 | $24.35 | -$29.35 | -$64.96 | $26.78 | -$31.89 | -$39.76 | -$25.07 | -$77.81 |
| `blend_edge` | -$50.16 | $3.89 | -$25.08 | $1.46 | -$18.51 | -$46.46 | -$27.30 | -$8.49 | -$26.33 | - | - | - | - | - | - | - | -$23.01 | -$33.85 | -$43.89 | -$0.91 | $29.12 | -$73.38 | -$49.55 | $2.02 | -$14.03 | -$30.52 | $13.54 | -$42.08 | -$49.00 | -$17.62 | -$82.78 |
| `blend_obs_edge` | -$53.46 | $4.11 | -$24.87 | $1.46 | -$12.68 | -$51.36 | -$27.08 | -$9.13 | -$26.22 | - | - | - | - | - | - | - | -$23.01 | -$38.61 | -$41.16 | $3.76 | $30.56 | -$63.54 | -$44.60 | $2.02 | -$14.03 | -$22.52 | $22.14 | -$42.08 | -$43.74 | -$17.51 | -$80.44 |
| `blend_safe_no` | $1.03 | -$17.50 | $0.74 | - | -$8.41 | $0.27 | $4.48 | -$9.44 | -$7.44 | - | - | - | - | - | - | - | - | $0.74 | - | $0.27 | - | -$0.83 | $2.52 | $0.27 | - | - | - | $1.87 | - | - | - |
| `blend_maker` | -$21.18 | -$24.49 | $21.99 | -$2.32 | -$24.55 | -$24.41 | -$7.15 | $0.51 | -$2.07 | - | - | - | - | - | - | - | $9.02 | $7.85 | -$32.96 | -$12.51 | $14.31 | -$51.03 | -$20.53 | $2.83 | -$8.77 | -$9.81 | $7.17 | $14.69 | -$24.47 | -$13.17 | -$10.77 |
| `calib_edge` | -$47.08 | $15.43 | -$18.55 | $9.65 | -$7.21 | -$44.66 | -$18.62 | $6.56 | $6.92 | - | - | - | - | - | - | - | $0.97 | -$35.40 | -$43.52 | -$2.02 | $34.48 | -$50.43 | -$38.48 | -$7.65 | $7.71 | -$22.29 | $36.78 | -$22.50 | -$33.69 | -$4.66 | -$69.25 |
| `fade_nws_edge` | $22.23 | -$33.35 | -$20.63 | -$12.08 | $11.82 | $26.95 | -$19.44 | -$24.06 | -$12.78 | - | - | - | - | - | - | - | -$17.17 | $13.57 | $14.52 | -$7.07 | -$57.24 | $43.65 | $21.82 | -$55.60 | -$2.90 | $19.17 | -$49.29 | -$7.39 | $16.13 | -$0.68 | $30.86 |
| `fade_blend_edge` | $21.26 | -$22.52 | $5.46 | -$25.37 | $4.26 | $27.12 | -$10.83 | -$19.02 | $3.60 | - | - | - | - | - | - | - | -$19.99 | $16.09 | $28.76 | -$12.79 | -$58.65 | $49.11 | $26.58 | -$32.07 | -$17.39 | -$9.23 | -$24.33 | -$0.00 | $23.68 | -$11.44 | $46.20 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $12.55 | - | - | - | $0.45 | - | - | - | $0.55 | - |
| `live_likely_yes` | - | -$3.38 | - | - | -$0.11 | - | -$0.76 | -$0.11 | -$0.11 | - | - | - | - | - | - | - | -$6.42 | - | -$1.49 | - | $0.82 | $11.72 | - | $1.60 | - | $1.31 | -$0.11 | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 978 | $6,142.10 | $144.66 | $394.20 (876 bets) | 64% | 63% | - | 8.8% |
| `market_safe_no` | 767 | $7,241.60 | $32.48 | $213.00 (684 bets) | 95% | 94% | - | 3.4% |
| `market_safe_no_97` | 893 | $8,779.10 | $15.09 | $128.80 | 98% | 98% | - | 1.6% |
| `longshot_no` | 450 | $4,385.40 | $9.98 | $64.95 | 98% | 98% | - | 1.7% |
| `nws_edge` | 994 | $3,166.80 | $124.89 | $246.20 (885 bets) | 33% | 26% | 69% | 11.7% |
| `blend_edge` | 966 | $2,969.20 | $119.56 | $231.20 (857 bets) | 32% | 24% | 61% | 11.8% |
| `blend_obs_edge` | 949 | $2,931.20 | $118.16 | $225.80 (840 bets) | 32% | 25% | 59% | 11.7% |
| `blend_safe_no` | 35 | $307.30 | $2.33 | $7.45 (22 bets) | 88% | 78% | 98% | 3.2% |
| `blend_maker` | 490 | $1,527.80 | $18.29 | -$180.15 | 32% | 26% | 66% | -10.6% |
| `calib_edge` | 780 | $2,053.70 | $88.17 | $147.35 | 27% | 22% | 40% | 11.5% |
| `fade_nws_edge` | 776 | $5,376.80 | $99.42 | $233.50 | 71% | 69% | 29% | 6.2% |
| `fade_blend_edge` | 777 | $5,544.40 | $94.88 | $219.20 | 73% | 72% | 38% | 5.7% |
| `live_dead_no` | 14 | $121.60 | $0.64 | $7.45 | 87% | 92% | 100% | 6.7% |
| `live_likely_yes` | 23 | $74.30 | $1.16 | $4.20 (20 bets) | 33% | 33% | - | 7.2% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 923 placed, 490 filled, 419 expired unfilled, 14 still resting (fill rate 54% of decided orders).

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
| `blend_edge` | D-1_evening | 2382 | 0.1264 | 0.0925 | market |
| `blend_edge` | D0_morning | 2586 | 0.1181 | 0.0681 | market |
| `blend_maker` | D-1_evening | 2298 | 0.1234 | 0.0929 | market |
| `blend_maker` | D0_morning | 2298 | 0.1081 | 0.0694 | market |
| `blend_obs_edge` | D-1_evening | 2382 | 0.1264 | 0.0925 | market |
| `blend_obs_edge` | D0_morning | 2586 | 0.1091 | 0.0681 | market |
| `blend_safe_no` | D-1_evening | 2382 | 0.1264 | 0.0925 | market |
| `blend_safe_no` | D0_morning | 2586 | 0.1091 | 0.0681 | market |
| `calib_edge` | D-1_evening | 2016 | 0.1029 | 0.0931 | market |
| `calib_edge` | D0_morning | 2298 | 0.0798 | 0.0691 | market |
| `fade_blend_edge` | D-1_evening | 2016 | 0.1233 | 0.0931 | market |
| `fade_blend_edge` | D0_morning | 2298 | 0.1171 | 0.0691 | market |
| `fade_nws_edge` | D-1_evening | 2016 | 0.1382 | 0.0931 | market |
| `fade_nws_edge` | D0_morning | 2298 | 0.1338 | 0.0691 | market |
| `nws_edge` | D-1_evening | 2382 | 0.1389 | 0.0925 | market |
| `nws_edge` | D0_morning | 2586 | 0.1324 | 0.0681 | market |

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
| kalshi | 11 | 2026-12-21 | 26892 |
| forecasts | 11 | 2026-12-21 | 4300 |
| obs | 11 | 2026-12-21 | 380 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8488. Settled Kalshi markets stored: 4470.
