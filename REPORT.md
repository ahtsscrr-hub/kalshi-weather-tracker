# Kalshi weather paper-trading report
_Updated 2026-12-18 15:08 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `fade_blend_edge`**, $4.64 on $3,205.36 put in across 439 settled bets (+0.1% ± 3%), not yet distinguishable from breaking even. Take the opposite side of every blend_edge bet, at the ask.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 593 | 375 | 63% | $3,803.55 | $3,750.00 | -$53.55 | -1.4% ± 3% | 114 ($727.26) |
| `market_safe_no` | 463 | 432 | 93% | $4,388.75 | $4,320.00 | -$68.75 | -1.6% ± 1% | 88 ($835.00) |
| `market_safe_no_97` | 474 | 465 | 98% | $4,668.63 | $4,650.00 | -$18.63 | -0.4% ± 1% | 118 ($1,161.64) |
| `longshot_no` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 65 ($635.04) |
| `nws_edge` | 605 | 153 | 25% | $1,930.39 | $1,530.00 | -$400.39 | -20.7% ± 7% | 117 ($374.10) |
| `blend_edge` | 597 | 138 | 23% | $1,868.55 | $1,380.00 | -$488.55 | -26.1% ± 5% | 114 ($351.62) |
| `blend_obs_edge` | 586 | 139 | 24% | $1,840.21 | $1,390.00 | -$450.21 | -24.5% ± 5% | 112 ($352.47) |
| `blend_safe_no` | 24 | 19 | 79% | $213.76 | $190.00 | -$23.76 | -11.1% ± 18% | 5 ($45.42) |
| `blend_maker` | 298 | 81 | 27% | $936.58 | $810.00 | -$126.58 | -13.5% ± 10% | 73 ($217.64) |
| `calib_edge` | 452 | 97 | 21% | $1,201.50 | $970.00 | -$231.50 | -19.3% ± 7% | 104 ($270.31) |
| `fade_nws_edge` | 422 | 291 | 69% | $2,990.87 | $2,910.00 | -$80.87 | -2.7% ± 4% | 101 ($714.73) |
| `fade_blend_edge` | 439 | 321 | 73% | $3,205.36 | $3,210.00 | $4.64 | +0.1% ± 3% | 98 ($705.66) |
| `live_dead_no` | 11 | 10 | 91% | $93.25 | $100.00 | $6.75 | +7.2% ± 203% | 1 ($9.82) |
| `live_likely_yes` | 15 | 6 | 40% | $57.66 | $60.00 | $2.34 | +4.1% ± 153% | 1 ($0.11) |
| `ladder_arb` | 36 | 6 | 17% | $59.76 | $60.00 | $0.24 | +0.4% ± 11% | 18 ($69.80) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 279 | 78 | 28% | $1,023.85 | $780.00 | -$243.85 | -23.8% ± 7% | 55 ($230.42) |
| `blend_edge / D0_morning` | 318 | 60 | 19% | $844.70 | $600.00 | -$244.70 | -29.0% ± 8% | 59 ($121.20) |
| `blend_maker / D-1_evening` | 111 | 44 | 40% | $456.96 | $440.00 | -$16.96 | -3.7% ± 12% | 19 ($86.59) |
| `blend_maker / D0_morning` | 187 | 37 | 20% | $479.62 | $370.00 | -$109.62 | -22.9% ± 15% | 54 ($131.05) |
| `blend_obs_edge / D-1_evening` | 279 | 78 | 28% | $1,023.85 | $780.00 | -$243.85 | -23.8% ± 7% | 55 ($230.42) |
| `blend_obs_edge / D0_morning` | 307 | 61 | 20% | $816.36 | $610.00 | -$206.36 | -25.3% ± 8% | 57 ($122.05) |
| `blend_safe_no / D-1_evening` | 13 | 10 | 77% | $120.49 | $100.00 | -$20.49 | -17.0% ± 13% | 3 ($28.05) |
| `blend_safe_no / D0_morning` | 11 | 9 | 82% | $93.27 | $90.00 | -$3.27 | -3.5% ± 36% | 2 ($17.37) |
| `calib_edge / D-1_evening` | 203 | 49 | 24% | $636.31 | $490.00 | -$146.31 | -23.0% ± 7% | 48 ($165.98) |
| `calib_edge / D0_morning` | 249 | 48 | 19% | $565.19 | $480.00 | -$85.19 | -15.1% ± 11% | 56 ($104.33) |
| `fade_blend_edge / D-1_evening` | 210 | 146 | 70% | $1,418.49 | $1,460.00 | $41.51 | +2.9% ± 5% | 53 ($342.62) |
| `fade_blend_edge / D0_morning` | 229 | 175 | 76% | $1,786.87 | $1,750.00 | -$36.87 | -2.1% ± 4% | 45 ($363.04) |
| `fade_nws_edge / D-1_evening` | 200 | 133 | 66% | $1,292.77 | $1,330.00 | $37.23 | +2.9% ± 6% | 54 ($362.75) |
| `fade_nws_edge / D0_morning` | 222 | 158 | 71% | $1,698.10 | $1,580.00 | -$118.10 | -7.0% ± 4% | 47 ($351.98) |
| `ladder_arb / ladder` | 36 | 6 | 17% | $59.76 | $60.00 | $0.24 | +0.4% ± 11% | 18 ($69.80) |
| `live_dead_no / D0_live` | 11 | 10 | 91% | $93.25 | $100.00 | $6.75 | +7.2% ± 203% | 1 ($9.82) |
| `live_likely_yes / D0_live` | 15 | 6 | 40% | $57.66 | $60.00 | $2.34 | +4.1% ± 153% | 1 ($0.11) |
| `longshot_no / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 13 ($126.99) |
| `longshot_no / D0_morning` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 52 ($508.05) |
| `market_favorite / D-1_evening` | 291 | 171 | 59% | $1,640.93 | $1,710.00 | $69.07 | +4.2% ± 6% | 59 ($328.17) |
| `market_favorite / D0_morning` | 302 | 204 | 68% | $2,162.62 | $2,040.00 | -$122.62 | -5.7% ± 4% | 55 ($399.09) |
| `market_safe_no / D-1_evening` | 242 | 232 | 96% | $2,295.08 | $2,320.00 | $24.92 | +1.1% ± 1% | 56 ($530.14) |
| `market_safe_no / D0_morning` | 221 | 200 | 90% | $2,093.67 | $2,000.00 | -$93.67 | -4.5% ± 2% | 32 ($304.86) |
| `market_safe_no_97 / D-1_evening` | 251 | 246 | 98% | $2,471.84 | $2,460.00 | -$11.84 | -0.5% ± 1% | 74 ($728.30) |
| `market_safe_no_97 / D0_morning` | 223 | 219 | 98% | $2,196.79 | $2,190.00 | -$6.79 | -0.3% ± 1% | 44 ($433.34) |
| `nws_edge / D-1_evening` | 286 | 84 | 29% | $1,062.71 | $840.00 | -$222.71 | -21.0% ± 12% | 58 ($214.75) |
| `nws_edge / D0_morning` | 319 | 69 | 22% | $867.68 | $690.00 | -$177.68 | -20.5% ± 8% | 59 ($159.35) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $19.79 | $33.45 | -$0.69 | -$50.78 | $5.07 | $47.98 | -$35.57 | -$31.82 | $29.59 | - | - | - | - | - | - | -$4.02 | $19.43 | $41.60 | -$9.01 | -$26.38 | $22.48 | -$11.83 | -$32.51 | -$36.40 | -$5.59 | -$60.01 | -$6.85 | -$7.84 | $15.61 | $30.75 |
| `market_safe_no` | $11.13 | -$28.72 | $9.51 | -$0.63 | $8.75 | $0.23 | -$8.82 | -$1.40 | $0.93 | - | - | - | - | - | - | -$4.17 | $2.84 | $11.28 | $8.81 | -$19.00 | -$8.79 | $1.73 | -$12.72 | -$22.16 | -$1.25 | -$16.13 | -$18.72 | $9.04 | $9.64 | -$0.13 |
| `market_safe_no_97` | $1.89 | $2.43 | $2.79 | -$8.11 | $3.06 | $4.05 | -$5.68 | -$6.58 | $3.24 | - | - | - | - | - | - | -$7.57 | $2.25 | $2.97 | $1.98 | -$16.58 | -$17.03 | $3.96 | $2.16 | $2.52 | $3.78 | $3.96 | -$6.04 | $2.34 | $1.80 | $3.78 |
| `longshot_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `nws_edge` | -$41.64 | $1.36 | -$11.99 | $25.79 | -$29.24 | -$35.80 | $7.01 | $9.15 | -$14.43 | - | - | - | - | - | - | -$21.52 | -$32.86 | -$29.24 | -$18.96 | $20.01 | -$50.83 | -$23.35 | $6.88 | -$28.28 | -$31.80 | $33.21 | -$31.60 | -$15.25 | -$27.96 | -$59.05 |
| `blend_edge` | -$25.02 | -$9.48 | -$25.74 | $18.29 | -$16.14 | -$32.81 | -$7.66 | $8.54 | -$34.87 | - | - | - | - | - | - | -$12.89 | -$39.13 | -$54.52 | -$15.54 | $31.81 | -$54.85 | -$27.30 | $1.87 | -$12.96 | -$24.38 | $8.23 | -$36.15 | -$15.53 | -$37.50 | -$74.82 |
| `blend_obs_edge` | -$29.76 | -$9.26 | -$25.53 | $18.29 | -$10.31 | -$37.71 | -$7.55 | $7.90 | -$34.76 | - | - | - | - | - | - | -$12.89 | -$39.13 | -$51.79 | -$10.87 | $33.25 | -$48.28 | -$23.31 | $1.87 | -$12.96 | -$16.49 | $15.48 | -$36.15 | -$10.27 | -$37.39 | -$72.59 |
| `blend_safe_no` | - | -$8.53 | $0.74 | - | -$8.41 | $0.27 | $4.21 | -$9.44 | -$7.44 | - | - | - | - | - | - | - | $0.74 | - | $0.27 | - | -$0.83 | $2.52 | $0.27 | - | - | - | $1.87 | - | - | - |
| `blend_maker` | -$8.03 | -$28.19 | $18.89 | $11.76 | -$20.18 | -$22.07 | $12.75 | $14.28 | -$5.79 | - | - | - | - | - | - | $4.94 | -$17.94 | -$37.05 | -$8.25 | $22.83 | -$39.88 | -$5.85 | $0.32 | -$0.13 | $5.37 | $18.19 | $4.50 | -$18.36 | -$23.09 | -$5.60 |
| `calib_edge` | -$23.38 | $2.06 | -$20.80 | $26.48 | -$4.12 | -$29.90 | -$6.73 | $21.89 | -$3.00 | - | - | - | - | - | - | $6.54 | -$42.46 | -$56.16 | -$10.92 | $39.98 | -$37.18 | -$18.57 | $3.49 | $8.78 | -$11.77 | $23.55 | -$11.15 | -$14.16 | -$16.20 | -$57.77 |
| `fade_nws_edge` | $17.91 | -$8.34 | -$5.09 | -$44.68 | $16.13 | $23.06 | -$22.73 | -$30.94 | $5.12 | - | - | - | - | - | - | -$19.00 | $29.14 | $22.95 | $7.00 | -$53.21 | $27.45 | -$0.10 | -$28.60 | -$0.10 | -$1.27 | -$48.57 | -$1.75 | $0.71 | $14.51 | $19.53 |
| `fade_blend_edge` | $2.18 | -$3.28 | $10.10 | -$37.82 | $8.57 | $23.23 | -$24.20 | -$31.24 | $15.88 | - | - | - | - | - | - | -$21.82 | $32.43 | $42.76 | $6.21 | -$54.80 | $33.09 | $9.93 | -$22.75 | -$14.59 | -$5.96 | -$23.28 | -$1.26 | $1.22 | $18.96 | $41.08 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $12.55 | - | - | - | $0.27 | - | - | - | $0.55 | - |
| `live_likely_yes` | - | -$3.27 | - | - | - | - | -$0.22 | - | - | - | - | - | - | - | - | -$6.42 | - | -$1.49 | - | $0.82 | $11.72 | - | - | - | $1.31 | -$0.11 | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 707 | $4,425.90 | $104.91 | $271.15 (605 bets) | 64% | 63% | - | 8.5% |
| `market_safe_no` | 551 | $5,200.30 | $23.45 | $138.65 (468 bets) | 95% | 93% | - | 3.1% |
| `market_safe_no_97` | 592 | $5,820.30 | $9.97 | $79.15 | 98% | 98% | - | 1.5% |
| `longshot_no` | 65 | $633.60 | $1.44 | $6.70 | 98% | - | - | 1.3% |
| `nws_edge` | 722 | $2,216.60 | $87.89 | $167.25 (613 bets) | 32% | 25% | 68% | 11.5% |
| `blend_edge` | 711 | $2,134.20 | $85.97 | $164.35 (602 bets) | 31% | 23% | 61% | 11.7% |
| `blend_obs_edge` | 698 | $2,107.60 | $85.08 | $162.15 (589 bets) | 31% | 24% | 59% | 11.7% |
| `blend_safe_no` | 29 | $257.40 | $1.78 | $6.55 (16 bets) | 89% | 79% | 98% | 3.2% |
| `blend_maker` | 348 | $1,081.10 | $12.89 | -$129.40 | 31% | 27% | 67% | -10.8% |
| `calib_edge` | 556 | $1,411.10 | $60.71 | $101.35 | 26% | 21% | 39% | 11.5% |
| `fade_nws_edge` | 523 | $3,639.10 | $66.50 | $156.70 | 71% | 69% | 30% | 6.1% |
| `fade_blend_edge` | 537 | $3,845.70 | $65.32 | $153.85 | 73% | 73% | 38% | 5.7% |
| `live_dead_no` | 12 | $102.50 | $0.57 | $7.30 | 86% | 91% | 100% | 7.7% |
| `live_likely_yes` | 16 | $56.90 | $0.87 | $3.00 (13 bets) | 36% | 40% | - | 6.8% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 17% | - | 11.2% |

Maker orders: 653 placed, 348 filled, 282 expired unfilled, 23 still resting (fill rate 55% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.1 | +1.5 | +2.1 | +1.1 |
| CHI | +0.9 | +0.4 | +0.2 | -0.3 |
| MIA | +1.6 | +0.8 | +1.1 | +0.8 |
| AUS | +1.5 | +1.3 | -2.8 | -3.0 |
| DEN | +1.4 | +1.9 | -1.2 | -1.7 |
| LAX | +0.8 | +1.0 | +2.7 | +2.3 |
| PHL | +1.7 | +0.8 | +0.8 | -0.3 |
| HOU | +1.3 | +1.0 | -0.1 | -0.5 |
| DAL | +2.1 | +1.7 | +0.2 | -0.2 |
| PHX | +1.3 | +0.6 | +3.9 | +3.2 |
| SAN | +0.2 | -0.2 | -0.1 | -0.8 |
| SEA | +1.2 | +0.7 | +0.1 | +0.1 |
| SFO | +1.0 | +0.6 | +0.6 | +0.2 |
| ATL | +1.5 | +1.2 | +0.3 | -0.2 |
| BOS | +1.4 | +1.0 | +1.0 | +0.4 |
| DCA | +1.3 | +0.9 | +0.8 | +0.2 |
| LAS | +0.6 | +0.5 | +2.2 | +1.1 |
| MSP | +1.6 | +0.5 | +0.2 | -0.1 |
| MSY | +1.4 | +1.5 | -0.9 | -0.9 |
| OKC | +0.9 | +0.7 | -1.4 | -0.9 |
| SAT | +1.2 | +0.8 | -0.9 | -1.7 |
| EWR | +1.7 | +1.1 | +0.6 | +0.3 |
| SDF | +1.2 | +0.7 | +0.0 | -0.6 |
| TTN | +1.5 | +0.8 | -0.8 | -0.5 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 302 | 1.13 | -0.17 | 54% |
| blend_edge (bias-corrected) | D-1_evening | 302 | 1.80 | -0.11 | 37% |
| nws_hourly | D-1_evening | 302 | 1.81 | -0.15 | 18% |
| om_nbm | D-1_evening | 302 | 1.90 | -0.12 | 33% |
| nws_grid | D-1_evening | 302 | 2.36 | -0.42 | 16% |
| nws_text | D-1_evening | 302 | 2.36 | -0.42 | 16% |
| om_icon | D-1_evening | 302 | 2.40 | +0.26 | 25% |
| om_best | D-1_evening | 302 | 2.46 | +0.79 | 26% |
| om_gfs | D-1_evening | 302 | 2.46 | +0.79 | 26% |
| om_hrrr | D-1_evening | 302 | 2.46 | +0.79 | 26% |
| nws_edge (bias-corrected) | D-1_evening | 302 | 2.49 | -0.01 | 27% |
| om_ecmwf | D-1_evening | 302 | 2.75 | +0.39 | 21% |
| om_gem | D-1_evening | 302 | 3.54 | +2.32 | 24% |
| market (price-implied) | D0_morning | 336 | 0.87 | -0.06 | 69% |
| blend_edge (bias-corrected) | D0_morning | 336 | 1.59 | -0.02 | 44% |
| om_nbm | D0_morning | 336 | 1.90 | -0.47 | 36% |
| om_best | D0_morning | 336 | 2.03 | +0.59 | 31% |
| om_gfs | D0_morning | 336 | 2.03 | +0.59 | 31% |
| om_hrrr | D0_morning | 336 | 2.03 | +0.59 | 31% |
| nws_grid | D0_morning | 336 | 2.15 | -0.42 | 18% |
| om_icon | D0_morning | 336 | 2.15 | +0.20 | 28% |
| nws_text | D0_morning | 336 | 2.15 | -0.43 | 18% |
| nws_edge (bias-corrected) | D0_morning | 336 | 2.17 | -0.19 | 32% |
| om_ecmwf | D0_morning | 336 | 2.70 | +0.18 | 23% |
| om_gem | D0_morning | 336 | 3.23 | +2.30 | 24% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 1746 | 0.1279 | 0.0921 | market |
| `blend_edge` | D0_morning | 1950 | 0.1197 | 0.0685 | market |
| `blend_maker` | D-1_evening | 1662 | 0.1237 | 0.0927 | market |
| `blend_maker` | D0_morning | 1662 | 0.1092 | 0.0704 | market |
| `blend_obs_edge` | D-1_evening | 1746 | 0.1279 | 0.0921 | market |
| `blend_obs_edge` | D0_morning | 1950 | 0.1105 | 0.0685 | market |
| `blend_safe_no` | D-1_evening | 1746 | 0.1279 | 0.0921 | market |
| `blend_safe_no` | D0_morning | 1950 | 0.1105 | 0.0685 | market |
| `calib_edge` | D-1_evening | 1380 | 0.1028 | 0.0930 | market |
| `calib_edge` | D0_morning | 1662 | 0.0805 | 0.0700 | market |
| `fade_blend_edge` | D-1_evening | 1380 | 0.1237 | 0.0930 | market |
| `fade_blend_edge` | D0_morning | 1662 | 0.1186 | 0.0700 | market |
| `fade_nws_edge` | D-1_evening | 1380 | 0.1400 | 0.0930 | market |
| `fade_nws_edge` | D0_morning | 1662 | 0.1352 | 0.0700 | market |
| `nws_edge` | D-1_evening | 1746 | 0.1405 | 0.0921 | market |
| `nws_edge` | D0_morning | 1950 | 0.1331 | 0.0685 | market |

## Recent settled bets

| Day | City | High/low | Strategy | Window | Bucket | Side | Price | In | Out | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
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
| 26DEC12 | KXLOWTEWR | ladder | `ladder_arb` | ladder | 29° or below | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC12 | KXLOWTEWR | ladder | `ladder_arb` | ladder | 30° to 31° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC12 | KXLOWTEWR | ladder | `ladder_arb` | ladder | 32° to 33° | YES | 0.02 | $0.22 | $0.00 | lost |
| 26DEC12 | KXLOWTEWR | ladder | `ladder_arb` | ladder | 34° to 35° | YES | 0.20 | $2.12 | $0.00 | lost |
| 26DEC12 | KXLOWTEWR | ladder | `ladder_arb` | ladder | 36° to 37° | YES | 0.37 | $3.87 | $0.00 | lost |
| 26DEC12 | KXLOWTEWR | ladder | `ladder_arb` | ladder | 38° or above | YES | 0.34 | $3.56 | $10.00 | won |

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
| kalshi | 8 | 2026-12-18 | 35432 |
| forecasts | 8 | 2026-12-18 | 5843 |
| obs | 8 | 2026-12-18 | 388 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8419. Settled Kalshi markets stored: 3534.
