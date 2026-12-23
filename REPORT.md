# Kalshi weather paper-trading report
_Updated 2026-12-23 15:01 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1058 | 644 | 61% | $6,790.15 | $6,440.00 | -$350.15 | -5.2% ± 3% | 118 ($709.01) |
| `market_safe_no` | 830 | 763 | 92% | $7,871.66 | $7,630.00 | -$241.66 | -3.1% ± 1% | 112 ($1,056.84) |
| `market_safe_no_97` | 983 | 960 | 98% | $9,680.87 | $9,600.00 | -$80.87 | -0.8% ± 0% | 103 ($1,013.26) |
| `longshot_no` | 569 | 547 | 96% | $5,556.03 | $5,470.00 | -$86.03 | -1.5% ± 1% | 143 ($1,390.83) |
| `nws_edge` | 1076 | 300 | 28% | $3,569.47 | $3,000.00 | -$569.47 | -16.0% ± 5% | 123 ($404.13) |
| `blend_edge` | 1044 | 273 | 26% | $3,348.04 | $2,730.00 | -$618.04 | -18.5% ± 10% | 117 ($334.72) |
| `blend_obs_edge` | 1026 | 273 | 27% | $3,301.74 | $2,730.00 | -$571.74 | -17.3% ± 10% | 114 ($346.62) |
| `blend_safe_no` | 35 | 26 | 74% | $307.48 | $260.00 | -$47.48 | -15.4% ± 13% | 11 ($96.11) |
| `blend_maker` | 537 | 149 | 28% | $1,702.22 | $1,490.00 | -$212.22 | -12.5% ± 7% | 57 ($165.13) |
| `calib_edge` | 850 | 195 | 23% | $2,343.00 | $1,950.00 | -$393.00 | -16.8% ± 12% | 99 ($239.46) |
| `fade_nws_edge` | 848 | 570 | 67% | $5,979.46 | $5,700.00 | -$279.46 | -4.7% ± 3% | 102 ($715.30) |
| `fade_blend_edge` | 850 | 598 | 70% | $6,166.31 | $5,980.00 | -$186.31 | -3.0% ± 2% | 100 ($750.36) |
| `live_dead_no` | 14 | 13 | 93% | $122.24 | $130.00 | $7.76 | +6.3% ± 159% | 1 ($9.35) |
| `live_likely_yes` | 28 | 10 | 36% | $108.11 | $100.00 | -$8.11 | -7.5% ± 82% | 2 ($8.23) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 501 | 160 | 32% | $1,917.34 | $1,600.00 | -$317.34 | -16.6% ± 7% | 56 ($211.92) |
| `blend_edge / D0_morning` | 543 | 113 | 21% | $1,430.70 | $1,130.00 | -$300.70 | -21.0% ± 18% | 61 ($122.80) |
| `blend_maker / D-1_evening` | 187 | 73 | 39% | $792.58 | $730.00 | -$62.58 | -7.9% ± 9% | 18 ($66.90) |
| `blend_maker / D0_morning` | 350 | 76 | 22% | $909.64 | $760.00 | -$149.64 | -16.5% ± 10% | 39 ($98.23) |
| `blend_obs_edge / D-1_evening` | 501 | 160 | 32% | $1,917.34 | $1,600.00 | -$317.34 | -16.6% ± 7% | 56 ($211.92) |
| `blend_obs_edge / D0_morning` | 525 | 113 | 22% | $1,384.40 | $1,130.00 | -$254.40 | -18.4% ± 19% | 58 ($134.70) |
| `blend_safe_no / D-1_evening` | 20 | 14 | 70% | $180.96 | $140.00 | -$40.96 | -22.6% ± 11% | 6 ($52.11) |
| `blend_safe_no / D0_morning` | 15 | 12 | 80% | $126.52 | $120.00 | -$6.52 | -5.2% ± 27% | 5 ($44.00) |
| `calib_edge / D-1_evening` | 394 | 109 | 28% | $1,314.33 | $1,090.00 | -$224.33 | -17.1% ± 10% | 45 ($135.36) |
| `calib_edge / D0_morning` | 456 | 86 | 19% | $1,028.67 | $860.00 | -$168.67 | -16.4% ± 22% | 54 ($104.10) |
| `fade_blend_edge / D-1_evening` | 427 | 281 | 66% | $2,858.59 | $2,810.00 | -$48.59 | -1.7% ± 4% | 54 ($370.70) |
| `fade_blend_edge / D0_morning` | 423 | 317 | 75% | $3,307.72 | $3,170.00 | -$137.72 | -4.2% ± 3% | 46 ($379.66) |
| `fade_nws_edge / D-1_evening` | 423 | 267 | 63% | $2,738.40 | $2,670.00 | -$68.40 | -2.5% ± 4% | 56 ($372.81) |
| `fade_nws_edge / D0_morning` | 425 | 303 | 71% | $3,241.06 | $3,030.00 | -$211.06 | -6.5% ± 3% | 46 ($342.49) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 14 | 13 | 93% | $122.24 | $130.00 | $7.76 | +6.3% ± 159% | 1 ($9.35) |
| `live_likely_yes / D0_live` | 28 | 10 | 36% | $108.11 | $100.00 | -$8.11 | -7.5% ± 82% | 2 ($8.23) |
| `longshot_no / D-1_evening` | 304 | 291 | 96% | $2,967.25 | $2,910.00 | -$57.25 | -1.9% ± 1% | 89 ($866.90) |
| `longshot_no / D0_morning` | 265 | 256 | 97% | $2,588.78 | $2,560.00 | -$28.78 | -1.1% ± 1% | 54 ($523.93) |
| `market_favorite / D-1_evening` | 528 | 290 | 55% | $2,971.53 | $2,900.00 | -$71.53 | -2.4% ± 4% | 62 ($337.60) |
| `market_favorite / D0_morning` | 530 | 354 | 67% | $3,818.62 | $3,540.00 | -$278.62 | -7.3% ± 3% | 56 ($371.41) |
| `market_safe_no / D-1_evening` | 455 | 428 | 94% | $4,314.77 | $4,280.00 | -$34.77 | -0.8% ± 1% | 66 ($622.75) |
| `market_safe_no / D0_morning` | 375 | 335 | 89% | $3,556.89 | $3,350.00 | -$206.89 | -5.8% ± 2% | 46 ($434.09) |
| `market_safe_no_97 / D-1_evening` | 541 | 527 | 97% | $5,327.56 | $5,270.00 | -$57.56 | -1.1% ± 1% | 66 ($649.02) |
| `market_safe_no_97 / D0_morning` | 442 | 433 | 98% | $4,353.31 | $4,330.00 | -$23.31 | -0.5% ± 1% | 37 ($364.24) |
| `nws_edge / D-1_evening` | 521 | 173 | 33% | $2,017.20 | $1,730.00 | -$287.20 | -14.2% ± 8% | 62 ($235.19) |
| `nws_edge / D0_morning` | 555 | 127 | 23% | $1,552.27 | $1,270.00 | -$282.27 | -18.2% ± 5% | 61 ($168.94) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $20.10 | $5.40 | -$28.06 | -$65.25 | -$34.53 | $41.07 | -$33.34 | -$35.47 | $13.71 | - | - | - | - | - | - | - | -$22.41 | -$3.91 | $14.34 | -$19.64 | -$69.10 | $47.73 | -$13.92 | -$74.78 | -$28.72 | -$8.43 | -$79.71 | -$8.00 | $20.04 | $1.34 | $11.39 |
| `market_safe_no` | $0.74 | -$78.08 | -$1.80 | -$3.80 | -$12.83 | $8.29 | -$4.52 | -$13.01 | $9.62 | - | - | - | - | - | - | - | $1.74 | $9.04 | -$19.92 | $5.54 | -$11.60 | -$1.68 | -$47.00 | -$17.73 | -$15.05 | $5.10 | -$44.73 | -$19.28 | $17.52 | $16.01 | -$24.23 |
| `market_safe_no_97` | $5.04 | -$4.60 | -$12.62 | -$4.60 | -$3.79 | $6.57 | -$11.45 | -$2.80 | $5.76 | - | - | - | - | - | - | - | -$5.23 | $4.59 | -$23.43 | $5.22 | -$12.17 | -$12.71 | -$22.53 | $4.68 | $5.76 | $6.93 | -$13.16 | -$2.89 | $5.40 | $4.05 | -$2.89 |
| `longshot_no` | $6.85 | -$24.52 | -$12.98 | $4.91 | -$23.32 | $5.48 | -$4.92 | $3.88 | $5.86 | - | - | - | - | - | - | - | $4.96 | $4.11 | -$20.82 | -$2.95 | $6.30 | $5.83 | -$34.07 | $3.93 | $5.20 | $3.91 | -$22.93 | $4.46 | $6.50 | $4.02 | -$15.72 |
| `nws_edge` | -$65.82 | $34.69 | -$24.21 | -$2.68 | -$16.70 | -$47.10 | $12.60 | -$20.21 | -$19.14 | - | - | - | - | - | - | - | -$34.11 | -$45.76 | -$5.25 | -$8.39 | $42.91 | -$77.78 | -$39.32 | $25.07 | -$31.07 | -$67.89 | $21.98 | -$50.65 | -$60.83 | -$20.67 | -$69.14 |
| `blend_edge` | -$50.39 | -$0.16 | -$47.85 | $10.11 | $15.27 | -$42.75 | -$43.03 | -$22.09 | -$27.04 | - | - | - | - | - | - | - | -$32.84 | -$55.19 | -$13.57 | -$0.93 | $40.22 | -$81.68 | -$31.10 | $2.82 | -$11.23 | -$34.20 | $27.79 | -$59.29 | -$51.56 | -$20.20 | -$89.15 |
| `blend_obs_edge` | -$53.69 | $0.06 | -$47.64 | $10.11 | $22.69 | -$46.17 | -$42.81 | -$22.62 | -$26.93 | - | - | - | - | - | - | - | -$31.78 | -$55.61 | -$10.84 | $3.74 | $41.66 | -$71.84 | -$31.98 | $2.82 | -$8.03 | -$26.09 | $36.39 | -$64.16 | -$47.05 | -$20.09 | -$81.88 |
| `blend_safe_no` | $1.03 | -$17.23 | $0.74 | - | -$8.41 | $0.27 | -$7.57 | -$9.44 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | $0.37 | $0.27 | - | -$0.83 | $2.52 | $0.27 | - | - | - | $4.77 | - | - | - |
| `blend_maker` | -$25.40 | -$12.81 | $7.21 | $26.24 | -$13.76 | -$14.86 | -$14.74 | -$10.83 | $8.94 | - | - | - | - | - | - | - | -$0.69 | -$8.86 | -$24.12 | -$24.30 | $32.27 | -$50.56 | -$26.58 | -$4.80 | -$2.85 | -$14.48 | $9.75 | $3.84 | -$30.34 | -$3.52 | -$16.97 |
| `calib_edge` | -$49.61 | $15.92 | -$42.39 | $22.75 | $21.62 | -$38.09 | -$40.89 | -$13.51 | $6.93 | - | - | - | - | - | - | - | -$11.73 | -$50.07 | -$31.48 | -$1.93 | $43.69 | -$57.28 | -$23.15 | -$6.63 | $13.71 | -$28.65 | $44.86 | -$48.53 | -$45.21 | $2.18 | -$75.51 |
| `fade_nws_edge` | $22.48 | -$57.30 | -$3.92 | -$30.34 | -$12.08 | $15.22 | -$38.41 | -$14.68 | -$2.16 | - | - | - | - | - | - | - | -$21.70 | $31.15 | -$15.76 | -$15.36 | -$94.18 | $43.58 | $1.94 | -$65.70 | -$8.01 | $16.02 | -$59.19 | -$0.25 | $33.90 | -$14.41 | $9.70 |
| `fade_blend_edge` | $11.75 | -$28.57 | $18.00 | -$43.63 | -$36.35 | $15.51 | -$1.04 | -$11.86 | -$2.31 | - | - | - | - | - | - | - | -$16.51 | $33.67 | -$9.85 | -$17.31 | -$79.50 | $49.62 | $0.70 | -$40.34 | -$26.17 | -$12.76 | -$50.62 | $10.06 | $23.41 | -$16.81 | $44.60 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.27 | - | - | $0.45 | - | - | - | $0.55 | - |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | -$0.11 | - | $0.82 | $2.84 | -$0.11 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $11.72 | - | $1.60 | - | $1.31 | -$7.65 | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1176 | $7,324.60 | $174.56 | $485.15 (1074 bets) | 64% | 61% | - | 9.0% |
| `market_safe_no` | 942 | $8,888.20 | $40.30 | $275.90 (859 bets) | 95% | 92% | - | 3.6% |
| `market_safe_no_97` | 1086 | $10,675.70 | $18.43 | $168.60 | 98% | 98% | - | 1.8% |
| `longshot_no` | 712 | $6,930.50 | $16.36 | $105.80 | 98% | 96% | - | 1.8% |
| `nws_edge` | 1199 | $3,823.80 | $149.80 | $303.00 (1090 bets) | 33% | 28% | 69% | 11.8% |
| `blend_edge` | 1161 | $3,540.60 | $142.16 | $280.90 (1052 bets) | 32% | 26% | 61% | 11.9% |
| `blend_obs_edge` | 1140 | $3,507.40 | $140.96 | $277.10 (1031 bets) | 32% | 27% | 59% | 11.9% |
| `blend_safe_no` | 46 | $400.40 | $3.19 | $15.50 (33 bets) | 88% | 74% | 98% | 4.7% |
| `blend_maker` | 575 | $1,788.80 | $21.26 | -$206.30 | 31% | 28% | 66% | -10.3% |
| `calib_edge` | 949 | $2,476.20 | $106.26 | $183.25 | 27% | 23% | 39% | 11.7% |
| `fade_nws_edge` | 950 | $6,573.40 | $121.36 | $286.05 | 70% | 67% | 29% | 6.2% |
| `fade_blend_edge` | 950 | $6,802.40 | $114.27 | $264.85 | 73% | 70% | 39% | 5.6% |
| `live_dead_no` | 15 | $130.90 | $0.69 | $10.60 | 88% | 93% | 100% | 8.6% |
| `live_likely_yes` | 30 | $114.60 | $1.74 | $7.20 (27 bets) | 39% | 36% | - | 7.8% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 1124 placed, 575 filled, 530 expired unfilled, 19 still resting (fill rate 52% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.2 | +1.5 | +2.2 | +1.7 |
| CHI | +1.2 | +0.8 | +0.3 | -0.1 |
| MIA | +1.6 | +1.0 | +1.1 | +0.9 |
| AUS | +1.6 | +1.4 | -2.9 | -3.5 |
| DEN | +1.3 | +1.6 | -1.7 | -3.1 |
| LAX | +0.7 | +0.9 | +2.7 | +2.6 |
| PHL | +1.8 | +1.1 | +0.9 | -0.2 |
| HOU | +1.2 | +0.5 | +0.1 | -0.2 |
| DAL | +2.2 | +1.8 | +0.2 | -0.2 |
| PHX | +1.3 | +0.8 | +4.1 | +3.7 |
| SAN | +0.2 | -0.0 | -0.1 | -0.9 |
| SEA | +1.3 | +1.0 | +0.1 | +0.3 |
| SFO | +0.9 | +0.5 | +0.5 | +0.2 |
| ATL | +1.7 | +1.7 | +0.3 | +0.0 |
| BOS | +1.5 | +1.3 | +1.2 | +1.2 |
| DCA | +1.5 | +1.2 | +1.0 | +0.4 |
| LAS | +0.6 | +0.5 | +2.2 | +1.4 |
| MSP | +1.6 | +0.8 | +0.5 | +0.3 |
| MSY | +1.3 | +1.2 | -0.7 | -0.8 |
| OKC | +1.1 | +0.8 | -1.9 | -2.3 |
| SAT | +1.3 | +0.8 | -0.7 | -1.4 |
| EWR | +1.8 | +1.4 | +0.7 | +0.6 |
| SDF | +1.5 | +1.4 | +0.1 | -0.6 |
| TTN | +1.6 | +1.0 | -0.6 | -0.4 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 542 | 1.16 | -0.06 | 54% |
| blend_edge (bias-corrected) | D-1_evening | 542 | 1.76 | -0.01 | 38% |
| nws_hourly | D-1_evening | 542 | 1.92 | +0.03 | 16% |
| om_nbm | D-1_evening | 542 | 2.02 | +0.08 | 31% |
| nws_grid | D-1_evening | 542 | 2.20 | -0.15 | 17% |
| nws_text | D-1_evening | 542 | 2.20 | -0.15 | 17% |
| nws_edge (bias-corrected) | D-1_evening | 542 | 2.32 | +0.26 | 30% |
| om_icon | D-1_evening | 542 | 2.42 | +0.37 | 26% |
| om_hrrr | D-1_evening | 542 | 2.78 | +0.96 | 22% |
| om_best | D-1_evening | 542 | 2.78 | +0.96 | 23% |
| om_gfs | D-1_evening | 542 | 2.78 | +0.96 | 23% |
| om_ecmwf | D-1_evening | 542 | 2.97 | +0.68 | 18% |
| om_gem | D-1_evening | 542 | 3.60 | +2.46 | 22% |
| market (price-implied) | D0_morning | 576 | 0.90 | +0.03 | 69% |
| blend_edge (bias-corrected) | D0_morning | 576 | 1.55 | +0.08 | 45% |
| om_nbm | D0_morning | 576 | 1.91 | -0.43 | 38% |
| nws_grid | D0_morning | 576 | 2.04 | -0.29 | 19% |
| nws_text | D0_morning | 576 | 2.05 | -0.29 | 19% |
| nws_edge (bias-corrected) | D0_morning | 576 | 2.08 | +0.00 | 32% |
| om_icon | D0_morning | 576 | 2.13 | +0.25 | 29% |
| om_best | D0_morning | 576 | 2.18 | +0.74 | 29% |
| om_gfs | D0_morning | 576 | 2.18 | +0.74 | 29% |
| om_hrrr | D0_morning | 576 | 2.18 | +0.74 | 29% |
| om_ecmwf | D0_morning | 576 | 2.84 | +0.36 | 21% |
| om_gem | D0_morning | 576 | 3.27 | +2.30 | 23% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 3168 | 0.1251 | 0.0952 | market |
| `blend_edge` | D0_morning | 3372 | 0.1177 | 0.0691 | market |
| `blend_maker` | D-1_evening | 3084 | 0.1228 | 0.0956 | market |
| `blend_maker` | D0_morning | 3084 | 0.1085 | 0.0702 | market |
| `blend_obs_edge` | D-1_evening | 3168 | 0.1251 | 0.0952 | market |
| `blend_obs_edge` | D0_morning | 3372 | 0.1093 | 0.0691 | market |
| `blend_safe_no` | D-1_evening | 3168 | 0.1251 | 0.0952 | market |
| `blend_safe_no` | D0_morning | 3372 | 0.1093 | 0.0691 | market |
| `calib_edge` | D-1_evening | 2802 | 0.1043 | 0.0960 | market |
| `calib_edge` | D0_morning | 3084 | 0.0804 | 0.0699 | market |
| `fade_blend_edge` | D-1_evening | 2802 | 0.1227 | 0.0960 | market |
| `fade_blend_edge` | D0_morning | 3084 | 0.1169 | 0.0699 | market |
| `fade_nws_edge` | D-1_evening | 2802 | 0.1366 | 0.0960 | market |
| `fade_nws_edge` | D0_morning | 3084 | 0.1320 | 0.0699 | market |
| `nws_edge` | D-1_evening | 3168 | 0.1373 | 0.0952 | market |
| `nws_edge` | D0_morning | 3372 | 0.1311 | 0.0691 | market |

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
| kalshi | 13 | 2026-12-23 | 38336 |
| forecasts | 13 | 2026-12-23 | 4781 |
| obs | 13 | 2026-12-23 | 443 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8539. Settled Kalshi markets stored: 5610.
