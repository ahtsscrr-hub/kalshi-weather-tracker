# Kalshi weather paper-trading report
_Updated 2026-12-20 13:25 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `longshot_no`**, $4.96 on $635.04 put in across 65 settled bets (+0.8% ± 2%), not yet distinguishable from breaking even. Long-shot fade: buy NO on every bracket whose YES midpoint is under 10c (no model), at up to 99c.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 705 | 443 | 63% | $4,524.61 | $4,430.00 | -$94.61 | -2.1% ± 3% | 178 ($1,150.10) |
| `market_safe_no` | 548 | 512 | 93% | $5,195.23 | $5,120.00 | -$75.23 | -1.4% ± 1% | 139 ($1,320.36) |
| `market_safe_no_97` | 592 | 582 | 98% | $5,830.27 | $5,820.00 | -$10.27 | -0.2% ± 1% | 195 ($1,920.03) |
| `longshot_no` | 65 | 64 | 98% | $635.04 | $640.00 | $4.96 | +0.8% ± 2% | 247 ($2,413.52) |
| `nws_edge` | 720 | 183 | 25% | $2,301.41 | $1,830.00 | -$471.41 | -20.5% ± 6% | 178 ($657.37) |
| `blend_edge` | 709 | 168 | 24% | $2,216.88 | $1,680.00 | -$536.88 | -24.2% ± 14% | 169 ($588.22) |
| `blend_obs_edge` | 696 | 169 | 24% | $2,189.39 | $1,690.00 | -$499.39 | -22.8% ± 14% | 166 ($575.47) |
| `blend_safe_no` | 25 | 20 | 80% | $222.73 | $200.00 | -$22.73 | -10.2% ± 17% | 9 ($80.53) |
| `blend_maker` | 364 | 98 | 27% | $1,138.69 | $980.00 | -$158.69 | -13.9% ± 9% | 104 ($334.99) |
| `calib_edge` | 555 | 119 | 21% | $1,470.01 | $1,190.00 | -$280.01 | -19.0% ± 17% | 147 ($447.23) |
| `fade_nws_edge` | 522 | 361 | 69% | $3,696.06 | $3,610.00 | -$86.06 | -2.3% ± 3% | 166 ($1,154.08) |
| `fade_blend_edge` | 536 | 389 | 73% | $3,902.14 | $3,890.00 | -$12.14 | -0.3% ± 3% | 160 ($1,143.48) |
| `live_dead_no` | 12 | 11 | 92% | $103.07 | $110.00 | $6.93 | +6.7% ± 186% | 0 ($0.00) |
| `live_likely_yes` | 19 | 7 | 37% | $66.39 | $70.00 | $3.61 | +5.4% ± 121% | 2 ($0.65) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 333 | 97 | 29% | $1,252.78 | $970.00 | -$282.78 | -22.6% ± 6% | 93 ($373.94) |
| `blend_edge / D0_morning` | 376 | 71 | 19% | $964.10 | $710.00 | -$254.10 | -26.4% ± 25% | 76 ($214.28) |
| `blend_maker / D-1_evening` | 130 | 51 | 39% | $543.55 | $510.00 | -$33.55 | -6.2% ± 11% | 35 ($143.97) |
| `blend_maker / D0_morning` | 234 | 47 | 20% | $595.14 | $470.00 | -$125.14 | -21.0% ± 13% | 69 ($191.02) |
| `blend_obs_edge / D-1_evening` | 333 | 97 | 29% | $1,252.78 | $970.00 | -$282.78 | -22.6% ± 6% | 93 ($373.94) |
| `blend_obs_edge / D0_morning` | 363 | 72 | 20% | $936.61 | $720.00 | -$216.61 | -23.1% ± 26% | 73 ($201.53) |
| `blend_safe_no / D-1_evening` | 14 | 11 | 79% | $129.46 | $110.00 | -$19.46 | -15.0% ± 12% | 5 ($45.32) |
| `blend_safe_no / D0_morning` | 11 | 9 | 82% | $93.27 | $90.00 | -$3.27 | -3.5% ± 36% | 4 ($35.21) |
| `calib_edge / D-1_evening` | 251 | 62 | 25% | $802.29 | $620.00 | -$182.29 | -22.7% ± 6% | 79 ($291.81) |
| `calib_edge / D0_morning` | 304 | 57 | 19% | $667.72 | $570.00 | -$97.72 | -14.6% ± 32% | 68 ($155.42) |
| `fade_blend_edge / D-1_evening` | 263 | 180 | 68% | $1,761.11 | $1,800.00 | $38.89 | +2.2% ± 5% | 90 ($592.08) |
| `fade_blend_edge / D0_morning` | 273 | 209 | 77% | $2,141.03 | $2,090.00 | -$51.03 | -2.4% ± 4% | 70 ($551.40) |
| `fade_nws_edge / D-1_evening` | 254 | 169 | 67% | $1,655.52 | $1,690.00 | $34.48 | +2.1% ± 5% | 92 ($584.07) |
| `fade_nws_edge / D0_morning` | 268 | 192 | 72% | $2,040.54 | $1,920.00 | -$120.54 | -5.9% ± 4% | 74 ($570.01) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 12 | 11 | 92% | $103.07 | $110.00 | $6.93 | +6.7% ± 186% | 0 ($0.00) |
| `live_likely_yes / D0_live` | 19 | 7 | 37% | $66.39 | $70.00 | $3.61 | +5.4% ± 121% | 2 ($0.65) |
| `longshot_no / D-1_evening` | 13 | 13 | 100% | $126.99 | $130.00 | $3.01 | +2.4% ± 0% | 158 ($1,543.09) |
| `longshot_no / D0_morning` | 52 | 51 | 98% | $508.05 | $510.00 | $1.95 | +0.4% ± 2% | 89 ($870.43) |
| `market_favorite / D-1_evening` | 349 | 204 | 58% | $1,966.15 | $2,040.00 | $73.85 | +3.8% ± 5% | 97 ($552.87) |
| `market_favorite / D0_morning` | 356 | 239 | 67% | $2,558.46 | $2,390.00 | -$168.46 | -6.6% ± 4% | 81 ($597.23) |
| `market_safe_no / D-1_evening` | 296 | 283 | 96% | $2,806.14 | $2,830.00 | $23.86 | +0.9% ± 1% | 82 ($778.49) |
| `market_safe_no / D0_morning` | 252 | 229 | 91% | $2,389.09 | $2,290.00 | -$99.09 | -4.1% ± 2% | 57 ($541.87) |
| `market_safe_no_97 / D-1_evening` | 325 | 319 | 98% | $3,200.14 | $3,190.00 | -$10.14 | -0.3% ± 1% | 119 ($1,172.09) |
| `market_safe_no_97 / D0_morning` | 267 | 263 | 99% | $2,630.13 | $2,630.00 | -$0.13 | -0.0% ± 1% | 76 ($747.94) |
| `nws_edge / D-1_evening` | 343 | 102 | 30% | $1,275.97 | $1,020.00 | -$255.97 | -20.1% ± 11% | 96 ($406.86) |
| `nws_edge / D0_morning` | 377 | 81 | 21% | $1,025.44 | $810.00 | -$215.44 | -21.0% ± 7% | 82 ($250.51) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $27.62 | $19.13 | $0.50 | -$59.96 | $6.61 | $42.82 | -$22.11 | -$40.72 | $25.55 | - | - | - | - | - | - | - | -$20.46 | -$13.22 | $33.87 | -$6.35 | -$30.53 | $27.22 | $3.15 | -$31.54 | -$23.16 | -$8.17 | -$64.22 | -$13.25 | $7.66 | $8.49 | $36.46 |
| `market_safe_no` | $12.53 | -$56.04 | $10.90 | $0.02 | $10.33 | $1.99 | -$7.44 | -$10.10 | $2.22 | - | - | - | - | - | - | - | -$1.60 | $5.63 | $3.69 | $9.72 | -$17.62 | -$8.15 | $4.14 | -$11.34 | -$21.24 | $1.05 | -$13.91 | -$17.05 | $12.08 | $14.08 | $0.88 |
| `market_safe_no_97` | $2.61 | -$6.94 | $3.51 | -$7.57 | $3.60 | $4.77 | -$5.05 | -$6.22 | $3.87 | - | - | - | - | - | - | - | -$6.40 | $3.33 | $3.33 | $2.70 | -$15.05 | -$16.13 | $4.86 | $3.06 | $3.33 | $4.68 | $4.50 | -$5.68 | $3.42 | $2.34 | $4.86 |
| `longshot_no` | $0.45 | -$9.36 | $1.01 | $0.18 | $0.18 | $0.54 | $0.18 | $0.18 | $0.55 | - | - | - | - | - | - | - | $1.18 | $0.63 | $1.02 | $0.36 | $0.72 | $0.46 | $0.45 | $0.54 | $0.83 | $0.55 | $0.83 | $0.37 | $1.65 | $0.92 | $0.54 |
| `nws_edge` | -$43.89 | $20.34 | -$15.23 | $4.33 | -$34.80 | -$36.52 | -$3.36 | $1.26 | -$6.14 | - | - | - | - | - | - | - | -$22.56 | -$14.64 | -$24.00 | -$23.94 | $23.65 | -$57.99 | -$41.28 | $1.95 | -$36.68 | -$44.34 | $35.95 | -$27.55 | -$30.67 | -$19.71 | -$75.59 |
| `blend_edge` | -$42.76 | $4.49 | -$28.98 | $12.13 | -$21.70 | -$33.53 | -$25.67 | $0.65 | -$31.76 | - | - | - | - | - | - | - | -$13.93 | -$21.86 | -$42.33 | -$15.16 | $35.23 | -$61.47 | -$39.56 | -$14.94 | -$21.36 | -$14.37 | $22.71 | -$36.53 | -$40.02 | -$24.85 | -$81.31 |
| `blend_obs_edge` | -$48.25 | $4.71 | -$28.77 | $12.13 | -$15.87 | -$38.43 | -$25.45 | $0.01 | -$31.65 | - | - | - | - | - | - | - | -$13.93 | -$21.86 | -$39.60 | -$10.49 | $36.67 | -$54.90 | -$35.57 | -$14.94 | -$21.36 | -$6.48 | $29.64 | -$36.53 | -$34.76 | -$24.74 | -$78.97 |
| `blend_safe_no` | $1.03 | -$8.53 | $0.74 | - | -$8.41 | $0.27 | $4.21 | -$9.44 | -$7.44 | - | - | - | - | - | - | - | - | $0.74 | - | $0.27 | - | -$0.83 | $2.52 | $0.27 | - | - | - | $1.87 | - | - | - |
| `blend_maker` | -$16.12 | -$24.26 | $15.84 | $5.98 | -$24.44 | -$24.41 | $2.95 | $11.74 | -$7.60 | - | - | - | - | - | - | - | $11.26 | $9.39 | -$28.79 | -$17.86 | $22.41 | -$47.77 | -$13.44 | -$10.09 | -$10.56 | $4.85 | $16.37 | $14.69 | -$24.26 | -$18.45 | -$6.12 |
| `calib_edge` | -$41.87 | $16.03 | -$24.04 | $20.32 | -$9.68 | -$31.73 | -$16.99 | $14.00 | $1.49 | - | - | - | - | - | - | - | $10.05 | -$25.19 | -$43.97 | -$16.27 | $43.73 | -$43.80 | -$29.45 | -$6.36 | $0.38 | -$16.56 | $37.71 | -$16.95 | -$24.82 | -$11.89 | -$64.15 |
| `fade_nws_edge` | $19.21 | -$28.83 | -$3.90 | -$25.05 | $17.67 | $17.90 | -$13.39 | -$24.88 | -$4.76 | - | - | - | - | - | - | - | -$22.44 | $5.13 | $15.22 | $9.66 | -$58.33 | $33.23 | $14.88 | -$27.63 | $6.73 | $5.23 | -$53.72 | -$9.27 | $12.17 | -$1.51 | $30.62 |
| `fade_blend_edge` | $18.24 | -$18.00 | $11.29 | -$33.49 | $10.11 | $18.07 | -$10.74 | -$25.18 | $11.62 | - | - | - | - | - | - | - | -$25.26 | $9.25 | $29.46 | $3.94 | -$59.74 | $38.69 | $19.64 | -$9.87 | -$7.76 | -$22.99 | -$28.76 | -$3.70 | $16.72 | $0.36 | $45.96 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $12.55 | - | - | - | $0.45 | - | - | - | $0.55 | - |
| `live_likely_yes` | - | -$3.27 | - | - | -$0.11 | - | -$0.22 | -$0.11 | -$0.11 | - | - | - | - | - | - | - | -$6.42 | - | -$1.49 | - | $0.82 | $11.72 | - | $1.60 | - | $1.31 | -$0.11 | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 883 | $5,543.90 | $130.81 | $353.10 (781 bets) | 64% | 63% | - | 8.7% |
| `market_safe_no` | 687 | $6,486.50 | $29.09 | $188.05 (604 bets) | 95% | 93% | - | 3.3% |
| `market_safe_no_97` | 787 | $7,737.00 | $13.30 | $109.20 | 98% | 98% | - | 1.6% |
| `longshot_no` | 312 | $3,041.70 | $6.86 | $42.80 | 98% | 98% | - | 1.6% |
| `nws_edge` | 898 | $2,846.50 | $112.28 | $218.60 (789 bets) | 33% | 25% | 69% | 11.6% |
| `blend_edge` | 878 | $2,696.70 | $108.40 | $207.95 (769 bets) | 32% | 24% | 61% | 11.7% |
| `blend_obs_edge` | 862 | $2,657.80 | $107.06 | $202.85 (753 bets) | 32% | 24% | 59% | 11.7% |
| `blend_safe_no` | 34 | $301.10 | $2.16 | $7.10 (21 bets) | 89% | 80% | 98% | 3.1% |
| `blend_maker` | 447 | $1,394.10 | $16.70 | -$165.30 | 32% | 27% | 66% | -10.7% |
| `calib_edge` | 702 | $1,838.30 | $78.94 | $128.95 | 27% | 21% | 40% | 11.3% |
| `fade_nws_edge` | 688 | $4,761.90 | $88.24 | $206.75 | 70% | 69% | 29% | 6.2% |
| `fade_blend_edge` | 696 | $4,960.40 | $85.22 | $196.65 | 72% | 73% | 38% | 5.7% |
| `live_dead_no` | 12 | $102.50 | $0.57 | $7.30 | 86% | 92% | 100% | 7.7% |
| `live_likely_yes` | 21 | $66.00 | $1.04 | $3.85 (18 bets) | 32% | 37% | - | 7.4% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 829 placed, 447 filled, 361 expired unfilled, 21 still resting (fill rate 55% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.1 | +1.5 | +2.1 | +1.3 |
| CHI | +1.0 | +0.6 | +0.2 | -0.3 |
| MIA | +1.5 | +0.7 | +1.0 | +0.7 |
| AUS | +1.6 | +1.4 | -3.1 | -3.6 |
| DEN | +1.4 | +2.0 | -1.3 | -2.3 |
| LAX | +0.7 | +0.8 | +2.6 | +2.5 |
| PHL | +1.7 | +0.7 | +0.9 | -0.2 |
| HOU | +1.3 | +0.7 | -0.0 | -0.4 |
| DAL | +2.3 | +1.8 | +0.2 | -0.1 |
| PHX | +1.3 | +0.6 | +4.0 | +3.5 |
| SAN | +0.2 | -0.2 | -0.3 | -1.1 |
| SEA | +1.2 | +0.8 | +0.0 | +0.0 |
| SFO | +0.8 | +0.1 | +0.5 | +0.2 |
| ATL | +1.6 | +1.5 | +0.3 | -0.2 |
| BOS | +1.5 | +1.2 | +1.0 | +0.7 |
| DCA | +1.4 | +1.0 | +0.9 | +0.4 |
| LAS | +0.5 | +0.4 | +2.1 | +1.0 |
| MSP | +1.6 | +0.6 | +0.3 | +0.1 |
| MSY | +1.4 | +1.4 | -0.9 | -1.0 |
| OKC | +1.0 | +0.8 | -1.5 | -1.2 |
| SAT | +1.4 | +1.0 | -0.9 | -1.7 |
| EWR | +1.7 | +1.1 | +0.5 | +0.3 |
| SDF | +1.3 | +0.8 | -0.0 | -0.6 |
| TTN | +1.5 | +0.8 | -0.7 | -0.4 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 398 | 1.09 | -0.16 | 56% |
| blend_edge (bias-corrected) | D-1_evening | 398 | 1.74 | -0.16 | 38% |
| nws_hourly | D-1_evening | 398 | 1.83 | -0.13 | 18% |
| om_nbm | D-1_evening | 398 | 1.96 | -0.03 | 33% |
| nws_grid | D-1_evening | 398 | 2.24 | -0.36 | 17% |
| nws_text | D-1_evening | 398 | 2.24 | -0.36 | 17% |
| nws_edge (bias-corrected) | D-1_evening | 398 | 2.33 | +0.06 | 28% |
| om_icon | D-1_evening | 398 | 2.38 | +0.29 | 26% |
| om_best | D-1_evening | 398 | 2.56 | +0.57 | 24% |
| om_gfs | D-1_evening | 398 | 2.56 | +0.57 | 24% |
| om_hrrr | D-1_evening | 398 | 2.56 | +0.57 | 24% |
| om_ecmwf | D-1_evening | 398 | 2.90 | +0.46 | 19% |
| om_gem | D-1_evening | 398 | 3.53 | +2.48 | 24% |
| market (price-implied) | D0_morning | 432 | 0.85 | -0.03 | 71% |
| blend_edge (bias-corrected) | D0_morning | 432 | 1.52 | -0.02 | 45% |
| om_nbm | D0_morning | 432 | 1.90 | -0.50 | 39% |
| om_best | D0_morning | 432 | 2.06 | +0.56 | 31% |
| om_gfs | D0_morning | 432 | 2.06 | +0.56 | 31% |
| om_hrrr | D0_morning | 432 | 2.06 | +0.56 | 31% |
| nws_edge (bias-corrected) | D0_morning | 432 | 2.08 | -0.14 | 32% |
| nws_grid | D0_morning | 432 | 2.08 | -0.41 | 18% |
| nws_text | D0_morning | 432 | 2.08 | -0.41 | 18% |
| om_icon | D0_morning | 432 | 2.12 | +0.22 | 29% |
| om_ecmwf | D0_morning | 432 | 2.79 | +0.17 | 22% |
| om_gem | D0_morning | 432 | 3.25 | +2.34 | 24% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 2094 | 0.1271 | 0.0929 | market |
| `blend_edge` | D0_morning | 2298 | 0.1188 | 0.0676 | market |
| `blend_maker` | D-1_evening | 2010 | 0.1236 | 0.0934 | market |
| `blend_maker` | D0_morning | 2010 | 0.1084 | 0.0691 | market |
| `blend_obs_edge` | D-1_evening | 2094 | 0.1271 | 0.0929 | market |
| `blend_obs_edge` | D0_morning | 2298 | 0.1095 | 0.0676 | market |
| `blend_safe_no` | D-1_evening | 2094 | 0.1271 | 0.0929 | market |
| `blend_safe_no` | D0_morning | 2298 | 0.1095 | 0.0676 | market |
| `calib_edge` | D-1_evening | 1728 | 0.1034 | 0.0937 | market |
| `calib_edge` | D0_morning | 2010 | 0.0796 | 0.0687 | market |
| `fade_blend_edge` | D-1_evening | 1728 | 0.1235 | 0.0937 | market |
| `fade_blend_edge` | D0_morning | 2010 | 0.1177 | 0.0687 | market |
| `fade_nws_edge` | D-1_evening | 1728 | 0.1387 | 0.0937 | market |
| `fade_nws_edge` | D0_morning | 2010 | 0.1343 | 0.0687 | market |
| `nws_edge` | D-1_evening | 2094 | 0.1394 | 0.0929 | market |
| `nws_edge` | D0_morning | 2298 | 0.1326 | 0.0676 | market |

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
| kalshi | 10 | 2026-12-20 | 29775 |
| forecasts | 10 | 2026-12-20 | 4517 |
| obs | 10 | 2026-12-20 | 347 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8464. Settled Kalshi markets stored: 4050.
