# Kalshi weather paper-trading report
_Updated 2026-12-16 13:21 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `market_safe_no_97`**, $10.33 on $2,019.67 put in across 205 settled bets (+0.5% ± 1%), not yet distinguishable from breaking even. Stricter safe NO: buy NO only on buckets priced 97-99c (no model).

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 333 | 214 | 64% | $2,138.69 | $2,140.00 | $1.31 | +0.1% ± 5% | 174 ($1,090.47) |
| `market_safe_no` | 261 | 242 | 93% | $2,475.12 | $2,420.00 | -$55.12 | -2.2% ± 2% | 138 ($1,310.46) |
| `market_safe_no_97` | 205 | 203 | 99% | $2,019.67 | $2,030.00 | $10.33 | +0.5% ± 1% | 181 ($1,781.92) |
| `nws_edge` | 341 | 80 | 23% | $1,031.49 | $800.00 | -$231.49 | -22.4% ± 7% | 177 ($573.84) |
| `blend_edge` | 342 | 77 | 23% | $1,047.74 | $770.00 | -$277.74 | -26.5% ± 6% | 172 ($559.38) |
| `blend_obs_edge` | 337 | 79 | 23% | $1,050.97 | $790.00 | -$260.97 | -24.8% ± 7% | 168 ($536.75) |
| `blend_safe_no` | 17 | 14 | 82% | $147.45 | $140.00 | -$7.45 | -5.1% ± 24% | 10 ($93.69) |
| `blend_maker` | 147 | 41 | 28% | $495.93 | $410.00 | -$85.93 | -17.3% ± 17% | 106 ($314.53) |
| `calib_edge` | 217 | 47 | 22% | $588.45 | $470.00 | -$118.45 | -20.1% ± 11% | 159 ($431.35) |
| `fade_nws_edge` | 191 | 132 | 69% | $1,352.78 | $1,320.00 | -$32.78 | -2.4% ± 5% | 149 ($1,056.15) |
| `fade_blend_edge` | 203 | 146 | 72% | $1,454.16 | $1,460.00 | $5.84 | +0.4% ± 5% | 158 ($1,155.06) |
| `live_dead_no` | 2 | 2 | 100% | $9.78 | $20.00 | $10.22 | +104.5% ± 1109% | 4 ($35.12) |
| `live_likely_yes` | 10 | 5 | 50% | $47.06 | $50.00 | $2.94 | +6.2% ± 228% | 2 ($1.60) |
| `ladder_arb` | 24 | 4 | 17% | $39.78 | $40.00 | $0.22 | +0.6% ± 15% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 154 | 42 | 27% | $550.97 | $420.00 | -$130.97 | -23.8% ± 7% | 92 ($352.88) |
| `blend_edge / D0_morning` | 188 | 35 | 19% | $496.77 | $350.00 | -$146.77 | -29.5% ± 10% | 80 ($206.50) |
| `blend_maker / D-1_evening` | 53 | 22 | 42% | $233.77 | $220.00 | -$13.77 | -5.9% ± 16% | 43 ($164.73) |
| `blend_maker / D0_morning` | 94 | 19 | 20% | $262.16 | $190.00 | -$72.16 | -27.5% ± 26% | 63 ($149.80) |
| `blend_obs_edge / D-1_evening` | 154 | 42 | 27% | $550.97 | $420.00 | -$130.97 | -23.8% ± 7% | 92 ($352.88) |
| `blend_obs_edge / D0_morning` | 183 | 37 | 20% | $500.00 | $370.00 | -$130.00 | -26.0% ± 10% | 76 ($183.87) |
| `blend_safe_no / D-1_evening` | 9 | 7 | 78% | $81.57 | $70.00 | -$11.57 | -14.2% ± 16% | 6 ($58.00) |
| `blend_safe_no / D0_morning` | 8 | 7 | 88% | $65.88 | $70.00 | $4.12 | +6.3% ± 47% | 4 ($35.69) |
| `calib_edge / D-1_evening` | 88 | 22 | 25% | $284.12 | $220.00 | -$64.12 | -22.6% ± 10% | 85 ($267.39) |
| `calib_edge / D0_morning` | 129 | 25 | 19% | $304.33 | $250.00 | -$54.33 | -17.9% ± 17% | 74 ($163.96) |
| `fade_blend_edge / D-1_evening` | 88 | 60 | 68% | $575.84 | $600.00 | $24.16 | +4.2% ± 9% | 88 ($597.65) |
| `fade_blend_edge / D0_morning` | 115 | 86 | 75% | $878.32 | $860.00 | -$18.32 | -2.1% ± 6% | 70 ($557.41) |
| `fade_nws_edge / D-1_evening` | 80 | 53 | 66% | $504.68 | $530.00 | $25.32 | +5.0% ± 9% | 84 ($554.35) |
| `fade_nws_edge / D0_morning` | 111 | 79 | 71% | $848.10 | $790.00 | -$58.10 | -6.9% ± 6% | 65 ($501.80) |
| `ladder_arb / ladder` | 24 | 4 | 17% | $39.78 | $40.00 | $0.22 | +0.6% ± 15% | 0 ($0.00) |
| `live_dead_no / D0_live` | 2 | 2 | 100% | $9.78 | $20.00 | $10.22 | +104.5% ± 1109% | 4 ($35.12) |
| `live_likely_yes / D0_live` | 10 | 5 | 50% | $47.06 | $50.00 | $2.94 | +6.2% ± 228% | 2 ($1.60) |
| `market_favorite / D-1_evening` | 157 | 92 | 59% | $875.65 | $920.00 | $44.35 | +5.1% ± 8% | 97 ($550.52) |
| `market_favorite / D0_morning` | 176 | 122 | 69% | $1,263.04 | $1,220.00 | -$43.04 | -3.4% ± 5% | 77 ($539.95) |
| `market_safe_no / D-1_evening` | 133 | 128 | 96% | $1,260.59 | $1,280.00 | $19.41 | +1.5% ± 2% | 83 ($788.17) |
| `market_safe_no / D0_morning` | 128 | 114 | 89% | $1,214.53 | $1,140.00 | -$74.53 | -6.1% ± 3% | 55 ($522.29) |
| `market_safe_no_97 / D-1_evening` | 91 | 91 | 100% | $896.50 | $910.00 | $13.50 | +1.5% ± 0% | 108 ($1,063.35) |
| `market_safe_no_97 / D0_morning` | 114 | 112 | 98% | $1,123.17 | $1,120.00 | -$3.17 | -0.3% ± 1% | 73 ($718.57) |
| `nws_edge / D-1_evening` | 154 | 43 | 28% | $553.40 | $430.00 | -$123.40 | -22.3% ± 8% | 96 ($355.92) |
| `nws_edge / D0_morning` | 187 | 37 | 20% | $478.09 | $370.00 | -$108.09 | -22.6% ± 10% | 81 ($217.92) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTTTN | KXLOWTATL | KXLOWTEWR | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $26.33 | $30.73 | -$15.58 | -$2.66 | $7.86 | $1.38 | -$22.21 | -$12.53 | $22.37 | - | - | - | - | -$1.31 | $0.77 | $20.23 | -$6.21 | $27.76 | $1.51 | -$24.54 | -$27.98 | -$33.40 | -$10.08 | -$24.44 | $3.40 | $10.01 | $9.72 | $20.18 |
| `market_safe_no` | $3.61 | -$14.27 | $4.24 | -$4.34 | $5.80 | -$5.02 | -$4.64 | $6.56 | -$2.95 | - | - | - | - | -$6.86 | -$1.51 | $5.81 | $4.17 | $6.39 | -$4.25 | -$2.88 | -$16.58 | -$26.12 | -$4.65 | -$2.13 | -$12.68 | $6.73 | $5.28 | $5.17 |
| `market_safe_no_97` | $0.81 | $0.99 | $0.99 | $0.63 | $1.08 | $1.71 | -$7.84 | $1.53 | $1.35 | - | - | - | - | -$8.56 | $1.53 | $1.35 | $0.99 | $0.90 | $1.17 | $1.53 | $0.27 | $0.90 | $1.89 | $1.62 | $1.35 | $1.62 | $1.17 | $1.35 |
| `nws_edge` | -$22.83 | -$5.90 | $3.54 | $3.82 | -$22.51 | -$13.23 | $12.39 | $13.22 | $4.53 | - | - | - | - | -$25.07 | -$16.64 | -$18.38 | -$10.90 | -$8.26 | -$14.39 | -$5.02 | $4.56 | -$12.47 | -$15.86 | $8.71 | -$27.60 | -$17.14 | -$8.73 | -$37.33 |
| `blend_edge` | -$19.57 | -$9.26 | $3.11 | -$13.26 | -$4.34 | -$8.03 | $17.83 | $4.87 | -$25.74 | - | - | - | - | -$11.48 | -$7.63 | -$31.05 | -$5.86 | -$12.12 | -$17.25 | -$4.46 | -$3.11 | $2.85 | -$8.44 | -$12.59 | -$35.27 | -$22.07 | -$19.26 | -$35.61 |
| `blend_obs_edge` | -$24.31 | -$9.15 | $3.21 | -$13.26 | -$4.98 | -$8.03 | $17.83 | $4.23 | -$25.74 | - | - | - | - | -$11.48 | -$7.63 | -$28.32 | -$5.86 | -$10.68 | -$12.16 | -$4.35 | -$3.11 | $2.85 | -$4.31 | -$6.25 | -$35.27 | -$16.81 | -$19.15 | -$38.24 |
| `blend_safe_no` | - | -$9.73 | $0.74 | - | -$8.41 | - | $4.21 | - | -$7.44 | - | - | - | - | - | $0.74 | - | $0.27 | - | $7.78 | $2.52 | - | - | - | - | $1.87 | - | - | - |
| `blend_maker` | -$12.06 | -$19.69 | $24.39 | -$13.46 | -$19.50 | -$4.71 | $18.36 | $16.93 | -$1.70 | - | - | - | - | -$3.39 | -$3.05 | -$24.41 | -$8.51 | -$7.15 | -$9.92 | $1.17 | $2.29 | $9.44 | $7.74 | -$0.95 | -$10.83 | -$10.96 | -$14.52 | -$1.44 |
| `calib_edge` | -$9.56 | -$5.21 | $2.35 | -$0.62 | -$10.61 | -$9.81 | $16.12 | $16.75 | $3.01 | - | - | - | - | $6.90 | -$20.59 | -$30.24 | -$8.96 | $2.97 | -$5.01 | -$2.97 | -$2.35 | $13.90 | $0.41 | -$5.83 | -$17.43 | -$16.27 | -$11.98 | -$23.42 |
| `fade_nws_edge` | $4.53 | $3.01 | -$12.23 | -$11.13 | $23.56 | $11.40 | -$29.91 | -$24.93 | -$4.79 | - | - | - | - | -$9.01 | $19.13 | $21.63 | $6.82 | -$14.94 | $0.78 | -$9.37 | -$15.05 | -$3.94 | -$5.76 | -$7.48 | $6.18 | $6.53 | $2.45 | $9.74 |
| `fade_blend_edge` | $4.15 | $3.13 | -$12.23 | -$0.06 | $6.56 | $9.51 | -$39.53 | -$18.06 | $14.58 | - | - | - | - | -$15.46 | $9.00 | $25.50 | $3.14 | -$1.68 | $5.36 | -$4.82 | -$7.20 | -$18.43 | -$10.45 | $8.85 | $9.34 | $12.90 | $7.07 | $14.67 |
| `live_dead_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | $10.22 | - | - | - | - | - | - | - | - | - |
| `live_likely_yes` | - | -$3.16 | - | - | - | - | -$0.11 | - | - | - | - | - | - | -$6.42 | - | - | - | $0.82 | $10.50 | - | - | - | $1.31 | - | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.13 | $0.06 | $0.01 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 507 | $3,153.50 | $75.66 | $183.40 (405 bets) | 64% | 64% | - | 8.2% |
| `market_safe_no` | 399 | $3,768.80 | $16.78 | $96.15 (316 bets) | 95% | 93% | - | 3.0% |
| `market_safe_no_97` | 386 | $3,795.10 | $6.49 | $53.35 | 98% | 99% | - | 1.6% |
| `nws_edge` | 518 | $1,544.00 | $61.33 | $109.30 (409 bets) | 31% | 23% | 68% | 11.1% |
| `blend_edge` | 514 | $1,545.50 | $61.62 | $109.70 (405 bets) | 31% | 23% | 62% | 11.1% |
| `blend_obs_edge` | 505 | $1,526.70 | $61.02 | $107.90 (396 bets) | 31% | 23% | 60% | 11.1% |
| `blend_safe_no` | 27 | $239.50 | $1.64 | $5.90 (14 bets) | 89% | 82% | 98% | 3.1% |
| `blend_maker` | 235 | $755.50 | $8.97 | -$76.85 | 33% | 28% | 67% | -9.0% |
| `calib_edge` | 376 | $978.40 | $41.40 | $68.85 | 27% | 22% | 40% | 11.3% |
| `fade_nws_edge` | 340 | $2,365.80 | $43.13 | $100.05 | 71% | 69% | 31% | 6.1% |
| `fade_blend_edge` | 361 | $2,565.10 | $44.12 | $100.50 | 72% | 72% | 38% | 5.6% |
| `live_dead_no` | 6 | $44.50 | $0.40 | $1.55 | 75% | 100% | 100% | 4.4% |
| `live_likely_yes` | 12 | $47.90 | $0.76 | $2.75 (9 bets) | 41% | 50% | - | 7.3% |
| `ladder_arb` | 24 | $38.30 | $1.48 | $3.60 | 17% | 17% | - | 13.3% |

Maker orders: 453 placed, 235 filled, 200 expired unfilled, 18 still resting (fill rate 54% of decided orders).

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
| `blend_edge` | D-1_evening | 942 | 0.1303 | 0.0890 | market |
| `blend_edge` | D0_morning | 1146 | 0.1195 | 0.0662 | market |
| `blend_maker` | D-1_evening | 858 | 0.1224 | 0.0898 | market |
| `blend_maker` | D0_morning | 858 | 0.1092 | 0.0691 | market |
| `blend_obs_edge` | D-1_evening | 942 | 0.1303 | 0.0890 | market |
| `blend_obs_edge` | D0_morning | 1146 | 0.1113 | 0.0662 | market |
| `blend_safe_no` | D-1_evening | 942 | 0.1303 | 0.0890 | market |
| `blend_safe_no` | D0_morning | 1146 | 0.1113 | 0.0662 | market |
| `calib_edge` | D-1_evening | 576 | 0.1000 | 0.0890 | market |
| `calib_edge` | D0_morning | 858 | 0.0790 | 0.0683 | market |
| `fade_blend_edge` | D-1_evening | 576 | 0.1216 | 0.0890 | market |
| `fade_blend_edge` | D0_morning | 858 | 0.1172 | 0.0683 | market |
| `fade_nws_edge` | D-1_evening | 576 | 0.1308 | 0.0890 | market |
| `fade_nws_edge` | D0_morning | 858 | 0.1273 | 0.0683 | market |
| `nws_edge` | D-1_evening | 942 | 0.1354 | 0.0890 | market |
| `nws_edge` | D0_morning | 1146 | 0.1257 | 0.0662 | market |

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
| 2026-12-14 | MIA | high | `nws_edge` | D-1_evening | 85° to 86° | NO | 0.25 | $2.64 | $0.00 | lost |
| 2026-12-14 | NYC | high | `nws_edge` | D-1_evening | 61° to 62° | NO | 0.66 | $6.76 | $10.00 | won |
| 2026-12-14 | PHL | high | `nws_edge` | D-1_evening | 64° to 65° | NO | 0.43 | $4.48 | $0.00 | lost |
| 2026-12-14 | ATL | high | `nws_edge` | D-1_evening | 64° to 65° | NO | 0.66 | $6.76 | $10.00 | won |
| 2026-12-14 | BOS | high | `nws_edge` | D-1_evening | 61° to 62° | NO | 0.41 | $4.27 | $10.00 | won |
| 2026-12-14 | DCA | high | `nws_edge` | D-1_evening | 63° to 64° | NO | 0.55 | $5.68 | $10.00 | won |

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
| kalshi | 6 | 2026-12-16 | 33283 |
| forecasts | 6 | 2026-12-16 | 4074 |
| obs | 6 | 2026-12-16 | 412 |

Kalshi temperature series seen: 128. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8368. Settled Kalshi markets stored: 2586.
