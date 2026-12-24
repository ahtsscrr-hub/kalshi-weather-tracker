# Kalshi weather paper-trading report
_Updated 2026-12-24 14:20 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1144 | 694 | 61% | $7,300.71 | $6,940.00 | -$360.71 | -4.9% ± 2% | 116 ($696.23) |
| `market_safe_no` | 915 | 840 | 92% | $8,673.85 | $8,400.00 | -$273.85 | -3.2% ± 1% | 116 ($1,096.37) |
| `market_safe_no_97` | 1063 | 1040 | 98% | $10,468.00 | $10,400.00 | -$68.00 | -0.6% ± 0% | 118 ($1,161.64) |
| `longshot_no` | 679 | 656 | 97% | $6,625.91 | $6,560.00 | -$65.91 | -1.0% ± 1% | 157 ($1,531.27) |
| `nws_edge` | 1167 | 316 | 27% | $3,857.54 | $3,160.00 | -$697.54 | -18.1% ± 4% | 113 ($373.75) |
| `blend_edge` | 1129 | 289 | 26% | $3,601.78 | $2,890.00 | -$711.78 | -19.8% ± 9% | 114 ($330.17) |
| `blend_obs_edge` | 1109 | 289 | 26% | $3,559.40 | $2,890.00 | -$669.40 | -18.8% ± 9% | 110 ($342.67) |
| `blend_safe_no` | 39 | 29 | 74% | $345.17 | $290.00 | -$55.17 | -16.0% ± 12% | 17 ($148.06) |
| `blend_maker` | 574 | 157 | 27% | $1,806.91 | $1,570.00 | -$236.91 | -13.1% ± 7% | 49 ($162.45) |
| `calib_edge` | 923 | 204 | 22% | $2,523.08 | $2,040.00 | -$483.08 | -19.1% ± 11% | 102 ($274.87) |
| `fade_nws_edge` | 922 | 628 | 68% | $6,499.35 | $6,280.00 | -$219.35 | -3.4% ± 2% | 97 ($680.31) |
| `fade_blend_edge` | 923 | 655 | 71% | $6,706.31 | $6,550.00 | -$156.31 | -2.3% ± 2% | 98 ($724.39) |
| `live_dead_no` | 15 | 14 | 93% | $131.59 | $140.00 | $8.41 | +6.4% ± 149% | 3 ($28.90) |
| `live_likely_yes` | 32 | 12 | 38% | $125.42 | $120.00 | -$5.42 | -4.3% ± 72% | 2 ($15.63) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 541 | 171 | 32% | $2,075.34 | $1,710.00 | -$365.34 | -17.6% ± 7% | 62 ($217.97) |
| `blend_edge / D0_morning` | 588 | 118 | 20% | $1,526.44 | $1,180.00 | -$346.44 | -22.7% ± 17% | 52 ($112.20) |
| `blend_maker / D-1_evening` | 204 | 79 | 39% | $855.53 | $790.00 | -$65.53 | -7.7% ± 8% | 18 ($71.15) |
| `blend_maker / D0_morning` | 370 | 78 | 21% | $951.38 | $780.00 | -$171.38 | -18.0% ± 9% | 31 ($91.30) |
| `blend_obs_edge / D-1_evening` | 541 | 171 | 32% | $2,075.34 | $1,710.00 | -$365.34 | -17.6% ± 7% | 62 ($217.97) |
| `blend_obs_edge / D0_morning` | 568 | 118 | 21% | $1,484.06 | $1,180.00 | -$304.06 | -20.5% ± 17% | 48 ($124.70) |
| `blend_safe_no / D-1_evening` | 23 | 17 | 74% | $209.11 | $170.00 | -$39.11 | -18.7% ± 10% | 9 ($79.58) |
| `blend_safe_no / D0_morning` | 16 | 12 | 75% | $136.06 | $120.00 | -$16.06 | -11.8% ± 26% | 8 ($68.48) |
| `calib_edge / D-1_evening` | 426 | 114 | 27% | $1,411.34 | $1,140.00 | -$271.34 | -19.2% ± 9% | 58 ($183.74) |
| `calib_edge / D0_morning` | 497 | 90 | 18% | $1,111.74 | $900.00 | -$211.74 | -19.0% ± 20% | 44 ($91.13) |
| `fade_blend_edge / D-1_evening` | 466 | 309 | 66% | $3,119.76 | $3,090.00 | -$29.76 | -1.0% ± 4% | 61 ($434.53) |
| `fade_blend_edge / D0_morning` | 457 | 346 | 76% | $3,586.55 | $3,460.00 | -$126.55 | -3.5% ± 3% | 37 ($289.86) |
| `fade_nws_edge / D-1_evening` | 464 | 298 | 64% | $3,016.34 | $2,980.00 | -$36.34 | -1.2% ± 4% | 59 ($405.02) |
| `fade_nws_edge / D0_morning` | 458 | 330 | 72% | $3,483.01 | $3,300.00 | -$183.01 | -5.3% ± 3% | 38 ($275.29) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 15 | 14 | 93% | $131.59 | $140.00 | $8.41 | +6.4% ± 149% | 3 ($28.90) |
| `live_likely_yes / D0_live` | 32 | 12 | 38% | $125.42 | $120.00 | -$5.42 | -4.3% ± 72% | 2 ($15.63) |
| `longshot_no / D-1_evening` | 374 | 360 | 96% | $3,648.79 | $3,600.00 | -$48.79 | -1.3% ± 1% | 106 ($1,035.21) |
| `longshot_no / D0_morning` | 305 | 296 | 97% | $2,977.12 | $2,960.00 | -$17.12 | -0.6% ± 1% | 51 ($496.06) |
| `market_favorite / D-1_evening` | 574 | 312 | 54% | $3,219.08 | $3,120.00 | -$99.08 | -3.1% ± 4% | 64 ($351.37) |
| `market_favorite / D0_morning` | 570 | 382 | 67% | $4,081.63 | $3,820.00 | -$261.63 | -6.4% ± 3% | 52 ($344.86) |
| `market_safe_no / D-1_evening` | 504 | 472 | 94% | $4,776.94 | $4,720.00 | -$56.94 | -1.2% ± 1% | 70 ($663.36) |
| `market_safe_no / D0_morning` | 411 | 368 | 90% | $3,896.91 | $3,680.00 | -$216.91 | -5.6% ± 2% | 46 ($433.01) |
| `market_safe_no_97 / D-1_evening` | 593 | 579 | 98% | $5,839.10 | $5,790.00 | -$49.10 | -0.8% ± 1% | 82 ($806.95) |
| `market_safe_no_97 / D0_morning` | 470 | 461 | 98% | $4,628.90 | $4,610.00 | -$18.90 | -0.4% ± 1% | 36 ($354.69) |
| `nws_edge / D-1_evening` | 567 | 183 | 32% | $2,182.27 | $1,830.00 | -$352.27 | -16.1% ± 7% | 62 ($228.02) |
| `nws_edge / D0_morning` | 600 | 133 | 22% | $1,675.27 | $1,330.00 | -$345.27 | -20.6% ± 5% | 51 ($145.73) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $38.14 | -$5.29 | -$21.01 | -$52.20 | -$29.77 | $36.03 | -$26.46 | -$30.24 | $8.53 | - | - | - | - | - | - | - | -$7.43 | -$8.93 | $18.31 | -$16.27 | -$76.36 | $43.16 | -$19.74 | -$89.46 | -$24.77 | -$1.25 | -$94.34 | -$21.13 | $17.52 | -$14.10 | $16.35 |
| `market_safe_no` | $2.77 | -$95.40 | $0.32 | $0.37 | -$10.04 | $1.35 | -$4.06 | -$20.69 | $10.91 | - | - | - | - | - | - | - | $1.74 | $9.41 | -$18.62 | -$2.14 | -$9.37 | $1.55 | -$45.90 | -$14.58 | -$14.40 | $6.48 | -$53.80 | -$34.67 | $19.09 | $18.40 | -$22.57 |
| `market_safe_no_97` | $5.76 | -$4.15 | -$11.90 | -$4.15 | -$3.34 | $6.84 | -$11.45 | -$2.08 | $6.12 | - | - | - | - | - | - | - | -$4.96 | $5.04 | -$22.98 | $5.58 | -$11.81 | -$11.90 | -$21.90 | $5.04 | $6.03 | $7.56 | -$12.44 | -$1.36 | $5.85 | $4.86 | -$2.26 |
| `longshot_no` | $7.57 | -$22.59 | -$11.61 | $7.03 | -$20.08 | $7.23 | -$4.46 | $4.60 | $6.59 | - | - | - | - | - | - | - | $5.23 | $4.93 | -$20.00 | -$1.94 | $7.40 | $7.47 | -$32.61 | $5.59 | $5.47 | $4.64 | -$22.21 | -$3.72 | $8.25 | $5.94 | -$14.63 |
| `nws_edge` | -$71.66 | $32.86 | -$27.79 | -$4.36 | -$19.38 | -$39.53 | $3.85 | -$29.56 | -$22.86 | - | - | - | - | - | - | - | -$46.12 | -$54.64 | -$3.83 | -$13.35 | $24.80 | -$79.72 | -$36.20 | $26.19 | -$36.76 | -$81.20 | $20.78 | -$63.82 | -$83.26 | -$10.55 | -$81.43 |
| `blend_edge` | -$47.41 | -$1.88 | -$52.53 | $6.36 | $12.06 | -$33.09 | -$51.78 | -$25.28 | -$36.90 | - | - | - | - | - | - | - | -$44.85 | -$67.15 | -$16.59 | -$9.94 | $39.25 | -$83.62 | -$35.51 | $10.70 | -$13.89 | -$47.51 | $32.23 | -$73.30 | -$68.32 | -$4.13 | -$98.70 |
| `blend_obs_edge` | -$50.71 | -$1.66 | -$52.32 | $6.36 | $19.48 | -$36.51 | -$51.56 | -$25.28 | -$36.79 | - | - | - | - | - | - | - | -$43.79 | -$67.57 | -$13.86 | -$5.27 | $40.69 | -$73.78 | -$36.39 | $10.70 | -$10.69 | -$39.40 | $40.83 | -$78.06 | -$68.48 | -$3.91 | -$91.43 |
| `blend_safe_no` | $1.03 | -$17.23 | $0.74 | - | -$7.95 | $0.27 | -$7.57 | -$9.44 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | $0.37 | $0.27 | - | -$0.56 | $2.52 | $0.27 | - | - | - | -$4.77 | $1.12 | - | - |
| `blend_maker` | -$30.14 | -$13.02 | $3.84 | $29.37 | -$14.48 | -$14.97 | -$14.74 | -$11.34 | $7.92 | - | - | - | - | - | - | - | -$5.86 | -$20.35 | -$32.11 | -$27.14 | $32.27 | -$45.82 | -$30.12 | $0.35 | -$5.09 | -$16.51 | $15.29 | -$1.51 | -$36.29 | $6.26 | -$12.72 |
| `calib_edge` | -$50.00 | $14.20 | -$47.07 | $19.00 | $18.41 | -$38.95 | -$49.64 | -$13.62 | -$2.93 | - | - | - | - | - | - | - | -$23.74 | -$58.94 | -$38.82 | -$10.94 | $42.83 | -$53.98 | -$27.56 | -$3.49 | $13.38 | -$41.96 | $49.30 | -$54.44 | -$66.64 | $18.36 | -$75.84 |
| `fade_nws_edge` | $25.39 | -$57.12 | -$2.81 | -$30.00 | -$11.16 | $4.45 | -$31.53 | -$9.05 | -$0.48 | - | - | - | - | - | - | - | -$12.65 | $36.23 | -$21.69 | -$11.97 | -$81.53 | $43.98 | -$1.83 | -$70.17 | -$4.06 | $23.20 | -$58.83 | $11.28 | $52.20 | -$25.86 | $14.66 |
| `fade_blend_edge` | $6.37 | -$28.01 | $21.07 | -$44.07 | -$35.43 | $1.79 | $5.84 | -$10.48 | $4.45 | - | - | - | - | - | - | - | -$7.46 | $41.56 | -$10.81 | -$10.28 | -$80.93 | $50.02 | $4.04 | -$50.54 | -$24.20 | -$5.58 | -$56.23 | $21.68 | $36.39 | -$34.52 | $49.02 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.27 | - | - | $1.10 | - | - | - | $0.55 | - |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | -$0.11 | - | $0.82 | $2.84 | -$0.11 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | - | $1.49 | - | $1.31 | -$7.76 | - | - | $1.88 | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1260 | $7,809.30 | $187.64 | $528.05 (1158 bets) | 63% | 61% | - | 9.2% |
| `market_safe_no` | 1031 | $9,726.00 | $44.22 | $323.85 (948 bets) | 95% | 92% | - | 3.8% |
| `market_safe_no_97` | 1181 | $11,609.60 | $20.04 | $190.90 | 98% | 98% | - | 1.8% |
| `longshot_no` | 836 | $8,138.00 | $19.18 | $128.70 | 98% | 97% | - | 1.8% |
| `nws_edge` | 1280 | $4,071.80 | $159.49 | $320.10 (1171 bets) | 33% | 27% | 69% | 11.8% |
| `blend_edge` | 1243 | $3,780.20 | $151.75 | $298.45 (1134 bets) | 32% | 26% | 60% | 11.9% |
| `blend_obs_edge` | 1219 | $3,751.40 | $150.67 | $295.45 (1110 bets) | 32% | 26% | 59% | 11.9% |
| `blend_safe_no` | 56 | $489.40 | $3.83 | $20.65 (43 bets) | 88% | 74% | 99% | 5.0% |
| `blend_maker` | 613 | $1,915.00 | $22.69 | -$219.65 | 32% | 27% | 66% | -10.3% |
| `calib_edge` | 1025 | $2,682.80 | $115.15 | $199.70 | 27% | 22% | 39% | 11.7% |
| `fade_nws_edge` | 1019 | $7,049.60 | $130.06 | $302.45 | 70% | 68% | 28% | 6.1% |
| `fade_blend_edge` | 1021 | $7,307.90 | $122.80 | $281.75 | 73% | 71% | 39% | 5.5% |
| `live_dead_no` | 18 | $159.70 | $0.79 | $14.50 | 89% | 93% | 100% | 9.6% |
| `live_likely_yes` | 34 | $139.00 | $2.05 | $7.90 (31 bets) | 41% | 38% | - | 7.2% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 1208 placed, 613 filled, 585 expired unfilled, 10 still resting (fill rate 51% of decided orders).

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
| `blend_edge` | D-1_evening | 3444 | 0.1253 | 0.0953 | market |
| `blend_edge` | D0_morning | 3648 | 0.1179 | 0.0682 | market |
| `blend_maker` | D-1_evening | 3360 | 0.1232 | 0.0957 | market |
| `blend_maker` | D0_morning | 3360 | 0.1090 | 0.0691 | market |
| `blend_obs_edge` | D-1_evening | 3444 | 0.1253 | 0.0953 | market |
| `blend_obs_edge` | D0_morning | 3648 | 0.1097 | 0.0682 | market |
| `blend_safe_no` | D-1_evening | 3444 | 0.1253 | 0.0953 | market |
| `blend_safe_no` | D0_morning | 3648 | 0.1097 | 0.0682 | market |
| `calib_edge` | D-1_evening | 3078 | 0.1045 | 0.0961 | market |
| `calib_edge` | D0_morning | 3360 | 0.0800 | 0.0689 | market |
| `fade_blend_edge` | D-1_evening | 3078 | 0.1231 | 0.0961 | market |
| `fade_blend_edge` | D0_morning | 3360 | 0.1171 | 0.0689 | market |
| `fade_nws_edge` | D-1_evening | 3078 | 0.1398 | 0.0961 | market |
| `fade_nws_edge` | D0_morning | 3360 | 0.1354 | 0.0689 | market |
| `nws_edge` | D-1_evening | 3444 | 0.1401 | 0.0953 | market |
| `nws_edge` | D0_morning | 3648 | 0.1343 | 0.0682 | market |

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
| kalshi | 14 | 2026-12-24 | 31922 |
| forecasts | 14 | 2026-12-24 | 4584 |
| obs | 14 | 2026-12-24 | 466 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8563. Settled Kalshi markets stored: 6018.
