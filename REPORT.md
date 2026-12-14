# Kalshi weather paper-trading report
_Updated 2026-12-14 13:00 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `fade_blend_edge`**, $23.64 on $266.36 put in across 35 settled bets (+8.9% ± 10%), not yet distinguishable from breaking even. Take the opposite side of every blend_edge bet, at the ask.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 144 | 95 | 66% | $942.55 | $950.00 | $7.45 | +0.8% ± 7% | 177 ($1,097.86) |
| `market_safe_no` | 113 | 105 | 93% | $1,072.51 | $1,050.00 | -$22.51 | -2.1% ± 3% | 145 ($1,373.43) |
| `market_safe_no_97` | 35 | 34 | 97% | $344.87 | $340.00 | -$4.87 | -1.4% ± 3% | 153 ($1,507.14) |
| `nws_edge` | 154 | 29 | 19% | $410.49 | $290.00 | -$120.49 | -29.4% ± 11% | 175 ($580.78) |
| `blend_edge` | 154 | 26 | 17% | $407.04 | $260.00 | -$147.04 | -36.1% ± 11% | 176 ($599.75) |
| `blend_obs_edge` | 151 | 26 | 17% | $396.48 | $260.00 | -$136.48 | -34.4% ± 11% | 174 ($613.54) |
| `blend_safe_no` | 13 | 11 | 85% | $118.99 | $110.00 | -$8.99 | -7.6% ± 12% | 8 ($64.91) |
| `blend_maker` | 52 | 12 | 23% | $186.17 | $120.00 | -$66.17 | -35.5% ± 39% | 96 ($329.31) |
| `calib_edge` | 43 | 6 | 14% | $95.93 | $60.00 | -$35.93 | -37.5% ± 44% | 161 ($464.44) |
| `fade_nws_edge` | 34 | 26 | 76% | $261.53 | $260.00 | -$1.53 | -0.6% ± 10% | 144 ($992.57) |
| `fade_blend_edge` | 35 | 29 | 83% | $266.36 | $290.00 | $23.64 | +8.9% ± 10% | 156 ($1,098.96) |
| `live_dead_no` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 1 ($0.43) |
| `live_likely_yes` | 4 | 1 | 25% | $17.98 | $10.00 | -$7.98 | -44.4% ± 28% | 4 ($25.92) |
| `ladder_arb` | 18 | 3 | 17% | $29.91 | $30.00 | $0.09 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 60 | 14 | 23% | $173.75 | $140.00 | -$33.75 | -19.4% ± 11% | 95 ($378.71) |
| `blend_edge / D0_morning` | 94 | 12 | 13% | $233.29 | $120.00 | -$113.29 | -48.6% ± 17% | 81 ($221.04) |
| `blend_maker / D-1_evening` | 22 | 8 | 36% | $96.75 | $80.00 | -$16.75 | -17.3% ± 25% | 31 ($137.02) |
| `blend_maker / D0_morning` | 30 | 4 | 13% | $89.42 | $40.00 | -$49.42 | -55.3% ± 66% | 65 ($192.29) |
| `blend_obs_edge / D-1_evening` | 60 | 14 | 23% | $173.75 | $140.00 | -$33.75 | -19.4% ± 11% | 95 ($378.71) |
| `blend_obs_edge / D0_morning` | 91 | 12 | 13% | $222.73 | $120.00 | -$102.73 | -46.1% ± 17% | 79 ($234.83) |
| `blend_safe_no / D-1_evening` | 7 | 6 | 86% | $64.59 | $60.00 | -$4.59 | -7.1% ± 16% | 4 ($36.06) |
| `blend_safe_no / D0_morning` | 6 | 5 | 83% | $54.40 | $50.00 | -$4.40 | -8.1% ± 19% | 4 ($28.85) |
| `calib_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 88 ($284.12) |
| `calib_edge / D0_morning` | 43 | 6 | 14% | $95.93 | $60.00 | -$35.93 | -37.5% ± 44% | 73 ($180.32) |
| `fade_blend_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 88 ($575.84) |
| `fade_blend_edge / D0_morning` | 35 | 29 | 83% | $266.36 | $290.00 | $23.64 | +8.9% ± 10% | 68 ($523.12) |
| `fade_nws_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 80 ($504.68) |
| `fade_nws_edge / D0_morning` | 34 | 26 | 76% | $261.53 | $260.00 | -$1.53 | -0.6% ± 10% | 64 ($487.89) |
| `ladder_arb / ladder` | 18 | 3 | 17% | $29.91 | $30.00 | $0.09 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 1 ($0.43) |
| `live_likely_yes / D0_live` | 4 | 1 | 25% | $17.98 | $10.00 | -$7.98 | -44.4% ± 28% | 4 ($25.92) |
| `market_favorite / D-1_evening` | 61 | 34 | 56% | $342.69 | $340.00 | -$2.69 | -0.8% ± 12% | 97 ($535.91) |
| `market_favorite / D0_morning` | 83 | 61 | 73% | $599.86 | $610.00 | $10.14 | +1.7% ± 8% | 80 ($561.95) |
| `market_safe_no / D-1_evening` | 51 | 49 | 96% | $484.03 | $490.00 | $5.97 | +1.2% ± 3% | 84 ($795.64) |
| `market_safe_no / D0_morning` | 62 | 56 | 90% | $588.48 | $560.00 | -$28.48 | -4.8% ± 4% | 61 ($577.79) |
| `market_safe_no_97 / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 91 ($896.50) |
| `market_safe_no_97 / D0_morning` | 35 | 34 | 97% | $344.87 | $340.00 | -$4.87 | -1.4% ± 3% | 62 ($610.64) |
| `nws_edge / D-1_evening` | 60 | 16 | 27% | $194.41 | $160.00 | -$34.41 | -17.7% ± 13% | 95 ($360.48) |
| `nws_edge / D0_morning` | 94 | 13 | 14% | $216.08 | $130.00 | -$86.08 | -39.8% ± 17% | 80 ($220.30) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXLOWTATL | KXLOWTEWR | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $6.86 | -$1.56 | -$1.38 | -$3.31 | -$9.25 | -$3.78 | $20.27 | $2.48 | $9.91 | - | - | - | $3.63 | -$11.66 | -$0.75 | -$8.94 | $21.40 | $9.45 | -$17.37 | -$9.89 | -$2.96 | $11.92 | -$21.99 | -$2.36 | $5.36 | $5.38 | $5.99 |
| `market_safe_no` | $1.38 | -$18.99 | $2.49 | $1.86 | $2.58 | -$8.33 | $2.87 | $3.61 | $4.38 | - | - | - | -$8.16 | $4.24 | $0.91 | $1.84 | $2.13 | $2.22 | $2.12 | $1.75 | -$18.44 | $3.60 | -$8.05 | -$6.94 | $3.24 | $2.88 | $2.30 |
| `market_safe_no_97` | $0.18 | $0.18 | - | $0.09 | $0.27 | $0.09 | $0.18 | $0.27 | $0.09 | - | - | - | -$9.46 | $0.18 | $0.18 | $0.27 | $0.27 | $0.27 | $0.45 | - | $0.18 | $0.63 | $0.27 | - | - | - | $0.54 |
| `nws_edge` | -$6.69 | -$3.89 | -$10.87 | -$5.34 | $1.57 | $2.77 | -$13.37 | $1.03 | $2.09 | - | - | - | -$21.44 | $4.17 | $9.49 | $2.41 | -$8.16 | -$11.55 | -$4.44 | -$8.37 | -$3.17 | -$19.37 | $12.74 | -$9.68 | -$5.53 | -$5.30 | -$19.59 |
| `blend_edge` | -$6.69 | -$7.48 | -$11.30 | -$11.07 | $1.57 | $2.77 | -$13.37 | -$7.00 | -$8.02 | - | - | - | -$13.50 | $5.08 | -$3.18 | $2.41 | -$3.99 | -$10.41 | $1.09 | -$8.37 | -$3.17 | -$15.19 | $6.37 | -$13.52 | -$5.53 | -$10.77 | -$13.77 |
| `blend_obs_edge` | -$6.69 | -$7.37 | -$11.20 | -$11.07 | $1.57 | $2.77 | -$13.37 | -$7.00 | -$8.02 | - | - | - | -$13.50 | $5.08 | -$0.45 | $2.41 | -$3.99 | -$5.32 | $1.09 | -$8.37 | -$3.17 | -$17.20 | $8.28 | -$13.63 | -$0.27 | -$10.66 | -$16.40 |
| `blend_safe_no` | - | -$9.73 | $0.74 | - | -$8.41 | - | $4.21 | - | - | - | - | - | - | - | - | $0.27 | - | - | $2.52 | - | - | - | - | $1.41 | - | - | - |
| `blend_maker` | -$9.52 | -$7.90 | $2.71 | $0.69 | -$9.30 | -$0.33 | -$8.80 | -$2.24 | $2.95 | - | - | - | $5.34 | $5.55 | -$9.81 | -$2.94 | -$5.95 | -$13.65 | $11.40 | -$4.76 | $4.52 | -$3.85 | $5.55 | -$1.22 | -$10.52 | -$11.96 | -$2.13 |
| `calib_edge` | $3.32 | -$4.07 | -$7.62 | -$4.90 | -$4.81 | -$2.13 | -$3.36 | -$2.74 | -$0.11 | - | - | - | $5.29 | -$7.21 | -$5.09 | -$2.23 | -$0.54 | -$5.13 | $5.81 | -$3.98 | $6.72 | -$4.38 | $5.70 | $4.21 | -$2.55 | -$3.49 | -$2.64 |
| `fade_nws_edge` | -$4.17 | $3.43 | $6.39 | $4.21 | $3.80 | $1.49 | $2.95 | -$5.36 | $0.56 | - | - | - | -$6.18 | $5.16 | $0.65 | $1.31 | -$5.08 | $3.83 | -$6.57 | $3.04 | -$7.55 | $3.34 | -$6.47 | -$5.38 | $1.88 | $2.73 | $0.46 |
| `fade_blend_edge` | -$4.17 | $3.43 | $6.39 | $4.21 | $3.80 | $4.46 | $2.95 | $1.60 | $5.93 | - | - | - | -$6.18 | $5.16 | $4.52 | $1.31 | $0.27 | $4.39 | -$6.57 | $3.04 | -$7.55 | $3.43 | -$6.47 | -$5.38 | $1.88 | $2.73 | $0.46 |
| `live_dead_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `live_likely_yes` | - | -$0.11 | - | - | - | - | - | - | - | - | - | - | -$8.69 | - | - | - | -$0.11 | $0.93 | - | - | - | - | - | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.06 | $0.01 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 321 | $1,992.50 | $47.91 | $104.00 (219 bets) | 64% | 66% | - | 7.6% |
| `market_safe_no` | 258 | $2,435.00 | $10.94 | $60.40 (175 bets) | 95% | 93% | - | 2.9% |
| `market_safe_no_97` | 188 | $1,848.90 | $3.11 | $27.25 | 99% | 97% | - | 1.6% |
| `nws_edge` | 329 | $953.00 | $38.27 | $56.55 (220 bets) | 30% | 19% | 65% | 9.9% |
| `blend_edge` | 330 | $968.20 | $38.59 | $59.30 (221 bets) | 31% | 17% | 62% | 10.1% |
| `blend_obs_edge` | 325 | $971.20 | $38.82 | $63.25 (216 bets) | 31% | 17% | 61% | 10.5% |
| `blend_safe_no` | 21 | $182.50 | $1.40 | $5.00 (8 bets) | 88% | 85% | 98% | 3.5% |
| `blend_maker` | 122 | $421.40 | $4.88 | -$40.50 | 35% | 23% | 70% | -8.5% |
| `calib_edge` | 204 | $537.80 | $22.57 | $36.80 | 27% | 14% | 40% | 11.0% |
| `fade_nws_edge` | 178 | $1,231.30 | $22.80 | $49.10 | 70% | 76% | 37% | 5.8% |
| `fade_blend_edge` | 191 | $1,341.60 | $23.72 | $51.45 | 71% | 83% | 40% | 5.6% |
| `live_dead_no` | 1 | $0.40 | $0.03 | $0.10 | 4% | - | 100% | 32.5% |
| `live_likely_yes` | 8 | $43.40 | $0.50 | $2.05 (5 bets) | 55% | 25% | - | 5.9% |
| `ladder_arb` | 18 | $28.80 | $1.11 | $2.95 | 17% | 17% | - | 14.1% |

Maker orders: 267 placed, 122 filled, 119 expired unfilled, 26 still resting (fill rate 51% of decided orders).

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
| `blend_edge` | D-1_evening | 366 | 0.1439 | 0.0889 | market |
| `blend_edge` | D0_morning | 570 | 0.1225 | 0.0590 | market |
| `blend_maker` | D-1_evening | 282 | 0.1241 | 0.0916 | market |
| `blend_maker` | D0_morning | 282 | 0.1091 | 0.0605 | market |
| `blend_obs_edge` | D-1_evening | 366 | 0.1439 | 0.0889 | market |
| `blend_obs_edge` | D0_morning | 570 | 0.1135 | 0.0590 | market |
| `blend_safe_no` | D-1_evening | 366 | 0.1439 | 0.0889 | market |
| `blend_safe_no` | D0_morning | 570 | 0.1135 | 0.0590 | market |
| `calib_edge` | D0_morning | 282 | 0.0724 | 0.0581 | market |
| `fade_blend_edge` | D0_morning | 282 | 0.1187 | 0.0581 | market |
| `fade_nws_edge` | D0_morning | 282 | 0.1283 | 0.0581 | market |
| `nws_edge` | D-1_evening | 366 | 0.1426 | 0.0889 | market |
| `nws_edge` | D0_morning | 570 | 0.1246 | 0.0590 | market |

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
| 2026-12-12 | MIA | high | `nws_edge` | D-1_evening | 77° to 78° | NO | 0.43 | $4.48 | $10.00 | won |
| 2026-12-12 | NYC | high | `nws_edge` | D-1_evening | 48° to 49° | NO | 0.34 | $3.56 | $0.00 | lost |
| 2026-12-12 | PHL | high | `nws_edge` | D-1_evening | 45° or below | YES | 0.01 | $0.11 | $0.00 | lost |
| 2026-12-12 | ATL | high | `nws_edge` | D-1_evening | 52° or below | YES | 0.02 | $0.22 | $0.00 | lost |
| 2026-12-12 | BOS | high | `nws_edge` | D-1_evening | 48° to 49° | NO | 0.27 | $2.84 | $0.00 | lost |
| 2026-12-12 | DCA | high | `nws_edge` | D-1_evening | 51° to 52° | NO | 0.29 | $3.05 | $0.00 | lost |
| 2026-12-12 | EWR | high | `nws_edge` | D-1_evening | 46° or below | YES | 0.01 | $0.11 | $0.00 | lost |
| 2026-12-12 | SDF | high | `nws_edge` | D-1_evening | 53° or below | YES | 0.01 | $0.11 | $0.00 | lost |
| 2026-12-12 | TTN | high | `nws_edge` | D-1_evening | 48° to 49° | NO | 0.31 | $3.25 | $0.00 | lost |
| 2026-12-12 | ATL | low | `nws_edge` | D-1_evening | 33° to 34° | NO | 0.54 | $5.58 | $10.00 | won |
| 2026-12-12 | BOS | low | `nws_edge` | D-1_evening | 38° or above | YES | 0.01 | $0.11 | $0.00 | lost |
| 2026-12-12 | DCA | low | `nws_edge` | D-1_evening | 34° to 35° | NO | 0.57 | $5.88 | $10.00 | won |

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
| 2026-12-13 | ATL | high | `blend_edge` | D-1_evening | 56° or below | NO | 0.35 | 77% | $3.66 |
| 2026-12-13 | ATL | low | `blend_edge` | D-1_evening | 45° or above | NO | 0.47 | 64% | $4.88 |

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
| kalshi | 4 | 2026-12-14 | 34522 |
| forecasts | 4 | 2026-12-14 | 3973 |
| obs | 4 | 2026-12-14 | 398 |

Kalshi temperature series seen: 126. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8320. Settled Kalshi markets stored: 2010.
