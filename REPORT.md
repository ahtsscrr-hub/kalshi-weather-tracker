# Kalshi weather paper-trading report
_Updated 2026-12-17 13:18 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `fade_blend_edge`**, $46.22 on $2,063.78 put in across 289 settled bets (+2.2% ± 4%), not yet distinguishable from breaking even. Take the opposite side of every blend_edge bet, at the ask.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 427 | 267 | 63% | $2,722.19 | $2,670.00 | -$52.19 | -1.9% ± 4% | 174 ($1,117.42) |
| `market_safe_no` | 339 | 313 | 92% | $3,215.01 | $3,130.00 | -$85.01 | -2.6% ± 2% | 130 ($1,230.97) |
| `market_safe_no_97` | 295 | 289 | 98% | $2,904.82 | $2,890.00 | -$14.82 | -0.5% ± 1% | 186 ($1,832.82) |
| `nws_edge` | 437 | 103 | 24% | $1,346.79 | $1,030.00 | -$316.79 | -23.5% ± 9% | 176 ($606.26) |
| `blend_edge` | 433 | 98 | 23% | $1,371.21 | $980.00 | -$391.21 | -28.5% ± 6% | 172 ($537.78) |
| `blend_obs_edge` | 425 | 99 | 23% | $1,357.34 | $990.00 | -$367.34 | -27.1% ± 6% | 169 ($523.31) |
| `blend_safe_no` | 22 | 17 | 77% | $195.81 | $170.00 | -$25.81 | -13.2% ± 19% | 6 ($54.40) |
| `blend_maker` | 202 | 53 | 26% | $659.61 | $530.00 | -$129.61 | -19.6% ± 14% | 106 ($310.39) |
| `calib_edge` | 300 | 64 | 21% | $847.82 | $640.00 | -$207.82 | -24.5% ± 9% | 160 ($378.61) |
| `fade_nws_edge` | 273 | 192 | 70% | $1,932.53 | $1,920.00 | -$12.53 | -0.6% ± 4% | 156 ($1,112.98) |
| `fade_blend_edge` | 289 | 211 | 73% | $2,063.78 | $2,110.00 | $46.22 | +2.2% ± 4% | 157 ($1,179.97) |
| `live_dead_no` | 5 | 4 | 80% | $35.74 | $40.00 | $4.26 | +11.9% ± 449% | 7 ($67.33) |
| `live_likely_yes` | 12 | 5 | 42% | $48.66 | $50.00 | $1.34 | +2.8% ± 191% | 2 ($8.89) |
| `ladder_arb` | 24 | 4 | 17% | $39.78 | $40.00 | $0.22 | +0.6% ± 15% | 12 ($19.87) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 199 | 55 | 28% | $743.80 | $550.00 | -$193.80 | -26.1% ± 7% | 91 ($328.95) |
| `blend_edge / D0_morning` | 234 | 43 | 18% | $627.41 | $430.00 | -$197.41 | -31.5% ± 10% | 81 ($208.83) |
| `blend_maker / D-1_evening` | 75 | 29 | 39% | $317.78 | $290.00 | -$27.78 | -8.7% ± 14% | 39 ($153.12) |
| `blend_maker / D0_morning` | 127 | 24 | 19% | $341.83 | $240.00 | -$101.83 | -29.8% ± 21% | 67 ($157.27) |
| `blend_obs_edge / D-1_evening` | 199 | 55 | 28% | $743.80 | $550.00 | -$193.80 | -26.1% ± 7% | 91 ($328.95) |
| `blend_obs_edge / D0_morning` | 226 | 44 | 19% | $613.54 | $440.00 | -$173.54 | -28.3% ± 10% | 78 ($194.36) |
| `blend_safe_no / D-1_evening` | 13 | 10 | 77% | $120.49 | $100.00 | -$20.49 | -17.0% ± 13% | 2 ($19.08) |
| `blend_safe_no / D0_morning` | 9 | 7 | 78% | $75.32 | $70.00 | -$5.32 | -7.1% ± 44% | 4 ($35.32) |
| `calib_edge / D-1_evening` | 130 | 32 | 25% | $438.31 | $320.00 | -$118.31 | -27.0% ± 8% | 83 ($225.27) |
| `calib_edge / D0_morning` | 170 | 32 | 19% | $409.51 | $320.00 | -$89.51 | -21.9% ± 15% | 77 ($153.34) |
| `fade_blend_edge / D-1_evening` | 133 | 92 | 69% | $868.13 | $920.00 | $51.87 | +6.0% ± 7% | 87 ($612.72) |
| `fade_blend_edge / D0_morning` | 156 | 119 | 76% | $1,195.65 | $1,190.00 | -$5.65 | -0.5% ± 5% | 70 ($567.25) |
| `fade_nws_edge / D-1_evening` | 123 | 84 | 68% | $783.15 | $840.00 | $56.85 | +7.3% ± 7% | 87 ($582.28) |
| `fade_nws_edge / D0_morning` | 150 | 108 | 72% | $1,149.38 | $1,080.00 | -$69.38 | -6.0% ± 5% | 69 ($530.70) |
| `ladder_arb / ladder` | 24 | 4 | 17% | $39.78 | $40.00 | $0.22 | +0.6% ± 15% | 12 ($19.87) |
| `live_dead_no / D0_live` | 5 | 4 | 80% | $35.74 | $40.00 | $4.26 | +11.9% ± 449% | 7 ($67.33) |
| `live_likely_yes / D0_live` | 12 | 5 | 42% | $48.66 | $50.00 | $1.34 | +2.8% ± 191% | 2 ($8.89) |
| `market_favorite / D-1_evening` | 205 | 116 | 57% | $1,140.82 | $1,160.00 | $19.18 | +1.7% ± 7% | 97 ($560.48) |
| `market_favorite / D0_morning` | 222 | 151 | 68% | $1,581.37 | $1,510.00 | -$71.37 | -4.5% ± 5% | 77 ($556.94) |
| `market_safe_no / D-1_evening` | 177 | 170 | 96% | $1,678.50 | $1,700.00 | $21.50 | +1.3% ± 2% | 76 ($720.95) |
| `market_safe_no / D0_morning` | 162 | 143 | 88% | $1,536.51 | $1,430.00 | -$106.51 | -6.9% ± 3% | 54 ($510.02) |
| `market_safe_no_97 / D-1_evening` | 143 | 140 | 98% | $1,407.86 | $1,400.00 | -$7.86 | -0.6% ± 1% | 118 ($1,162.36) |
| `market_safe_no_97 / D0_morning` | 152 | 149 | 98% | $1,496.96 | $1,490.00 | -$6.96 | -0.5% ± 1% | 68 ($670.46) |
| `nws_edge / D-1_evening` | 202 | 56 | 28% | $739.73 | $560.00 | -$179.73 | -24.3% ± 16% | 95 ($359.92) |
| `nws_edge / D0_morning` | 235 | 47 | 20% | $607.06 | $470.00 | -$137.06 | -22.6% ± 10% | 81 ($246.34) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTTTN | KXLOWTATL | KXLOWTEWR | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $10.51 | $34.32 | -$17.99 | -$27.93 | -$11.14 | $24.69 | -$35.43 | -$14.60 | $20.71 | - | - | - | - | $6.57 | $6.59 | $31.31 | -$2.43 | $1.25 | -$1.41 | -$14.51 | -$27.59 | -$30.73 | $2.17 | -$35.35 | -$1.67 | $4.35 | $9.42 | $16.70 |
| `market_safe_no` | $5.65 | -$22.99 | $6.27 | -$3.13 | $7.00 | -$1.61 | -$4.10 | -$1.67 | -$1.93 | - | - | - | - | -$4.44 | $0.91 | $7.20 | $5.75 | -$1.84 | -$12.40 | -$1.51 | -$15.94 | -$25.39 | -$3.57 | -$18.99 | -$9.91 | $7.84 | $6.77 | -$2.98 |
| `market_safe_no_97` | $1.26 | $1.89 | $1.44 | -$8.92 | $1.71 | $2.79 | -$6.94 | -$8.11 | $1.62 | - | - | - | - | -$8.11 | $1.71 | $1.98 | $1.35 | $1.35 | -$18.38 | $2.88 | $0.81 | $1.53 | $3.33 | $2.34 | $2.16 | $2.07 | $1.35 | $2.07 |
| `nws_edge` | -$23.27 | -$4.42 | $1.66 | $2.95 | -$8.53 | -$8.07 | $19.90 | $3.04 | $4.55 | - | - | - | - | -$31.85 | -$21.46 | -$20.57 | -$18.46 | $5.09 | -$29.41 | -$20.42 | $0.75 | -$19.84 | -$35.07 | $14.97 | -$32.67 | -$25.52 | -$16.96 | -$53.18 |
| `blend_edge` | -$6.02 | -$7.35 | -$13.72 | $1.65 | $5.57 | -$12.28 | $10.93 | -$5.31 | -$25.72 | - | - | - | - | -$18.26 | -$21.37 | -$45.17 | -$13.85 | $2.31 | -$32.27 | -$19.86 | -$7.03 | -$4.52 | -$27.65 | -$1.01 | -$40.34 | -$25.80 | -$27.71 | -$56.43 |
| `blend_obs_edge` | -$10.76 | -$7.24 | -$13.51 | $1.65 | $7.35 | -$17.18 | $11.04 | -$5.95 | -$25.72 | - | - | - | - | -$18.26 | -$21.37 | -$42.44 | -$13.85 | $3.75 | -$27.18 | -$16.19 | -$7.03 | -$4.52 | -$19.76 | $2.51 | -$40.34 | -$20.54 | -$27.60 | -$54.20 |
| `blend_safe_no` | - | -$9.46 | $0.74 | - | -$8.41 | $0.27 | $4.21 | -$9.44 | -$7.44 | - | - | - | - | - | $0.74 | - | $0.27 | - | -$1.95 | $2.52 | $0.27 | - | - | - | $1.87 | - | - | - |
| `blend_maker` | -$2.76 | -$26.28 | $23.06 | -$8.21 | -$5.99 | -$11.90 | $15.64 | $14.49 | -$6.88 | - | - | - | - | -$5.02 | -$14.19 | -$30.97 | -$14.90 | $7.68 | -$19.13 | -$1.27 | $1.55 | $0.42 | $3.78 | $15.29 | -$15.38 | -$17.54 | -$26.42 | -$4.68 |
| `calib_edge` | -$4.38 | -$3.30 | -$8.78 | $14.29 | $1.72 | -$13.55 | $9.33 | $6.57 | $3.03 | - | - | - | - | $0.12 | -$34.11 | -$44.36 | -$16.95 | $17.40 | -$20.03 | -$8.34 | -$6.27 | $6.53 | -$15.04 | $9.72 | -$22.50 | -$24.43 | -$15.11 | -$39.38 |
| `fade_nws_edge` | $4.53 | -$0.08 | -$13.15 | -$15.80 | $4.56 | $4.00 | -$28.96 | -$18.76 | -$6.45 | - | - | - | - | -$4.78 | $21.52 | $22.16 | $12.81 | -$29.83 | $12.71 | $0.66 | -$15.00 | -$1.27 | $6.49 | -$18.39 | $8.25 | $12.90 | $8.32 | $21.03 |
| `fade_blend_edge` | -$11.67 | -$0.23 | $2.24 | -$16.66 | -$6.99 | $11.50 | -$33.31 | -$11.89 | $12.92 | - | - | - | - | -$11.23 | $19.59 | $37.41 | $9.31 | -$16.84 | $17.29 | $5.21 | -$7.06 | -$15.76 | $1.80 | -$5.98 | $11.41 | $13.41 | $12.94 | $28.81 |
| `live_dead_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.54 | - | - | $11.53 | - | - | - | $0.27 | - | - | - | - | - |
| `live_likely_yes` | - | -$3.27 | - | - | - | - | -$0.11 | - | - | - | - | - | - | -$6.42 | - | -$1.49 | - | $0.82 | $10.50 | - | - | - | $1.31 | - | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.13 | $0.06 | $0.01 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 601 | $3,750.20 | $89.41 | $226.05 (499 bets) | 64% | 63% | - | 8.4% |
| `market_safe_no` | 469 | $4,426.00 | $19.98 | $118.30 (386 bets) | 95% | 92% | - | 3.1% |
| `market_safe_no_97` | 481 | $4,729.60 | $8.04 | $65.30 | 98% | 98% | - | 1.6% |
| `nws_edge` | 613 | $1,878.20 | $74.85 | $143.85 (504 bets) | 32% | 24% | 68% | 11.6% |
| `blend_edge` | 605 | $1,835.20 | $73.79 | $141.70 (496 bets) | 32% | 23% | 62% | 11.7% |
| `blend_obs_edge` | 594 | $1,807.80 | $72.85 | $139.25 (485 bets) | 32% | 23% | 60% | 11.7% |
| `blend_safe_no` | 28 | $248.50 | $1.71 | $6.40 (15 bets) | 89% | 77% | 98% | 3.3% |
| `blend_maker` | 284 | $889.00 | $10.63 | -$100.75 | 32% | 26% | 67% | -10.1% |
| `calib_edge` | 460 | $1,175.90 | $50.53 | $85.35 | 27% | 21% | 39% | 11.6% |
| `fade_nws_edge` | 429 | $2,990.70 | $54.81 | $134.15 | 71% | 70% | 30% | 6.3% |
| `fade_blend_edge` | 446 | $3,189.40 | $54.35 | $132.10 | 73% | 73% | 38% | 5.8% |
| `live_dead_no` | 12 | $102.50 | $0.57 | $7.30 | 86% | 80% | 100% | 7.7% |
| `live_likely_yes` | 14 | $56.70 | $0.85 | $2.90 (11 bets) | 41% | 42% | - | 6.6% |
| `ladder_arb` | 36 | $57.50 | $2.15 | $4.85 | 17% | 17% | - | 12.2% |

Maker orders: 547 placed, 284 filled, 239 expired unfilled, 24 still resting (fill rate 54% of decided orders).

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
| `blend_edge` | D-1_evening | 1230 | 0.1330 | 0.0926 | market |
| `blend_edge` | D0_morning | 1434 | 0.1227 | 0.0700 | market |
| `blend_maker` | D-1_evening | 1146 | 0.1273 | 0.0935 | market |
| `blend_maker` | D0_morning | 1146 | 0.1118 | 0.0731 | market |
| `blend_obs_edge` | D-1_evening | 1230 | 0.1330 | 0.0926 | market |
| `blend_obs_edge` | D0_morning | 1434 | 0.1130 | 0.0700 | market |
| `blend_safe_no` | D-1_evening | 1230 | 0.1330 | 0.0926 | market |
| `blend_safe_no` | D0_morning | 1434 | 0.1130 | 0.0700 | market |
| `calib_edge` | D-1_evening | 864 | 0.1057 | 0.0941 | market |
| `calib_edge` | D0_morning | 1146 | 0.0829 | 0.0726 | market |
| `fade_blend_edge` | D-1_evening | 864 | 0.1284 | 0.0941 | market |
| `fade_blend_edge` | D0_morning | 1146 | 0.1218 | 0.0726 | market |
| `fade_nws_edge` | D-1_evening | 864 | 0.1424 | 0.0941 | market |
| `fade_nws_edge` | D0_morning | 1146 | 0.1362 | 0.0726 | market |
| `nws_edge` | D-1_evening | 1230 | 0.1424 | 0.0926 | market |
| `nws_edge` | D0_morning | 1434 | 0.1331 | 0.0700 | market |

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
| kalshi | 7 | 2026-12-17 | 26119 |
| forecasts | 7 | 2026-12-17 | 3902 |
| obs | 7 | 2026-12-17 | 310 |

Kalshi temperature series seen: 128. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8393. Settled Kalshi markets stored: 2874.
