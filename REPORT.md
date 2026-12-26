# Kalshi weather paper-trading report
_Updated 2026-12-26 14:18 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1323 | 806 | 61% | $8,407.45 | $8,060.00 | -$347.45 | -4.1% ± 2% | 122 ($757.11) |
| `market_safe_no` | 1075 | 990 | 92% | $10,184.42 | $9,900.00 | -$284.42 | -2.8% ± 1% | 105 ($995.55) |
| `market_safe_no_97` | 1246 | 1219 | 98% | $12,271.72 | $12,190.00 | -$81.72 | -0.7% ± 0% | 129 ($1,270.20) |
| `longshot_no` | 926 | 898 | 97% | $9,036.46 | $8,980.00 | -$56.46 | -0.6% ± 1% | 174 ($1,699.47) |
| `nws_edge` | 1345 | 360 | 27% | $4,413.75 | $3,600.00 | -$813.75 | -18.4% ± 4% | 124 ($430.59) |
| `blend_edge` | 1307 | 327 | 25% | $4,102.34 | $3,270.00 | -$832.34 | -20.3% ± 8% | 120 ($411.15) |
| `blend_obs_edge` | 1283 | 326 | 25% | $4,056.75 | $3,260.00 | -$796.75 | -19.6% ± 8% | 118 ($415.52) |
| `blend_safe_no` | 49 | 38 | 78% | $434.72 | $380.00 | -$54.72 | -12.6% ± 10% | 10 ($86.85) |
| `blend_maker` | 645 | 171 | 27% | $2,024.42 | $1,710.00 | -$314.42 | -15.5% ± 6% | 50 ($158.00) |
| `calib_edge` | 1082 | 234 | 22% | $2,905.51 | $2,340.00 | -$565.51 | -19.5% ± 10% | 104 ($319.46) |
| `fade_nws_edge` | 1064 | 726 | 68% | $7,491.09 | $7,260.00 | -$231.09 | -3.1% ± 2% | 104 ($710.50) |
| `fade_blend_edge` | 1076 | 770 | 72% | $7,848.20 | $7,700.00 | -$148.20 | -1.9% ± 2% | 108 ($763.76) |
| `live_dead_no` | 18 | 17 | 94% | $159.35 | $170.00 | $10.65 | +6.7% ± 124% | 1 ($9.73) |
| `live_likely_yes` | 37 | 15 | 41% | $150.05 | $150.00 | -$0.05 | -0.0% ± 62% | 0 ($0.00) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 630 | 192 | 30% | $2,386.31 | $1,920.00 | -$466.31 | -19.5% ± 6% | 63 ($259.91) |
| `blend_edge / D0_morning` | 677 | 135 | 20% | $1,716.03 | $1,350.00 | -$366.03 | -21.3% ± 15% | 57 ($151.24) |
| `blend_maker / D-1_evening` | 229 | 85 | 37% | $958.09 | $850.00 | -$108.09 | -11.3% ± 8% | 16 ($65.21) |
| `blend_maker / D0_morning` | 416 | 86 | 21% | $1,066.33 | $860.00 | -$206.33 | -19.3% ± 8% | 34 ($92.79) |
| `blend_obs_edge / D-1_evening` | 630 | 192 | 30% | $2,386.31 | $1,920.00 | -$466.31 | -19.5% ± 6% | 63 ($259.91) |
| `blend_obs_edge / D0_morning` | 653 | 134 | 21% | $1,670.44 | $1,340.00 | -$330.44 | -19.8% ± 15% | 55 ($155.61) |
| `blend_safe_no / D-1_evening` | 29 | 22 | 76% | $265.11 | $220.00 | -$45.11 | -17.0% ± 9% | 5 ($42.85) |
| `blend_safe_no / D0_morning` | 20 | 16 | 80% | $169.61 | $160.00 | -$9.61 | -5.7% ± 21% | 5 ($44.00) |
| `calib_edge / D-1_evening` | 507 | 129 | 25% | $1,645.52 | $1,290.00 | -$355.52 | -21.6% ± 8% | 52 ($193.25) |
| `calib_edge / D0_morning` | 575 | 105 | 18% | $1,259.99 | $1,050.00 | -$209.99 | -16.7% ± 17% | 52 ($126.21) |
| `fade_blend_edge / D-1_evening` | 553 | 375 | 68% | $3,739.01 | $3,750.00 | $10.99 | +0.3% ± 3% | 61 ($400.94) |
| `fade_blend_edge / D0_morning` | 523 | 395 | 76% | $4,109.19 | $3,950.00 | -$159.19 | -3.9% ± 3% | 47 ($362.82) |
| `fade_nws_edge / D-1_evening` | 544 | 352 | 65% | $3,555.27 | $3,520.00 | -$35.27 | -1.0% ± 4% | 59 ($380.61) |
| `fade_nws_edge / D0_morning` | 520 | 374 | 72% | $3,935.82 | $3,740.00 | -$195.82 | -5.0% ± 3% | 45 ($329.89) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 18 | 17 | 94% | $159.35 | $170.00 | $10.65 | +6.7% ± 124% | 1 ($9.73) |
| `live_likely_yes / D0_live` | 37 | 15 | 41% | $150.05 | $150.00 | -$0.05 | -0.0% ± 62% | 0 ($0.00) |
| `longshot_no / D-1_evening` | 537 | 521 | 97% | $5,240.80 | $5,210.00 | -$30.80 | -0.6% ± 1% | 116 ($1,133.85) |
| `longshot_no / D0_morning` | 389 | 377 | 97% | $3,795.66 | $3,770.00 | -$25.66 | -0.7% ± 1% | 58 ($565.62) |
| `market_favorite / D-1_evening` | 666 | 364 | 55% | $3,719.65 | $3,640.00 | -$79.65 | -2.1% ± 4% | 68 ($380.05) |
| `market_favorite / D0_morning` | 657 | 442 | 67% | $4,687.80 | $4,420.00 | -$267.80 | -5.7% ± 3% | 54 ($377.06) |
| `market_safe_no / D-1_evening` | 601 | 566 | 94% | $5,694.99 | $5,660.00 | -$34.99 | -0.6% ± 1% | 64 ($609.39) |
| `market_safe_no / D0_morning` | 474 | 424 | 89% | $4,489.43 | $4,240.00 | -$249.43 | -5.6% ± 1% | 41 ($386.16) |
| `market_safe_no_97 / D-1_evening` | 715 | 699 | 98% | $7,041.19 | $6,990.00 | -$51.19 | -0.7% ± 1% | 89 ($875.96) |
| `market_safe_no_97 / D0_morning` | 531 | 520 | 98% | $5,230.53 | $5,200.00 | -$30.53 | -0.6% ± 1% | 40 ($394.24) |
| `nws_edge / D-1_evening` | 657 | 209 | 32% | $2,505.82 | $2,090.00 | -$415.82 | -16.6% ± 7% | 67 ($260.85) |
| `nws_edge / D0_morning` | 688 | 151 | 22% | $1,907.93 | $1,510.00 | -$397.93 | -20.9% ± 5% | 57 ($169.74) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $37.68 | $5.15 | -$25.27 | -$55.10 | -$33.33 | $56.16 | -$5.52 | -$41.56 | $13.64 | - | - | - | - | - | - | - | $10.64 | -$1.25 | $3.02 | -$22.28 | -$49.31 | $40.91 | -$31.02 | -$74.98 | -$38.78 | -$11.64 | -$105.20 | -$20.48 | -$7.93 | -$7.18 | $16.18 |
| `market_safe_no` | $6.09 | -$91.70 | $3.28 | $2.13 | -$15.89 | $4.50 | $1.47 | -$35.61 | $13.05 | - | - | - | - | - | - | - | $3.77 | $12.55 | -$11.11 | -$4.07 | -$6.86 | $4.70 | -$51.27 | -$10.51 | -$12.09 | $8.80 | -$61.20 | -$49.20 | $2.43 | $20.91 | -$18.59 |
| `market_safe_no_97` | $7.47 | -$3.79 | -$10.46 | -$2.71 | -$11.99 | $8.28 | -$10.01 | -$0.10 | $7.02 | - | - | - | - | - | - | - | -$4.33 | $6.12 | -$31.99 | $6.48 | -$11.18 | -$10.91 | -$41.00 | $6.30 | $6.66 | $8.01 | -$11.18 | $0.17 | $6.84 | $5.40 | -$0.82 |
| `longshot_no` | $10.21 | -$19.27 | -$9.15 | $9.59 | -$27.81 | $10.90 | -$1.82 | $6.58 | $8.23 | - | - | - | - | - | - | - | $6.69 | $7.95 | -$25.49 | $0.07 | $9.33 | $8.92 | -$48.84 | $8.15 | $7.58 | $5.09 | -$20.48 | -$0.79 | $0.16 | $8.06 | -$10.32 |
| `nws_edge` | -$71.27 | $28.15 | -$34.12 | $0.14 | -$30.95 | -$54.74 | -$7.20 | -$11.20 | -$31.21 | - | - | - | - | - | - | - | -$78.40 | -$59.08 | $9.31 | -$23.43 | -$3.45 | -$76.32 | -$28.73 | $24.68 | -$40.07 | -$72.90 | $11.71 | -$83.32 | -$66.86 | -$15.73 | -$98.76 |
| `blend_edge` | -$57.29 | -$23.13 | -$52.70 | -$2.09 | $3.85 | -$54.67 | -$58.48 | -$2.19 | -$45.25 | - | - | - | - | - | - | - | -$71.76 | -$75.70 | -$8.70 | -$14.75 | $20.65 | -$85.37 | -$33.59 | $5.81 | -$9.24 | -$38.99 | $21.58 | -$96.86 | -$51.41 | -$9.18 | -$92.88 |
| `blend_obs_edge` | -$60.59 | -$22.91 | -$52.38 | -$3.68 | $10.00 | -$54.04 | -$61.40 | -$2.19 | -$45.14 | - | - | - | - | - | - | - | -$70.81 | -$76.12 | -$8.30 | -$9.97 | $22.20 | -$72.08 | -$34.47 | $4.15 | -$6.04 | -$30.88 | $30.29 | -$101.73 | -$56.20 | -$8.85 | -$85.61 |
| `blend_safe_no` | $1.03 | -$17.23 | $0.74 | - | -$7.95 | $0.27 | -$6.83 | -$4.39 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | -$6.73 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.46 | -$4.77 | $1.12 | - | - |
| `blend_maker` | -$35.40 | -$22.33 | $8.58 | $27.62 | -$30.17 | -$16.10 | -$32.52 | -$4.58 | $11.33 | - | - | - | - | - | - | - | -$10.01 | -$25.40 | -$33.76 | -$27.96 | $21.53 | -$50.26 | -$31.04 | -$7.26 | -$9.65 | -$17.12 | $4.98 | -$4.75 | -$20.75 | $3.32 | -$12.72 |
| `calib_edge` | -$54.82 | -$1.07 | -$46.07 | $10.34 | $10.31 | -$50.91 | -$58.47 | $9.47 | -$11.28 | - | - | - | - | - | - | - | -$46.02 | -$67.49 | -$29.44 | -$15.64 | $25.83 | -$50.79 | -$25.64 | -$10.04 | $19.10 | -$27.86 | $43.62 | -$72.04 | -$49.41 | $7.54 | -$74.73 |
| `fade_nws_edge` | $20.34 | -$58.05 | $2.21 | -$36.46 | -$3.27 | $13.96 | -$25.77 | -$33.37 | $0.90 | - | - | - | - | - | - | - | $13.82 | $35.26 | -$39.98 | -$7.72 | -$61.60 | $38.32 | -$15.38 | -$72.63 | -$7.86 | $12.25 | -$55.31 | $26.15 | $26.75 | -$28.49 | $24.84 |
| `fade_blend_edge` | $13.10 | -$12.03 | $17.25 | -$38.58 | -$31.35 | $17.19 | $8.49 | -$39.72 | $5.83 | - | - | - | - | - | - | - | $14.69 | $44.70 | -$23.01 | -$10.65 | -$66.24 | $47.77 | -$3.09 | -$50.53 | -$35.13 | -$16.53 | -$47.51 | $40.39 | $14.89 | -$33.52 | $35.39 |
| `live_dead_no` | $0.65 | - | - | - | - | - | $0.37 | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.73 | $1.41 | - | $1.10 | - | - | - | $0.55 | - |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | -$0.11 | - | $4.16 | $2.84 | $1.11 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | -$0.11 | $1.49 | $1.03 | $1.31 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1445 | $8,949.20 | $215.36 | $612.50 (1343 bets) | 63% | 61% | - | 9.3% |
| `market_safe_no` | 1180 | $11,129.30 | $50.67 | $379.35 (1097 bets) | 95% | 92% | - | 3.9% |
| `market_safe_no_97` | 1375 | $13,518.80 | $23.12 | $224.35 | 98% | 98% | - | 1.8% |
| `longshot_no` | 1100 | $10,711.00 | $24.93 | $174.20 | 98% | 97% | - | 1.9% |
| `nws_edge` | 1469 | $4,662.00 | $182.34 | $370.95 (1360 bets) | 33% | 27% | 69% | 11.9% |
| `blend_edge` | 1427 | $4,339.80 | $173.69 | $344.10 (1318 bets) | 32% | 25% | 60% | 11.9% |
| `blend_obs_edge` | 1401 | $4,299.90 | $172.37 | $341.85 (1292 bets) | 32% | 25% | 58% | 12.0% |
| `blend_safe_no` | 59 | $517.60 | $3.97 | $21.30 (46 bets) | 88% | 78% | 99% | 4.9% |
| `blend_maker` | 680 | $2,113.40 | $25.06 | -$242.00 | 31% | 27% | 66% | -10.3% |
| `calib_edge` | 1186 | $3,092.50 | $132.47 | $231.85 | 27% | 22% | 39% | 11.8% |
| `fade_nws_edge` | 1168 | $8,051.10 | $150.49 | $350.20 | 70% | 68% | 28% | 6.2% |
| `fade_blend_edge` | 1184 | $8,469.60 | $142.36 | $325.85 | 73% | 72% | 39% | 5.5% |
| `live_dead_no` | 19 | $168.20 | $0.88 | $14.90 | 89% | 94% | 100% | 9.4% |
| `live_likely_yes` | 37 | $147.90 | $2.15 | $8.20 (34 bets) | 41% | 41% | - | 7.0% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 1393 placed, 680 filled, 698 expired unfilled, 15 still resting (fill rate 49% of decided orders).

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
| `blend_edge` | D-1_evening | 3996 | 0.1245 | 0.0947 | market |
| `blend_edge` | D0_morning | 4200 | 0.1172 | 0.0685 | market |
| `blend_maker` | D-1_evening | 3912 | 0.1226 | 0.0950 | market |
| `blend_maker` | D0_morning | 3912 | 0.1087 | 0.0693 | market |
| `blend_obs_edge` | D-1_evening | 3996 | 0.1245 | 0.0947 | market |
| `blend_obs_edge` | D0_morning | 4200 | 0.1093 | 0.0685 | market |
| `blend_safe_no` | D-1_evening | 3996 | 0.1245 | 0.0947 | market |
| `blend_safe_no` | D0_morning | 4200 | 0.1093 | 0.0685 | market |
| `calib_edge` | D-1_evening | 3630 | 0.1039 | 0.0952 | market |
| `calib_edge` | D0_morning | 3912 | 0.0801 | 0.0692 | market |
| `fade_blend_edge` | D-1_evening | 3630 | 0.1225 | 0.0952 | market |
| `fade_blend_edge` | D0_morning | 3912 | 0.1165 | 0.0692 | market |
| `fade_nws_edge` | D-1_evening | 3630 | 0.1409 | 0.0952 | market |
| `fade_nws_edge` | D0_morning | 3912 | 0.1367 | 0.0692 | market |
| `nws_edge` | D-1_evening | 3996 | 0.1411 | 0.0947 | market |
| `nws_edge` | D0_morning | 4200 | 0.1356 | 0.0685 | market |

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
| kalshi | 16 | 2026-12-26 | 36108 |
| forecasts | 16 | 2026-12-26 | 4797 |
| obs | 16 | 2026-12-26 | 340 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8611. Settled Kalshi markets stored: 6822.
