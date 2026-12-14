# Kalshi weather paper-trading report
_Updated 2026-12-14 15:14 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `fade_blend_edge`**, $22.24 on $717.76 put in across 99 settled bets (+3.1% ± 7%), not yet distinguishable from breaking even. Take the opposite side of every blend_edge bet, at the ask.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 219 | 141 | 64% | $1,419.19 | $1,410.00 | -$9.19 | -0.6% ± 6% | 116 ($725.70) |
| `market_safe_no` | 173 | 157 | 91% | $1,639.46 | $1,570.00 | -$69.46 | -4.2% ± 2% | 91 ($864.18) |
| `market_safe_no_97` | 92 | 91 | 99% | $906.14 | $910.00 | $3.86 | +0.4% ± 1% | 113 ($1,113.53) |
| `nws_edge` | 227 | 47 | 21% | $631.07 | $470.00 | -$161.07 | -25.5% ± 9% | 116 ($403.50) |
| `blend_edge` | 228 | 45 | 20% | $657.61 | $450.00 | -$207.61 | -31.6% ± 9% | 116 ($393.42) |
| `blend_obs_edge` | 224 | 45 | 20% | $650.88 | $450.00 | -$200.88 | -30.9% ± 9% | 115 ($403.38) |
| `blend_safe_no` | 15 | 12 | 80% | $128.65 | $120.00 | -$8.65 | -6.7% ± 27% | 6 ($55.25) |
| `blend_maker` | 89 | 24 | 27% | $309.07 | $240.00 | -$69.07 | -22.3% ± 28% | 73 ($244.51) |
| `calib_edge` | 112 | 24 | 21% | $294.04 | $240.00 | -$54.04 | -18.4% ± 19% | 106 ($296.21) |
| `fade_nws_edge` | 92 | 66 | 72% | $675.43 | $660.00 | -$15.43 | -2.3% ± 8% | 100 ($686.89) |
| `fade_blend_edge` | 99 | 74 | 75% | $717.76 | $740.00 | $22.24 | +3.1% ± 7% | 105 ($745.28) |
| `live_dead_no` | 1 | 1 | 100% | $0.43 | $10.00 | $9.57 | +2225.6% | 0 ($0.00) |
| `live_likely_yes` | 6 | 3 | 50% | $27.48 | $30.00 | $2.52 | +9.2% ± 381% | 2 ($16.42) |
| `ladder_arb` | 18 | 3 | 17% | $29.91 | $30.00 | $0.09 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 97 | 24 | 25% | $323.26 | $240.00 | -$83.26 | -25.8% ± 9% | 58 ($229.20) |
| `blend_edge / D0_morning` | 131 | 21 | 16% | $334.35 | $210.00 | -$124.35 | -37.2% ± 14% | 58 ($164.22) |
| `blend_maker / D-1_evening` | 32 | 13 | 41% | $141.60 | $130.00 | -$11.60 | -8.2% ± 21% | 21 ($92.17) |
| `blend_maker / D0_morning` | 57 | 11 | 19% | $167.47 | $110.00 | -$57.47 | -34.3% ± 42% | 52 ($152.34) |
| `blend_obs_edge / D-1_evening` | 97 | 24 | 25% | $323.26 | $240.00 | -$83.26 | -25.8% ± 9% | 58 ($229.20) |
| `blend_obs_edge / D0_morning` | 127 | 21 | 17% | $327.62 | $210.00 | -$117.62 | -35.9% ± 14% | 57 ($174.18) |
| `blend_safe_no / D-1_evening` | 8 | 6 | 75% | $72.03 | $60.00 | -$12.03 | -16.7% ± 18% | 3 ($28.62) |
| `blend_safe_no / D0_morning` | 7 | 6 | 86% | $56.62 | $60.00 | $3.38 | +6.0% ± 54% | 3 ($26.63) |
| `calib_edge / D-1_evening` | 34 | 9 | 26% | $109.53 | $90.00 | -$19.53 | -17.8% ± 18% | 54 ($174.59) |
| `calib_edge / D0_morning` | 78 | 15 | 19% | $184.51 | $150.00 | -$34.51 | -18.7% ± 27% | 52 ($121.62) |
| `fade_blend_edge / D-1_evening` | 33 | 23 | 70% | $211.68 | $230.00 | $18.32 | +8.7% ± 15% | 55 ($364.16) |
| `fade_blend_edge / D0_morning` | 66 | 51 | 77% | $506.08 | $510.00 | $3.92 | +0.8% ± 8% | 50 ($381.12) |
| `fade_nws_edge / D-1_evening` | 31 | 22 | 71% | $204.46 | $220.00 | $15.54 | +7.6% ± 16% | 49 ($300.22) |
| `fade_nws_edge / D0_morning` | 61 | 44 | 72% | $470.97 | $440.00 | -$30.97 | -6.6% ± 8% | 51 ($386.67) |
| `ladder_arb / ladder` | 18 | 3 | 17% | $29.91 | $30.00 | $0.09 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 1 | 1 | 100% | $0.43 | $10.00 | $9.57 | +2225.6% | 0 ($0.00) |
| `live_likely_yes / D0_live` | 6 | 3 | 50% | $27.48 | $30.00 | $2.52 | +9.2% ± 381% | 2 ($16.42) |
| `market_favorite / D-1_evening` | 99 | 57 | 58% | $555.68 | $570.00 | $14.32 | +2.6% ± 10% | 59 ($322.92) |
| `market_favorite / D0_morning` | 120 | 84 | 70% | $863.51 | $840.00 | -$23.51 | -2.7% ± 7% | 57 ($402.78) |
| `market_safe_no / D-1_evening` | 82 | 77 | 94% | $777.19 | $770.00 | -$7.19 | -0.9% ± 3% | 53 ($502.48) |
| `market_safe_no / D0_morning` | 91 | 80 | 88% | $862.27 | $800.00 | -$62.27 | -7.2% ± 4% | 38 ($361.70) |
| `market_safe_no_97 / D-1_evening` | 32 | 32 | 100% | $315.14 | $320.00 | $4.86 | +1.5% ± 0% | 59 ($581.36) |
| `market_safe_no_97 / D0_morning` | 60 | 59 | 98% | $591.00 | $590.00 | -$1.00 | -0.2% ± 2% | 54 ($532.17) |
| `nws_edge / D-1_evening` | 97 | 25 | 26% | $324.40 | $250.00 | -$74.40 | -22.9% ± 11% | 58 ($230.49) |
| `nws_edge / D0_morning` | 130 | 22 | 17% | $306.67 | $220.00 | -$86.67 | -28.3% ± 14% | 58 ($173.01) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXLOWTATL | KXLOWTEWR | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $19.06 | $20.43 | $0.96 | -$8.80 | -$7.76 | $5.73 | $1.22 | -$17.09 | $30.01 | - | - | - | $3.63 | -$11.66 | $11.03 | -$16.01 | $19.27 | $13.16 | -$20.36 | -$31.14 | -$24.87 | $11.92 | -$27.64 | -$8.15 | $5.36 | $5.38 | $17.13 |
| `market_safe_no` | $3.05 | -$17.23 | $3.87 | -$6.74 | $3.87 | -$6.48 | -$5.75 | $5.73 | $5.48 | - | - | - | -$8.16 | $4.24 | $2.94 | $3.05 | $3.80 | -$5.18 | -$5.75 | -$17.04 | -$26.77 | $3.60 | -$4.71 | -$15.46 | $3.24 | $2.88 | $4.06 |
| `market_safe_no_97` | $0.27 | $0.27 | $0.45 | $0.27 | $0.72 | $0.72 | $1.80 | $0.81 | $0.81 | - | - | - | -$9.46 | $0.18 | $1.08 | $0.45 | $0.54 | $0.63 | $0.99 | - | $0.18 | $0.63 | $0.90 | $0.63 | - | - | $0.99 |
| `nws_edge` | -$24.99 | -$4.44 | -$10.80 | $9.05 | -$6.13 | -$10.21 | -$4.26 | $14.07 | -$1.36 | - | - | - | -$21.44 | $4.17 | -$4.45 | $4.45 | -$6.17 | -$19.38 | $2.73 | $10.24 | -$22.12 | -$19.37 | $10.71 | -$20.97 | -$5.53 | -$5.30 | -$29.57 |
| `blend_edge` | -$20.25 | -$13.11 | -$11.23 | -$3.89 | $3.41 | -$10.21 | -$1.31 | $5.72 | -$25.55 | - | - | - | -$13.50 | $5.08 | -$17.12 | $4.45 | -$7.14 | -$18.24 | $3.82 | $2.57 | -$5.64 | -$15.19 | -$6.16 | -$24.17 | -$5.53 | -$10.77 | -$23.65 |
| `blend_obs_edge` | -$24.99 | -$13.00 | -$11.13 | -$3.89 | $3.41 | -$10.21 | -$1.31 | $5.08 | -$25.55 | - | - | - | -$13.50 | $5.08 | -$14.39 | $4.45 | -$5.70 | -$13.15 | $3.82 | $2.57 | -$5.64 | -$17.20 | -$4.25 | -$24.17 | -$0.27 | -$10.66 | -$26.28 |
| `blend_safe_no` | - | -$9.73 | $0.74 | - | -$8.41 | - | $4.21 | - | -$7.44 | - | - | - | - | - | - | $0.27 | - | $7.78 | $2.52 | - | - | - | - | $1.41 | - | - | - |
| `blend_maker` | -$15.40 | -$15.24 | $8.55 | $1.29 | -$12.10 | -$4.29 | $3.40 | $12.58 | $1.45 | - | - | - | $5.34 | $5.55 | -$16.90 | -$4.06 | -$2.00 | -$12.77 | $8.16 | $2.40 | $3.80 | -$3.85 | $2.19 | -$9.51 | -$10.52 | -$11.96 | -$5.18 |
| `calib_edge` | -$10.24 | -$9.70 | -$7.55 | $2.28 | -$2.97 | -$11.99 | $5.75 | $14.55 | $3.20 | - | - | - | $5.29 | -$7.21 | -$19.03 | $1.35 | -$0.03 | -$6.43 | $5.20 | $6.96 | $4.25 | -$4.38 | $0.49 | -$6.33 | -$2.55 | -$3.49 | -$11.46 |
| `fade_nws_edge` | $8.03 | $3.43 | $4.31 | -$12.88 | $10.21 | $11.00 | -$9.73 | -$19.99 | $2.52 | - | - | - | -$6.18 | $5.16 | $12.43 | -$5.76 | -$12.25 | $7.54 | -$15.94 | -$18.21 | $8.61 | $3.34 | -$5.06 | $2.69 | $1.88 | $2.73 | $6.69 |
| `fade_blend_edge` | $6.43 | $8.14 | $4.31 | -$6.20 | $0.67 | $13.97 | -$16.10 | -$13.12 | $16.44 | - | - | - | -$6.18 | $5.16 | $16.30 | -$5.76 | -$1.86 | $8.10 | -$11.76 | -$10.36 | -$6.53 | $3.43 | $3.54 | $2.51 | $1.88 | $2.73 | $6.50 |
| `live_dead_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | $9.57 | - | - | - | - | - | - | - | - | - |
| `live_likely_yes` | - | -$0.11 | - | - | - | - | - | - | - | - | - | - | -$8.69 | - | - | - | $0.82 | $10.50 | - | - | - | - | - | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.06 | $0.01 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 335 | $2,095.30 | $49.59 | $108.70 (233 bets) | 64% | 64% | - | 7.6% |
| `market_safe_no` | 264 | $2,492.50 | $11.14 | $60.95 (181 bets) | 95% | 91% | - | 2.9% |
| `market_safe_no_97` | 205 | $2,016.30 | $3.37 | $29.00 | 99% | 99% | - | 1.6% |
| `nws_edge` | 343 | $994.50 | $40.07 | $60.65 (234 bets) | 30% | 21% | 66% | 10.1% |
| `blend_edge` | 344 | $1,010.70 | $40.33 | $63.65 (235 bets) | 31% | 20% | 63% | 10.3% |
| `blend_obs_edge` | 339 | $1,013.70 | $40.56 | $67.60 (230 bets) | 31% | 20% | 61% | 10.7% |
| `blend_safe_no` | 21 | $182.50 | $1.40 | $5.00 (8 bets) | 88% | 80% | 98% | 3.5% |
| `blend_maker` | 134 | $464.00 | $5.36 | -$43.90 | 35% | 27% | 69% | -8.3% |
| `calib_edge` | 218 | $566.40 | $23.85 | $38.55 | 27% | 21% | 40% | 11.0% |
| `fade_nws_edge` | 192 | $1,338.00 | $24.32 | $53.20 | 71% | 72% | 36% | 5.8% |
| `fade_blend_edge` | 204 | $1,437.80 | $25.24 | $55.75 | 72% | 75% | 40% | 5.6% |
| `live_dead_no` | 1 | $0.40 | $0.03 | $0.10 | 4% | 100% | 100% | 32.5% |
| `live_likely_yes` | 8 | $43.40 | $0.50 | $2.05 (5 bets) | 55% | 50% | - | 5.9% |
| `ladder_arb` | 18 | $28.80 | $1.11 | $2.95 | 17% | 17% | - | 14.1% |

Maker orders: 281 placed, 134 filled, 119 expired unfilled, 28 still resting (fill rate 53% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +0.8 | +0.9 | +2.3 | +1.6 |
| CHI | +1.0 | +0.7 | +0.5 | +0.2 |
| MIA | +1.6 | +0.7 | +1.1 | +1.2 |
| AUS | +1.2 | +0.9 | -2.7 | -1.6 |
| DEN | +1.1 | +1.4 | -0.7 | -0.0 |
| LAX | +0.7 | +0.5 | +2.7 | +1.6 |
| PHL | +1.6 | +0.6 | +1.1 | +0.2 |
| HOU | +1.0 | +0.6 | -0.3 | -0.7 |
| DAL | +1.8 | +1.1 | +0.1 | +0.2 |
| PHX | +1.2 | +0.4 | +3.7 | +2.2 |
| SAN | +0.3 | +0.2 | +0.4 | +0.1 |
| SEA | +1.1 | +0.3 | -0.0 | +0.2 |
| SFO | +1.0 | +0.7 | +0.6 | +0.1 |
| ATL | +1.2 | +0.9 | +0.8 | +0.6 |
| BOS | +1.5 | +1.3 | +1.3 | +1.1 |
| DCA | +1.3 | +0.9 | +1.2 | +0.8 |
| LAS | +0.4 | +0.1 | +2.4 | +1.1 |
| MSP | +1.3 | +0.2 | +0.1 | -0.1 |
| MSY | +1.0 | +1.0 | -0.6 | +0.1 |
| OKC | +0.8 | +0.5 | -1.2 | +0.1 |
| SAT | +0.7 | -0.4 | -0.9 | -1.1 |
| EWR | +1.7 | +1.3 | +0.8 | +0.8 |
| SDF | +1.5 | +1.3 | +0.2 | +0.0 |
| TTN | +1.4 | +0.7 | -0.6 | +0.1 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 110 | 1.14 | -0.11 | 56% |
| nws_hourly | D-1_evening | 110 | 1.78 | -0.20 | 20% |
| om_nbm | D-1_evening | 110 | 1.78 | -0.14 | 34% |
| blend_edge (bias-corrected) | D-1_evening | 110 | 2.09 | +0.40 | 31% |
| nws_grid | D-1_evening | 110 | 2.15 | -0.51 | 16% |
| nws_text | D-1_evening | 110 | 2.15 | -0.51 | 16% |
| om_best | D-1_evening | 110 | 2.21 | +1.15 | 30% |
| om_gfs | D-1_evening | 110 | 2.21 | +1.15 | 30% |
| om_hrrr | D-1_evening | 110 | 2.21 | +1.15 | 30% |
| nws_edge (bias-corrected) | D-1_evening | 110 | 2.30 | -0.14 | 28% |
| om_ecmwf | D-1_evening | 110 | 2.45 | +0.73 | 27% |
| om_icon | D-1_evening | 110 | 2.46 | +0.38 | 22% |
| om_gem | D-1_evening | 110 | 3.78 | +2.09 | 25% |
| market (price-implied) | D0_morning | 144 | 0.83 | -0.01 | 70% |
| blend_edge (bias-corrected) | D0_morning | 144 | 1.69 | +0.11 | 40% |
| om_nbm | D0_morning | 144 | 1.74 | -0.34 | 39% |
| nws_grid | D0_morning | 144 | 1.81 | -0.34 | 18% |
| nws_text | D0_morning | 144 | 1.82 | -0.36 | 18% |
| nws_edge (bias-corrected) | D0_morning | 144 | 1.87 | -0.40 | 26% |
| om_best | D0_morning | 144 | 2.00 | +0.89 | 30% |
| om_gfs | D0_morning | 144 | 2.00 | +0.89 | 30% |
| om_hrrr | D0_morning | 144 | 2.00 | +0.89 | 30% |
| om_icon | D0_morning | 144 | 2.04 | +0.28 | 26% |
| om_ecmwf | D0_morning | 144 | 2.61 | +0.58 | 25% |
| om_gem | D0_morning | 144 | 3.41 | +2.13 | 23% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 594 | 0.1362 | 0.0913 | market |
| `blend_edge` | D0_morning | 798 | 0.1218 | 0.0659 | market |
| `blend_maker` | D-1_evening | 510 | 0.1240 | 0.0932 | market |
| `blend_maker` | D0_morning | 510 | 0.1121 | 0.0706 | market |
| `blend_obs_edge` | D-1_evening | 594 | 0.1362 | 0.0913 | market |
| `blend_obs_edge` | D0_morning | 798 | 0.1141 | 0.0659 | market |
| `blend_safe_no` | D-1_evening | 594 | 0.1362 | 0.0913 | market |
| `blend_safe_no` | D0_morning | 798 | 0.1141 | 0.0659 | market |
| `calib_edge` | D-1_evening | 228 | 0.1043 | 0.0951 | market |
| `calib_edge` | D0_morning | 510 | 0.0803 | 0.0693 | market |
| `fade_blend_edge` | D-1_evening | 228 | 0.1239 | 0.0951 | market |
| `fade_blend_edge` | D0_morning | 510 | 0.1193 | 0.0693 | market |
| `fade_nws_edge` | D-1_evening | 228 | 0.1381 | 0.0951 | market |
| `fade_nws_edge` | D0_morning | 510 | 0.1332 | 0.0693 | market |
| `nws_edge` | D-1_evening | 594 | 0.1409 | 0.0913 | market |
| `nws_edge` | D0_morning | 798 | 0.1288 | 0.0659 | market |

## Recent settled bets

| Day | City | High/low | Strategy | Window | Bucket | Side | Price | In | Out | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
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
| 2026-12-13 | MIA | high | `nws_edge` | D-1_evening | 81° to 82° | NO | 0.37 | $3.87 | $0.00 | lost |
| 2026-12-13 | NYC | high | `nws_edge` | D-1_evening | 55° to 56° | NO | 0.38 | $3.97 | $0.00 | lost |
| 2026-12-13 | PHL | high | `nws_edge` | D-1_evening | 56° to 57° | NO | 0.25 | $2.64 | $10.00 | won |
| 2026-12-13 | ATL | high | `nws_edge` | D-1_evening | 56° or below | NO | 0.35 | $3.66 | $0.00 | lost |
| 2026-12-13 | BOS | high | `nws_edge` | D-1_evening | 51° to 52° | NO | 0.43 | $4.48 | $0.00 | lost |
| 2026-12-13 | DCA | high | `nws_edge` | D-1_evening | 57° to 58° | NO | 0.35 | $3.66 | $0.00 | lost |
| 2026-12-13 | EWR | high | `nws_edge` | D-1_evening | 56° to 57° | NO | 0.34 | $3.56 | $10.00 | won |
| 2026-12-13 | SDF | high | `nws_edge` | D-1_evening | 50° to 51° | NO | 0.63 | $6.47 | $0.00 | lost |
| 2026-12-13 | TTN | high | `nws_edge` | D-1_evening | 55° to 56° | NO | 0.37 | $3.87 | $0.00 | lost |
| 2026-12-13 | ATL | low | `nws_edge` | D-1_evening | 45° or above | NO | 0.47 | $4.88 | $0.00 | lost |
| 2026-12-13 | BOS | low | `nws_edge` | D-1_evening | 35° or above | YES | 0.02 | $0.22 | $0.00 | lost |
| 2026-12-13 | DCA | low | `nws_edge` | D-1_evening | 39° or above | NO | 0.35 | $3.66 | $0.00 | lost |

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
| kalshi | 4 | 2026-12-14 | 42088 |
| forecasts | 4 | 2026-12-14 | 4650 |
| obs | 4 | 2026-12-14 | 460 |

Kalshi temperature series seen: 126. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8323. Settled Kalshi markets stored: 2238.
