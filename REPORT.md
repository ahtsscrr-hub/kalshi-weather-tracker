# Kalshi weather paper-trading report
_Updated 2026-12-27 14:22 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `live_likely_yes`**, $3.37 on $156.63 put in across 39 settled bets (+2.2% ± 59%), not yet distinguishable from breaking even. Live: after the afternoon peak (or morning low) looks done, buy YES on the bracket holding it if it's 90c or less.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1415 | 873 | 62% | $9,001.59 | $8,730.00 | -$271.59 | -3.0% ± 2% | 125 ($760.52) |
| `market_safe_no` | 1152 | 1065 | 92% | $10,913.25 | $10,650.00 | -$263.25 | -2.4% ± 1% | 100 ($949.81) |
| `market_safe_no_97` | 1336 | 1307 | 98% | $13,158.13 | $13,070.00 | -$88.13 | -0.7% ± 0% | 135 ($1,329.48) |
| `longshot_no` | 1051 | 1020 | 97% | $10,256.48 | $10,200.00 | -$56.48 | -0.6% ± 1% | 182 ($1,777.91) |
| `nws_edge` | 1439 | 381 | 26% | $4,745.94 | $3,810.00 | -$935.94 | -19.7% ± 5% | 125 ($432.46) |
| `blend_edge` | 1397 | 344 | 25% | $4,401.35 | $3,440.00 | -$961.35 | -21.8% ± 8% | 121 ($434.32) |
| `blend_obs_edge` | 1371 | 343 | 25% | $4,352.43 | $3,430.00 | -$922.43 | -21.2% ± 8% | 121 ($452.59) |
| `blend_safe_no` | 49 | 38 | 78% | $434.72 | $380.00 | -$54.72 | -12.6% ± 10% | 15 ($132.46) |
| `blend_maker` | 679 | 179 | 26% | $2,129.50 | $1,790.00 | -$339.50 | -15.9% ± 6% | 51 ($179.97) |
| `calib_edge` | 1161 | 249 | 21% | $3,152.81 | $2,490.00 | -$662.81 | -21.0% ± 10% | 102 ($305.23) |
| `fade_nws_edge` | 1143 | 784 | 69% | $8,024.88 | $7,840.00 | -$184.88 | -2.3% ± 2% | 107 ($730.22) |
| `fade_blend_edge` | 1157 | 834 | 72% | $8,427.52 | $8,340.00 | -$87.52 | -1.0% ± 2% | 110 ($754.77) |
| `live_dead_no` | 18 | 17 | 94% | $159.35 | $170.00 | $10.65 | +6.7% ± 124% | 1 ($9.73) |
| `live_likely_yes` | 39 | 16 | 41% | $156.63 | $160.00 | $3.37 | +2.2% ± 59% | 1 ($5.78) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 673 | 205 | 30% | $2,559.18 | $2,050.00 | -$509.18 | -19.9% ± 9% | 66 ($283.15) |
| `blend_edge / D0_morning` | 724 | 139 | 19% | $1,842.17 | $1,390.00 | -$452.17 | -24.5% ± 14% | 55 ($151.17) |
| `blend_maker / D-1_evening` | 241 | 89 | 37% | $1,002.61 | $890.00 | -$112.61 | -11.2% ± 8% | 14 ($63.62) |
| `blend_maker / D0_morning` | 438 | 90 | 21% | $1,126.89 | $900.00 | -$226.89 | -20.1% ± 8% | 37 ($116.35) |
| `blend_obs_edge / D-1_evening` | 673 | 205 | 30% | $2,559.18 | $2,050.00 | -$509.18 | -19.9% ± 9% | 66 ($283.15) |
| `blend_obs_edge / D0_morning` | 698 | 138 | 20% | $1,793.25 | $1,380.00 | -$413.25 | -23.0% ± 14% | 55 ($169.44) |
| `blend_safe_no / D-1_evening` | 29 | 22 | 76% | $265.11 | $220.00 | -$45.11 | -17.0% ± 9% | 8 ($70.52) |
| `blend_safe_no / D0_morning` | 20 | 16 | 80% | $169.61 | $160.00 | -$9.61 | -5.7% ± 21% | 7 ($61.94) |
| `calib_edge / D-1_evening` | 543 | 140 | 26% | $1,786.40 | $1,400.00 | -$386.40 | -21.6% ± 11% | 53 ($175.06) |
| `calib_edge / D0_morning` | 618 | 109 | 18% | $1,366.41 | $1,090.00 | -$276.41 | -20.2% ± 16% | 49 ($130.17) |
| `fade_blend_edge / D-1_evening` | 595 | 404 | 68% | $4,017.62 | $4,040.00 | $22.38 | +0.6% ± 3% | 64 ($410.41) |
| `fade_blend_edge / D0_morning` | 562 | 430 | 77% | $4,409.90 | $4,300.00 | -$109.90 | -2.5% ± 3% | 46 ($344.36) |
| `fade_nws_edge / D-1_evening` | 585 | 380 | 65% | $3,813.06 | $3,800.00 | -$13.06 | -0.3% ± 3% | 60 ($382.76) |
| `fade_nws_edge / D0_morning` | 558 | 404 | 72% | $4,211.82 | $4,040.00 | -$171.82 | -4.1% ± 3% | 47 ($347.46) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 18 | 17 | 94% | $159.35 | $170.00 | $10.65 | +6.7% ± 124% | 1 ($9.73) |
| `live_likely_yes / D0_live` | 39 | 16 | 41% | $156.63 | $160.00 | $3.37 | +2.2% ± 59% | 1 ($5.78) |
| `longshot_no / D-1_evening` | 614 | 595 | 97% | $5,992.83 | $5,950.00 | -$42.83 | -0.7% ± 1% | 119 ($1,164.31) |
| `longshot_no / D0_morning` | 437 | 425 | 97% | $4,263.65 | $4,250.00 | -$13.65 | -0.3% ± 1% | 63 ($613.60) |
| `market_favorite / D-1_evening` | 714 | 394 | 55% | $3,993.56 | $3,940.00 | -$53.56 | -1.3% ± 4% | 68 ($375.61) |
| `market_favorite / D0_morning` | 701 | 479 | 68% | $5,008.03 | $4,790.00 | -$218.03 | -4.4% ± 3% | 57 ($384.91) |
| `market_safe_no / D-1_evening` | 646 | 610 | 94% | $6,122.38 | $6,100.00 | -$22.38 | -0.4% ± 1% | 58 ($551.75) |
| `market_safe_no / D0_morning` | 506 | 455 | 90% | $4,790.87 | $4,550.00 | -$240.87 | -5.0% ± 1% | 42 ($398.06) |
| `market_safe_no_97 / D-1_evening` | 772 | 754 | 98% | $7,602.28 | $7,540.00 | -$62.28 | -0.8% ± 1% | 93 ($915.87) |
| `market_safe_no_97 / D0_morning` | 564 | 553 | 98% | $5,555.85 | $5,530.00 | -$25.85 | -0.5% ± 1% | 42 ($413.61) |
| `nws_edge / D-1_evening` | 704 | 222 | 32% | $2,690.93 | $2,220.00 | -$470.93 | -17.5% ± 9% | 67 ($269.21) |
| `nws_edge / D0_morning` | 735 | 159 | 22% | $2,055.01 | $1,590.00 | -$465.01 | -22.6% ± 4% | 58 ($163.25) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $40.00 | $18.14 | -$22.34 | -$57.93 | -$28.34 | $68.21 | -$9.29 | -$40.88 | -$0.09 | - | - | - | - | - | - | - | $15.34 | $6.77 | $6.70 | -$19.13 | -$55.41 | $56.14 | -$21.12 | -$66.11 | -$46.15 | -$20.09 | -$100.76 | -$6.68 | -$1.42 | -$11.37 | $24.22 |
| `market_safe_no` | $7.66 | -$89.02 | $4.29 | $5.18 | -$14.12 | $6.73 | $3.67 | -$43.47 | $6.12 | - | - | - | - | - | - | - | $6.81 | $13.19 | -$10.84 | -$1.47 | -$6.22 | $5.90 | -$47.93 | -$10.14 | -$11.08 | $10.48 | -$60.83 | -$46.51 | $3.82 | $21.92 | -$17.39 |
| `market_safe_no_97` | $8.19 | -$3.25 | -$9.56 | -$2.26 | -$11.63 | $8.73 | -$8.93 | $0.53 | $7.29 | - | - | - | - | - | - | - | -$3.34 | $6.48 | -$41.54 | $6.66 | -$10.82 | -$10.46 | -$40.73 | $6.66 | $7.74 | $8.91 | -$10.37 | $0.44 | $7.29 | -$3.88 | -$0.28 |
| `longshot_no` | $11.30 | -$17.90 | -$7.51 | $12.82 | -$26.52 | $13.58 | -$0.28 | $7.21 | -$0.11 | - | - | - | - | - | - | - | $8.98 | $8.68 | -$35.04 | $0.25 | $10.06 | $9.83 | -$47.00 | $8.88 | $8.66 | $5.99 | -$19.30 | $0.87 | $1.07 | -$1.22 | -$9.78 |
| `nws_edge` | -$78.26 | $20.00 | -$39.12 | -$2.28 | -$26.59 | -$70.15 | -$8.25 | -$23.71 | -$19.44 | - | - | - | - | - | - | - | -$77.79 | -$70.02 | $0.04 | -$28.05 | -$14.41 | -$90.05 | -$39.22 | $13.39 | -$27.71 | -$69.68 | $1.03 | -$97.11 | -$75.23 | -$3.36 | -$109.97 |
| `blend_edge` | -$62.27 | -$38.14 | -$53.45 | -$9.06 | $2.31 | -$55.13 | -$74.47 | -$14.70 | -$39.05 | - | - | - | - | - | - | - | -$71.15 | -$80.59 | -$14.43 | -$31.96 | $19.30 | -$86.20 | -$44.29 | -$3.36 | $3.12 | -$35.77 | $11.12 | -$116.71 | -$64.92 | -$1.14 | -$100.41 |
| `blend_obs_edge` | -$65.57 | -$37.81 | -$53.13 | -$10.65 | $8.57 | -$54.50 | -$77.39 | -$15.55 | -$38.94 | - | - | - | - | - | - | - | -$70.20 | -$81.01 | -$14.03 | -$22.29 | $20.85 | -$73.23 | -$45.17 | -$5.02 | $2.26 | -$24.21 | $19.83 | -$121.58 | -$69.71 | -$0.81 | -$93.14 |
| `blend_safe_no` | $1.03 | -$17.23 | $0.74 | - | -$7.95 | $0.27 | -$6.83 | -$4.39 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | -$6.73 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.46 | -$4.77 | $1.12 | - | - |
| `blend_maker` | -$35.40 | -$29.93 | $8.58 | $32.07 | -$24.12 | -$17.22 | -$37.28 | -$4.58 | $11.22 | - | - | - | - | - | - | - | -$10.01 | -$27.23 | -$38.21 | -$36.97 | $21.53 | -$56.84 | -$40.94 | -$11.21 | $6.89 | -$3.80 | -$3.84 | -$5.57 | -$32.99 | $9.07 | -$12.72 |
| `calib_edge` | -$58.84 | -$15.97 | -$46.82 | $7.37 | $10.05 | -$54.22 | -$67.41 | -$2.93 | -$2.55 | - | - | - | - | - | - | - | -$39.63 | -$70.79 | -$35.17 | -$27.96 | $21.73 | -$51.94 | -$36.34 | -$19.21 | $31.46 | -$21.19 | $33.16 | -$91.89 | -$62.92 | $21.46 | -$82.26 |
| `fade_nws_edge` | $22.66 | -$50.89 | $5.14 | -$39.29 | -$13.10 | $26.01 | -$29.54 | -$23.25 | -$12.83 | - | - | - | - | - | - | - | $8.62 | $43.28 | -$32.13 | -$5.22 | -$52.93 | $50.31 | -$7.24 | -$63.76 | -$21.66 | $3.80 | -$47.00 | $35.53 | $33.41 | -$47.12 | $32.32 |
| `fade_blend_edge` | $14.95 | $0.96 | $16.34 | -$36.56 | -$32.43 | $15.20 | $20.19 | -$29.60 | -$2.55 | - | - | - | - | - | - | - | $9.49 | $47.60 | -$19.33 | $3.32 | -$67.77 | $46.98 | $5.42 | -$42.78 | -$48.93 | -$24.98 | -$39.20 | $54.19 | $26.48 | -$44.92 | $40.41 |
| `live_dead_no` | $0.65 | - | - | - | - | - | $0.37 | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.73 | $1.41 | - | $1.10 | - | - | - | $0.55 | - |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | -$0.11 | - | $4.16 | $2.84 | $1.00 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | $3.42 | $1.49 | $1.03 | $1.31 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1540 | $9,532.70 | $229.41 | $641.90 (1438 bets) | 63% | 62% | - | 9.1% |
| `market_safe_no` | 1252 | $11,809.40 | $53.66 | $397.50 (1169 bets) | 95% | 92% | - | 3.8% |
| `market_safe_no_97` | 1471 | $14,462.90 | $24.71 | $240.05 | 98% | 98% | - | 1.8% |
| `longshot_no` | 1233 | $12,006.50 | $27.89 | $195.25 | 98% | 97% | - | 1.9% |
| `nws_edge` | 1564 | $4,983.80 | $194.60 | $392.95 (1455 bets) | 33% | 26% | 69% | 11.8% |
| `blend_edge` | 1518 | $4,650.30 | $185.37 | $364.10 (1409 bets) | 32% | 25% | 60% | 11.8% |
| `blend_obs_edge` | 1492 | $4,620.60 | $184.42 | $362.75 (1383 bets) | 32% | 25% | 58% | 11.8% |
| `blend_safe_no` | 64 | $562.90 | $4.28 | $22.40 (51 bets) | 89% | 78% | 99% | 4.7% |
| `blend_maker` | 719 | $2,244.60 | $26.54 | -$254.00 | 32% | 26% | 65% | -10.1% |
| `calib_edge` | 1263 | $3,316.50 | $141.54 | $245.20 | 27% | 21% | 39% | 11.7% |
| `fade_nws_edge` | 1250 | $8,593.30 | $161.80 | $371.50 | 70% | 69% | 28% | 6.2% |
| `fade_blend_edge` | 1267 | $9,029.10 | $153.19 | $345.45 | 72% | 72% | 38% | 5.5% |
| `live_dead_no` | 19 | $168.20 | $0.88 | $14.90 | 89% | 94% | 100% | 9.4% |
| `live_likely_yes` | 40 | $159.90 | $2.51 | $9.40 (37 bets) | 41% | 41% | - | 7.4% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 1488 placed, 719 filled, 758 expired unfilled, 11 still resting (fill rate 49% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.3 | +1.6 | +2.1 | +1.7 |
| CHI | +1.1 | +0.8 | +0.1 | -0.4 |
| MIA | +1.5 | +0.9 | +0.8 | +0.3 |
| AUS | +1.7 | +1.6 | -3.1 | -3.8 |
| DEN | +1.3 | +1.8 | -1.7 | -2.9 |
| LAX | +0.8 | +1.0 | +2.7 | +2.8 |
| PHL | +1.9 | +1.2 | +0.9 | +0.0 |
| HOU | +1.3 | +0.8 | -0.0 | -0.4 |
| DAL | +2.4 | +2.0 | +0.1 | -0.4 |
| PHX | +1.3 | +0.9 | +4.0 | +3.7 |
| SAN | +0.3 | +0.1 | -0.2 | -0.9 |
| SEA | +1.5 | +1.4 | +0.2 | +0.3 |
| SFO | +0.8 | +0.4 | +0.5 | +0.2 |
| ATL | +1.9 | +1.9 | +0.3 | +0.1 |
| BOS | +1.6 | +1.3 | +1.1 | +1.0 |
| DCA | +1.5 | +1.2 | +0.8 | +0.2 |
| LAS | +0.4 | +0.4 | +2.0 | +1.3 |
| MSP | +1.8 | +1.1 | +0.4 | +0.3 |
| MSY | +1.3 | +1.4 | -0.8 | -1.0 |
| OKC | +1.0 | +0.9 | -2.1 | -2.6 |
| SAT | +1.4 | +1.3 | -0.7 | -1.4 |
| EWR | +1.9 | +1.5 | +0.5 | +0.2 |
| SDF | +1.6 | +1.4 | +0.0 | -0.7 |
| TTN | +1.7 | +1.1 | -0.7 | -0.5 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 732 | 1.16 | -0.07 | 55% |
| blend_edge (bias-corrected) | D-1_evening | 732 | 1.75 | -0.08 | 38% |
| nws_hourly | D-1_evening | 732 | 1.95 | -0.01 | 16% |
| om_nbm | D-1_evening | 732 | 2.10 | -0.03 | 29% |
| om_icon | D-1_evening | 732 | 2.43 | +0.30 | 26% |
| nws_grid | D-1_evening | 732 | 2.43 | -0.11 | 17% |
| nws_text | D-1_evening | 732 | 2.43 | -0.11 | 17% |
| nws_edge (bias-corrected) | D-1_evening | 732 | 2.49 | +0.24 | 30% |
| om_hrrr | D-1_evening | 732 | 2.77 | +0.99 | 22% |
| om_best | D-1_evening | 732 | 2.77 | +0.99 | 23% |
| om_gfs | D-1_evening | 732 | 2.77 | +0.99 | 23% |
| om_ecmwf | D-1_evening | 732 | 3.00 | +0.63 | 19% |
| om_gem | D-1_evening | 732 | 3.71 | +2.46 | 21% |
| market (price-implied) | D0_morning | 766 | 0.90 | +0.05 | 69% |
| blend_edge (bias-corrected) | D0_morning | 766 | 1.54 | +0.07 | 45% |
| om_nbm | D0_morning | 766 | 1.95 | -0.45 | 37% |
| om_icon | D0_morning | 766 | 2.13 | +0.25 | 29% |
| om_best | D0_morning | 766 | 2.19 | +0.74 | 29% |
| om_gfs | D0_morning | 766 | 2.19 | +0.74 | 29% |
| om_hrrr | D0_morning | 766 | 2.19 | +0.74 | 29% |
| nws_text | D0_morning | 766 | 2.30 | -0.20 | 19% |
| nws_grid | D0_morning | 766 | 2.31 | -0.21 | 19% |
| nws_edge (bias-corrected) | D0_morning | 766 | 2.31 | +0.08 | 31% |
| om_ecmwf | D0_morning | 766 | 2.85 | +0.35 | 22% |
| om_gem | D0_morning | 766 | 3.36 | +2.30 | 22% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 4284 | 0.1240 | 0.0940 | market |
| `blend_edge` | D0_morning | 4488 | 0.1165 | 0.0673 | market |
| `blend_maker` | D-1_evening | 4200 | 0.1222 | 0.0943 | market |
| `blend_maker` | D0_morning | 4200 | 0.1081 | 0.0679 | market |
| `blend_obs_edge` | D-1_evening | 4284 | 0.1240 | 0.0940 | market |
| `blend_obs_edge` | D0_morning | 4488 | 0.1088 | 0.0673 | market |
| `blend_safe_no` | D-1_evening | 4284 | 0.1240 | 0.0940 | market |
| `blend_safe_no` | D0_morning | 4488 | 0.1088 | 0.0673 | market |
| `calib_edge` | D-1_evening | 3918 | 0.1033 | 0.0945 | market |
| `calib_edge` | D0_morning | 4200 | 0.0791 | 0.0678 | market |
| `fade_blend_edge` | D-1_evening | 3918 | 0.1221 | 0.0945 | market |
| `fade_blend_edge` | D0_morning | 4200 | 0.1158 | 0.0678 | market |
| `fade_nws_edge` | D-1_evening | 3918 | 0.1400 | 0.0945 | market |
| `fade_nws_edge` | D0_morning | 4200 | 0.1358 | 0.0678 | market |
| `nws_edge` | D-1_evening | 4284 | 0.1403 | 0.0940 | market |
| `nws_edge` | D0_morning | 4488 | 0.1349 | 0.0673 | market |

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
| kalshi | 17 | 2026-12-27 | 30615 |
| forecasts | 17 | 2026-12-27 | 4456 |
| obs | 17 | 2026-12-27 | 359 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8635. Settled Kalshi markets stored: 7254.
