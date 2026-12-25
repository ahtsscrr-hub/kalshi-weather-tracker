# Kalshi weather paper-trading report
_Updated 2026-12-25 14:04 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1232 | 750 | 61% | $7,845.22 | $7,500.00 | -$345.22 | -4.4% ± 2% | 121 ($733.00) |
| `market_safe_no` | 1002 | 923 | 92% | $9,496.22 | $9,230.00 | -$266.22 | -2.8% ± 1% | 99 ($933.99) |
| `market_safe_no_97` | 1148 | 1122 | 98% | $11,304.77 | $11,220.00 | -$84.77 | -0.7% ± 0% | 143 ($1,409.93) |
| `longshot_no` | 798 | 772 | 97% | $7,784.71 | $7,720.00 | -$64.71 | -0.8% ± 1% | 176 ($1,723.07) |
| `nws_edge` | 1252 | 336 | 27% | $4,148.60 | $3,360.00 | -$788.60 | -19.0% ± 4% | 123 ($355.02) |
| `blend_edge` | 1216 | 303 | 25% | $3,831.29 | $3,030.00 | -$801.29 | -20.9% ± 9% | 120 ($360.80) |
| `blend_obs_edge` | 1192 | 303 | 25% | $3,794.56 | $3,030.00 | -$764.56 | -20.1% ± 9% | 120 ($363.70) |
| `blend_safe_no` | 43 | 32 | 74% | $381.90 | $320.00 | -$61.90 | -16.2% ± 11% | 15 ($129.94) |
| `blend_maker` | 607 | 163 | 27% | $1,906.92 | $1,630.00 | -$276.92 | -14.5% ± 6% | 52 ($157.10) |
| `calib_edge` | 1000 | 215 | 22% | $2,712.16 | $2,150.00 | -$562.16 | -20.7% ± 11% | 107 ($264.00) |
| `fade_nws_edge` | 993 | 679 | 68% | $6,979.49 | $6,790.00 | -$189.49 | -2.7% ± 2% | 97 ($705.29) |
| `fade_blend_edge` | 996 | 714 | 72% | $7,258.21 | $7,140.00 | -$118.21 | -1.6% ± 2% | 104 ($763.56) |
| `live_dead_no` | 17 | 16 | 94% | $149.72 | $160.00 | $10.28 | +6.9% ± 131% | 2 ($19.36) |
| `live_likely_yes` | 36 | 15 | 42% | $149.94 | $150.00 | $0.06 | +0.0% ± 64% | 0 ($0.00) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 584 | 178 | 30% | $2,215.82 | $1,780.00 | -$435.82 | -19.7% ± 6% | 65 ($244.51) |
| `blend_edge / D0_morning` | 632 | 125 | 20% | $1,615.47 | $1,250.00 | -$365.47 | -22.6% ± 16% | 55 ($116.29) |
| `blend_maker / D-1_evening` | 216 | 80 | 37% | $894.09 | $800.00 | -$94.09 | -10.5% ± 8% | 18 ($82.12) |
| `blend_maker / D0_morning` | 391 | 83 | 21% | $1,012.83 | $830.00 | -$182.83 | -18.1% ± 9% | 34 ($74.98) |
| `blend_obs_edge / D-1_evening` | 584 | 178 | 30% | $2,215.82 | $1,780.00 | -$435.82 | -19.7% ± 6% | 65 ($244.51) |
| `blend_obs_edge / D0_morning` | 608 | 125 | 21% | $1,578.74 | $1,250.00 | -$328.74 | -20.8% ± 16% | 55 ($119.19) |
| `blend_safe_no / D-1_evening` | 25 | 18 | 72% | $227.14 | $180.00 | -$47.14 | -20.8% ± 10% | 8 ($71.09) |
| `blend_safe_no / D0_morning` | 18 | 14 | 78% | $154.76 | $140.00 | -$14.76 | -9.5% ± 23% | 7 ($58.85) |
| `calib_edge / D-1_evening` | 467 | 119 | 25% | $1,532.46 | $1,190.00 | -$342.46 | -22.3% ± 9% | 56 ($172.66) |
| `calib_edge / D0_morning` | 533 | 96 | 18% | $1,179.70 | $960.00 | -$219.70 | -18.6% ± 19% | 51 ($91.34) |
| `fade_blend_edge / D-1_evening` | 509 | 345 | 68% | $3,437.54 | $3,450.00 | $12.46 | +0.4% ± 4% | 61 ($414.33) |
| `fade_blend_edge / D0_morning` | 487 | 369 | 76% | $3,820.67 | $3,690.00 | -$130.67 | -3.4% ± 3% | 43 ($349.23) |
| `fade_nws_edge / D-1_evening` | 505 | 327 | 65% | $3,281.76 | $3,270.00 | -$11.76 | -0.4% ± 4% | 58 ($411.38) |
| `fade_nws_edge / D0_morning` | 488 | 352 | 72% | $3,697.73 | $3,520.00 | -$177.73 | -4.8% ± 3% | 39 ($293.91) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 17 | 16 | 94% | $149.72 | $160.00 | $10.28 | +6.9% ± 131% | 2 ($19.36) |
| `live_likely_yes / D0_live` | 36 | 15 | 42% | $149.94 | $150.00 | $0.06 | +0.0% ± 64% | 0 ($0.00) |
| `longshot_no / D-1_evening` | 449 | 434 | 97% | $4,380.36 | $4,340.00 | -$40.36 | -0.9% ± 1% | 123 ($1,203.65) |
| `longshot_no / D0_morning` | 349 | 338 | 97% | $3,404.35 | $3,380.00 | -$24.35 | -0.7% ± 1% | 53 ($519.42) |
| `market_favorite / D-1_evening` | 619 | 340 | 55% | $3,474.75 | $3,400.00 | -$74.75 | -2.2% ± 4% | 67 ($356.29) |
| `market_favorite / D0_morning` | 613 | 410 | 67% | $4,370.47 | $4,100.00 | -$270.47 | -6.2% ± 3% | 54 ($376.71) |
| `market_safe_no / D-1_evening` | 553 | 520 | 94% | $5,241.75 | $5,200.00 | -$41.75 | -0.8% ± 1% | 67 ($633.95) |
| `market_safe_no / D0_morning` | 449 | 403 | 90% | $4,254.47 | $4,030.00 | -$224.47 | -5.3% ± 2% | 32 ($300.04) |
| `market_safe_no_97 / D-1_evening` | 649 | 634 | 98% | $6,390.01 | $6,340.00 | -$50.01 | -0.8% ± 1% | 98 ($966.05) |
| `market_safe_no_97 / D0_morning` | 499 | 488 | 98% | $4,914.76 | $4,880.00 | -$34.76 | -0.7% ± 1% | 45 ($443.88) |
| `nws_edge / D-1_evening` | 610 | 195 | 32% | $2,356.81 | $1,950.00 | -$406.81 | -17.3% ± 7% | 67 ($217.84) |
| `nws_edge / D0_morning` | 642 | 141 | 22% | $1,791.79 | $1,410.00 | -$381.79 | -21.3% ± 5% | 56 ($137.18) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $43.66 | -$5.55 | -$20.21 | -$51.30 | -$34.03 | $47.94 | -$25.25 | -$42.97 | $22.98 | - | - | - | - | - | - | - | -$3.33 | $4.32 | $4.78 | -$33.16 | -$64.46 | $43.10 | -$26.20 | -$69.66 | -$29.94 | -$11.64 | -$99.44 | -$23.12 | $12.10 | -$1.41 | $17.57 |
| `market_safe_no` | $5.45 | -$93.55 | $2.64 | $1.57 | -$8.58 | $3.29 | -$1.86 | -$20.42 | $11.75 | - | - | - | - | - | - | - | $3.50 | $11.72 | -$13.88 | -$7.88 | -$8.26 | $2.01 | -$53.41 | -$11.62 | -$12.65 | $8.80 | -$62.50 | -$41.71 | $19.93 | $19.89 | -$20.45 |
| `market_safe_no_97` | $6.57 | -$4.15 | -$11.45 | -$3.34 | -$2.71 | $7.74 | -$10.46 | -$1.45 | $6.66 | - | - | - | - | - | - | - | -$4.69 | $5.49 | -$32.44 | $6.12 | -$11.54 | -$11.72 | -$41.45 | $5.76 | $6.30 | $8.01 | -$11.81 | -$0.37 | $6.48 | $5.04 | -$1.36 |
| `longshot_no` | $8.94 | -$21.48 | -$10.51 | $8.40 | -$18.53 | $9.80 | -$2.73 | $5.23 | $7.13 | - | - | - | - | - | - | - | $6.33 | $6.95 | -$28.44 | -$1.40 | $8.13 | $8.11 | -$50.59 | $7.61 | $7.22 | $5.09 | -$21.39 | -$2.26 | $8.88 | $6.68 | -$11.88 |
| `nws_edge` | -$73.59 | $31.90 | -$33.68 | -$9.98 | -$23.90 | -$42.50 | $8.83 | -$18.61 | -$35.26 | - | - | - | - | - | - | - | -$63.35 | -$61.31 | $3.98 | -$10.81 | $12.49 | -$80.68 | -$38.22 | $15.78 | -$48.04 | -$72.90 | $14.44 | -$68.10 | -$84.68 | -$24.69 | -$85.72 |
| `blend_edge` | -$50.40 | -$8.01 | -$55.20 | -$1.79 | $12.27 | -$40.75 | -$51.25 | -$14.33 | -$49.30 | - | - | - | - | - | - | - | -$62.08 | -$77.82 | -$8.78 | -$7.40 | $26.94 | -$84.58 | -$37.31 | $0.29 | -$17.21 | -$38.99 | $22.46 | -$81.64 | -$69.23 | -$13.00 | -$94.18 |
| `blend_obs_edge` | -$53.70 | -$7.79 | -$54.88 | -$3.06 | $18.42 | -$44.17 | -$54.17 | -$14.33 | -$49.19 | - | - | - | - | - | - | - | -$61.02 | -$78.24 | -$6.05 | -$2.62 | $28.38 | -$74.74 | -$38.19 | $4.83 | -$14.01 | -$30.88 | $31.17 | -$86.40 | -$74.34 | -$12.67 | -$86.91 |
| `blend_safe_no` | $1.03 | -$17.23 | $0.74 | - | -$7.95 | $0.27 | -$7.57 | -$9.44 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | -$6.73 | $0.27 | - | -$0.56 | $2.52 | $0.64 | - | - | - | -$4.77 | $1.12 | - | - |
| `blend_maker` | -$30.65 | -$18.58 | $3.84 | $21.97 | -$23.88 | -$15.89 | -$19.20 | $0.97 | $5.18 | - | - | - | - | - | - | - | -$5.86 | -$28.55 | -$27.79 | -$27.14 | $25.58 | -$46.22 | -$30.12 | -$0.27 | -$9.14 | -$17.12 | $11.14 | -$1.51 | -$30.94 | -$0.02 | -$12.72 |
| `calib_edge` | -$52.99 | $8.07 | -$49.63 | $10.96 | $18.73 | -$46.61 | -$50.50 | -$2.67 | -$15.33 | - | - | - | - | - | - | - | -$36.23 | -$69.61 | -$31.01 | -$8.29 | $30.52 | -$54.94 | -$29.36 | -$9.36 | $11.13 | -$27.86 | $44.50 | -$62.78 | -$67.55 | $9.60 | -$80.95 |
| `fade_nws_edge` | $26.32 | -$57.38 | $2.21 | -$25.20 | -$9.15 | $4.83 | -$39.29 | -$21.78 | $10.24 | - | - | - | - | - | - | - | $1.45 | $40.60 | -$32.60 | -$16.46 | -$71.23 | $43.92 | -$4.12 | -$61.84 | $4.82 | $12.25 | -$54.86 | $13.47 | $46.78 | -$17.59 | $15.12 |
| `fade_blend_edge` | $7.76 | -$22.73 | $21.98 | -$37.10 | -$37.88 | $7.50 | $3.13 | -$23.21 | $15.17 | - | - | - | - | - | - | - | $6.64 | $49.95 | -$21.72 | -$14.77 | -$70.63 | $49.96 | $1.75 | -$42.21 | -$22.45 | -$16.53 | -$47.78 | $27.71 | $34.92 | -$27.75 | $40.08 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.73 | $1.41 | - | $1.10 | - | - | - | $0.55 | - |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | -$0.11 | - | $4.16 | $2.84 | $1.11 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | -$0.11 | $1.49 | $1.03 | $1.31 | -$7.76 | - | - | $1.88 | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1353 | $8,376.60 | $201.62 | $573.15 (1251 bets) | 63% | 61% | - | 9.2% |
| `market_safe_no` | 1101 | $10,382.80 | $47.41 | $355.70 (1018 bets) | 95% | 92% | - | 3.9% |
| `market_safe_no_97` | 1291 | $12,693.00 | $21.70 | $210.05 | 98% | 98% | - | 1.8% |
| `longshot_no` | 974 | $9,485.80 | $21.98 | $150.85 | 98% | 97% | - | 1.8% |
| `nws_edge` | 1375 | $4,333.90 | $169.72 | $344.20 (1266 bets) | 33% | 27% | 69% | 11.9% |
| `blend_edge` | 1336 | $4,030.30 | $161.79 | $319.60 (1227 bets) | 31% | 25% | 60% | 11.9% |
| `blend_obs_edge` | 1312 | $3,997.60 | $160.66 | $318.15 (1203 bets) | 32% | 25% | 58% | 12.0% |
| `blend_safe_no` | 58 | $507.90 | $3.94 | $21.25 (45 bets) | 88% | 74% | 99% | 5.0% |
| `blend_maker` | 649 | $2,016.60 | $23.92 | -$233.90 | 31% | 27% | 66% | -10.4% |
| `calib_edge` | 1107 | $2,853.50 | $122.66 | $214.70 | 27% | 22% | 39% | 11.8% |
| `fade_nws_edge` | 1090 | $7,545.70 | $139.08 | $324.40 | 71% | 68% | 28% | 6.1% |
| `fade_blend_edge` | 1100 | $7,890.10 | $131.67 | $301.70 | 73% | 72% | 39% | 5.5% |
| `live_dead_no` | 19 | $168.20 | $0.88 | $14.90 | 89% | 94% | 100% | 9.4% |
| `live_likely_yes` | 36 | $147.80 | $2.14 | $8.15 (33 bets) | 42% | 42% | - | 7.0% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 1301 placed, 649 filled, 642 expired unfilled, 10 still resting (fill rate 50% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.2 | +1.6 | +2.2 | +1.6 |
| CHI | +1.1 | +0.8 | -0.0 | -0.5 |
| MIA | +1.6 | +1.1 | +0.9 | +0.3 |
| AUS | +1.7 | +1.5 | -2.9 | -3.3 |
| DEN | +1.3 | +1.6 | -1.7 | -3.0 |
| LAX | +0.7 | +0.9 | +2.7 | +2.7 |
| PHL | +1.8 | +1.1 | +0.8 | -0.3 |
| HOU | +1.3 | +0.7 | -0.0 | -0.3 |
| DAL | +2.3 | +1.9 | +0.1 | -0.3 |
| PHX | +1.2 | +0.8 | +4.1 | +3.7 |
| SAN | +0.2 | -0.1 | -0.1 | -0.9 |
| SEA | +1.4 | +1.2 | +0.1 | +0.2 |
| SFO | +0.9 | +0.5 | +0.5 | +0.3 |
| ATL | +1.8 | +1.7 | +0.3 | +0.0 |
| BOS | +1.5 | +1.3 | +1.2 | +1.1 |
| DCA | +1.4 | +1.2 | +0.8 | +0.1 |
| LAS | +0.5 | +0.4 | +2.1 | +1.4 |
| MSP | +1.6 | +0.8 | +0.3 | +0.1 |
| MSY | +1.4 | +1.4 | -0.8 | -1.0 |
| OKC | +1.0 | +0.7 | -2.1 | -2.5 |
| SAT | +1.4 | +1.0 | -0.8 | -1.5 |
| EWR | +1.8 | +1.4 | +0.6 | +0.4 |
| SDF | +1.5 | +1.2 | -0.1 | -1.0 |
| TTN | +1.6 | +1.0 | -0.7 | -0.5 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 636 | 1.15 | -0.07 | 55% |
| blend_edge (bias-corrected) | D-1_evening | 636 | 1.76 | -0.12 | 38% |
| nws_hourly | D-1_evening | 636 | 1.93 | -0.04 | 17% |
| om_nbm | D-1_evening | 636 | 2.04 | -0.05 | 31% |
| om_icon | D-1_evening | 636 | 2.38 | +0.25 | 26% |
| nws_grid | D-1_evening | 636 | 2.41 | -0.25 | 17% |
| nws_text | D-1_evening | 636 | 2.41 | -0.24 | 17% |
| nws_edge (bias-corrected) | D-1_evening | 636 | 2.50 | +0.12 | 29% |
| om_hrrr | D-1_evening | 636 | 2.73 | +0.98 | 23% |
| om_best | D-1_evening | 636 | 2.73 | +0.98 | 23% |
| om_gfs | D-1_evening | 636 | 2.73 | +0.98 | 23% |
| om_ecmwf | D-1_evening | 636 | 2.94 | +0.61 | 19% |
| om_gem | D-1_evening | 636 | 3.60 | +2.31 | 22% |
| market (price-implied) | D0_morning | 670 | 0.90 | +0.02 | 69% |
| blend_edge (bias-corrected) | D0_morning | 670 | 1.54 | +0.02 | 45% |
| om_nbm | D0_morning | 670 | 1.92 | -0.47 | 38% |
| om_icon | D0_morning | 670 | 2.09 | +0.20 | 30% |
| om_best | D0_morning | 670 | 2.16 | +0.70 | 29% |
| om_gfs | D0_morning | 670 | 2.16 | +0.70 | 29% |
| om_hrrr | D0_morning | 670 | 2.16 | +0.70 | 29% |
| nws_text | D0_morning | 670 | 2.28 | -0.35 | 19% |
| nws_grid | D0_morning | 670 | 2.28 | -0.36 | 19% |
| nws_edge (bias-corrected) | D0_morning | 670 | 2.30 | -0.07 | 31% |
| om_ecmwf | D0_morning | 670 | 2.80 | +0.35 | 22% |
| om_gem | D0_morning | 670 | 3.27 | +2.21 | 23% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 3714 | 0.1248 | 0.0943 | market |
| `blend_edge` | D0_morning | 3918 | 0.1171 | 0.0689 | market |
| `blend_maker` | D-1_evening | 3630 | 0.1228 | 0.0947 | market |
| `blend_maker` | D0_morning | 3630 | 0.1087 | 0.0698 | market |
| `blend_obs_edge` | D-1_evening | 3714 | 0.1248 | 0.0943 | market |
| `blend_obs_edge` | D0_morning | 3918 | 0.1093 | 0.0689 | market |
| `blend_safe_no` | D-1_evening | 3714 | 0.1248 | 0.0943 | market |
| `blend_safe_no` | D0_morning | 3918 | 0.1093 | 0.0689 | market |
| `calib_edge` | D-1_evening | 3348 | 0.1038 | 0.0949 | market |
| `calib_edge` | D0_morning | 3630 | 0.0804 | 0.0696 | market |
| `fade_blend_edge` | D-1_evening | 3348 | 0.1227 | 0.0949 | market |
| `fade_blend_edge` | D0_morning | 3630 | 0.1164 | 0.0696 | market |
| `fade_nws_edge` | D-1_evening | 3348 | 0.1403 | 0.0949 | market |
| `fade_nws_edge` | D0_morning | 3630 | 0.1358 | 0.0696 | market |
| `nws_edge` | D-1_evening | 3714 | 0.1405 | 0.0943 | market |
| `nws_edge` | D0_morning | 3918 | 0.1347 | 0.0689 | market |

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
| kalshi | 15 | 2026-12-25 | 39086 |
| forecasts | 15 | 2026-12-25 | 4828 |
| obs | 15 | 2026-12-25 | 457 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8587. Settled Kalshi markets stored: 6420.
