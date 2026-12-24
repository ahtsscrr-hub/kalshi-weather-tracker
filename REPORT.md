# Kalshi weather paper-trading report
_Updated 2026-12-24 13:17 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1082 | 661 | 61% | $6,950.14 | $6,610.00 | -$340.14 | -4.9% ± 3% | 174 ($1,017.84) |
| `market_safe_no` | 844 | 777 | 92% | $8,004.84 | $7,770.00 | -$234.84 | -2.9% ± 1% | 186 ($1,755.94) |
| `market_safe_no_97` | 1002 | 979 | 98% | $9,867.99 | $9,790.00 | -$77.99 | -0.8% ± 0% | 176 ($1,732.01) |
| `longshot_no` | 594 | 572 | 96% | $5,799.81 | $5,720.00 | -$79.81 | -1.4% ± 1% | 239 ($2,327.73) |
| `nws_edge` | 1100 | 303 | 28% | $3,660.42 | $3,030.00 | -$630.42 | -17.2% ± 5% | 176 ($554.66) |
| `blend_edge` | 1068 | 277 | 26% | $3,437.42 | $2,770.00 | -$667.42 | -19.4% ± 10% | 172 ($484.79) |
| `blend_obs_edge` | 1049 | 277 | 26% | $3,395.68 | $2,770.00 | -$625.68 | -18.4% ± 10% | 167 ($496.65) |
| `blend_safe_no` | 36 | 27 | 75% | $316.36 | $270.00 | -$46.36 | -14.7% ± 13% | 20 ($176.87) |
| `blend_maker` | 547 | 151 | 28% | $1,739.32 | $1,510.00 | -$229.32 | -13.2% ± 7% | 81 ($245.55) |
| `calib_edge` | 871 | 198 | 23% | $2,421.52 | $1,980.00 | -$441.52 | -18.2% ± 12% | 151 ($366.69) |
| `fade_nws_edge` | 870 | 589 | 68% | $6,130.47 | $5,890.00 | -$240.47 | -3.9% ± 3% | 145 ($1,020.23) |
| `fade_blend_edge` | 871 | 615 | 71% | $6,308.07 | $6,150.00 | -$158.07 | -2.5% ± 2% | 147 ($1,097.84) |
| `live_dead_no` | 15 | 14 | 93% | $131.59 | $140.00 | $8.41 | +6.4% ± 149% | 3 ($28.90) |
| `live_likely_yes` | 29 | 11 | 38% | $116.23 | $110.00 | -$6.23 | -5.4% ± 79% | 5 ($24.82) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 513 | 163 | 32% | $1,977.69 | $1,630.00 | -$347.69 | -17.6% ± 7% | 90 ($315.62) |
| `blend_edge / D0_morning` | 555 | 114 | 21% | $1,459.73 | $1,140.00 | -$319.73 | -21.9% ± 18% | 82 ($169.17) |
| `blend_maker / D-1_evening` | 193 | 75 | 39% | $819.94 | $750.00 | -$69.94 | -8.5% ± 9% | 29 ($106.74) |
| `blend_maker / D0_morning` | 354 | 76 | 21% | $919.38 | $760.00 | -$159.38 | -17.3% ± 9% | 52 ($138.81) |
| `blend_obs_edge / D-1_evening` | 513 | 163 | 32% | $1,977.69 | $1,630.00 | -$347.69 | -17.6% ± 7% | 90 ($315.62) |
| `blend_obs_edge / D0_morning` | 536 | 114 | 21% | $1,417.99 | $1,140.00 | -$277.99 | -19.6% ± 18% | 77 ($181.03) |
| `blend_safe_no / D-1_evening` | 21 | 15 | 71% | $189.84 | $150.00 | -$39.84 | -21.0% ± 11% | 11 ($98.85) |
| `blend_safe_no / D0_morning` | 15 | 12 | 80% | $126.52 | $120.00 | -$6.52 | -5.2% ± 27% | 9 ($78.02) |
| `calib_edge / D-1_evening` | 404 | 111 | 27% | $1,359.26 | $1,110.00 | -$249.26 | -18.3% ± 10% | 80 ($235.82) |
| `calib_edge / D0_morning` | 467 | 87 | 19% | $1,062.26 | $870.00 | -$192.26 | -18.1% ± 21% | 71 ($130.87) |
| `fade_blend_edge / D-1_evening` | 439 | 290 | 66% | $2,928.26 | $2,900.00 | -$28.26 | -1.0% ± 4% | 88 ($626.03) |
| `fade_blend_edge / D0_morning` | 432 | 325 | 75% | $3,379.81 | $3,250.00 | -$129.81 | -3.8% ± 3% | 59 ($471.81) |
| `fade_nws_edge / D-1_evening` | 435 | 277 | 64% | $2,814.62 | $2,770.00 | -$44.62 | -1.6% ± 4% | 88 ($606.74) |
| `fade_nws_edge / D0_morning` | 435 | 312 | 72% | $3,315.85 | $3,120.00 | -$195.85 | -5.9% ± 3% | 57 ($413.49) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 15 | 14 | 93% | $131.59 | $140.00 | $8.41 | +6.4% ± 149% | 3 ($28.90) |
| `live_likely_yes / D0_live` | 29 | 11 | 38% | $116.23 | $110.00 | -$6.23 | -5.4% ± 79% | 5 ($24.82) |
| `longshot_no / D-1_evening` | 318 | 305 | 96% | $3,103.88 | $3,050.00 | -$53.88 | -1.7% ± 1% | 162 ($1,580.12) |
| `longshot_no / D0_morning` | 276 | 267 | 97% | $2,695.93 | $2,670.00 | -$25.93 | -1.0% ± 1% | 77 ($747.61) |
| `market_favorite / D-1_evening` | 540 | 297 | 55% | $3,044.83 | $2,970.00 | -$74.83 | -2.5% ± 4% | 98 ($525.62) |
| `market_favorite / D0_morning` | 542 | 364 | 67% | $3,905.31 | $3,640.00 | -$265.31 | -6.8% ± 3% | 76 ($492.22) |
| `market_safe_no / D-1_evening` | 462 | 435 | 94% | $4,381.27 | $4,350.00 | -$31.27 | -0.7% ± 1% | 112 ($1,059.03) |
| `market_safe_no / D0_morning` | 382 | 342 | 90% | $3,623.57 | $3,420.00 | -$203.57 | -5.6% ± 2% | 74 ($696.91) |
| `market_safe_no_97 / D-1_evening` | 552 | 538 | 97% | $5,435.76 | $5,380.00 | -$55.76 | -1.0% ± 1% | 123 ($1,210.29) |
| `market_safe_no_97 / D0_morning` | 450 | 441 | 98% | $4,432.23 | $4,410.00 | -$22.23 | -0.5% ± 1% | 53 ($521.72) |
| `nws_edge / D-1_evening` | 533 | 175 | 33% | $2,070.42 | $1,750.00 | -$320.42 | -15.5% ± 8% | 96 ($339.87) |
| `nws_edge / D0_morning` | 567 | 128 | 23% | $1,590.00 | $1,280.00 | -$310.00 | -19.5% ± 5% | 80 ($214.79) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $20.10 | $5.40 | -$28.06 | -$65.25 | -$34.53 | $41.07 | -$26.46 | -$35.47 | $13.71 | - | - | - | - | - | - | - | -$7.43 | -$8.93 | $14.34 | -$19.64 | -$69.10 | $47.73 | -$13.92 | -$74.78 | -$24.77 | -$1.25 | -$79.71 | -$8.00 | $17.52 | -$14.10 | $11.39 |
| `market_safe_no` | $0.74 | -$78.08 | -$1.80 | -$3.80 | -$12.83 | $8.29 | -$4.06 | -$13.01 | $9.62 | - | - | - | - | - | - | - | $1.74 | $9.41 | -$19.92 | $5.54 | -$11.60 | -$1.68 | -$47.00 | -$17.73 | -$14.40 | $6.48 | -$44.73 | -$19.28 | $19.09 | $18.40 | -$24.23 |
| `market_safe_no_97` | $5.04 | -$4.60 | -$12.62 | -$4.60 | -$3.79 | $6.57 | -$11.45 | -$2.80 | $5.76 | - | - | - | - | - | - | - | -$4.96 | $5.04 | -$23.43 | $5.22 | -$12.17 | -$12.71 | -$22.53 | $4.68 | $6.03 | $7.56 | -$13.16 | -$2.89 | $5.85 | $4.86 | -$2.89 |
| `longshot_no` | $6.85 | -$24.52 | -$12.98 | $4.91 | -$23.32 | $5.48 | -$4.46 | $3.88 | $5.86 | - | - | - | - | - | - | - | $5.23 | $4.93 | -$20.82 | -$2.95 | $6.30 | $5.83 | -$34.07 | $3.93 | $5.47 | $4.64 | -$22.93 | $4.46 | $8.25 | $5.94 | -$15.72 |
| `nws_edge` | -$65.82 | $34.69 | -$24.21 | -$2.68 | -$16.70 | -$47.10 | $3.85 | -$20.21 | -$19.14 | - | - | - | - | - | - | - | -$46.12 | -$54.64 | -$5.25 | -$8.39 | $42.91 | -$77.78 | -$39.32 | $25.07 | -$36.76 | -$81.20 | $21.98 | -$50.65 | -$83.26 | -$10.55 | -$69.14 |
| `blend_edge` | -$50.39 | -$0.16 | -$47.85 | $10.11 | $15.27 | -$42.75 | -$51.78 | -$22.09 | -$27.04 | - | - | - | - | - | - | - | -$44.85 | -$67.15 | -$13.57 | -$0.93 | $40.22 | -$81.68 | -$31.10 | $2.82 | -$13.89 | -$47.51 | $27.79 | -$59.29 | -$68.32 | -$4.13 | -$89.15 |
| `blend_obs_edge` | -$53.69 | $0.06 | -$47.64 | $10.11 | $22.69 | -$46.17 | -$51.56 | -$22.62 | -$26.93 | - | - | - | - | - | - | - | -$43.79 | -$67.57 | -$10.84 | $3.74 | $41.66 | -$71.84 | -$31.98 | $2.82 | -$10.69 | -$39.40 | $36.39 | -$64.16 | -$68.48 | -$3.91 | -$81.88 |
| `blend_safe_no` | $1.03 | -$17.23 | $0.74 | - | -$8.41 | $0.27 | -$7.57 | -$9.44 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | $0.37 | $0.27 | - | -$0.83 | $2.52 | $0.27 | - | - | - | $4.77 | $1.12 | - | - |
| `blend_maker` | -$25.40 | -$12.81 | $7.21 | $26.24 | -$13.76 | -$14.86 | -$14.74 | -$10.83 | $8.94 | - | - | - | - | - | - | - | -$5.86 | -$20.35 | -$24.12 | -$24.30 | $32.27 | -$50.56 | -$26.58 | -$4.80 | -$5.09 | -$16.51 | $9.75 | $3.84 | -$36.29 | $6.26 | -$16.97 |
| `calib_edge` | -$49.61 | $15.92 | -$42.39 | $22.75 | $21.62 | -$38.09 | -$49.64 | -$13.51 | $6.93 | - | - | - | - | - | - | - | -$23.74 | -$58.94 | -$31.48 | -$1.93 | $43.69 | -$57.28 | -$23.15 | -$6.63 | $13.38 | -$41.96 | $44.86 | -$48.53 | -$66.64 | $18.36 | -$75.51 |
| `fade_nws_edge` | $22.48 | -$57.30 | -$3.92 | -$30.34 | -$12.08 | $15.22 | -$31.53 | -$14.68 | -$2.16 | - | - | - | - | - | - | - | -$12.65 | $36.23 | -$15.76 | -$15.36 | -$94.18 | $43.58 | $1.94 | -$65.70 | -$4.06 | $23.20 | -$59.19 | -$0.25 | $52.20 | -$25.86 | $9.70 |
| `fade_blend_edge` | $11.75 | -$28.57 | $18.00 | -$43.63 | -$36.35 | $15.51 | $5.84 | -$11.86 | -$2.31 | - | - | - | - | - | - | - | -$7.46 | $41.56 | -$9.85 | -$17.31 | -$79.50 | $49.62 | $0.70 | -$40.34 | -$24.20 | -$5.58 | -$50.62 | $10.06 | $36.39 | -$34.52 | $44.60 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.27 | - | - | $1.10 | - | - | - | $0.55 | - |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | -$0.11 | - | $0.82 | $2.84 | -$0.11 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $11.72 | - | $1.60 | - | $1.31 | -$7.65 | - | - | $1.88 | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1256 | $7,780.80 | $187.18 | $526.00 (1154 bets) | 63% | 61% | - | 9.2% |
| `market_safe_no` | 1030 | $9,716.60 | $44.18 | $323.35 (947 bets) | 95% | 92% | - | 3.8% |
| `market_safe_no_97` | 1178 | $11,580.00 | $20.00 | $190.70 | 98% | 98% | - | 1.8% |
| `longshot_no` | 833 | $8,108.40 | $19.14 | $128.50 | 98% | 96% | - | 1.8% |
| `nws_edge` | 1276 | $4,056.20 | $158.88 | $318.05 (1167 bets) | 33% | 28% | 69% | 11.8% |
| `blend_edge` | 1240 | $3,770.90 | $151.31 | $296.55 (1131 bets) | 32% | 26% | 60% | 11.9% |
| `blend_obs_edge` | 1216 | $3,742.10 | $150.23 | $293.55 (1107 bets) | 32% | 26% | 59% | 11.9% |
| `blend_safe_no` | 56 | $489.40 | $3.83 | $20.65 (43 bets) | 88% | 75% | 99% | 5.0% |
| `blend_maker` | 610 | $1,910.80 | $22.62 | -$219.30 | 32% | 28% | 66% | -10.3% |
| `calib_edge` | 1022 | $2,673.50 | $114.71 | $197.80 | 27% | 23% | 39% | 11.7% |
| `fade_nws_edge` | 1015 | $7,021.10 | $129.60 | $300.40 | 70% | 68% | 28% | 6.1% |
| `fade_blend_edge` | 1018 | $7,283.40 | $122.51 | $279.85 | 73% | 71% | 39% | 5.5% |
| `live_dead_no` | 18 | $159.70 | $0.79 | $14.50 | 89% | 93% | 100% | 9.6% |
| `live_likely_yes` | 34 | $139.00 | $2.05 | $7.90 (31 bets) | 41% | 38% | - | 7.2% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 1204 placed, 610 filled, 576 expired unfilled, 18 still resting (fill rate 51% of decided orders).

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
| `blend_edge` | D-1_evening | 3240 | 0.1250 | 0.0947 | market |
| `blend_edge` | D0_morning | 3444 | 0.1173 | 0.0687 | market |
| `blend_maker` | D-1_evening | 3156 | 0.1227 | 0.0951 | market |
| `blend_maker` | D0_morning | 3156 | 0.1083 | 0.0697 | market |
| `blend_obs_edge` | D-1_evening | 3240 | 0.1250 | 0.0947 | market |
| `blend_obs_edge` | D0_morning | 3444 | 0.1091 | 0.0687 | market |
| `blend_safe_no` | D-1_evening | 3240 | 0.1250 | 0.0947 | market |
| `blend_safe_no` | D0_morning | 3444 | 0.1091 | 0.0687 | market |
| `calib_edge` | D-1_evening | 2874 | 0.1039 | 0.0954 | market |
| `calib_edge` | D0_morning | 3156 | 0.0801 | 0.0695 | market |
| `fade_blend_edge` | D-1_evening | 2874 | 0.1226 | 0.0954 | market |
| `fade_blend_edge` | D0_morning | 3156 | 0.1164 | 0.0695 | market |
| `fade_nws_edge` | D-1_evening | 2874 | 0.1366 | 0.0954 | market |
| `fade_nws_edge` | D0_morning | 3156 | 0.1321 | 0.0695 | market |
| `nws_edge` | D-1_evening | 3240 | 0.1372 | 0.0947 | market |
| `nws_edge` | D0_morning | 3444 | 0.1312 | 0.0687 | market |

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
| kalshi | 14 | 2026-12-24 | 29816 |
| forecasts | 14 | 2026-12-24 | 4154 |
| obs | 14 | 2026-12-24 | 427 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8560. Settled Kalshi markets stored: 5718.
