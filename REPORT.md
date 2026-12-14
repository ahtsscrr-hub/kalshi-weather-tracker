# Kalshi weather paper-trading report
_Updated 2026-12-14 14:11 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `fade_blend_edge`**, $40.27 on $669.73 put in across 93 settled bets (+6.0% ± 7%), not yet distinguishable from breaking even. Take the opposite side of every blend_edge bet, at the ask.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 211 | 140 | 66% | $1,368.23 | $1,400.00 | $31.77 | +2.3% ± 6% | 114 ($702.27) |
| `market_safe_no` | 167 | 153 | 92% | $1,582.51 | $1,530.00 | -$52.51 | -3.3% ± 2% | 92 ($873.06) |
| `market_safe_no_97` | 83 | 82 | 99% | $817.76 | $820.00 | $2.24 | +0.3% ± 1% | 110 ($1,083.62) |
| `nws_edge` | 220 | 45 | 20% | $601.23 | $450.00 | -$151.23 | -25.2% ± 9% | 113 ($404.65) |
| `blend_edge` | 220 | 42 | 19% | $637.20 | $420.00 | -$217.20 | -34.1% ± 9% | 114 ($384.20) |
| `blend_obs_edge` | 216 | 42 | 19% | $630.47 | $420.00 | -$210.47 | -33.4% ± 9% | 113 ($394.16) |
| `blend_safe_no` | 15 | 12 | 80% | $128.65 | $120.00 | -$8.65 | -6.7% ± 27% | 6 ($55.25) |
| `blend_maker` | 85 | 22 | 26% | $300.55 | $220.00 | -$80.55 | -26.8% ± 29% | 67 ($225.47) |
| `calib_edge` | 105 | 22 | 21% | $280.68 | $220.00 | -$60.68 | -21.6% ± 20% | 103 ($290.58) |
| `fade_nws_edge` | 86 | 62 | 72% | $638.91 | $620.00 | -$18.91 | -3.0% ± 8% | 96 ($645.28) |
| `fade_blend_edge` | 93 | 71 | 76% | $669.73 | $710.00 | $40.27 | +6.0% ± 7% | 102 ($725.68) |
| `live_dead_no` | 1 | 1 | 100% | $0.43 | $10.00 | $9.57 | +2225.6% | 0 ($0.00) |
| `live_likely_yes` | 6 | 3 | 50% | $27.48 | $30.00 | $2.52 | +9.2% ± 381% | 2 ($16.42) |
| `ladder_arb` | 18 | 3 | 17% | $29.91 | $30.00 | $0.09 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 93 | 22 | 24% | $311.68 | $220.00 | -$91.68 | -29.4% ± 9% | 62 ($240.78) |
| `blend_edge / D0_morning` | 127 | 20 | 16% | $325.52 | $200.00 | -$125.52 | -38.6% ± 14% | 52 ($143.42) |
| `blend_maker / D-1_evening` | 31 | 12 | 39% | $138.26 | $120.00 | -$18.26 | -13.2% ± 21% | 22 ($95.51) |
| `blend_maker / D0_morning` | 54 | 10 | 19% | $162.29 | $100.00 | -$62.29 | -38.4% ± 44% | 45 ($129.96) |
| `blend_obs_edge / D-1_evening` | 93 | 22 | 24% | $311.68 | $220.00 | -$91.68 | -29.4% ± 9% | 62 ($240.78) |
| `blend_obs_edge / D0_morning` | 123 | 20 | 16% | $318.79 | $200.00 | -$118.79 | -37.3% ± 14% | 51 ($153.38) |
| `blend_safe_no / D-1_evening` | 8 | 6 | 75% | $72.03 | $60.00 | -$12.03 | -16.7% ± 18% | 3 ($28.62) |
| `blend_safe_no / D0_morning` | 7 | 6 | 86% | $56.62 | $60.00 | $3.38 | +6.0% ± 54% | 3 ($26.63) |
| `calib_edge / D-1_evening` | 31 | 8 | 26% | $105.00 | $80.00 | -$25.00 | -23.8% ± 18% | 57 ($179.12) |
| `calib_edge / D0_morning` | 74 | 14 | 19% | $175.68 | $140.00 | -$35.68 | -20.3% ± 28% | 46 ($111.46) |
| `fade_blend_edge / D-1_evening` | 30 | 22 | 73% | $188.82 | $220.00 | $31.18 | +16.5% ± 16% | 58 ($387.02) |
| `fade_blend_edge / D0_morning` | 63 | 49 | 78% | $480.91 | $490.00 | $9.09 | +1.9% ± 8% | 44 ($338.66) |
| `fade_nws_edge / D-1_evening` | 28 | 20 | 71% | $188.24 | $200.00 | $11.76 | +6.2% ± 16% | 52 ($316.44) |
| `fade_nws_edge / D0_morning` | 58 | 42 | 72% | $450.67 | $420.00 | -$30.67 | -6.8% ± 8% | 44 ($328.84) |
| `ladder_arb / ladder` | 18 | 3 | 17% | $29.91 | $30.00 | $0.09 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 1 | 1 | 100% | $0.43 | $10.00 | $9.57 | +2225.6% | 0 ($0.00) |
| `live_likely_yes / D0_live` | 6 | 3 | 50% | $27.48 | $30.00 | $2.52 | +9.2% ± 381% | 2 ($16.42) |
| `market_favorite / D-1_evening` | 95 | 57 | 60% | $531.69 | $570.00 | $38.31 | +7.2% ± 10% | 63 ($346.91) |
| `market_favorite / D0_morning` | 116 | 83 | 72% | $836.54 | $830.00 | -$6.54 | -0.8% ± 7% | 51 ($355.36) |
| `market_safe_no / D-1_evening` | 78 | 74 | 95% | $738.94 | $740.00 | $1.06 | +0.1% ± 3% | 57 ($540.73) |
| `market_safe_no / D0_morning` | 89 | 79 | 89% | $843.57 | $790.00 | -$53.57 | -6.4% ± 4% | 35 ($332.33) |
| `market_safe_no_97 / D-1_evening` | 27 | 27 | 100% | $266.04 | $270.00 | $3.96 | +1.5% ± 0% | 64 ($630.46) |
| `market_safe_no_97 / D0_morning` | 56 | 55 | 98% | $551.72 | $550.00 | -$1.72 | -0.3% ± 2% | 46 ($453.16) |
| `nws_edge / D-1_evening` | 94 | 24 | 26% | $308.39 | $240.00 | -$68.39 | -22.2% ± 11% | 61 ($246.50) |
| `nws_edge / D0_morning` | 126 | 21 | 17% | $292.84 | $210.00 | -$82.84 | -28.3% ± 14% | 52 ($158.15) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXLOWTATL | KXLOWTEWR | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $19.06 | $20.43 | $0.96 | -$8.80 | -$7.76 | $5.73 | $20.27 | -$17.09 | $30.01 | - | - | - | $3.63 | -$11.66 | $11.03 | -$16.01 | $19.27 | $13.16 | -$20.36 | -$31.14 | -$2.96 | $11.92 | -$27.64 | -$8.15 | $5.36 | $5.38 | $17.13 |
| `market_safe_no` | $3.05 | -$17.23 | $3.87 | -$6.74 | $3.87 | -$6.48 | $2.87 | $5.73 | $5.48 | - | - | - | -$8.16 | $4.24 | $2.94 | $3.05 | $3.80 | -$5.18 | -$5.75 | -$17.04 | -$18.44 | $3.60 | -$4.71 | -$15.46 | $3.24 | $2.88 | $4.06 |
| `market_safe_no_97` | $0.27 | $0.27 | $0.45 | $0.27 | $0.72 | $0.72 | $0.18 | $0.81 | $0.81 | - | - | - | -$9.46 | $0.18 | $1.08 | $0.45 | $0.54 | $0.63 | $0.99 | - | $0.18 | $0.63 | $0.90 | $0.63 | - | - | $0.99 |
| `nws_edge` | -$24.99 | -$4.44 | -$10.80 | $9.05 | -$6.13 | -$10.21 | -$13.37 | $14.07 | -$1.36 | - | - | - | -$21.44 | $4.17 | -$4.45 | $4.45 | -$6.17 | -$19.38 | $2.73 | $10.24 | -$3.17 | -$19.37 | $10.71 | -$20.97 | -$5.53 | -$5.30 | -$29.57 |
| `blend_edge` | -$20.25 | -$13.11 | -$11.23 | -$3.89 | $3.41 | -$10.21 | -$13.37 | $5.72 | -$25.55 | - | - | - | -$13.50 | $5.08 | -$17.12 | $4.45 | -$7.14 | -$18.24 | $3.82 | $2.57 | -$3.17 | -$15.19 | -$6.16 | -$24.17 | -$5.53 | -$10.77 | -$23.65 |
| `blend_obs_edge` | -$24.99 | -$13.00 | -$11.13 | -$3.89 | $3.41 | -$10.21 | -$13.37 | $5.08 | -$25.55 | - | - | - | -$13.50 | $5.08 | -$14.39 | $4.45 | -$5.70 | -$13.15 | $3.82 | $2.57 | -$3.17 | -$17.20 | -$4.25 | -$24.17 | -$0.27 | -$10.66 | -$26.28 |
| `blend_safe_no` | - | -$9.73 | $0.74 | - | -$8.41 | - | $4.21 | - | -$7.44 | - | - | - | - | - | - | $0.27 | - | $7.78 | $2.52 | - | - | - | - | $1.41 | - | - | - |
| `blend_maker` | -$15.40 | -$15.24 | $8.55 | $1.29 | -$12.10 | -$4.29 | -$8.80 | $12.58 | $1.45 | - | - | - | $5.34 | $5.55 | -$16.90 | -$4.06 | -$2.00 | -$12.77 | $8.16 | $2.40 | $4.52 | -$3.85 | $2.19 | -$9.51 | -$10.52 | -$11.96 | -$5.18 |
| `calib_edge` | -$10.24 | -$9.70 | -$7.55 | $2.28 | -$2.97 | -$11.99 | -$3.36 | $14.55 | $3.20 | - | - | - | $5.29 | -$7.21 | -$19.03 | $1.35 | -$0.03 | -$6.43 | $5.20 | $6.96 | $6.72 | -$4.38 | $0.49 | -$6.33 | -$2.55 | -$3.49 | -$11.46 |
| `fade_nws_edge` | $8.03 | $3.43 | $4.31 | -$12.88 | $10.21 | $11.00 | $2.95 | -$19.99 | $2.52 | - | - | - | -$6.18 | $5.16 | $12.43 | -$5.76 | -$12.25 | $7.54 | -$15.94 | -$18.21 | -$7.55 | $3.34 | -$5.06 | $2.69 | $1.88 | $2.73 | $6.69 |
| `fade_blend_edge` | $6.43 | $8.14 | $4.31 | -$6.20 | $0.67 | $13.97 | $2.95 | -$13.12 | $16.44 | - | - | - | -$6.18 | $5.16 | $16.30 | -$5.76 | -$1.86 | $8.10 | -$11.76 | -$10.36 | -$7.55 | $3.43 | $3.54 | $2.51 | $1.88 | $2.73 | $6.50 |
| `live_dead_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | $9.57 | - | - | - | - | - | - | - | - | - |
| `live_likely_yes` | - | -$0.11 | - | - | - | - | - | - | - | - | - | - | -$8.69 | - | - | - | $0.82 | $10.50 | - | - | - | - | - | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.06 | $0.01 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 325 | $2,022.10 | $48.40 | $105.80 (223 bets) | 64% | 66% | - | 7.6% |
| `market_safe_no` | 259 | $2,444.60 | $10.97 | $60.60 (176 bets) | 95% | 92% | - | 2.9% |
| `market_safe_no_97` | 193 | $1,898.20 | $3.18 | $27.95 | 99% | 99% | - | 1.6% |
| `nws_edge` | 333 | $967.00 | $38.88 | $58.35 (224 bets) | 30% | 20% | 65% | 10.1% |
| `blend_edge` | 334 | $982.20 | $39.20 | $61.10 (225 bets) | 31% | 19% | 62% | 10.2% |
| `blend_obs_edge` | 329 | $985.20 | $39.43 | $65.05 (220 bets) | 31% | 19% | 61% | 10.6% |
| `blend_safe_no` | 21 | $182.50 | $1.40 | $5.00 (8 bets) | 88% | 80% | 98% | 3.5% |
| `blend_maker` | 127 | $445.40 | $5.12 | -$40.85 | 35% | 26% | 70% | -8.0% |
| `calib_edge` | 208 | $548.20 | $23.06 | $37.75 | 27% | 21% | 40% | 11.1% |
| `fade_nws_edge` | 182 | $1,260.90 | $23.29 | $50.90 | 71% | 72% | 37% | 5.9% |
| `fade_blend_edge` | 195 | $1,371.20 | $24.21 | $53.25 | 72% | 76% | 40% | 5.6% |
| `live_dead_no` | 1 | $0.40 | $0.03 | $0.10 | 4% | 100% | 100% | 32.5% |
| `live_likely_yes` | 8 | $43.40 | $0.50 | $2.05 (5 bets) | 55% | 50% | - | 5.9% |
| `ladder_arb` | 18 | $28.80 | $1.11 | $2.95 | 17% | 17% | - | 14.1% |

Maker orders: 271 placed, 127 filled, 119 expired unfilled, 25 still resting (fill rate 52% of decided orders).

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
| `blend_edge` | D-1_evening | 570 | 0.1366 | 0.0896 | market |
| `blend_edge` | D0_morning | 774 | 0.1220 | 0.0649 | market |
| `blend_maker` | D-1_evening | 486 | 0.1239 | 0.0912 | market |
| `blend_maker` | D0_morning | 486 | 0.1115 | 0.0692 | market |
| `blend_obs_edge` | D-1_evening | 570 | 0.1366 | 0.0896 | market |
| `blend_obs_edge` | D0_morning | 774 | 0.1138 | 0.0649 | market |
| `blend_safe_no` | D-1_evening | 570 | 0.1366 | 0.0896 | market |
| `blend_safe_no` | D0_morning | 774 | 0.1138 | 0.0649 | market |
| `calib_edge` | D-1_evening | 204 | 0.1021 | 0.0907 | market |
| `calib_edge` | D0_morning | 486 | 0.0790 | 0.0678 | market |
| `fade_blend_edge` | D-1_evening | 204 | 0.1236 | 0.0907 | market |
| `fade_blend_edge` | D0_morning | 486 | 0.1195 | 0.0678 | market |
| `fade_nws_edge` | D-1_evening | 204 | 0.1339 | 0.0907 | market |
| `fade_nws_edge` | D0_morning | 486 | 0.1319 | 0.0678 | market |
| `nws_edge` | D-1_evening | 570 | 0.1395 | 0.0896 | market |
| `nws_edge` | D0_morning | 774 | 0.1278 | 0.0649 | market |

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
| kalshi | 4 | 2026-12-14 | 37431 |
| forecasts | 4 | 2026-12-14 | 4125 |
| obs | 4 | 2026-12-14 | 430 |

Kalshi temperature series seen: 126. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8323. Settled Kalshi markets stored: 2214.
