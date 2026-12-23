# Kalshi weather paper-trading report
_Updated 2026-12-23 13:06 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 989 | 609 | 62% | $6,359.43 | $6,090.00 | -$269.43 | -4.2% ± 3% | 173 ($1,039.56) |
| `market_safe_no` | 772 | 710 | 92% | $7,321.79 | $7,100.00 | -$221.79 | -3.0% ± 1% | 161 ($1,522.08) |
| `market_safe_no_97` | 906 | 887 | 98% | $8,922.21 | $8,870.00 | -$52.21 | -0.6% ± 0% | 173 ($1,702.91) |
| `longshot_no` | 466 | 449 | 96% | $4,552.11 | $4,490.00 | -$62.11 | -1.4% ± 1% | 234 ($2,278.80) |
| `nws_edge` | 1006 | 272 | 27% | $3,323.73 | $2,720.00 | -$603.73 | -18.2% ± 5% | 179 ($606.16) |
| `blend_edge` | 978 | 246 | 25% | $3,122.58 | $2,460.00 | -$662.58 | -21.2% ± 11% | 169 ($535.78) |
| `blend_obs_edge` | 961 | 246 | 26% | $3,076.39 | $2,460.00 | -$616.39 | -20.0% ± 11% | 166 ($539.59) |
| `blend_safe_no` | 32 | 23 | 72% | $278.86 | $230.00 | -$48.86 | -17.5% ± 15% | 14 ($124.73) |
| `blend_maker` | 505 | 133 | 26% | $1,581.06 | $1,330.00 | -$251.06 | -15.9% ± 7% | 82 ($267.61) |
| `calib_edge` | 792 | 174 | 22% | $2,162.09 | $1,740.00 | -$422.09 | -19.5% ± 13% | 146 ($402.00) |
| `fade_nws_edge` | 786 | 536 | 68% | $5,552.70 | $5,360.00 | -$192.70 | -3.5% ± 3% | 153 ($1,060.88) |
| `fade_blend_edge` | 788 | 563 | 71% | $5,726.09 | $5,630.00 | -$96.09 | -1.7% ± 3% | 152 ($1,108.45) |
| `live_dead_no` | 14 | 13 | 93% | $122.24 | $130.00 | $7.76 | +6.3% ± 159% | 1 ($9.35) |
| `live_likely_yes` | 26 | 10 | 38% | $91.50 | $100.00 | $8.50 | +9.3% ± 89% | 3 ($24.73) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 468 | 145 | 31% | $1,789.58 | $1,450.00 | -$339.58 | -19.0% ± 7% | 89 ($339.68) |
| `blend_edge / D0_morning` | 510 | 101 | 20% | $1,333.00 | $1,010.00 | -$323.00 | -24.2% ± 19% | 80 ($196.10) |
| `blend_maker / D-1_evening` | 174 | 66 | 38% | $727.26 | $660.00 | -$67.26 | -9.2% ± 9% | 31 ($132.22) |
| `blend_maker / D0_morning` | 331 | 67 | 20% | $853.80 | $670.00 | -$183.80 | -21.5% ± 10% | 51 ($135.39) |
| `blend_obs_edge / D-1_evening` | 468 | 145 | 31% | $1,789.58 | $1,450.00 | -$339.58 | -19.0% ± 7% | 89 ($339.68) |
| `blend_obs_edge / D0_morning` | 493 | 101 | 20% | $1,286.81 | $1,010.00 | -$276.81 | -21.5% ± 20% | 77 ($199.91) |
| `blend_safe_no / D-1_evening` | 18 | 12 | 67% | $162.07 | $120.00 | -$42.07 | -26.0% ± 12% | 8 ($71.00) |
| `blend_safe_no / D0_morning` | 14 | 11 | 79% | $116.79 | $110.00 | -$6.79 | -5.8% ± 29% | 6 ($53.73) |
| `calib_edge / D-1_evening` | 366 | 96 | 26% | $1,207.92 | $960.00 | -$247.92 | -20.5% ± 11% | 73 ($241.77) |
| `calib_edge / D0_morning` | 426 | 78 | 18% | $954.17 | $780.00 | -$174.17 | -18.3% ± 23% | 73 ($160.23) |
| `fade_blend_edge / D-1_evening` | 394 | 263 | 67% | $2,633.39 | $2,630.00 | -$3.39 | -0.1% ± 4% | 87 ($595.90) |
| `fade_blend_edge / D0_morning` | 394 | 300 | 76% | $3,092.70 | $3,000.00 | -$92.70 | -3.0% ± 3% | 65 ($512.55) |
| `fade_nws_edge / D-1_evening` | 391 | 251 | 64% | $2,538.59 | $2,510.00 | -$28.59 | -1.1% ± 4% | 88 ($572.62) |
| `fade_nws_edge / D0_morning` | 395 | 285 | 72% | $3,014.11 | $2,850.00 | -$164.11 | -5.4% ± 3% | 65 ($488.26) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 14 | 13 | 93% | $122.24 | $130.00 | $7.76 | +6.3% ± 159% | 1 ($9.35) |
| `live_likely_yes / D0_live` | 26 | 10 | 38% | $91.50 | $100.00 | $8.50 | +9.3% ± 89% | 3 ($24.73) |
| `longshot_no / D-1_evening` | 248 | 238 | 96% | $2,420.70 | $2,380.00 | -$40.70 | -1.7% ± 1% | 145 ($1,413.45) |
| `longshot_no / D0_morning` | 218 | 211 | 97% | $2,131.41 | $2,110.00 | -$21.41 | -1.0% ± 1% | 89 ($865.35) |
| `market_favorite / D-1_evening` | 493 | 276 | 56% | $2,784.14 | $2,760.00 | -$24.14 | -0.9% ± 4% | 97 ($524.99) |
| `market_favorite / D0_morning` | 496 | 333 | 67% | $3,575.29 | $3,330.00 | -$245.29 | -6.9% ± 3% | 76 ($514.57) |
| `market_safe_no / D-1_evening` | 424 | 399 | 94% | $4,020.68 | $3,990.00 | -$30.68 | -0.8% ± 1% | 97 ($916.84) |
| `market_safe_no / D0_morning` | 348 | 311 | 89% | $3,301.11 | $3,110.00 | -$191.11 | -5.8% ± 2% | 64 ($605.24) |
| `market_safe_no_97 / D-1_evening` | 500 | 488 | 98% | $4,923.41 | $4,880.00 | -$43.41 | -0.9% ± 1% | 107 ($1,053.17) |
| `market_safe_no_97 / D0_morning` | 406 | 399 | 98% | $3,998.80 | $3,990.00 | -$8.80 | -0.2% ± 1% | 66 ($649.74) |
| `nws_edge / D-1_evening` | 486 | 157 | 32% | $1,871.21 | $1,570.00 | -$301.21 | -16.1% ± 8% | 97 ($381.18) |
| `nws_edge / D0_morning` | 520 | 115 | 22% | $1,452.52 | $1,150.00 | -$302.52 | -20.8% ± 6% | 82 ($224.98) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $26.29 | $14.29 | -$24.29 | -$57.97 | -$12.45 | $28.81 | -$32.02 | -$37.26 | $18.09 | - | - | - | - | - | - | - | -$22.41 | -$3.91 | $10.81 | -$16.83 | -$54.26 | $40.86 | -$5.17 | -$55.55 | -$15.88 | -$8.43 | -$72.04 | -$12.95 | $20.04 | $1.34 | $1.46 |
| `market_safe_no` | -$1.28 | -$61.32 | $6.36 | -$5.56 | -$14.12 | $6.53 | -$5.35 | -$13.84 | $7.12 | - | - | - | - | - | - | - | $1.74 | $9.04 | -$21.68 | $4.15 | -$13.64 | -$3.15 | -$39.13 | -$18.19 | -$15.98 | $5.10 | -$35.56 | -$21.77 | $17.52 | $16.01 | -$24.79 |
| `market_safe_no_97` | $4.14 | -$4.96 | $6.21 | -$5.23 | -$4.24 | $6.30 | -$11.72 | -$3.52 | $5.22 | - | - | - | - | - | - | - | -$5.23 | $4.59 | -$24.06 | $4.50 | -$12.98 | -$13.88 | -$22.71 | $4.50 | $5.40 | $6.93 | $6.30 | -$3.70 | $5.40 | $4.05 | -$3.52 |
| `longshot_no` | $5.21 | -$6.27 | -$4.53 | $3.72 | -$24.69 | $3.45 | -$5.75 | $3.25 | $3.75 | - | - | - | - | - | - | - | $4.96 | $4.11 | -$23.21 | -$5.06 | $4.28 | $4.29 | -$35.45 | $3.75 | $4.84 | $3.91 | -$4.03 | $3.19 | $6.50 | $4.02 | -$16.35 |
| `nws_edge` | -$67.34 | $20.18 | -$21.08 | -$7.37 | -$28.00 | -$32.43 | $12.12 | -$16.21 | -$8.61 | - | - | - | - | - | - | - | -$34.11 | -$45.76 | $2.09 | -$18.17 | $34.83 | -$78.75 | -$42.08 | $8.71 | -$42.73 | -$67.89 | $24.45 | -$52.61 | -$60.83 | -$20.67 | -$61.47 |
| `blend_edge` | -$55.86 | $0.16 | -$41.99 | $5.42 | $5.40 | -$32.68 | -$32.63 | -$14.56 | -$33.48 | - | - | - | - | - | - | - | -$32.84 | -$55.19 | -$11.88 | -$10.71 | $36.05 | -$78.18 | -$34.71 | -$16.38 | -$22.89 | -$34.20 | $16.24 | -$61.25 | -$51.56 | -$20.20 | -$84.66 |
| `blend_obs_edge` | -$59.16 | $0.38 | -$41.78 | $5.42 | $12.82 | -$36.10 | -$32.41 | -$15.09 | -$33.37 | - | - | - | - | - | - | - | -$31.78 | -$55.61 | -$9.15 | -$6.04 | $37.49 | -$68.34 | -$35.59 | -$16.38 | -$19.69 | -$26.09 | $24.84 | -$66.23 | -$47.05 | -$20.09 | -$77.39 |
| `blend_safe_no` | $1.03 | -$17.50 | $0.74 | - | -$8.41 | $0.27 | -$7.57 | -$9.44 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | $0.37 | $0.27 | - | -$0.83 | $2.52 | $0.27 | - | - | - | $3.66 | - | - | - |
| `blend_maker` | -$36.08 | -$16.40 | $7.21 | $17.44 | -$18.81 | -$7.26 | -$4.86 | -$6.98 | -$0.16 | - | - | - | - | - | - | - | -$0.69 | -$8.86 | -$25.22 | -$24.30 | $28.13 | -$48.33 | -$30.83 | -$10.84 | -$9.00 | -$14.48 | $5.83 | $3.95 | -$30.34 | -$3.52 | -$16.66 |
| `calib_edge` | -$57.30 | $19.43 | -$39.48 | $18.06 | $18.29 | -$29.40 | -$30.49 | -$5.98 | $0.49 | - | - | - | - | - | - | - | -$11.73 | -$50.07 | -$29.79 | -$11.71 | $39.52 | -$54.18 | -$26.98 | -$25.83 | $2.05 | -$28.65 | $41.82 | -$46.11 | -$45.21 | $2.18 | -$71.02 |
| `fade_nws_edge` | $28.67 | -$40.02 | -$4.83 | -$23.06 | $3.88 | $2.96 | -$37.09 | -$16.38 | -$9.21 | - | - | - | - | - | - | - | -$21.70 | $31.15 | -$19.29 | -$3.88 | -$83.31 | $46.61 | $5.47 | -$46.47 | $4.83 | $16.02 | -$56.30 | $4.59 | $33.90 | -$14.41 | $5.17 |
| `fade_blend_edge` | $21.65 | -$25.21 | $15.97 | -$36.35 | -$24.26 | $7.81 | -$10.53 | -$18.34 | $6.61 | - | - | - | - | - | - | - | -$16.51 | $33.67 | -$9.04 | -$5.83 | -$73.21 | $47.60 | $4.88 | -$18.49 | -$13.33 | -$12.76 | -$35.23 | $14.90 | $23.41 | -$16.81 | $43.31 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.27 | - | - | $0.45 | - | - | - | $0.55 | - |
| `live_likely_yes` | $1.12 | -$3.38 | - | - | -$0.11 | - | $0.82 | $2.84 | -$0.11 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $11.72 | - | $1.60 | - | $1.31 | -$0.11 | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1162 | $7,226.30 | $172.69 | $474.25 (1060 bets) | 64% | 62% | - | 9.0% |
| `market_safe_no` | 933 | $8,804.00 | $39.87 | $269.90 (850 bets) | 95% | 92% | - | 3.5% |
| `market_safe_no_97` | 1079 | $10,606.80 | $18.32 | $168.20 | 98% | 98% | - | 1.8% |
| `longshot_no` | 700 | $6,814.90 | $16.01 | $104.85 | 98% | 96% | - | 1.8% |
| `nws_edge` | 1185 | $3,781.80 | $148.09 | $297.10 (1076 bets) | 33% | 27% | 69% | 11.8% |
| `blend_edge` | 1147 | $3,517.30 | $141.06 | $278.65 (1038 bets) | 32% | 25% | 61% | 11.9% |
| `blend_obs_edge` | 1127 | $3,476.40 | $139.58 | $273.15 (1018 bets) | 32% | 26% | 59% | 11.9% |
| `blend_safe_no` | 46 | $400.40 | $3.19 | $15.50 (33 bets) | 88% | 72% | 98% | 4.7% |
| `blend_maker` | 567 | $1,776.60 | $21.08 | -$205.05 | 32% | 26% | 66% | -10.4% |
| `calib_edge` | 938 | $2,458.70 | $105.39 | $181.70 | 27% | 22% | 40% | 11.7% |
| `fade_nws_edge` | 939 | $6,493.60 | $119.98 | $280.40 | 70% | 68% | 29% | 6.2% |
| `fade_blend_edge` | 940 | $6,721.20 | $113.34 | $262.80 | 73% | 71% | 38% | 5.6% |
| `live_dead_no` | 15 | $130.90 | $0.69 | $10.60 | 88% | 93% | 100% | 8.6% |
| `live_likely_yes` | 29 | $114.50 | $1.73 | $7.15 (26 bets) | 40% | 38% | - | 7.8% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 1110 placed, 567 filled, 523 expired unfilled, 20 still resting (fill rate 52% of decided orders).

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
| `blend_edge` | D-1_evening | 2958 | 0.1259 | 0.0947 | market |
| `blend_edge` | D0_morning | 3162 | 0.1181 | 0.0689 | market |
| `blend_maker` | D-1_evening | 2874 | 0.1234 | 0.0951 | market |
| `blend_maker` | D0_morning | 2874 | 0.1085 | 0.0700 | market |
| `blend_obs_edge` | D-1_evening | 2958 | 0.1259 | 0.0947 | market |
| `blend_obs_edge` | D0_morning | 3162 | 0.1093 | 0.0689 | market |
| `blend_safe_no` | D-1_evening | 2958 | 0.1259 | 0.0947 | market |
| `blend_safe_no` | D0_morning | 3162 | 0.1093 | 0.0689 | market |
| `calib_edge` | D-1_evening | 2592 | 0.1043 | 0.0955 | market |
| `calib_edge` | D0_morning | 2874 | 0.0803 | 0.0698 | market |
| `fade_blend_edge` | D-1_evening | 2592 | 0.1234 | 0.0955 | market |
| `fade_blend_edge` | D0_morning | 2874 | 0.1173 | 0.0698 | market |
| `fade_nws_edge` | D-1_evening | 2592 | 0.1372 | 0.0955 | market |
| `fade_nws_edge` | D0_morning | 2874 | 0.1324 | 0.0698 | market |
| `nws_edge` | D-1_evening | 2958 | 0.1379 | 0.0947 | market |
| `nws_edge` | D0_morning | 3162 | 0.1313 | 0.0689 | market |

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
| kalshi | 13 | 2026-12-23 | 34138 |
| forecasts | 13 | 2026-12-23 | 4157 |
| obs | 13 | 2026-12-23 | 387 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8536. Settled Kalshi markets stored: 5304.
