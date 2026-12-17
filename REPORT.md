# Kalshi weather paper-trading report
_Updated 2026-12-17 15:11 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.23 on $49.77 put in across 30 settled bets (+0.5% ± 12%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 497 | 310 | 62% | $3,173.46 | $3,100.00 | -$73.46 | -2.3% ± 4% | 118 ($770.81) |
| `market_safe_no` | 391 | 363 | 93% | $3,709.81 | $3,630.00 | -$79.81 | -2.2% ± 1% | 91 ($859.24) |
| `market_safe_no_97` | 376 | 369 | 98% | $3,703.03 | $3,690.00 | -$13.03 | -0.4% ± 1% | 112 ($1,103.44) |
| `nws_edge` | 508 | 129 | 25% | $1,578.52 | $1,290.00 | -$288.52 | -18.3% ± 8% | 119 ($418.88) |
| `blend_edge` | 504 | 118 | 23% | $1,574.44 | $1,180.00 | -$394.44 | -25.1% ± 6% | 115 ($367.66) |
| `blend_obs_edge` | 495 | 119 | 24% | $1,556.52 | $1,190.00 | -$366.52 | -23.5% ± 6% | 113 ($357.24) |
| `blend_safe_no` | 22 | 17 | 77% | $195.81 | $170.00 | -$25.81 | -13.2% ± 19% | 6 ($54.40) |
| `blend_maker` | 243 | 68 | 28% | $773.23 | $680.00 | -$93.23 | -12.1% ± 12% | 79 ($224.04) |
| `calib_edge` | 368 | 81 | 22% | $995.80 | $810.00 | -$185.80 | -18.7% ± 8% | 105 ($257.62) |
| `fade_nws_edge` | 333 | 226 | 68% | $2,361.13 | $2,260.00 | -$101.13 | -4.3% ± 4% | 109 ($781.09) |
| `fade_blend_edge` | 353 | 255 | 72% | $2,555.72 | $2,550.00 | -$5.72 | -0.2% ± 4% | 106 ($795.18) |
| `live_dead_no` | 7 | 6 | 86% | $55.29 | $60.00 | $4.71 | +8.5% ± 320% | 5 ($47.78) |
| `live_likely_yes` | 13 | 5 | 38% | $48.77 | $50.00 | $1.23 | +2.5% ± 177% | 1 ($8.78) |
| `ladder_arb` | 30 | 5 | 17% | $49.77 | $50.00 | $0.23 | +0.5% ± 12% | 12 ($59.87) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 234 | 67 | 29% | $858.55 | $670.00 | -$188.55 | -22.0% ± 6% | 56 ($214.20) |
| `blend_edge / D0_morning` | 270 | 51 | 19% | $715.89 | $510.00 | -$205.89 | -28.8% ± 9% | 59 ($153.46) |
| `blend_maker / D-1_evening` | 90 | 38 | 42% | $380.05 | $380.00 | -$0.05 | -0.0% ± 13% | 24 ($90.85) |
| `blend_maker / D0_morning` | 153 | 30 | 20% | $393.18 | $300.00 | -$93.18 | -23.7% ± 18% | 55 ($133.19) |
| `blend_obs_edge / D-1_evening` | 234 | 67 | 29% | $858.55 | $670.00 | -$188.55 | -22.0% ± 6% | 56 ($214.20) |
| `blend_obs_edge / D0_morning` | 261 | 52 | 20% | $697.97 | $520.00 | -$177.97 | -25.5% ± 9% | 57 ($143.04) |
| `blend_safe_no / D-1_evening` | 13 | 10 | 77% | $120.49 | $100.00 | -$20.49 | -17.0% ± 13% | 2 ($19.08) |
| `blend_safe_no / D0_morning` | 9 | 7 | 78% | $75.32 | $70.00 | -$5.32 | -7.1% ± 44% | 4 ($35.32) |
| `calib_edge / D-1_evening` | 163 | 42 | 26% | $519.63 | $420.00 | -$99.63 | -19.2% ± 8% | 50 ($143.95) |
| `calib_edge / D0_morning` | 205 | 39 | 19% | $476.17 | $390.00 | -$86.17 | -18.1% ± 13% | 55 ($113.67) |
| `fade_blend_edge / D-1_evening` | 166 | 113 | 68% | $1,108.22 | $1,130.00 | $21.78 | +2.0% ± 6% | 54 ($372.63) |
| `fade_blend_edge / D0_morning` | 187 | 142 | 76% | $1,447.50 | $1,420.00 | -$27.50 | -1.9% ± 5% | 52 ($422.55) |
| `fade_nws_edge / D-1_evening` | 155 | 99 | 64% | $1,000.03 | $990.00 | -$10.03 | -1.0% ± 7% | 55 ($365.40) |
| `fade_nws_edge / D0_morning` | 178 | 127 | 71% | $1,361.10 | $1,270.00 | -$91.10 | -6.7% ± 5% | 54 ($415.69) |
| `ladder_arb / ladder` | 30 | 5 | 17% | $49.77 | $50.00 | $0.23 | +0.5% ± 12% | 12 ($59.87) |
| `live_dead_no / D0_live` | 7 | 6 | 86% | $55.29 | $60.00 | $4.71 | +8.5% ± 320% | 5 ($47.78) |
| `live_likely_yes / D0_live` | 13 | 5 | 38% | $48.77 | $50.00 | $1.23 | +2.5% ± 177% | 1 ($8.78) |
| `market_favorite / D-1_evening` | 242 | 137 | 57% | $1,353.07 | $1,370.00 | $16.93 | +1.3% ± 6% | 60 ($348.23) |
| `market_favorite / D0_morning` | 255 | 173 | 68% | $1,820.39 | $1,730.00 | -$90.39 | -5.0% ± 5% | 58 ($422.58) |
| `market_safe_no / D-1_evening` | 205 | 196 | 96% | $1,944.94 | $1,960.00 | $15.06 | +0.8% ± 2% | 48 ($454.51) |
| `market_safe_no / D0_morning` | 186 | 167 | 90% | $1,764.87 | $1,670.00 | -$94.87 | -5.4% ± 2% | 43 ($404.73) |
| `market_safe_no_97 / D-1_evening` | 187 | 183 | 98% | $1,841.47 | $1,830.00 | -$11.47 | -0.6% ± 1% | 74 ($728.75) |
| `market_safe_no_97 / D0_morning` | 189 | 186 | 98% | $1,861.56 | $1,860.00 | -$1.56 | -0.1% ± 1% | 38 ($374.69) |
| `nws_edge / D-1_evening` | 238 | 73 | 31% | $869.47 | $730.00 | -$139.47 | -16.0% ± 14% | 59 ($230.18) |
| `nws_edge / D0_morning` | 270 | 56 | 21% | $709.05 | $560.00 | -$149.05 | -21.0% ± 9% | 60 ($188.70) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $23.04 | $25.43 | -$12.44 | -$36.40 | -$8.21 | $40.05 | -$22.18 | -$23.41 | $24.25 | - | - | - | - | - | $6.57 | $6.59 | $29.51 | -$20.15 | -$4.10 | $7.83 | -$29.55 | -$23.94 | -$41.03 | $2.17 | -$43.49 | -$12.39 | $4.35 | $9.42 | $24.62 |
| `market_safe_no` | $8.06 | -$31.97 | $7.10 | -$1.73 | $7.83 | -$1.24 | -$2.24 | -$1.67 | -$0.93 | - | - | - | - | - | -$4.44 | $0.91 | $8.96 | $7.42 | -$0.65 | -$11.19 | $0.06 | -$14.02 | -$23.91 | -$3.57 | -$17.89 | -$18.72 | $7.84 | $6.77 | -$0.59 |
| `market_safe_no_97` | $1.53 | $2.07 | $2.25 | -$8.74 | $2.70 | $3.51 | -$6.49 | -$7.39 | $2.61 | - | - | - | - | - | -$8.11 | $1.71 | $2.34 | $1.44 | $2.25 | -$18.11 | $3.60 | $1.62 | $1.89 | $3.33 | $3.24 | -$6.67 | $2.07 | $1.35 | $2.97 |
| `nws_edge` | -$34.23 | $8.76 | $3.93 | $16.11 | -$12.68 | -$21.86 | $1.34 | $5.36 | -$5.14 | - | - | - | - | - | -$31.85 | -$21.46 | -$13.76 | -$3.61 | $2.78 | -$29.63 | -$13.13 | $3.57 | -$9.52 | -$35.07 | $16.59 | -$22.95 | -$25.52 | -$16.96 | -$49.59 |
| `blend_edge` | -$16.98 | -$2.19 | -$14.81 | $14.81 | $0.42 | -$21.92 | -$7.63 | -$1.91 | -$29.61 | - | - | - | - | - | -$18.26 | -$21.37 | -$41.79 | -$3.44 | $8.60 | -$38.38 | -$17.94 | -$5.46 | $5.80 | -$27.65 | -$4.60 | -$31.26 | -$25.80 | -$27.71 | -$65.36 |
| `blend_obs_edge` | -$21.72 | -$1.97 | -$14.60 | $14.81 | $2.20 | -$26.82 | -$7.52 | -$2.55 | -$29.61 | - | - | - | - | - | -$18.26 | -$21.37 | -$39.06 | -$3.44 | $10.04 | -$33.29 | -$14.06 | -$5.46 | $5.80 | -$19.76 | $2.65 | -$31.26 | -$20.54 | -$27.60 | -$63.13 |
| `blend_safe_no` | - | -$9.46 | $0.74 | - | -$8.41 | $0.27 | $4.21 | -$9.44 | -$7.44 | - | - | - | - | - | - | $0.74 | - | $0.27 | - | -$1.95 | $2.52 | $0.27 | - | - | - | $1.87 | - | - | - |
| `blend_maker` | -$11.57 | -$18.01 | $26.50 | $5.91 | -$11.56 | -$13.53 | $8.65 | $14.49 | -$5.79 | - | - | - | - | - | -$5.02 | -$14.19 | -$24.31 | -$3.70 | $7.47 | -$24.28 | $2.74 | $1.44 | $10.08 | $3.78 | $11.03 | -$3.80 | -$17.54 | -$26.42 | -$5.60 |
| `calib_edge` | -$15.34 | $9.35 | -$9.87 | $27.45 | $2.74 | -$22.24 | -$3.01 | $9.97 | $2.15 | - | - | - | - | - | $0.12 | -$34.11 | -$45.33 | -$6.54 | $25.70 | -$26.14 | -$9.32 | -$4.70 | $16.85 | -$15.04 | $9.86 | -$10.50 | -$24.43 | -$15.11 | -$48.31 |
| `fade_nws_edge` | $12.93 | -$14.19 | -$16.84 | -$30.30 | $2.85 | $15.13 | -$15.71 | -$22.53 | -$2.91 | - | - | - | - | - | -$4.78 | $21.52 | $10.86 | -$4.91 | -$31.03 | $12.71 | -$8.63 | -$20.03 | -$14.73 | $6.49 | -$26.53 | -$5.12 | $12.90 | $8.32 | $13.40 |
| `fade_blend_edge` | -$3.27 | -$9.12 | $2.51 | -$31.16 | -$4.71 | $17.37 | -$20.06 | -$17.41 | $11.61 | - | - | - | - | - | -$11.23 | $19.59 | $33.19 | -$3.24 | -$26.66 | $22.39 | $1.77 | -$10.92 | -$29.22 | $1.80 | -$8.47 | -$1.78 | $13.41 | $12.94 | $34.95 |
| `live_dead_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $11.71 | - | - | - | $0.27 | - | - | - | - | - |
| `live_likely_yes` | - | -$3.27 | - | - | - | - | -$0.11 | - | - | - | - | - | - | - | -$6.42 | - | -$1.49 | - | $0.82 | $10.50 | - | - | - | $1.31 | -$0.11 | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.13 | $0.06 | $0.01 | $0.01 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 615 | $3,853.30 | $90.97 | $232.10 (513 bets) | 64% | 62% | - | 8.4% |
| `market_safe_no` | 482 | $4,548.50 | $20.55 | $120.85 (399 bets) | 95% | 93% | - | 3.1% |
| `market_safe_no_97` | 488 | $4,798.30 | $8.17 | $65.75 | 98% | 98% | - | 1.5% |
| `nws_edge` | 627 | $1,920.80 | $76.60 | $147.80 (518 bets) | 32% | 25% | 69% | 11.7% |
| `blend_edge` | 619 | $1,866.80 | $75.30 | $145.50 (510 bets) | 31% | 23% | 62% | 11.8% |
| `blend_obs_edge` | 608 | $1,839.40 | $74.36 | $143.05 (499 bets) | 31% | 24% | 60% | 11.8% |
| `blend_safe_no` | 28 | $248.50 | $1.71 | $6.40 (15 bets) | 89% | 77% | 98% | 3.3% |
| `blend_maker` | 299 | $940.30 | $11.20 | -$106.45 | 32% | 28% | 67% | -10.1% |
| `calib_edge` | 473 | $1,201.60 | $51.82 | $89.05 | 26% | 22% | 39% | 11.7% |
| `fade_nws_edge` | 442 | $3,086.00 | $56.22 | $138.05 | 71% | 68% | 30% | 6.3% |
| `fade_blend_edge` | 459 | $3,295.40 | $55.50 | $135.85 | 73% | 72% | 38% | 5.8% |
| `live_dead_no` | 12 | $102.50 | $0.57 | $7.30 | 86% | 86% | 100% | 7.7% |
| `live_likely_yes` | 14 | $56.70 | $0.85 | $2.90 (11 bets) | 41% | 38% | - | 6.6% |
| `ladder_arb` | 42 | $107.00 | $2.64 | $9.80 | 26% | 17% | - | 11.6% |

Maker orders: 561 placed, 299 filled, 239 expired unfilled, 23 still resting (fill rate 56% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.1 | +1.5 | +2.0 | +0.9 |
| CHI | +0.9 | +0.5 | +0.1 | -0.5 |
| MIA | +1.7 | +0.8 | +1.0 | +0.8 |
| AUS | +1.4 | +1.2 | -2.7 | -2.6 |
| DEN | +1.3 | +1.6 | -1.2 | -1.7 |
| LAX | +0.8 | +0.8 | +2.6 | +1.9 |
| PHL | +1.7 | +0.8 | +0.7 | -0.5 |
| HOU | +1.2 | +0.9 | -0.1 | -0.6 |
| DAL | +2.1 | +1.7 | +0.2 | -0.2 |
| PHX | +1.2 | +0.5 | +3.9 | +3.1 |
| SAN | +0.2 | -0.2 | -0.0 | -0.7 |
| SEA | +1.2 | +0.7 | +0.0 | +0.0 |
| SFO | +0.9 | +0.5 | +0.5 | -0.0 |
| ATL | +1.5 | +1.2 | +0.3 | -0.2 |
| BOS | +1.4 | +0.9 | +0.9 | +0.3 |
| DCA | +1.3 | +0.8 | +0.8 | +0.0 |
| LAS | +0.5 | +0.5 | +2.3 | +1.1 |
| MSP | +1.5 | +0.5 | +0.3 | +0.1 |
| MSY | +1.3 | +1.4 | -0.8 | -0.7 |
| OKC | +0.9 | +0.7 | -1.4 | -0.8 |
| SAT | +1.1 | +0.6 | -0.9 | -1.7 |
| EWR | +1.7 | +1.1 | +0.5 | +0.2 |
| SDF | +1.2 | +0.7 | +0.0 | -0.6 |
| TTN | +1.4 | +0.7 | -0.9 | -0.5 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 254 | 1.16 | -0.22 | 53% |
| nws_hourly | D-1_evening | 254 | 1.88 | -0.24 | 17% |
| om_nbm | D-1_evening | 254 | 1.92 | -0.20 | 32% |
| blend_edge (bias-corrected) | D-1_evening | 254 | 1.93 | -0.14 | 33% |
| om_icon | D-1_evening | 254 | 2.42 | +0.15 | 24% |
| om_best | D-1_evening | 254 | 2.48 | +0.83 | 27% |
| om_gfs | D-1_evening | 254 | 2.48 | +0.83 | 27% |
| om_hrrr | D-1_evening | 254 | 2.48 | +0.83 | 27% |
| nws_grid | D-1_evening | 254 | 2.50 | -0.57 | 15% |
| nws_text | D-1_evening | 254 | 2.50 | -0.57 | 15% |
| nws_edge (bias-corrected) | D-1_evening | 254 | 2.63 | -0.20 | 27% |
| om_ecmwf | D-1_evening | 254 | 2.73 | +0.34 | 22% |
| om_gem | D-1_evening | 254 | 3.61 | +2.22 | 22% |
| market (price-implied) | D0_morning | 288 | 0.89 | -0.08 | 68% |
| blend_edge (bias-corrected) | D0_morning | 288 | 1.68 | -0.08 | 41% |
| om_nbm | D0_morning | 288 | 1.88 | -0.48 | 36% |
| om_best | D0_morning | 288 | 2.02 | +0.60 | 32% |
| om_gfs | D0_morning | 288 | 2.02 | +0.60 | 32% |
| om_hrrr | D0_morning | 288 | 2.02 | +0.60 | 32% |
| om_icon | D0_morning | 288 | 2.17 | +0.10 | 27% |
| nws_grid | D0_morning | 288 | 2.24 | -0.53 | 18% |
| nws_text | D0_morning | 288 | 2.25 | -0.54 | 18% |
| nws_edge (bias-corrected) | D0_morning | 288 | 2.26 | -0.34 | 30% |
| om_ecmwf | D0_morning | 288 | 2.70 | +0.14 | 23% |
| om_gem | D0_morning | 288 | 3.25 | +2.19 | 24% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 1452 | 0.1311 | 0.0940 | market |
| `blend_edge` | D0_morning | 1656 | 0.1215 | 0.0694 | market |
| `blend_maker` | D-1_evening | 1368 | 0.1262 | 0.0948 | market |
| `blend_maker` | D0_morning | 1368 | 0.1104 | 0.0719 | market |
| `blend_obs_edge` | D-1_evening | 1452 | 0.1311 | 0.0940 | market |
| `blend_obs_edge` | D0_morning | 1656 | 0.1117 | 0.0694 | market |
| `blend_safe_no` | D-1_evening | 1452 | 0.1311 | 0.0940 | market |
| `blend_safe_no` | D0_morning | 1656 | 0.1117 | 0.0694 | market |
| `calib_edge` | D-1_evening | 1086 | 0.1056 | 0.0957 | market |
| `calib_edge` | D0_morning | 1368 | 0.0816 | 0.0714 | market |
| `fade_blend_edge` | D-1_evening | 1086 | 0.1267 | 0.0957 | market |
| `fade_blend_edge` | D0_morning | 1368 | 0.1205 | 0.0714 | market |
| `fade_nws_edge` | D-1_evening | 1086 | 0.1410 | 0.0957 | market |
| `fade_nws_edge` | D0_morning | 1368 | 0.1349 | 0.0714 | market |
| `nws_edge` | D-1_evening | 1452 | 0.1414 | 0.0940 | market |
| `nws_edge` | D0_morning | 1656 | 0.1325 | 0.0694 | market |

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
| kalshi | 7 | 2026-12-17 | 31634 |
| forecasts | 7 | 2026-12-17 | 4579 |
| obs | 7 | 2026-12-17 | 368 |

Kalshi temperature series seen: 128. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8396. Settled Kalshi markets stored: 3108.
