# Kalshi weather paper-trading report
_Updated 2026-12-26 15:11 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1331 | 810 | 61% | $8,458.59 | $8,100.00 | -$358.59 | -4.2% ± 2% | 124 ($773.61) |
| `market_safe_no` | 1082 | 997 | 92% | $10,251.21 | $9,970.00 | -$281.21 | -2.7% ± 1% | 104 ($985.90) |
| `market_safe_no_97` | 1259 | 1232 | 98% | $12,399.56 | $12,320.00 | -$79.56 | -0.6% ± 0% | 125 ($1,231.01) |
| `longshot_no` | 940 | 912 | 97% | $9,173.84 | $9,120.00 | -$53.84 | -0.6% ± 1% | 172 ($1,679.26) |
| `nws_edge` | 1353 | 364 | 27% | $4,442.44 | $3,640.00 | -$802.44 | -18.1% ± 4% | 126 ($434.00) |
| `blend_edge` | 1315 | 329 | 25% | $4,125.97 | $3,290.00 | -$835.97 | -20.3% ± 8% | 122 ($409.91) |
| `blend_obs_edge` | 1291 | 328 | 25% | $4,084.44 | $3,280.00 | -$804.44 | -19.7% ± 8% | 120 ($417.48) |
| `blend_safe_no` | 49 | 38 | 78% | $434.72 | $380.00 | -$54.72 | -12.6% ± 10% | 11 ($96.58) |
| `blend_maker` | 651 | 174 | 27% | $2,042.64 | $1,740.00 | -$302.64 | -14.8% ± 6% | 51 ($161.11) |
| `calib_edge` | 1089 | 236 | 22% | $2,922.09 | $2,360.00 | -$562.09 | -19.2% ± 10% | 106 ($329.98) |
| `fade_nws_edge` | 1071 | 729 | 68% | $7,538.66 | $7,290.00 | -$248.66 | -3.3% ± 2% | 105 ($718.42) |
| `fade_blend_edge` | 1083 | 775 | 72% | $7,900.30 | $7,750.00 | -$150.30 | -1.9% ± 2% | 108 ($762.67) |
| `live_dead_no` | 18 | 17 | 94% | $159.35 | $170.00 | $10.65 | +6.7% ± 124% | 1 ($9.73) |
| `live_likely_yes` | 37 | 15 | 41% | $150.05 | $150.00 | -$0.05 | -0.0% ± 62% | 0 ($0.00) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 634 | 194 | 31% | $2,406.65 | $1,940.00 | -$466.65 | -19.4% ± 6% | 59 ($239.57) |
| `blend_edge / D0_morning` | 681 | 135 | 20% | $1,719.32 | $1,350.00 | -$369.32 | -21.5% ± 14% | 63 ($170.34) |
| `blend_maker / D-1_evening` | 232 | 87 | 38% | $969.12 | $870.00 | -$99.12 | -10.2% ± 8% | 13 ($54.18) |
| `blend_maker / D0_morning` | 419 | 87 | 21% | $1,073.52 | $870.00 | -$203.52 | -19.0% ± 8% | 38 ($106.93) |
| `blend_obs_edge / D-1_evening` | 634 | 194 | 31% | $2,406.65 | $1,940.00 | -$466.65 | -19.4% ± 6% | 59 ($239.57) |
| `blend_obs_edge / D0_morning` | 657 | 134 | 20% | $1,677.79 | $1,340.00 | -$337.79 | -20.1% ± 15% | 61 ($177.91) |
| `blend_safe_no / D-1_evening` | 29 | 22 | 76% | $265.11 | $220.00 | -$45.11 | -17.0% ± 9% | 5 ($42.85) |
| `blend_safe_no / D0_morning` | 20 | 16 | 80% | $169.61 | $160.00 | -$9.61 | -5.7% ± 21% | 6 ($53.73) |
| `calib_edge / D-1_evening` | 510 | 131 | 26% | $1,658.81 | $1,310.00 | -$348.81 | -21.0% ± 8% | 49 ($179.96) |
| `calib_edge / D0_morning` | 579 | 105 | 18% | $1,263.28 | $1,050.00 | -$213.28 | -16.9% ± 17% | 57 ($150.02) |
| `fade_blend_edge / D-1_evening` | 557 | 377 | 68% | $3,761.94 | $3,770.00 | $8.06 | +0.2% ± 3% | 57 ($378.01) |
| `fade_blend_edge / D0_morning` | 526 | 398 | 76% | $4,138.36 | $3,980.00 | -$158.36 | -3.8% ± 3% | 51 ($384.66) |
| `fade_nws_edge / D-1_evening` | 548 | 353 | 64% | $3,579.22 | $3,530.00 | -$49.22 | -1.4% ± 3% | 55 ($356.66) |
| `fade_nws_edge / D0_morning` | 523 | 376 | 72% | $3,959.44 | $3,760.00 | -$199.44 | -5.0% ± 3% | 50 ($361.76) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 18 | 17 | 94% | $159.35 | $170.00 | $10.65 | +6.7% ± 124% | 1 ($9.73) |
| `live_likely_yes / D0_live` | 37 | 15 | 41% | $150.05 | $150.00 | -$0.05 | -0.0% ± 62% | 0 ($0.00) |
| `longshot_no / D-1_evening` | 543 | 527 | 97% | $5,299.35 | $5,270.00 | -$29.35 | -0.6% ± 1% | 110 ($1,075.30) |
| `longshot_no / D0_morning` | 397 | 385 | 97% | $3,874.49 | $3,850.00 | -$24.49 | -0.6% ± 1% | 62 ($603.96) |
| `market_favorite / D-1_evening` | 670 | 365 | 54% | $3,743.60 | $3,650.00 | -$93.60 | -2.5% ± 4% | 64 ($356.10) |
| `market_favorite / D0_morning` | 661 | 445 | 67% | $4,714.99 | $4,450.00 | -$264.99 | -5.6% ± 3% | 60 ($417.51) |
| `market_safe_no / D-1_evening` | 606 | 571 | 94% | $5,742.98 | $5,710.00 | -$32.98 | -0.6% ± 1% | 59 ($561.40) |
| `market_safe_no / D0_morning` | 476 | 426 | 89% | $4,508.23 | $4,260.00 | -$248.23 | -5.5% ± 1% | 45 ($424.50) |
| `market_safe_no_97 / D-1_evening` | 720 | 704 | 98% | $7,090.20 | $7,040.00 | -$50.20 | -0.7% ± 1% | 84 ($826.95) |
| `market_safe_no_97 / D0_morning` | 539 | 528 | 98% | $5,309.36 | $5,280.00 | -$29.36 | -0.6% ± 1% | 41 ($404.06) |
| `nws_edge / D-1_evening` | 661 | 212 | 32% | $2,525.48 | $2,120.00 | -$405.48 | -16.1% ± 7% | 63 ($241.19) |
| `nws_edge / D0_morning` | 692 | 152 | 22% | $1,916.96 | $1,520.00 | -$396.96 | -20.7% ± 5% | 63 ($192.81) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $37.68 | $5.15 | -$25.27 | -$55.10 | -$33.33 | $56.16 | -$9.29 | -$41.56 | $13.64 | - | - | - | - | - | - | - | $10.64 | -$1.25 | $3.02 | -$22.28 | -$49.31 | $40.91 | -$31.02 | -$74.98 | -$46.15 | -$11.64 | -$105.20 | -$20.48 | -$7.93 | -$7.18 | $16.18 |
| `market_safe_no` | $6.09 | -$91.70 | $3.28 | $2.13 | -$15.89 | $4.50 | $3.67 | -$35.61 | $13.05 | - | - | - | - | - | - | - | $3.77 | $12.55 | -$11.11 | -$4.07 | -$6.86 | $4.70 | -$51.27 | -$10.51 | -$11.08 | $8.80 | -$61.20 | -$49.20 | $2.43 | $20.91 | -$18.59 |
| `market_safe_no_97` | $7.47 | -$3.79 | -$10.46 | -$2.71 | -$11.99 | $8.28 | -$8.93 | -$0.10 | $7.02 | - | - | - | - | - | - | - | -$4.33 | $6.12 | -$31.99 | $6.48 | -$11.18 | -$10.91 | -$41.00 | $6.30 | $7.74 | $8.01 | -$11.18 | $0.17 | $6.84 | $5.40 | -$0.82 |
| `longshot_no` | $10.21 | -$19.27 | -$9.15 | $9.59 | -$27.81 | $10.90 | -$0.28 | $6.58 | $8.23 | - | - | - | - | - | - | - | $6.69 | $7.95 | -$25.49 | $0.07 | $9.33 | $8.92 | -$48.84 | $8.15 | $8.66 | $5.09 | -$20.48 | -$0.79 | $0.16 | $8.06 | -$10.32 |
| `nws_edge` | -$71.27 | $28.15 | -$34.12 | $0.14 | -$30.95 | -$54.74 | -$8.25 | -$11.20 | -$31.21 | - | - | - | - | - | - | - | -$78.40 | -$59.08 | $9.31 | -$23.43 | -$3.45 | -$76.32 | -$28.73 | $24.68 | -$27.71 | -$72.90 | $11.71 | -$83.32 | -$66.86 | -$15.73 | -$98.76 |
| `blend_edge` | -$57.29 | -$23.13 | -$52.70 | -$2.09 | $3.85 | -$54.67 | -$74.47 | -$2.19 | -$45.25 | - | - | - | - | - | - | - | -$71.76 | -$75.70 | -$8.70 | -$14.75 | $20.65 | -$85.37 | -$33.59 | $5.81 | $3.12 | -$38.99 | $21.58 | -$96.86 | -$51.41 | -$9.18 | -$92.88 |
| `blend_obs_edge` | -$60.59 | -$22.91 | -$52.38 | -$3.68 | $10.00 | -$54.04 | -$77.39 | -$2.19 | -$45.14 | - | - | - | - | - | - | - | -$70.81 | -$76.12 | -$8.30 | -$9.97 | $22.20 | -$72.08 | -$34.47 | $4.15 | $2.26 | -$30.88 | $30.29 | -$101.73 | -$56.20 | -$8.85 | -$85.61 |
| `blend_safe_no` | $1.03 | -$17.23 | $0.74 | - | -$7.95 | $0.27 | -$6.83 | -$4.39 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | -$6.73 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.46 | -$4.77 | $1.12 | - | - |
| `blend_maker` | -$35.40 | -$22.33 | $8.58 | $27.62 | -$30.17 | -$16.10 | -$37.28 | -$4.58 | $11.33 | - | - | - | - | - | - | - | -$10.01 | -$25.40 | -$33.76 | -$27.96 | $21.53 | -$50.26 | -$31.04 | -$7.26 | $6.89 | -$17.12 | $4.98 | -$4.75 | -$20.75 | $3.32 | -$12.72 |
| `calib_edge` | -$54.82 | -$1.07 | -$46.07 | $10.34 | $10.31 | -$50.91 | -$67.41 | $9.47 | -$11.28 | - | - | - | - | - | - | - | -$46.02 | -$67.49 | -$29.44 | -$15.64 | $25.83 | -$50.79 | -$25.64 | -$10.04 | $31.46 | -$27.86 | $43.62 | -$72.04 | -$49.41 | $7.54 | -$74.73 |
| `fade_nws_edge` | $20.34 | -$58.05 | $2.21 | -$36.46 | -$3.27 | $13.96 | -$29.54 | -$33.37 | $0.90 | - | - | - | - | - | - | - | $13.82 | $35.26 | -$39.98 | -$7.72 | -$61.60 | $38.32 | -$15.38 | -$72.63 | -$21.66 | $12.25 | -$55.31 | $26.15 | $26.75 | -$28.49 | $24.84 |
| `fade_blend_edge` | $13.10 | -$12.03 | $17.25 | -$38.58 | -$31.35 | $17.19 | $20.19 | -$39.72 | $5.83 | - | - | - | - | - | - | - | $14.69 | $44.70 | -$23.01 | -$10.65 | -$66.24 | $47.77 | -$3.09 | -$50.53 | -$48.93 | -$16.53 | -$47.51 | $40.39 | $14.89 | -$33.52 | $35.39 |
| `live_dead_no` | $0.65 | - | - | - | - | - | $0.37 | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.73 | $1.41 | - | $1.10 | - | - | - | $0.55 | - |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | -$0.11 | - | $4.16 | $2.84 | $1.11 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | -$0.11 | $1.49 | $1.03 | $1.31 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1455 | $9,015.40 | $216.80 | $617.25 (1353 bets) | 63% | 61% | - | 9.3% |
| `market_safe_no` | 1186 | $11,186.20 | $50.91 | $380.65 (1103 bets) | 95% | 92% | - | 3.9% |
| `market_safe_no_97` | 1384 | $13,607.30 | $23.27 | $225.45 | 98% | 98% | - | 1.8% |
| `longshot_no` | 1112 | $10,827.90 | $25.20 | $175.80 | 98% | 97% | - | 1.9% |
| `nws_edge` | 1479 | $4,692.90 | $183.54 | $373.60 (1370 bets) | 33% | 27% | 69% | 11.9% |
| `blend_edge` | 1437 | $4,361.30 | $174.58 | $344.95 (1328 bets) | 32% | 25% | 60% | 11.9% |
| `blend_obs_edge` | 1411 | $4,328.40 | $173.52 | $343.45 (1302 bets) | 32% | 25% | 58% | 11.9% |
| `blend_safe_no` | 60 | $527.30 | $4.00 | $21.45 (47 bets) | 89% | 78% | 99% | 4.8% |
| `blend_maker` | 685 | $2,129.90 | $25.24 | -$243.15 | 31% | 27% | 66% | -10.2% |
| `calib_edge` | 1195 | $3,118.60 | $133.47 | $233.05 | 27% | 22% | 39% | 11.8% |
| `fade_nws_edge` | 1176 | $8,105.50 | $151.58 | $352.75 | 70% | 68% | 28% | 6.2% |
| `fade_blend_edge` | 1191 | $8,519.80 | $143.17 | $326.55 | 73% | 72% | 39% | 5.5% |
| `live_dead_no` | 19 | $168.20 | $0.88 | $14.90 | 89% | 94% | 100% | 9.4% |
| `live_likely_yes` | 37 | $147.90 | $2.15 | $8.20 (34 bets) | 41% | 41% | - | 7.0% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 1403 placed, 685 filled, 701 expired unfilled, 17 still resting (fill rate 49% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.3 | +1.5 | +2.1 | +1.6 |
| CHI | +1.1 | +0.8 | +0.0 | -0.5 |
| MIA | +1.5 | +0.9 | +0.9 | +0.3 |
| AUS | +1.7 | +1.6 | -3.0 | -3.5 |
| DEN | +1.3 | +1.7 | -1.6 | -2.8 |
| LAX | +0.7 | +0.9 | +2.7 | +2.8 |
| PHL | +1.9 | +1.1 | +0.9 | -0.1 |
| HOU | +1.2 | +0.7 | +0.0 | -0.3 |
| DAL | +2.3 | +1.9 | +0.1 | -0.4 |
| PHX | +1.3 | +0.8 | +4.1 | +3.8 |
| SAN | +0.2 | -0.0 | -0.2 | -0.9 |
| SEA | +1.5 | +1.3 | +0.2 | +0.3 |
| SFO | +0.8 | +0.3 | +0.5 | +0.3 |
| ATL | +1.8 | +1.8 | +0.3 | +0.0 |
| BOS | +1.5 | +1.3 | +1.1 | +1.0 |
| DCA | +1.5 | +1.2 | +0.8 | +0.1 |
| LAS | +0.4 | +0.3 | +2.1 | +1.4 |
| MSP | +1.6 | +1.0 | +0.3 | +0.2 |
| MSY | +1.4 | +1.5 | -0.8 | -1.0 |
| OKC | +1.0 | +0.9 | -2.1 | -2.6 |
| SAT | +1.4 | +1.2 | -0.8 | -1.5 |
| EWR | +1.9 | +1.4 | +0.5 | +0.2 |
| SDF | +1.5 | +1.3 | -0.1 | -0.9 |
| TTN | +1.7 | +1.0 | -0.7 | -0.5 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 684 | 1.15 | -0.08 | 55% |
| blend_edge (bias-corrected) | D-1_evening | 684 | 1.74 | -0.12 | 38% |
| nws_hourly | D-1_evening | 684 | 1.93 | -0.06 | 16% |
| om_nbm | D-1_evening | 684 | 2.04 | -0.07 | 31% |
| om_icon | D-1_evening | 684 | 2.40 | +0.24 | 26% |
| nws_grid | D-1_evening | 684 | 2.44 | -0.17 | 17% |
| nws_text | D-1_evening | 684 | 2.44 | -0.17 | 17% |
| nws_edge (bias-corrected) | D-1_evening | 684 | 2.51 | +0.19 | 30% |
| om_hrrr | D-1_evening | 684 | 2.74 | +0.94 | 23% |
| om_best | D-1_evening | 684 | 2.74 | +0.94 | 23% |
| om_gfs | D-1_evening | 684 | 2.74 | +0.94 | 23% |
| om_ecmwf | D-1_evening | 684 | 2.96 | +0.58 | 19% |
| om_gem | D-1_evening | 684 | 3.65 | +2.38 | 21% |
| market (price-implied) | D0_morning | 718 | 0.90 | +0.03 | 69% |
| blend_edge (bias-corrected) | D0_morning | 718 | 1.53 | +0.03 | 45% |
| om_nbm | D0_morning | 718 | 1.91 | -0.48 | 38% |
| om_icon | D0_morning | 718 | 2.12 | +0.20 | 29% |
| om_best | D0_morning | 718 | 2.17 | +0.69 | 29% |
| om_gfs | D0_morning | 718 | 2.17 | +0.69 | 29% |
| om_hrrr | D0_morning | 718 | 2.17 | +0.69 | 29% |
| nws_text | D0_morning | 718 | 2.31 | -0.26 | 19% |
| nws_grid | D0_morning | 718 | 2.32 | -0.27 | 19% |
| nws_edge (bias-corrected) | D0_morning | 718 | 2.33 | +0.03 | 31% |
| om_ecmwf | D0_morning | 718 | 2.81 | +0.31 | 22% |
| om_gem | D0_morning | 718 | 3.31 | +2.25 | 22% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 4020 | 0.1244 | 0.0948 | market |
| `blend_edge` | D0_morning | 4224 | 0.1172 | 0.0685 | market |
| `blend_maker` | D-1_evening | 3936 | 0.1226 | 0.0951 | market |
| `blend_maker` | D0_morning | 3936 | 0.1087 | 0.0693 | market |
| `blend_obs_edge` | D-1_evening | 4020 | 0.1244 | 0.0948 | market |
| `blend_obs_edge` | D0_morning | 4224 | 0.1093 | 0.0685 | market |
| `blend_safe_no` | D-1_evening | 4020 | 0.1244 | 0.0948 | market |
| `blend_safe_no` | D0_morning | 4224 | 0.1093 | 0.0685 | market |
| `calib_edge` | D-1_evening | 3654 | 0.1039 | 0.0954 | market |
| `calib_edge` | D0_morning | 3936 | 0.0801 | 0.0691 | market |
| `fade_blend_edge` | D-1_evening | 3654 | 0.1225 | 0.0954 | market |
| `fade_blend_edge` | D0_morning | 3936 | 0.1165 | 0.0691 | market |
| `fade_nws_edge` | D-1_evening | 3654 | 0.1410 | 0.0954 | market |
| `fade_nws_edge` | D0_morning | 3936 | 0.1368 | 0.0691 | market |
| `nws_edge` | D-1_evening | 4020 | 0.1411 | 0.0948 | market |
| `nws_edge` | D0_morning | 4224 | 0.1357 | 0.0685 | market |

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
| kalshi | 16 | 2026-12-26 | 38841 |
| forecasts | 16 | 2026-12-26 | 5318 |
| obs | 16 | 2026-12-26 | 364 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8611. Settled Kalshi markets stored: 6846.
