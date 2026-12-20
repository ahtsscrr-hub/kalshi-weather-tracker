# Kalshi weather paper-trading report
_Updated 2026-12-20 14:30 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `longshot_no`**, $9.13 on $1,670.87 put in across 171 settled bets (+0.5% ± 1%), not yet distinguishable from breaking even. Long-shot fade: buy NO on every bracket whose YES midpoint is under 10c (no model), at up to 99c.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 777 | 487 | 63% | $4,982.46 | $4,870.00 | -$112.46 | -2.3% ± 3% | 110 ($724.60) |
| `market_safe_no` | 608 | 568 | 93% | $5,764.57 | $5,680.00 | -$84.57 | -1.5% ± 1% | 80 ($760.65) |
| `market_safe_no_97` | 677 | 667 | 99% | $6,667.13 | $6,670.00 | $2.87 | +0.0% ± 0% | 114 ($1,122.63) |
| `longshot_no` | 171 | 168 | 98% | $1,670.87 | $1,680.00 | $9.13 | +0.5% ± 1% | 146 ($1,426.78) |
| `nws_edge` | 793 | 208 | 26% | $2,580.95 | $2,080.00 | -$500.95 | -19.4% ± 6% | 109 ($383.25) |
| `blend_edge` | 777 | 188 | 24% | $2,462.88 | $1,880.00 | -$582.88 | -23.7% ± 13% | 104 ($343.52) |
| `blend_obs_edge` | 764 | 189 | 25% | $2,427.30 | $1,890.00 | -$537.30 | -22.1% ± 13% | 101 ($338.86) |
| `blend_safe_no` | 26 | 20 | 77% | $231.70 | $200.00 | -$31.70 | -13.7% ± 17% | 8 ($71.56) |
| `blend_maker` | 401 | 106 | 26% | $1,258.45 | $1,060.00 | -$198.45 | -15.8% ± 8% | 70 ($223.63) |
| `calib_edge` | 615 | 133 | 22% | $1,659.78 | $1,330.00 | -$329.78 | -19.9% ± 16% | 90 ($258.76) |
| `fade_nws_edge` | 590 | 404 | 68% | $4,155.71 | $4,040.00 | -$115.71 | -2.8% ± 3% | 101 ($721.81) |
| `fade_blend_edge` | 602 | 435 | 72% | $4,372.81 | $4,350.00 | -$22.81 | -0.5% ± 3% | 95 ($682.63) |
| `live_dead_no` | 12 | 11 | 92% | $103.07 | $110.00 | $6.93 | +6.7% ± 186% | 0 ($0.00) |
| `live_likely_yes` | 20 | 7 | 35% | $66.50 | $70.00 | $3.50 | +5.3% ± 115% | 1 ($0.54) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 368 | 109 | 30% | $1,393.08 | $1,090.00 | -$303.08 | -21.8% ± 6% | 58 ($233.64) |
| `blend_edge / D0_morning` | 409 | 79 | 19% | $1,069.80 | $790.00 | -$279.80 | -26.2% ± 23% | 46 ($109.88) |
| `blend_maker / D-1_evening` | 141 | 54 | 38% | $589.26 | $540.00 | -$49.26 | -8.4% ± 10% | 24 ($98.26) |
| `blend_maker / D0_morning` | 260 | 52 | 20% | $669.19 | $520.00 | -$149.19 | -22.3% ± 12% | 46 ($125.37) |
| `blend_obs_edge / D-1_evening` | 368 | 109 | 30% | $1,393.08 | $1,090.00 | -$303.08 | -21.8% ± 6% | 58 ($233.64) |
| `blend_obs_edge / D0_morning` | 396 | 80 | 20% | $1,034.22 | $800.00 | -$234.22 | -22.6% ± 24% | 43 ($105.22) |
| `blend_safe_no / D-1_evening` | 15 | 11 | 73% | $138.43 | $110.00 | -$28.43 | -20.5% ± 13% | 4 ($36.35) |
| `blend_safe_no / D0_morning` | 11 | 9 | 82% | $93.27 | $90.00 | -$3.27 | -3.5% ± 36% | 4 ($35.21) |
| `calib_edge / D-1_evening` | 281 | 72 | 26% | $917.45 | $720.00 | -$197.45 | -21.5% ± 6% | 49 ($176.65) |
| `calib_edge / D0_morning` | 334 | 61 | 18% | $742.33 | $610.00 | -$132.33 | -17.8% ± 29% | 41 ($82.11) |
| `fade_blend_edge / D-1_evening` | 298 | 203 | 68% | $1,997.39 | $2,030.00 | $32.61 | +1.6% ± 5% | 55 ($355.80) |
| `fade_blend_edge / D0_morning` | 304 | 232 | 76% | $2,375.42 | $2,320.00 | -$55.42 | -2.3% ± 3% | 40 ($326.83) |
| `fade_nws_edge / D-1_evening` | 290 | 189 | 65% | $1,875.02 | $1,890.00 | $14.98 | +0.8% ± 5% | 56 ($364.57) |
| `fade_nws_edge / D0_morning` | 300 | 215 | 72% | $2,280.69 | $2,150.00 | -$130.69 | -5.7% ± 4% | 45 ($357.24) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 12 | 11 | 92% | $103.07 | $110.00 | $6.93 | +6.7% ± 186% | 0 ($0.00) |
| `live_likely_yes / D0_live` | 20 | 7 | 35% | $66.50 | $70.00 | $3.50 | +5.3% ± 115% | 1 ($0.54) |
| `longshot_no / D-1_evening` | 76 | 76 | 100% | $742.68 | $760.00 | $17.32 | +2.3% ± 0% | 95 ($927.40) |
| `longshot_no / D0_morning` | 95 | 92 | 97% | $928.19 | $920.00 | -$8.19 | -0.9% ± 2% | 51 ($499.38) |
| `market_favorite / D-1_evening` | 386 | 225 | 58% | $2,177.54 | $2,250.00 | $72.46 | +3.3% ± 5% | 60 ($341.48) |
| `market_favorite / D0_morning` | 391 | 262 | 67% | $2,804.92 | $2,620.00 | -$184.92 | -6.6% ± 4% | 50 ($383.12) |
| `market_safe_no / D-1_evening` | 330 | 317 | 96% | $3,128.96 | $3,170.00 | $41.04 | +1.3% ± 1% | 48 ($455.67) |
| `market_safe_no / D0_morning` | 278 | 251 | 90% | $2,635.61 | $2,510.00 | -$125.61 | -4.8% ± 2% | 32 ($304.98) |
| `market_safe_no_97 / D-1_evening` | 374 | 368 | 98% | $3,682.31 | $3,680.00 | -$2.31 | -0.1% ± 1% | 70 ($689.92) |
| `market_safe_no_97 / D0_morning` | 303 | 299 | 99% | $2,984.82 | $2,990.00 | $5.18 | +0.2% ± 1% | 44 ($432.71) |
| `nws_edge / D-1_evening` | 380 | 118 | 31% | $1,443.76 | $1,180.00 | -$263.76 | -18.3% ± 10% | 59 ($239.07) |
| `nws_edge / D0_morning` | 413 | 90 | 22% | $1,137.19 | $900.00 | -$237.19 | -20.9% ± 7% | 50 ($144.18) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $30.64 | $14.61 | -$22.20 | -$46.99 | $10.26 | $52.80 | -$12.47 | -$36.76 | $18.85 | - | - | - | - | - | - | - | -$20.46 | -$13.22 | $41.09 | -$23.08 | -$24.32 | $32.77 | $14.64 | -$59.51 | -$32.79 | -$8.17 | -$59.79 | -$20.06 | $7.66 | $8.49 | $35.55 |
| `market_safe_no` | $14.46 | -$53.53 | $13.21 | $0.29 | $12.09 | $4.40 | -$7.44 | -$8.64 | $4.53 | - | - | - | - | - | - | - | -$1.60 | $5.63 | $4.25 | $1.56 | -$16.05 | -$5.93 | $6.54 | -$20.42 | -$19.77 | $1.05 | -$21.68 | -$24.83 | $12.08 | $14.08 | $1.15 |
| `market_safe_no_97` | $3.15 | -$6.40 | $4.23 | -$6.85 | $4.41 | $4.95 | -$4.69 | -$5.41 | $4.59 | - | - | - | - | - | - | - | -$6.40 | $3.33 | $4.23 | $3.33 | -$14.42 | -$15.23 | $5.85 | $3.78 | $4.32 | $4.68 | $4.86 | -$4.87 | $3.42 | $2.34 | $5.67 |
| `longshot_no` | $2.65 | -$8.08 | $2.47 | $0.90 | $1.55 | $1.64 | $0.54 | $0.99 | $1.73 | - | - | - | - | - | - | - | $1.18 | $0.63 | $2.48 | -$7.44 | $2.38 | $1.36 | $2.37 | $1.26 | $1.82 | $0.55 | -$7.23 | $1.46 | $1.65 | $0.92 | $1.35 |
| `nws_edge` | -$51.29 | $19.74 | -$1.10 | -$11.33 | -$31.61 | -$49.45 | -$13.92 | -$2.45 | -$0.71 | - | - | - | - | - | - | - | -$22.56 | -$14.64 | -$25.56 | -$9.69 | $17.43 | -$69.90 | -$51.27 | $24.35 | -$29.35 | -$44.34 | $26.78 | -$31.89 | -$30.67 | -$19.71 | -$77.81 |
| `blend_edge` | -$50.16 | $3.89 | -$25.08 | $1.46 | -$18.51 | -$46.46 | -$36.23 | -$8.49 | -$26.33 | - | - | - | - | - | - | - | -$13.93 | -$21.86 | -$43.89 | -$0.91 | $29.12 | -$73.38 | -$49.55 | $2.02 | -$14.03 | -$14.37 | $13.54 | -$42.08 | -$40.02 | -$24.85 | -$82.78 |
| `blend_obs_edge` | -$53.46 | $4.11 | -$24.87 | $1.46 | -$12.68 | -$51.36 | -$36.01 | -$9.13 | -$26.22 | - | - | - | - | - | - | - | -$13.93 | -$21.86 | -$41.16 | $3.76 | $30.56 | -$63.54 | -$44.60 | $2.02 | -$14.03 | -$6.48 | $22.14 | -$42.08 | -$34.76 | -$24.74 | -$80.44 |
| `blend_safe_no` | $1.03 | -$17.50 | $0.74 | - | -$8.41 | $0.27 | $4.21 | -$9.44 | -$7.44 | - | - | - | - | - | - | - | - | $0.74 | - | $0.27 | - | -$0.83 | $2.52 | $0.27 | - | - | - | $1.87 | - | - | - |
| `blend_maker` | -$21.18 | -$24.49 | $21.99 | -$2.32 | -$24.55 | -$24.41 | -$7.15 | $0.51 | -$2.07 | - | - | - | - | - | - | - | $11.26 | $9.39 | -$32.96 | -$12.51 | $14.31 | -$51.03 | -$20.53 | $2.83 | -$8.77 | $4.85 | $7.17 | $14.69 | -$24.26 | -$18.45 | -$10.77 |
| `calib_edge` | -$47.08 | $15.43 | -$18.55 | $9.65 | -$7.21 | -$44.66 | -$27.55 | $6.56 | $6.92 | - | - | - | - | - | - | - | $10.05 | -$25.19 | -$43.52 | -$2.02 | $34.48 | -$50.43 | -$38.48 | -$7.65 | $7.71 | -$16.56 | $36.78 | -$22.50 | -$24.82 | -$11.89 | -$69.25 |
| `fade_nws_edge` | $22.23 | -$33.35 | -$20.63 | -$12.08 | $11.82 | $26.95 | -$3.75 | -$24.06 | -$12.78 | - | - | - | - | - | - | - | -$22.44 | $5.13 | $14.52 | -$7.07 | -$57.24 | $43.65 | $21.82 | -$55.60 | -$2.90 | $5.23 | -$49.29 | -$7.39 | $12.17 | -$1.51 | $30.86 |
| `fade_blend_edge` | $21.26 | -$22.52 | $5.46 | -$25.37 | $4.26 | $27.12 | -$1.10 | -$19.02 | $3.60 | - | - | - | - | - | - | - | -$25.26 | $9.25 | $28.76 | -$12.79 | -$58.65 | $49.11 | $26.58 | -$32.07 | -$17.39 | -$22.99 | -$24.33 | -$0.00 | $16.72 | $0.36 | $46.20 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $12.55 | - | - | - | $0.45 | - | - | - | $0.55 | - |
| `live_likely_yes` | - | -$3.38 | - | - | -$0.11 | - | -$0.22 | -$0.11 | -$0.11 | - | - | - | - | - | - | - | -$6.42 | - | -$1.49 | - | $0.82 | $11.72 | - | $1.60 | - | $1.31 | -$0.11 | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 887 | $5,575.80 | $131.26 | $355.90 (785 bets) | 64% | 63% | - | 8.7% |
| `market_safe_no` | 688 | $6,496.10 | $29.12 | $188.40 (605 bets) | 95% | 93% | - | 3.3% |
| `market_safe_no_97` | 791 | $7,776.40 | $13.36 | $109.55 | 98% | 99% | - | 1.6% |
| `longshot_no` | 317 | $3,090.70 | $6.95 | $43.50 | 98% | 98% | - | 1.6% |
| `nws_edge` | 902 | $2,851.60 | $112.60 | $219.75 (793 bets) | 33% | 26% | 69% | 11.7% |
| `blend_edge` | 881 | $2,697.90 | $108.50 | $208.45 (772 bets) | 32% | 24% | 61% | 11.7% |
| `blend_obs_edge` | 865 | $2,659.00 | $107.16 | $203.35 (756 bets) | 32% | 25% | 59% | 11.7% |
| `blend_safe_no` | 34 | $301.10 | $2.16 | $7.10 (21 bets) | 89% | 77% | 98% | 3.1% |
| `blend_maker` | 457 | $1,424.50 | $17.02 | -$168.50 | 32% | 26% | 66% | -10.6% |
| `calib_edge` | 705 | $1,839.50 | $79.04 | $129.45 | 27% | 22% | 39% | 11.3% |
| `fade_nws_edge` | 691 | $4,789.10 | $88.42 | $207.50 | 71% | 68% | 29% | 6.2% |
| `fade_blend_edge` | 697 | $4,970.20 | $85.24 | $196.70 | 73% | 72% | 38% | 5.7% |
| `live_dead_no` | 12 | $102.50 | $0.57 | $7.30 | 86% | 92% | 100% | 7.7% |
| `live_likely_yes` | 21 | $66.00 | $1.04 | $3.85 (18 bets) | 32% | 35% | - | 7.4% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 832 placed, 457 filled, 361 expired unfilled, 14 still resting (fill rate 56% of decided orders).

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
| `blend_edge` | D-1_evening | 2316 | 0.1263 | 0.0928 | market |
| `blend_edge` | D0_morning | 2520 | 0.1182 | 0.0682 | market |
| `blend_maker` | D-1_evening | 2232 | 0.1231 | 0.0932 | market |
| `blend_maker` | D0_morning | 2232 | 0.1082 | 0.0696 | market |
| `blend_obs_edge` | D-1_evening | 2316 | 0.1263 | 0.0928 | market |
| `blend_obs_edge` | D0_morning | 2520 | 0.1093 | 0.0682 | market |
| `blend_safe_no` | D-1_evening | 2316 | 0.1263 | 0.0928 | market |
| `blend_safe_no` | D0_morning | 2520 | 0.1093 | 0.0682 | market |
| `calib_edge` | D-1_evening | 1950 | 0.1030 | 0.0935 | market |
| `calib_edge` | D0_morning | 2232 | 0.0799 | 0.0693 | market |
| `fade_blend_edge` | D-1_evening | 1950 | 0.1230 | 0.0935 | market |
| `fade_blend_edge` | D0_morning | 2232 | 0.1171 | 0.0693 | market |
| `fade_nws_edge` | D-1_evening | 1950 | 0.1382 | 0.0935 | market |
| `fade_nws_edge` | D0_morning | 2232 | 0.1337 | 0.0693 | market |
| `nws_edge` | D-1_evening | 2316 | 0.1389 | 0.0928 | market |
| `nws_edge` | D0_morning | 2520 | 0.1323 | 0.0682 | market |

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
| kalshi | 10 | 2026-12-20 | 31337 |
| forecasts | 10 | 2026-12-20 | 4938 |
| obs | 10 | 2026-12-20 | 373 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8467. Settled Kalshi markets stored: 4368.
