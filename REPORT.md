# Kalshi weather paper-trading report
_Updated 2026-12-18 13:16 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.23 on $49.77 put in across 30 settled bets (+0.5% ± 12%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 518 | 324 | 63% | $3,321.48 | $3,240.00 | -$81.48 | -2.5% ± 4% | 178 ($1,136.13) |
| `market_safe_no` | 406 | 378 | 93% | $3,851.22 | $3,780.00 | -$71.22 | -1.8% ± 1% | 139 ($1,315.21) |
| `market_safe_no_97` | 395 | 388 | 98% | $3,890.60 | $3,880.00 | -$10.60 | -0.3% ± 1% | 189 ($1,860.75) |
| `longshot_no` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 53 ($517.97) |
| `nws_edge` | 530 | 136 | 26% | $1,651.27 | $1,360.00 | -$291.27 | -17.6% ± 8% | 178 ($614.74) |
| `blend_edge` | 526 | 124 | 24% | $1,647.51 | $1,240.00 | -$407.51 | -24.7% ± 5% | 171 ($538.81) |
| `blend_obs_edge` | 517 | 125 | 24% | $1,628.11 | $1,250.00 | -$378.11 | -23.2% ± 6% | 168 ($530.83) |
| `blend_safe_no` | 23 | 18 | 78% | $204.69 | $180.00 | -$24.69 | -12.1% ± 19% | 6 ($54.49) |
| `blend_maker` | 257 | 72 | 28% | $806.68 | $720.00 | -$86.68 | -10.7% ± 12% | 103 ($314.00) |
| `calib_edge` | 389 | 87 | 22% | $1,048.23 | $870.00 | -$178.23 | -17.0% ± 8% | 154 ($397.29) |
| `fade_nws_edge` | 352 | 238 | 68% | $2,497.91 | $2,380.00 | -$117.91 | -4.7% ± 4% | 162 ($1,147.97) |
| `fade_blend_edge` | 373 | 269 | 72% | $2,703.91 | $2,690.00 | -$13.91 | -0.5% ± 4% | 154 ($1,132.83) |
| `live_dead_no` | 10 | 9 | 90% | $83.90 | $90.00 | $6.10 | +7.3% ± 223% | 2 ($19.17) |
| `live_likely_yes` | 14 | 6 | 43% | $57.55 | $60.00 | $2.45 | +4.3% ± 164% | 1 ($0.11) |
| `ladder_arb` | 30 | 5 | 17% | $49.77 | $50.00 | $0.23 | +0.5% ± 12% | 24 ($79.79) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 245 | 70 | 29% | $902.36 | $700.00 | -$202.36 | -22.4% ± 6% | 89 ($351.91) |
| `blend_edge / D0_morning` | 281 | 54 | 19% | $745.15 | $540.00 | -$205.15 | -27.5% ± 9% | 82 ($186.90) |
| `blend_maker / D-1_evening` | 96 | 40 | 42% | $398.50 | $400.00 | $1.50 | +0.4% ± 13% | 34 ($145.05) |
| `blend_maker / D0_morning` | 161 | 32 | 20% | $408.18 | $320.00 | -$88.18 | -21.6% ± 17% | 69 ($168.95) |
| `blend_obs_edge / D-1_evening` | 245 | 70 | 29% | $902.36 | $700.00 | -$202.36 | -22.4% ± 6% | 89 ($351.91) |
| `blend_obs_edge / D0_morning` | 272 | 55 | 20% | $725.75 | $550.00 | -$175.75 | -24.2% ± 9% | 79 ($178.92) |
| `blend_safe_no / D-1_evening` | 13 | 10 | 77% | $120.49 | $100.00 | -$20.49 | -17.0% ± 13% | 3 ($28.05) |
| `blend_safe_no / D0_morning` | 10 | 8 | 80% | $84.20 | $80.00 | -$4.20 | -5.0% ± 39% | 3 ($26.44) |
| `calib_edge / D-1_evening` | 173 | 45 | 26% | $551.51 | $450.00 | -$101.51 | -18.4% ± 8% | 78 ($250.78) |
| `calib_edge / D0_morning` | 216 | 42 | 19% | $496.72 | $420.00 | -$76.72 | -15.4% ± 12% | 76 ($146.51) |
| `fade_blend_edge / D-1_evening` | 176 | 120 | 68% | $1,173.49 | $1,200.00 | $26.51 | +2.3% ± 6% | 87 ($587.62) |
| `fade_blend_edge / D0_morning` | 197 | 149 | 76% | $1,530.42 | $1,490.00 | -$40.42 | -2.6% ± 4% | 67 ($545.21) |
| `fade_nws_edge / D-1_evening` | 164 | 105 | 64% | $1,059.03 | $1,050.00 | -$9.03 | -0.9% ± 6% | 90 ($596.49) |
| `fade_nws_edge / D0_morning` | 188 | 133 | 71% | $1,438.88 | $1,330.00 | -$108.88 | -7.6% ± 5% | 72 ($551.48) |
| `ladder_arb / ladder` | 30 | 5 | 17% | $49.77 | $50.00 | $0.23 | +0.5% ± 12% | 24 ($79.79) |
| `live_dead_no / D0_live` | 10 | 9 | 90% | $83.90 | $90.00 | $6.10 | +7.3% ± 223% | 2 ($19.17) |
| `live_likely_yes / D0_live` | 14 | 6 | 43% | $57.55 | $60.00 | $2.45 | +4.3% ± 164% | 1 ($0.11) |
| `longshot_no / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 13 ($126.99) |
| `longshot_no / D0_morning` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 40 ($390.98) |
| `market_favorite / D-1_evening` | 253 | 145 | 57% | $1,423.22 | $1,450.00 | $26.78 | +1.9% ± 6% | 97 ($545.88) |
| `market_favorite / D0_morning` | 265 | 179 | 68% | $1,898.26 | $1,790.00 | -$108.26 | -5.7% ± 4% | 81 ($590.25) |
| `market_safe_no / D-1_evening` | 214 | 205 | 96% | $2,029.68 | $2,050.00 | $20.32 | +1.0% ± 1% | 84 ($795.54) |
| `market_safe_no / D0_morning` | 192 | 173 | 90% | $1,821.54 | $1,730.00 | -$91.54 | -5.0% ± 2% | 55 ($519.67) |
| `market_safe_no_97 / D-1_evening` | 199 | 195 | 98% | $1,959.85 | $1,950.00 | -$9.85 | -0.5% ± 1% | 126 ($1,240.29) |
| `market_safe_no_97 / D0_morning` | 196 | 193 | 98% | $1,930.75 | $1,930.00 | -$0.75 | -0.0% ± 1% | 63 ($620.46) |
| `nws_edge / D-1_evening` | 249 | 76 | 31% | $907.83 | $760.00 | -$147.83 | -16.3% ± 14% | 95 ($369.63) |
| `nws_edge / D0_morning` | 281 | 60 | 21% | $743.44 | $600.00 | -$143.44 | -19.3% ± 9% | 83 ($245.11) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $23.04 | $25.43 | -$12.44 | -$36.40 | -$8.21 | $40.05 | -$22.18 | -$23.41 | $24.25 | - | - | - | - | - | -$4.02 | $19.43 | $29.51 | -$20.15 | -$4.10 | $11.32 | -$29.55 | -$23.94 | -$41.03 | -$5.59 | -$43.49 | -$12.39 | -$7.84 | $15.61 | $24.62 |
| `market_safe_no` | $8.06 | -$31.97 | $7.10 | -$1.73 | $7.83 | -$1.24 | -$2.24 | -$1.67 | -$0.93 | - | - | - | - | - | -$4.17 | $2.84 | $8.96 | $7.42 | -$0.65 | -$11.19 | $0.06 | -$14.02 | -$23.91 | -$1.25 | -$17.89 | -$18.72 | $9.04 | $9.64 | -$0.59 |
| `market_safe_no_97` | $1.53 | $2.07 | $2.25 | -$8.74 | $2.70 | $3.51 | -$6.49 | -$7.39 | $2.61 | - | - | - | - | - | -$7.57 | $2.25 | $2.34 | $1.44 | $2.25 | -$17.93 | $3.60 | $1.62 | $1.89 | $3.78 | $3.24 | -$6.67 | $2.34 | $1.80 | $2.97 |
| `longshot_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `nws_edge` | -$34.23 | $8.76 | $3.93 | $16.11 | -$12.68 | -$21.86 | $1.34 | $5.36 | -$5.14 | - | - | - | - | - | -$21.52 | -$32.86 | -$13.76 | -$3.61 | $2.78 | -$33.85 | -$13.13 | $3.57 | -$9.52 | -$31.80 | $16.59 | -$22.95 | -$15.25 | -$27.96 | -$49.59 |
| `blend_edge` | -$16.98 | -$2.19 | -$14.81 | $14.81 | $0.42 | -$21.92 | -$7.63 | -$1.91 | -$29.61 | - | - | - | - | - | -$12.89 | -$39.13 | -$41.79 | -$3.44 | $8.60 | -$42.81 | -$17.94 | -$5.46 | $5.80 | -$24.38 | -$4.60 | -$31.26 | -$15.53 | -$37.50 | -$65.36 |
| `blend_obs_edge` | -$21.72 | -$1.97 | -$14.60 | $14.81 | $2.20 | -$26.82 | -$7.52 | -$2.55 | -$29.61 | - | - | - | - | - | -$12.89 | -$39.13 | -$39.06 | -$3.44 | $10.04 | -$36.24 | -$14.06 | -$5.46 | $5.80 | -$16.49 | $2.65 | -$31.26 | -$10.27 | -$37.39 | -$63.13 |
| `blend_safe_no` | - | -$9.46 | $0.74 | - | -$8.41 | $0.27 | $4.21 | -$9.44 | -$7.44 | - | - | - | - | - | - | $0.74 | - | $0.27 | - | -$0.83 | $2.52 | $0.27 | - | - | - | $1.87 | - | - | - |
| `blend_maker` | -$11.57 | -$18.01 | $26.50 | $5.91 | -$11.56 | -$13.53 | $8.65 | $14.49 | -$5.79 | - | - | - | - | - | $4.94 | -$17.94 | -$24.31 | -$3.70 | $7.47 | -$28.04 | $2.74 | $1.44 | $10.08 | $5.37 | $11.03 | -$3.80 | -$18.36 | -$23.09 | -$5.60 |
| `calib_edge` | -$15.34 | $9.35 | -$9.87 | $27.45 | $2.74 | -$22.24 | -$3.01 | $9.97 | $2.15 | - | - | - | - | - | $6.54 | -$42.46 | -$45.33 | -$6.54 | $25.70 | -$29.09 | -$9.32 | -$4.70 | $16.85 | -$11.77 | $9.86 | -$10.50 | -$14.16 | -$16.20 | -$48.31 |
| `fade_nws_edge` | $12.93 | -$14.19 | -$16.84 | -$30.30 | $2.85 | $15.13 | -$15.71 | -$22.53 | -$2.91 | - | - | - | - | - | -$19.00 | $29.14 | $10.86 | -$4.91 | -$31.03 | $16.29 | -$8.63 | -$20.03 | -$14.73 | -$1.27 | -$26.53 | -$5.12 | $0.71 | $14.51 | $13.40 |
| `fade_blend_edge` | -$3.27 | -$9.12 | $2.51 | -$31.16 | -$4.71 | $17.37 | -$20.06 | -$17.41 | $11.61 | - | - | - | - | - | -$21.82 | $32.43 | $33.19 | -$3.24 | -$26.66 | $25.88 | $1.77 | -$10.92 | -$29.22 | -$5.96 | -$8.47 | -$1.78 | $1.22 | $18.96 | $34.95 |
| `live_dead_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $12.55 | - | - | - | $0.27 | - | - | - | $0.55 | - |
| `live_likely_yes` | - | -$3.27 | - | - | - | - | -$0.11 | - | - | - | - | - | - | - | -$6.42 | - | -$1.49 | - | $0.82 | $11.72 | - | - | - | $1.31 | -$0.11 | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.13 | $0.06 | $0.01 | $0.01 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 696 | $4,354.40 | $103.21 | $266.25 (594 bets) | 64% | 63% | - | 8.5% |
| `market_safe_no` | 545 | $5,143.20 | $23.23 | $137.65 (462 bets) | 95% | 93% | - | 3.1% |
| `market_safe_no_97` | 584 | $5,741.50 | $9.85 | $78.65 | 98% | 98% | - | 1.5% |
| `longshot_no` | 53 | $516.80 | $1.17 | $5.70 | 98% | - | - | 1.3% |
| `nws_edge` | 708 | $2,179.50 | $86.51 | $164.45 (599 bets) | 32% | 26% | 68% | 11.5% |
| `blend_edge` | 697 | $2,101.80 | $84.52 | $161.65 (588 bets) | 31% | 24% | 61% | 11.7% |
| `blend_obs_edge` | 685 | $2,075.30 | $83.64 | $159.50 (576 bets) | 32% | 24% | 59% | 11.7% |
| `blend_safe_no` | 29 | $257.40 | $1.78 | $6.55 (16 bets) | 89% | 78% | 98% | 3.2% |
| `blend_maker` | 338 | $1,065.20 | $12.65 | -$123.20 | 32% | 28% | 67% | -10.4% |
| `calib_edge` | 543 | $1,386.00 | $59.52 | $99.45 | 27% | 22% | 39% | 11.5% |
| `fade_nws_edge` | 514 | $3,580.60 | $65.28 | $154.25 | 71% | 68% | 30% | 6.1% |
| `fade_blend_edge` | 527 | $3,772.70 | $64.04 | $151.45 | 73% | 72% | 38% | 5.7% |
| `live_dead_no` | 12 | $102.50 | $0.57 | $7.30 | 86% | 90% | 100% | 7.7% |
| `live_likely_yes` | 15 | $56.80 | $0.86 | $2.95 (12 bets) | 38% | 43% | - | 6.7% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 17% | - | 11.2% |

Maker orders: 642 placed, 338 filled, 282 expired unfilled, 22 still resting (fill rate 55% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.1 | +1.5 | +2.1 | +1.1 |
| CHI | +0.9 | +0.4 | +0.2 | -0.3 |
| MIA | +1.6 | +0.8 | +1.1 | +0.8 |
| AUS | +1.5 | +1.3 | -2.8 | -3.0 |
| DEN | +1.4 | +1.9 | -1.2 | -1.7 |
| LAX | +0.8 | +1.0 | +2.7 | +2.3 |
| PHL | +1.7 | +0.8 | +0.8 | -0.3 |
| HOU | +1.3 | +1.0 | -0.1 | -0.5 |
| DAL | +2.1 | +1.7 | +0.2 | -0.2 |
| PHX | +1.3 | +0.6 | +3.9 | +3.2 |
| SAN | +0.2 | -0.2 | -0.1 | -0.8 |
| SEA | +1.2 | +0.7 | +0.1 | +0.1 |
| SFO | +1.0 | +0.6 | +0.6 | +0.2 |
| ATL | +1.5 | +1.2 | +0.3 | -0.2 |
| BOS | +1.4 | +1.0 | +1.0 | +0.4 |
| DCA | +1.3 | +0.9 | +0.8 | +0.2 |
| LAS | +0.6 | +0.5 | +2.2 | +1.1 |
| MSP | +1.6 | +0.5 | +0.2 | -0.1 |
| MSY | +1.4 | +1.5 | -0.9 | -0.9 |
| OKC | +0.9 | +0.7 | -1.4 | -0.9 |
| SAT | +1.2 | +0.8 | -0.9 | -1.7 |
| EWR | +1.7 | +1.1 | +0.6 | +0.3 |
| SDF | +1.2 | +0.7 | +0.0 | -0.6 |
| TTN | +1.5 | +0.8 | -0.8 | -0.5 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 302 | 1.13 | -0.17 | 54% |
| blend_edge (bias-corrected) | D-1_evening | 302 | 1.80 | -0.11 | 37% |
| nws_hourly | D-1_evening | 302 | 1.81 | -0.15 | 18% |
| om_nbm | D-1_evening | 302 | 1.90 | -0.12 | 33% |
| nws_grid | D-1_evening | 302 | 2.36 | -0.42 | 16% |
| nws_text | D-1_evening | 302 | 2.36 | -0.42 | 16% |
| om_icon | D-1_evening | 302 | 2.40 | +0.26 | 25% |
| om_best | D-1_evening | 302 | 2.46 | +0.79 | 26% |
| om_gfs | D-1_evening | 302 | 2.46 | +0.79 | 26% |
| om_hrrr | D-1_evening | 302 | 2.46 | +0.79 | 26% |
| nws_edge (bias-corrected) | D-1_evening | 302 | 2.49 | -0.01 | 27% |
| om_ecmwf | D-1_evening | 302 | 2.75 | +0.39 | 21% |
| om_gem | D-1_evening | 302 | 3.54 | +2.32 | 24% |
| market (price-implied) | D0_morning | 336 | 0.87 | -0.06 | 69% |
| blend_edge (bias-corrected) | D0_morning | 336 | 1.59 | -0.02 | 44% |
| om_nbm | D0_morning | 336 | 1.90 | -0.47 | 36% |
| om_best | D0_morning | 336 | 2.03 | +0.59 | 31% |
| om_gfs | D0_morning | 336 | 2.03 | +0.59 | 31% |
| om_hrrr | D0_morning | 336 | 2.03 | +0.59 | 31% |
| nws_grid | D0_morning | 336 | 2.15 | -0.42 | 18% |
| om_icon | D0_morning | 336 | 2.15 | +0.20 | 28% |
| nws_text | D0_morning | 336 | 2.15 | -0.43 | 18% |
| nws_edge (bias-corrected) | D0_morning | 336 | 2.17 | -0.19 | 32% |
| om_ecmwf | D0_morning | 336 | 2.70 | +0.18 | 23% |
| om_gem | D0_morning | 336 | 3.23 | +2.30 | 24% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 1518 | 0.1304 | 0.0933 | market |
| `blend_edge` | D0_morning | 1722 | 0.1210 | 0.0688 | market |
| `blend_maker` | D-1_evening | 1434 | 0.1258 | 0.0940 | market |
| `blend_maker` | D0_morning | 1434 | 0.1090 | 0.0711 | market |
| `blend_obs_edge` | D-1_evening | 1518 | 0.1304 | 0.0933 | market |
| `blend_obs_edge` | D0_morning | 1722 | 0.1105 | 0.0688 | market |
| `blend_safe_no` | D-1_evening | 1518 | 0.1304 | 0.0933 | market |
| `blend_safe_no` | D0_morning | 1722 | 0.1105 | 0.0688 | market |
| `calib_edge` | D-1_evening | 1152 | 0.1047 | 0.0946 | market |
| `calib_edge` | D0_morning | 1434 | 0.0807 | 0.0706 | market |
| `fade_blend_edge` | D-1_evening | 1152 | 0.1262 | 0.0946 | market |
| `fade_blend_edge` | D0_morning | 1434 | 0.1199 | 0.0706 | market |
| `fade_nws_edge` | D-1_evening | 1152 | 0.1413 | 0.0946 | market |
| `fade_nws_edge` | D0_morning | 1434 | 0.1350 | 0.0706 | market |
| `nws_edge` | D-1_evening | 1518 | 0.1416 | 0.0933 | market |
| `nws_edge` | D0_morning | 1722 | 0.1326 | 0.0688 | market |

## Recent settled bets

| Day | City | High/low | Strategy | Window | Bucket | Side | Price | In | Out | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 31° or below | YES | 0.03 | $0.33 | $0.00 | lost |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 32° to 33° | YES | 0.06 | $0.64 | $0.00 | lost |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 34° to 35° | YES | 0.86 | $8.69 | $10.00 | won |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 36° to 37° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 38° to 39° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 40° or above | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC14 | KXHIGHTTTN | ladder | `ladder_arb` | ladder | 60° or below | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC14 | KXHIGHTTTN | ladder | `ladder_arb` | ladder | 61° to 62° | YES | 0.25 | $2.64 | $0.00 | lost |
| 26DEC14 | KXHIGHTTTN | ladder | `ladder_arb` | ladder | 63° to 64° | YES | 0.64 | $6.57 | $10.00 | won |
| 26DEC14 | KXHIGHTTTN | ladder | `ladder_arb` | ladder | 65° to 66° | YES | 0.03 | $0.33 | $0.00 | lost |
| 26DEC14 | KXHIGHTTTN | ladder | `ladder_arb` | ladder | 67° to 68° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC14 | KXHIGHTTTN | ladder | `ladder_arb` | ladder | 69° or above | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC12 | KXLOWTATL | ladder | `ladder_arb` | ladder | 28° or below | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC12 | KXLOWTATL | ladder | `ladder_arb` | ladder | 29° to 30° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC12 | KXLOWTATL | ladder | `ladder_arb` | ladder | 31° to 32° | YES | 0.07 | $0.75 | $0.00 | lost |
| 26DEC12 | KXLOWTATL | ladder | `ladder_arb` | ladder | 33° to 34° | YES | 0.14 | $1.49 | $0.00 | lost |
| 26DEC12 | KXLOWTATL | ladder | `ladder_arb` | ladder | 35° to 36° | YES | 0.55 | $5.68 | $10.00 | won |
| 26DEC12 | KXLOWTATL | ladder | `ladder_arb` | ladder | 37° or above | YES | 0.17 | $1.80 | $0.00 | lost |
| 26DEC12 | KXLOWTEWR | ladder | `ladder_arb` | ladder | 29° or below | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC12 | KXLOWTEWR | ladder | `ladder_arb` | ladder | 30° to 31° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC12 | KXLOWTEWR | ladder | `ladder_arb` | ladder | 32° to 33° | YES | 0.02 | $0.22 | $0.00 | lost |
| 26DEC12 | KXLOWTEWR | ladder | `ladder_arb` | ladder | 34° to 35° | YES | 0.20 | $2.12 | $0.00 | lost |
| 26DEC12 | KXLOWTEWR | ladder | `ladder_arb` | ladder | 36° to 37° | YES | 0.37 | $3.87 | $0.00 | lost |
| 26DEC12 | KXLOWTEWR | ladder | `ladder_arb` | ladder | 38° or above | YES | 0.34 | $3.56 | $10.00 | won |
| 26DEC12 | KXHIGHDEN | ladder | `ladder_arb` | ladder | 29° or below | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC12 | KXHIGHDEN | ladder | `ladder_arb` | ladder | 30° to 31° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC12 | KXHIGHDEN | ladder | `ladder_arb` | ladder | 32° to 33° | YES | 0.02 | $0.22 | $0.00 | lost |
| 26DEC12 | KXHIGHDEN | ladder | `ladder_arb` | ladder | 34° to 35° | YES | 0.05 | $0.54 | $0.00 | lost |
| 26DEC12 | KXHIGHDEN | ladder | `ladder_arb` | ladder | 36° to 37° | YES | 0.87 | $8.78 | $10.00 | won |
| 26DEC12 | KXHIGHDEN | ladder | `ladder_arb` | ladder | 38° or above | YES | 0.02 | $0.22 | $0.00 | lost |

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
| kalshi | 8 | 2026-12-18 | 31023 |
| forecasts | 8 | 2026-12-18 | 5145 |
| obs | 8 | 2026-12-18 | 337 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8416. Settled Kalshi markets stored: 3210.
