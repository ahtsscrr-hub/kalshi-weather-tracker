# Kalshi weather paper-trading report
_Updated 2026-12-25 15:27 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1242 | 758 | 61% | $7,906.58 | $7,580.00 | -$326.58 | -4.1% ± 2% | 121 ($745.98) |
| `market_safe_no` | 1014 | 934 | 92% | $9,609.37 | $9,340.00 | -$269.37 | -2.8% ± 1% | 95 ($896.40) |
| `market_safe_no_97` | 1158 | 1132 | 98% | $11,403.24 | $11,320.00 | -$83.24 | -0.7% ± 0% | 140 ($1,380.38) |
| `longshot_no` | 809 | 783 | 97% | $7,892.72 | $7,830.00 | -$62.72 | -0.8% ± 1% | 175 ($1,712.59) |
| `nws_edge` | 1262 | 339 | 27% | $4,183.51 | $3,390.00 | -$793.51 | -19.0% ± 4% | 123 ($354.25) |
| `blend_edge` | 1225 | 307 | 25% | $3,867.71 | $3,070.00 | -$797.71 | -20.6% ± 9% | 121 ($358.32) |
| `blend_obs_edge` | 1201 | 307 | 26% | $3,830.98 | $3,070.00 | -$760.98 | -19.9% ± 9% | 121 ($357.77) |
| `blend_safe_no` | 47 | 36 | 77% | $416.11 | $360.00 | -$56.11 | -13.5% ± 10% | 11 ($95.73) |
| `blend_maker` | 611 | 163 | 27% | $1,920.75 | $1,630.00 | -$290.75 | -15.1% ± 6% | 57 ($172.12) |
| `calib_edge` | 1008 | 218 | 22% | $2,739.32 | $2,180.00 | -$559.32 | -20.4% ± 11% | 108 ($259.96) |
| `fade_nws_edge` | 1003 | 686 | 68% | $7,054.35 | $6,860.00 | -$194.35 | -2.8% ± 2% | 96 ($699.60) |
| `fade_blend_edge` | 1005 | 719 | 72% | $7,320.38 | $7,190.00 | -$130.38 | -1.8% ± 2% | 105 ($778.31) |
| `live_dead_no` | 18 | 17 | 94% | $159.35 | $170.00 | $10.65 | +6.7% ± 124% | 1 ($9.73) |
| `live_likely_yes` | 36 | 15 | 42% | $149.94 | $150.00 | $0.06 | +0.0% ± 64% | 0 ($0.00) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 589 | 180 | 31% | $2,236.72 | $1,800.00 | -$436.72 | -19.5% ± 6% | 60 ($223.61) |
| `blend_edge / D0_morning` | 636 | 127 | 20% | $1,630.99 | $1,270.00 | -$360.99 | -22.1% ± 15% | 61 ($134.71) |
| `blend_maker / D-1_evening` | 217 | 80 | 37% | $900.04 | $800.00 | -$100.04 | -11.1% ± 8% | 17 ($76.17) |
| `blend_maker / D0_morning` | 394 | 83 | 21% | $1,020.71 | $830.00 | -$190.71 | -18.7% ± 9% | 40 ($95.95) |
| `blend_obs_edge / D-1_evening` | 589 | 180 | 31% | $2,236.72 | $1,800.00 | -$436.72 | -19.5% ± 6% | 60 ($223.61) |
| `blend_obs_edge / D0_morning` | 612 | 127 | 21% | $1,594.26 | $1,270.00 | -$324.26 | -20.3% ± 16% | 61 ($134.16) |
| `blend_safe_no / D-1_evening` | 28 | 21 | 75% | $255.57 | $210.00 | -$45.57 | -17.8% ± 9% | 5 ($42.66) |
| `blend_safe_no / D0_morning` | 19 | 15 | 79% | $160.54 | $150.00 | -$10.54 | -6.6% ± 22% | 6 ($53.07) |
| `calib_edge / D-1_evening` | 471 | 120 | 25% | $1,544.10 | $1,200.00 | -$344.10 | -22.3% ± 8% | 52 ($161.02) |
| `calib_edge / D0_morning` | 537 | 98 | 18% | $1,195.22 | $980.00 | -$215.22 | -18.0% ± 18% | 56 ($98.94) |
| `fade_blend_edge / D-1_evening` | 514 | 348 | 68% | $3,469.04 | $3,480.00 | $10.96 | +0.3% ± 4% | 56 ($382.83) |
| `fade_blend_edge / D0_morning` | 491 | 371 | 76% | $3,851.34 | $3,710.00 | -$141.34 | -3.7% ± 3% | 49 ($395.48) |
| `fade_nws_edge / D-1_evening` | 510 | 331 | 65% | $3,321.78 | $3,310.00 | -$11.78 | -0.4% ± 4% | 53 ($371.36) |
| `fade_nws_edge / D0_morning` | 493 | 355 | 72% | $3,732.57 | $3,550.00 | -$182.57 | -4.9% ± 3% | 43 ($328.24) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 18 | 17 | 94% | $159.35 | $170.00 | $10.65 | +6.7% ± 124% | 1 ($9.73) |
| `live_likely_yes / D0_live` | 36 | 15 | 42% | $149.94 | $150.00 | $0.06 | +0.0% ± 64% | 0 ($0.00) |
| `longshot_no / D-1_evening` | 456 | 441 | 97% | $4,449.00 | $4,410.00 | -$39.00 | -0.9% ± 1% | 116 ($1,135.01) |
| `longshot_no / D0_morning` | 353 | 342 | 97% | $3,443.72 | $3,420.00 | -$23.72 | -0.7% ± 1% | 59 ($577.58) |
| `market_favorite / D-1_evening` | 624 | 344 | 55% | $3,498.56 | $3,440.00 | -$58.56 | -1.7% ± 4% | 62 ($332.48) |
| `market_favorite / D0_morning` | 618 | 414 | 67% | $4,408.02 | $4,140.00 | -$268.02 | -6.1% ± 3% | 59 ($413.50) |
| `market_safe_no / D-1_evening` | 560 | 527 | 94% | $5,307.59 | $5,270.00 | -$37.59 | -0.7% ± 1% | 60 ($568.11) |
| `market_safe_no / D0_morning` | 454 | 407 | 90% | $4,301.78 | $4,070.00 | -$231.78 | -5.4% ± 2% | 35 ($328.29) |
| `market_safe_no_97 / D-1_evening` | 655 | 640 | 98% | $6,449.11 | $6,400.00 | -$49.11 | -0.8% ± 1% | 92 ($906.95) |
| `market_safe_no_97 / D0_morning` | 503 | 492 | 98% | $4,954.13 | $4,920.00 | -$34.13 | -0.7% ± 1% | 48 ($473.43) |
| `nws_edge / D-1_evening` | 615 | 196 | 32% | $2,369.73 | $1,960.00 | -$409.73 | -17.3% ± 7% | 62 ($204.92) |
| `nws_edge / D0_morning` | 647 | 143 | 22% | $1,813.78 | $1,430.00 | -$383.78 | -21.2% ± 5% | 61 ($149.33) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $43.66 | -$5.55 | -$20.21 | -$51.30 | -$34.03 | $47.94 | -$5.52 | -$35.22 | $22.98 | - | - | - | - | - | - | - | -$3.33 | $4.32 | $4.78 | -$33.16 | -$64.46 | $43.10 | -$26.20 | -$69.66 | -$38.78 | -$11.64 | -$99.44 | -$23.12 | $12.10 | -$1.41 | $17.57 |
| `market_safe_no` | $5.45 | -$93.55 | $2.64 | $1.57 | -$8.58 | $3.29 | $1.47 | -$27.46 | $11.75 | - | - | - | - | - | - | - | $3.50 | $11.72 | -$13.88 | -$7.88 | -$8.26 | $2.01 | -$53.41 | -$11.62 | -$12.09 | $8.80 | -$62.50 | -$41.71 | $19.93 | $19.89 | -$20.45 |
| `market_safe_no_97` | $6.57 | -$4.15 | -$11.45 | -$3.34 | -$2.71 | $7.74 | -$10.01 | -$0.73 | $6.66 | - | - | - | - | - | - | - | -$4.69 | $5.49 | -$32.44 | $6.12 | -$11.54 | -$11.72 | -$41.45 | $5.76 | $6.66 | $8.01 | -$11.81 | -$0.37 | $6.48 | $5.04 | -$1.36 |
| `longshot_no` | $8.94 | -$21.48 | -$10.51 | $8.40 | -$18.53 | $9.80 | -$1.82 | $5.95 | $7.13 | - | - | - | - | - | - | - | $6.33 | $6.95 | -$28.44 | -$1.40 | $8.13 | $8.11 | -$50.59 | $7.61 | $7.58 | $5.09 | -$21.39 | -$2.26 | $8.88 | $6.68 | -$11.88 |
| `nws_edge` | -$73.59 | $31.90 | -$33.68 | -$9.98 | -$23.90 | -$42.50 | -$7.20 | -$15.46 | -$35.26 | - | - | - | - | - | - | - | -$63.35 | -$61.31 | $3.98 | -$10.81 | $12.49 | -$80.68 | -$38.22 | $15.78 | -$40.07 | -$72.90 | $14.44 | -$68.10 | -$84.68 | -$24.69 | -$85.72 |
| `blend_edge` | -$50.40 | -$8.01 | -$55.20 | -$1.79 | $12.27 | -$40.75 | -$58.48 | -$11.49 | -$49.30 | - | - | - | - | - | - | - | -$62.08 | -$77.82 | -$8.78 | -$7.40 | $26.94 | -$84.58 | -$37.31 | $0.29 | -$9.24 | -$38.99 | $22.46 | -$81.64 | -$69.23 | -$13.00 | -$94.18 |
| `blend_obs_edge` | -$53.70 | -$7.79 | -$54.88 | -$3.06 | $18.42 | -$44.17 | -$61.40 | -$11.49 | -$49.19 | - | - | - | - | - | - | - | -$61.02 | -$78.24 | -$6.05 | -$2.62 | $28.38 | -$74.74 | -$38.19 | $4.83 | -$6.04 | -$30.88 | $31.17 | -$86.40 | -$74.34 | -$12.67 | -$86.91 |
| `blend_safe_no` | $1.03 | -$17.23 | $0.74 | - | -$7.95 | $0.27 | -$6.83 | -$4.39 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | -$6.73 | $0.27 | - | -$0.56 | $2.52 | $0.64 | - | - | - | -$4.77 | $1.12 | - | - |
| `blend_maker` | -$30.65 | -$18.58 | $3.84 | $21.97 | -$23.88 | -$15.89 | -$32.52 | $0.97 | $5.18 | - | - | - | - | - | - | - | -$5.86 | -$28.55 | -$27.79 | -$27.14 | $25.58 | -$46.22 | -$30.12 | -$0.27 | -$9.65 | -$17.12 | $11.14 | -$1.51 | -$30.94 | -$0.02 | -$12.72 |
| `calib_edge` | -$52.99 | $8.07 | -$49.63 | $10.96 | $18.73 | -$46.61 | -$58.47 | $0.17 | -$15.33 | - | - | - | - | - | - | - | -$36.23 | -$69.61 | -$31.01 | -$8.29 | $30.52 | -$54.94 | -$29.36 | -$9.36 | $19.10 | -$27.86 | $44.50 | -$62.78 | -$67.55 | $9.60 | -$80.95 |
| `fade_nws_edge` | $26.32 | -$57.38 | $2.21 | -$25.20 | -$9.15 | $4.83 | -$25.77 | -$27.48 | $10.24 | - | - | - | - | - | - | - | $1.45 | $40.60 | -$32.60 | -$16.46 | -$71.23 | $43.92 | -$4.12 | -$61.84 | -$7.86 | $12.25 | -$54.86 | $13.47 | $46.78 | -$17.59 | $15.12 |
| `fade_blend_edge` | $7.76 | -$22.73 | $21.98 | -$37.10 | -$37.88 | $7.50 | $8.49 | -$28.06 | $15.17 | - | - | - | - | - | - | - | $6.64 | $49.95 | -$21.72 | -$14.77 | -$70.63 | $49.96 | $1.75 | -$42.21 | -$35.13 | -$16.53 | -$47.78 | $27.71 | $34.92 | -$27.75 | $40.08 |
| `live_dead_no` | $0.65 | - | - | - | - | - | $0.37 | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.73 | $1.41 | - | $1.10 | - | - | - | $0.55 | - |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | -$0.11 | - | $4.16 | $2.84 | $1.11 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | -$0.11 | $1.49 | $1.03 | $1.31 | -$7.76 | - | - | $1.88 | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1363 | $8,449.70 | $202.86 | $578.95 (1261 bets) | 63% | 61% | - | 9.3% |
| `market_safe_no` | 1109 | $10,458.00 | $47.77 | $358.35 (1026 bets) | 95% | 92% | - | 3.9% |
| `market_safe_no_97` | 1298 | $12,761.80 | $21.82 | $210.85 | 98% | 98% | - | 1.8% |
| `longshot_no` | 984 | $9,583.10 | $22.21 | $152.45 | 98% | 97% | - | 1.8% |
| `nws_edge` | 1385 | $4,366.70 | $171.06 | $349.65 (1276 bets) | 33% | 27% | 69% | 11.9% |
| `blend_edge` | 1346 | $4,062.80 | $163.23 | $323.75 (1237 bets) | 31% | 25% | 60% | 12.0% |
| `blend_obs_edge` | 1322 | $4,026.80 | $161.95 | $321.00 (1213 bets) | 32% | 26% | 58% | 12.0% |
| `blend_safe_no` | 58 | $507.90 | $3.94 | $21.25 (45 bets) | 88% | 77% | 99% | 5.0% |
| `blend_maker` | 655 | $2,038.50 | $24.17 | -$235.70 | 31% | 27% | 66% | -10.4% |
| `calib_edge` | 1116 | $2,875.60 | $123.68 | $216.85 | 27% | 22% | 39% | 11.8% |
| `fade_nws_edge` | 1099 | $7,613.80 | $140.15 | $329.80 | 71% | 68% | 28% | 6.2% |
| `fade_blend_edge` | 1110 | $7,965.90 | $132.79 | $305.85 | 73% | 72% | 39% | 5.5% |
| `live_dead_no` | 19 | $168.20 | $0.88 | $14.90 | 89% | 94% | 100% | 9.4% |
| `live_likely_yes` | 36 | $147.80 | $2.14 | $8.15 (33 bets) | 42% | 42% | - | 7.0% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 1311 placed, 655 filled, 643 expired unfilled, 13 still resting (fill rate 50% of decided orders).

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
| `blend_edge` | D-1_evening | 3744 | 0.1246 | 0.0944 | market |
| `blend_edge` | D0_morning | 3948 | 0.1170 | 0.0689 | market |
| `blend_maker` | D-1_evening | 3660 | 0.1227 | 0.0947 | market |
| `blend_maker` | D0_morning | 3660 | 0.1087 | 0.0698 | market |
| `blend_obs_edge` | D-1_evening | 3744 | 0.1246 | 0.0944 | market |
| `blend_obs_edge` | D0_morning | 3948 | 0.1094 | 0.0689 | market |
| `blend_safe_no` | D-1_evening | 3744 | 0.1246 | 0.0944 | market |
| `blend_safe_no` | D0_morning | 3948 | 0.1094 | 0.0689 | market |
| `calib_edge` | D-1_evening | 3378 | 0.1037 | 0.0950 | market |
| `calib_edge` | D0_morning | 3660 | 0.0804 | 0.0696 | market |
| `fade_blend_edge` | D-1_evening | 3378 | 0.1225 | 0.0950 | market |
| `fade_blend_edge` | D0_morning | 3660 | 0.1163 | 0.0696 | market |
| `fade_nws_edge` | D-1_evening | 3378 | 0.1401 | 0.0950 | market |
| `fade_nws_edge` | D0_morning | 3660 | 0.1356 | 0.0696 | market |
| `nws_edge` | D-1_evening | 3744 | 0.1404 | 0.0944 | market |
| `nws_edge` | D0_morning | 3948 | 0.1345 | 0.0689 | market |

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
| kalshi | 15 | 2026-12-25 | 43704 |
| forecasts | 15 | 2026-12-25 | 5335 |
| obs | 15 | 2026-12-25 | 488 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8587. Settled Kalshi markets stored: 6450.
