# Kalshi weather paper-trading report
_Updated 2026-12-16 14:31 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `fade_blend_edge`**, $3.88 on $1,896.12 put in across 265 settled bets (+0.2% ± 4%), not yet distinguishable from breaking even. Take the opposite side of every blend_edge bet, at the ask.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 400 | 249 | 62% | $2,551.63 | $2,490.00 | -$61.63 | -2.4% ± 4% | 111 ($707.15) |
| `market_safe_no` | 321 | 295 | 92% | $3,044.80 | $2,950.00 | -$94.80 | -3.1% ± 2% | 82 ($778.27) |
| `market_safe_no_97` | 269 | 263 | 98% | $2,649.05 | $2,630.00 | -$19.05 | -0.7% ± 1% | 119 ($1,172.36) |
| `nws_edge` | 409 | 98 | 24% | $1,249.51 | $980.00 | -$269.51 | -21.6% ± 7% | 113 ($371.83) |
| `blend_edge` | 406 | 95 | 23% | $1,275.03 | $950.00 | -$325.03 | -25.5% ± 6% | 112 ($348.10) |
| `blend_obs_edge` | 399 | 96 | 24% | $1,265.03 | $960.00 | -$305.03 | -24.1% ± 7% | 110 ($338.70) |
| `blend_safe_no` | 22 | 17 | 77% | $195.81 | $170.00 | -$25.81 | -13.2% ± 19% | 5 ($45.33) |
| `blend_maker` | 186 | 52 | 28% | $602.66 | $520.00 | -$82.66 | -13.7% ± 15% | 71 ($218.85) |
| `calib_edge` | 277 | 62 | 22% | $766.62 | $620.00 | -$146.62 | -19.1% ± 10% | 103 ($262.97) |
| `fade_nws_edge` | 250 | 173 | 69% | $1,777.26 | $1,730.00 | -$47.26 | -2.7% ± 5% | 94 ($661.29) |
| `fade_blend_edge` | 265 | 190 | 72% | $1,896.12 | $1,900.00 | $3.88 | +0.2% ± 4% | 100 ($742.72) |
| `live_dead_no` | 4 | 3 | 75% | $26.01 | $30.00 | $3.99 | +15.3% ± 564% | 2 ($18.89) |
| `live_likely_yes` | 12 | 5 | 42% | $48.66 | $50.00 | $1.34 | +2.8% ± 191% | 0 ($0.00) |
| `ladder_arb` | 24 | 4 | 17% | $39.78 | $40.00 | $0.22 | +0.6% ± 15% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 186 | 52 | 28% | $687.96 | $520.00 | -$167.96 | -24.4% ± 7% | 60 ($215.89) |
| `blend_edge / D0_morning` | 220 | 43 | 20% | $587.07 | $430.00 | -$157.07 | -26.8% ± 10% | 52 ($132.21) |
| `blend_maker / D-1_evening` | 69 | 29 | 42% | $293.23 | $290.00 | -$3.23 | -1.1% ± 15% | 27 ($105.27) |
| `blend_maker / D0_morning` | 117 | 23 | 20% | $309.43 | $230.00 | -$79.43 | -25.7% ± 23% | 44 ($113.58) |
| `blend_obs_edge / D-1_evening` | 186 | 52 | 28% | $687.96 | $520.00 | -$167.96 | -24.4% ± 7% | 60 ($215.89) |
| `blend_obs_edge / D0_morning` | 213 | 44 | 21% | $577.07 | $440.00 | -$137.07 | -23.8% ± 11% | 50 ($122.81) |
| `blend_safe_no / D-1_evening` | 13 | 10 | 77% | $120.49 | $100.00 | -$20.49 | -17.0% ± 13% | 2 ($19.08) |
| `blend_safe_no / D0_morning` | 9 | 7 | 78% | $75.32 | $70.00 | -$5.32 | -7.1% ± 44% | 3 ($26.25) |
| `calib_edge / D-1_evening` | 118 | 30 | 25% | $388.04 | $300.00 | -$88.04 | -22.7% ± 9% | 55 ($163.47) |
| `calib_edge / D0_morning` | 159 | 32 | 20% | $378.58 | $320.00 | -$58.58 | -15.5% ± 16% | 48 ($99.50) |
| `fade_blend_edge / D-1_evening` | 120 | 82 | 68% | $784.55 | $820.00 | $35.45 | +4.5% ± 7% | 56 ($388.94) |
| `fade_blend_edge / D0_morning` | 145 | 108 | 74% | $1,111.57 | $1,080.00 | -$31.57 | -2.8% ± 5% | 44 ($353.78) |
| `fade_nws_edge / D-1_evening` | 110 | 74 | 67% | $700.66 | $740.00 | $39.34 | +5.6% ± 8% | 54 ($358.37) |
| `fade_nws_edge / D0_morning` | 140 | 99 | 71% | $1,076.60 | $990.00 | -$86.60 | -8.0% ± 5% | 40 ($302.92) |
| `ladder_arb / ladder` | 24 | 4 | 17% | $39.78 | $40.00 | $0.22 | +0.6% ± 15% | 0 ($0.00) |
| `live_dead_no / D0_live` | 4 | 3 | 75% | $26.01 | $30.00 | $3.99 | +15.3% ± 564% | 2 ($18.89) |
| `live_likely_yes / D0_live` | 12 | 5 | 42% | $48.66 | $50.00 | $1.34 | +2.8% ± 191% | 0 ($0.00) |
| `market_favorite / D-1_evening` | 191 | 108 | 57% | $1,061.95 | $1,080.00 | $18.05 | +1.7% ± 7% | 63 ($364.22) |
| `market_favorite / D0_morning` | 209 | 141 | 67% | $1,489.68 | $1,410.00 | -$79.68 | -5.3% ± 5% | 48 ($342.93) |
| `market_safe_no / D-1_evening` | 168 | 161 | 96% | $1,593.02 | $1,610.00 | $16.98 | +1.1% ± 2% | 48 ($455.74) |
| `market_safe_no / D0_morning` | 153 | 134 | 88% | $1,451.78 | $1,340.00 | -$111.78 | -7.7% ± 3% | 34 ($322.53) |
| `market_safe_no_97 / D-1_evening` | 126 | 123 | 98% | $1,240.65 | $1,230.00 | -$10.65 | -0.9% ± 1% | 73 ($719.20) |
| `market_safe_no_97 / D0_morning` | 143 | 140 | 98% | $1,408.40 | $1,400.00 | -$8.40 | -0.6% ± 1% | 46 ($453.16) |
| `nws_edge / D-1_evening` | 188 | 52 | 28% | $682.56 | $520.00 | -$162.56 | -23.8% ± 8% | 62 ($226.76) |
| `nws_edge / D0_morning` | 221 | 46 | 21% | $566.95 | $460.00 | -$106.95 | -18.9% ± 10% | 51 ($145.07) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTTTN | KXLOWTATL | KXLOWTEWR | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $10.51 | $34.32 | -$17.99 | -$27.93 | -$11.14 | $24.69 | -$22.21 | -$14.60 | $20.71 | - | - | - | - | -$1.31 | $0.77 | $31.31 | -$2.43 | $1.25 | -$1.41 | -$14.51 | -$27.59 | -$33.40 | -$10.08 | -$35.35 | -$1.67 | $10.01 | $9.72 | $16.70 |
| `market_safe_no` | $5.65 | -$22.99 | $6.27 | -$3.13 | $7.00 | -$1.61 | -$4.64 | -$1.67 | -$1.93 | - | - | - | - | -$6.86 | -$1.51 | $7.20 | $5.75 | -$1.84 | -$12.40 | -$1.51 | -$15.94 | -$26.12 | -$4.65 | -$18.99 | -$9.91 | $6.73 | $5.28 | -$2.98 |
| `market_safe_no_97` | $1.26 | $1.89 | $1.44 | -$8.92 | $1.71 | $2.79 | -$7.84 | -$8.11 | $1.62 | - | - | - | - | -$8.56 | $1.53 | $1.98 | $1.35 | $1.35 | -$18.38 | $2.88 | $0.81 | $0.90 | $1.89 | $2.34 | $2.16 | $1.62 | $1.17 | $2.07 |
| `nws_edge` | -$23.27 | -$4.42 | $1.66 | $2.95 | -$8.53 | -$8.07 | $12.39 | $3.04 | $4.55 | - | - | - | - | -$25.07 | -$16.64 | -$20.57 | -$18.46 | $5.09 | -$29.41 | -$20.42 | $0.75 | -$12.47 | -$15.86 | $14.97 | -$32.67 | -$17.14 | -$8.73 | -$53.18 |
| `blend_edge` | -$6.02 | -$7.35 | -$13.72 | $1.65 | $5.57 | -$12.28 | $17.83 | -$5.31 | -$25.72 | - | - | - | - | -$11.48 | -$7.63 | -$45.17 | -$13.85 | $2.31 | -$32.27 | -$19.86 | -$7.03 | $2.85 | -$8.44 | -$1.01 | -$40.34 | -$22.07 | -$19.26 | -$56.43 |
| `blend_obs_edge` | -$10.76 | -$7.24 | -$13.51 | $1.65 | $7.35 | -$17.18 | $17.83 | -$5.95 | -$25.72 | - | - | - | - | -$11.48 | -$7.63 | -$42.44 | -$13.85 | $3.75 | -$27.18 | -$16.19 | -$7.03 | $2.85 | -$4.31 | $2.51 | -$40.34 | -$16.81 | -$19.15 | -$54.20 |
| `blend_safe_no` | - | -$9.46 | $0.74 | - | -$8.41 | $0.27 | $4.21 | -$9.44 | -$7.44 | - | - | - | - | - | $0.74 | - | $0.27 | - | -$1.95 | $2.52 | $0.27 | - | - | - | $1.87 | - | - | - |
| `blend_maker` | -$2.76 | -$26.28 | $23.06 | -$8.21 | -$5.99 | -$11.90 | $18.36 | $14.49 | -$6.88 | - | - | - | - | -$3.39 | -$3.05 | -$30.97 | -$14.90 | $7.68 | -$19.13 | -$1.27 | $1.55 | $9.44 | $7.74 | $15.29 | -$15.38 | -$10.96 | -$14.52 | -$4.68 |
| `calib_edge` | -$4.38 | -$3.30 | -$8.78 | $14.29 | $1.72 | -$13.55 | $16.12 | $6.57 | $3.03 | - | - | - | - | $6.90 | -$20.59 | -$44.36 | -$16.95 | $17.40 | -$20.03 | -$8.34 | -$6.27 | $13.90 | $0.41 | $9.72 | -$22.50 | -$16.27 | -$11.98 | -$39.38 |
| `fade_nws_edge` | $4.53 | -$0.08 | -$13.15 | -$15.80 | $4.56 | $4.00 | -$29.91 | -$18.76 | -$6.45 | - | - | - | - | -$9.01 | $19.13 | $22.16 | $12.81 | -$29.83 | $12.71 | $0.66 | -$15.00 | -$3.94 | -$5.76 | -$18.39 | $8.25 | $6.53 | $2.45 | $21.03 |
| `fade_blend_edge` | -$11.67 | -$0.23 | $2.24 | -$16.66 | -$6.99 | $11.50 | -$39.53 | -$11.89 | $12.92 | - | - | - | - | -$15.46 | $9.00 | $37.41 | $9.31 | -$16.84 | $17.29 | $5.21 | -$7.06 | -$18.43 | -$10.45 | -$5.98 | $11.41 | $12.90 | $7.07 | $28.81 |
| `live_dead_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.54 | - | - | $11.53 | - | - | - | - | - | - | - | - | - |
| `live_likely_yes` | - | -$3.27 | - | - | - | - | -$0.11 | - | - | - | - | - | - | -$6.42 | - | -$1.49 | - | $0.82 | $10.50 | - | - | - | $1.31 | - | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.13 | $0.06 | $0.01 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 511 | $3,182.60 | $76.18 | $185.65 (409 bets) | 64% | 62% | - | 8.2% |
| `market_safe_no` | 403 | $3,806.10 | $16.97 | $97.85 (320 bets) | 95% | 92% | - | 3.0% |
| `market_safe_no_97` | 388 | $3,814.90 | $6.51 | $53.60 | 98% | 98% | - | 1.6% |
| `nws_edge` | 522 | $1,559.40 | $61.94 | $111.55 (413 bets) | 31% | 24% | 68% | 11.1% |
| `blend_edge` | 518 | $1,560.90 | $62.23 | $111.95 (409 bets) | 31% | 23% | 63% | 11.2% |
| `blend_obs_edge` | 509 | $1,542.10 | $61.63 | $110.15 (400 bets) | 32% | 24% | 61% | 11.1% |
| `blend_safe_no` | 27 | $239.50 | $1.64 | $5.90 (14 bets) | 89% | 77% | 98% | 3.1% |
| `blend_maker` | 246 | $777.10 | $9.30 | -$82.70 | 32% | 28% | 67% | -9.4% |
| `calib_edge` | 380 | $987.70 | $41.89 | $70.15 | 27% | 22% | 40% | 11.3% |
| `fade_nws_edge` | 344 | $2,394.90 | $43.65 | $102.30 | 71% | 69% | 31% | 6.1% |
| `fade_blend_edge` | 365 | $2,594.20 | $44.64 | $102.75 | 72% | 72% | 38% | 5.7% |
| `live_dead_no` | 6 | $44.50 | $0.40 | $1.55 | 75% | 75% | 100% | 4.4% |
| `live_likely_yes` | 12 | $47.90 | $0.76 | $2.75 (9 bets) | 41% | 42% | - | 7.3% |
| `ladder_arb` | 24 | $38.30 | $1.48 | $3.60 | 17% | 17% | - | 13.3% |

Maker orders: 457 placed, 246 filled, 200 expired unfilled, 11 still resting (fill rate 55% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +0.9 | +1.1 | +2.1 | +1.0 |
| CHI | +0.9 | +0.5 | +0.2 | -0.6 |
| MIA | +1.6 | +0.4 | +1.0 | +0.8 |
| AUS | +1.2 | +0.8 | -2.6 | -2.2 |
| DEN | +1.3 | +1.6 | -0.9 | -1.1 |
| LAX | +0.7 | +0.7 | +2.7 | +1.9 |
| PHL | +1.6 | +0.7 | +0.8 | -0.5 |
| HOU | +1.1 | +0.9 | -0.2 | -0.7 |
| DAL | +1.9 | +1.5 | +0.1 | -0.1 |
| PHX | +1.2 | +0.4 | +3.8 | +2.8 |
| SAN | +0.2 | -0.1 | +0.1 | -0.6 |
| SEA | +1.2 | +0.6 | -0.0 | -0.0 |
| SFO | +0.9 | +0.3 | +0.5 | -0.0 |
| ATL | +1.4 | +1.0 | +0.4 | -0.1 |
| BOS | +1.4 | +0.8 | +1.2 | +0.5 |
| DCA | +1.2 | +0.8 | +0.8 | -0.0 |
| LAS | +0.5 | +0.3 | +2.3 | +1.0 |
| MSP | +1.5 | +0.5 | +0.2 | +0.1 |
| MSY | +1.2 | +1.3 | -0.8 | -0.5 |
| OKC | +0.9 | +0.7 | -1.3 | -0.4 |
| SAT | +0.9 | +0.3 | -0.8 | -1.4 |
| EWR | +1.7 | +1.1 | +0.5 | -0.0 |
| SDF | +1.2 | +0.6 | -0.0 | -0.7 |
| TTN | +1.4 | +0.7 | -0.9 | -0.7 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 206 | 1.16 | -0.21 | 54% |
| nws_hourly | D-1_evening | 206 | 1.78 | -0.24 | 18% |
| om_nbm | D-1_evening | 206 | 1.85 | -0.25 | 32% |
| blend_edge (bias-corrected) | D-1_evening | 206 | 1.97 | -0.14 | 33% |
| nws_grid | D-1_evening | 206 | 2.34 | -0.68 | 17% |
| nws_text | D-1_evening | 206 | 2.34 | -0.68 | 17% |
| om_icon | D-1_evening | 206 | 2.37 | +0.10 | 23% |
| om_best | D-1_evening | 206 | 2.40 | +0.80 | 27% |
| om_gfs | D-1_evening | 206 | 2.40 | +0.80 | 27% |
| om_hrrr | D-1_evening | 206 | 2.40 | +0.80 | 27% |
| nws_edge (bias-corrected) | D-1_evening | 206 | 2.52 | -0.36 | 30% |
| om_ecmwf | D-1_evening | 206 | 2.70 | +0.32 | 20% |
| om_gem | D-1_evening | 206 | 3.58 | +2.06 | 22% |
| market (price-implied) | D0_morning | 240 | 0.88 | -0.11 | 68% |
| blend_edge (bias-corrected) | D0_morning | 240 | 1.72 | -0.14 | 38% |
| om_nbm | D0_morning | 240 | 1.82 | -0.45 | 38% |
| om_best | D0_morning | 240 | 1.95 | +0.53 | 32% |
| om_gfs | D0_morning | 240 | 1.95 | +0.53 | 32% |
| om_hrrr | D0_morning | 240 | 1.95 | +0.53 | 32% |
| nws_grid | D0_morning | 240 | 2.08 | -0.60 | 20% |
| nws_text | D0_morning | 240 | 2.09 | -0.61 | 20% |
| om_icon | D0_morning | 240 | 2.15 | +0.08 | 25% |
| nws_edge (bias-corrected) | D0_morning | 240 | 2.16 | -0.49 | 29% |
| om_ecmwf | D0_morning | 240 | 2.72 | +0.21 | 21% |
| om_gem | D0_morning | 240 | 3.22 | +2.11 | 25% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 1146 | 0.1330 | 0.0930 | market |
| `blend_edge` | D0_morning | 1350 | 0.1225 | 0.0712 | market |
| `blend_maker` | D-1_evening | 1062 | 0.1269 | 0.0940 | market |
| `blend_maker` | D0_morning | 1062 | 0.1122 | 0.0750 | market |
| `blend_obs_edge` | D-1_evening | 1146 | 0.1330 | 0.0930 | market |
| `blend_obs_edge` | D0_morning | 1350 | 0.1133 | 0.0712 | market |
| `blend_safe_no` | D-1_evening | 1146 | 0.1330 | 0.0930 | market |
| `blend_safe_no` | D0_morning | 1350 | 0.1133 | 0.0712 | market |
| `calib_edge` | D-1_evening | 780 | 0.1059 | 0.0949 | market |
| `calib_edge` | D0_morning | 1062 | 0.0838 | 0.0743 | market |
| `fade_blend_edge` | D-1_evening | 780 | 0.1280 | 0.0949 | market |
| `fade_blend_edge` | D0_morning | 1062 | 0.1215 | 0.0743 | market |
| `fade_nws_edge` | D-1_evening | 780 | 0.1434 | 0.0949 | market |
| `fade_nws_edge` | D0_morning | 1062 | 0.1367 | 0.0743 | market |
| `nws_edge` | D-1_evening | 1146 | 0.1432 | 0.0930 | market |
| `nws_edge` | D0_morning | 1350 | 0.1333 | 0.0712 | market |

## Recent settled bets

| Day | City | High/low | Strategy | Window | Bucket | Side | Price | In | Out | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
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
| 2026-12-15 | MIA | high | `nws_edge` | D-1_evening | 79° to 80° | NO | 0.60 | $6.17 | $0.00 | lost |
| 2026-12-15 | NYC | high | `nws_edge` | D-1_evening | 64° to 65° | NO | 0.50 | $5.18 | $0.00 | lost |
| 2026-12-15 | PHL | high | `nws_edge` | D-1_evening | 64° to 65° | NO | 0.58 | $5.98 | $10.00 | won |
| 2026-12-15 | ATL | high | `nws_edge` | D-1_evening | 57° or below | YES | 0.01 | $0.11 | $0.00 | lost |
| 2026-12-15 | BOS | high | `nws_edge` | D-1_evening | 64° to 65° | NO | 0.52 | $5.38 | $0.00 | lost |
| 2026-12-15 | DCA | high | `nws_edge` | D-1_evening | 64° to 65° | NO | 0.68 | $6.96 | $10.00 | won |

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
| kalshi | 6 | 2026-12-16 | 35414 |
| forecasts | 6 | 2026-12-16 | 4508 |
| obs | 6 | 2026-12-16 | 440 |

Kalshi temperature series seen: 128. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8371. Settled Kalshi markets stored: 2790.
