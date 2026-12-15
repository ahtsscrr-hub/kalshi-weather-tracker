# Kalshi weather paper-trading report
_Updated 2026-12-15 13:16 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `market_safe_no_97`**, $6.56 on $1,103.44 put in across 112 settled bets (+0.6% ± 1%), not yet distinguishable from breaking even. Stricter safe NO: buy NO only on buckets priced 97-99c (no model).

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 238 | 152 | 64% | $1,540.78 | $1,520.00 | -$20.78 | -1.3% ± 5% | 178 ($1,095.92) |
| `market_safe_no` | 187 | 169 | 90% | $1,771.98 | $1,690.00 | -$81.98 | -4.6% ± 2% | 146 ($1,386.82) |
| `market_safe_no_97` | 112 | 111 | 99% | $1,103.44 | $1,110.00 | $6.56 | +0.6% ± 1% | 174 ($1,712.82) |
| `nws_edge` | 246 | 52 | 21% | $700.32 | $520.00 | -$180.32 | -25.7% ± 9% | 179 ($609.44) |
| `blend_edge` | 248 | 52 | 21% | $738.17 | $520.00 | -$218.17 | -29.6% ± 8% | 173 ($595.99) |
| `blend_obs_edge` | 244 | 53 | 22% | $735.30 | $530.00 | -$205.30 | -27.9% ± 8% | 170 ($588.86) |
| `blend_safe_no` | 16 | 13 | 81% | $137.91 | $130.00 | -$7.91 | -5.7% ± 25% | 10 ($94.35) |
| `blend_maker` | 97 | 26 | 27% | $337.51 | $260.00 | -$77.51 | -23.0% ± 25% | 105 ($316.26) |
| `calib_edge` | 130 | 28 | 22% | $346.32 | $280.00 | -$66.32 | -19.1% ± 17% | 160 ($472.37) |
| `fade_nws_edge` | 108 | 77 | 71% | $782.29 | $770.00 | -$12.29 | -1.6% ± 7% | 156 ($1,087.00) |
| `fade_blend_edge` | 117 | 85 | 73% | $835.76 | $850.00 | $14.24 | +1.7% ± 7% | 162 ($1,152.82) |
| `live_dead_no` | 1 | 1 | 100% | $0.43 | $10.00 | $9.57 | +2225.6% | 1 ($9.35) |
| `live_likely_yes` | 8 | 5 | 62% | $43.90 | $50.00 | $6.10 | +13.9% ± 283% | 2 ($3.16) |
| `ladder_arb` | 18 | 3 | 17% | $29.91 | $30.00 | $0.09 | +0.3% ± 19% | 6 ($9.87) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 107 | 28 | 26% | $369.54 | $280.00 | -$89.54 | -24.2% ± 9% | 93 ($375.75) |
| `blend_edge / D0_morning` | 141 | 24 | 17% | $368.63 | $240.00 | -$128.63 | -34.9% ± 13% | 80 ($220.24) |
| `blend_maker / D-1_evening` | 35 | 14 | 40% | $155.14 | $140.00 | -$15.14 | -9.8% ± 20% | 40 ($162.64) |
| `blend_maker / D0_morning` | 62 | 12 | 19% | $182.37 | $120.00 | -$62.37 | -34.2% ± 38% | 65 ($153.62) |
| `blend_obs_edge / D-1_evening` | 107 | 28 | 26% | $369.54 | $280.00 | -$89.54 | -24.2% ± 9% | 93 ($375.75) |
| `blend_obs_edge / D0_morning` | 137 | 25 | 18% | $365.76 | $250.00 | -$115.76 | -31.6% ± 13% | 77 ($213.11) |
| `blend_safe_no / D-1_evening` | 8 | 6 | 75% | $72.03 | $60.00 | -$12.03 | -16.7% ± 18% | 7 ($67.54) |
| `blend_safe_no / D0_morning` | 8 | 7 | 88% | $65.88 | $70.00 | $4.12 | +6.3% ± 47% | 3 ($26.81) |
| `calib_edge / D-1_evening` | 43 | 11 | 26% | $138.45 | $110.00 | -$28.45 | -20.5% ± 15% | 87 ($299.86) |
| `calib_edge / D0_morning` | 87 | 17 | 20% | $207.87 | $170.00 | -$37.87 | -18.2% ± 24% | 73 ($172.51) |
| `fade_blend_edge / D-1_evening` | 43 | 29 | 67% | $273.44 | $290.00 | $16.56 | +6.1% ± 13% | 90 ($594.69) |
| `fade_blend_edge / D0_morning` | 74 | 56 | 76% | $562.32 | $560.00 | -$2.32 | -0.4% ± 8% | 72 ($558.13) |
| `fade_nws_edge / D-1_evening` | 39 | 28 | 72% | $255.08 | $280.00 | $24.92 | +9.8% ± 14% | 84 ($528.07) |
| `fade_nws_edge / D0_morning` | 69 | 49 | 71% | $527.21 | $490.00 | -$37.21 | -7.1% ± 8% | 72 ($558.93) |
| `ladder_arb / ladder` | 18 | 3 | 17% | $29.91 | $30.00 | $0.09 | +0.3% ± 19% | 6 ($9.87) |
| `live_dead_no / D0_live` | 1 | 1 | 100% | $0.43 | $10.00 | $9.57 | +2225.6% | 1 ($9.35) |
| `live_likely_yes / D0_live` | 8 | 5 | 62% | $43.90 | $50.00 | $6.10 | +13.9% ± 283% | 2 ($3.16) |
| `market_favorite / D-1_evening` | 109 | 63 | 58% | $612.91 | $630.00 | $17.09 | +2.8% ± 9% | 97 ($530.86) |
| `market_favorite / D0_morning` | 129 | 89 | 69% | $927.87 | $890.00 | -$37.87 | -4.1% ± 6% | 81 ($565.06) |
| `market_safe_no / D-1_evening` | 90 | 85 | 94% | $852.66 | $850.00 | -$2.66 | -0.3% ± 3% | 89 ($844.92) |
| `market_safe_no / D0_morning` | 97 | 84 | 87% | $919.32 | $840.00 | -$79.32 | -8.6% ± 4% | 57 ($541.90) |
| `market_safe_no_97 / D-1_evening` | 43 | 43 | 100% | $423.61 | $430.00 | $6.39 | +1.5% ± 0% | 100 ($984.25) |
| `market_safe_no_97 / D0_morning` | 69 | 68 | 99% | $679.83 | $680.00 | $0.17 | +0.0% ± 1% | 74 ($728.57) |
| `nws_edge / D-1_evening` | 106 | 27 | 25% | $359.37 | $270.00 | -$89.37 | -24.9% ± 11% | 97 ($381.85) |
| `nws_edge / D0_morning` | 140 | 25 | 18% | $340.95 | $250.00 | -$90.95 | -26.7% ± 13% | 82 ($227.59) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXLOWTATL | KXLOWTEWR | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $19.06 | $20.43 | $0.96 | -$8.80 | -$7.76 | $5.73 | $1.22 | -$17.09 | $30.01 | - | - | - | -$11.72 | -$4.84 | $11.03 | -$16.01 | $19.27 | $13.16 | -$20.36 | -$31.14 | -$24.87 | -$13.13 | -$27.64 | -$8.15 | $15.77 | $16.96 | $17.13 |
| `market_safe_no` | $3.05 | -$17.23 | $3.87 | -$6.74 | $3.87 | -$6.48 | -$5.75 | $5.73 | $5.48 | - | - | - | -$7.79 | -$2.62 | $2.94 | $3.05 | $3.80 | -$5.18 | -$5.75 | -$17.04 | -$26.77 | -$5.48 | -$4.71 | -$15.46 | $5.09 | $4.08 | $4.06 |
| `market_safe_no_97` | $0.27 | $0.27 | $0.45 | $0.27 | $0.72 | $0.72 | $1.80 | $0.81 | $0.81 | - | - | - | -$9.01 | $0.63 | $1.08 | $0.45 | $0.54 | $0.63 | $0.99 | - | $0.18 | $1.08 | $0.90 | $0.63 | $0.72 | $0.63 | $0.99 |
| `nws_edge` | -$24.99 | -$4.44 | -$10.80 | $9.05 | -$6.13 | -$10.21 | -$4.26 | $14.07 | -$1.36 | - | - | - | -$17.60 | -$7.74 | -$4.45 | $4.45 | -$6.17 | -$19.38 | $2.73 | $10.24 | -$22.12 | -$9.14 | $10.71 | -$20.97 | -$18.66 | -$13.58 | -$29.57 |
| `blend_edge` | -$20.25 | -$13.11 | -$11.23 | -$3.89 | $3.41 | -$10.21 | -$1.31 | $5.72 | -$25.55 | - | - | - | -$4.01 | -$1.97 | -$17.12 | $4.45 | -$7.14 | -$18.24 | $3.82 | $2.57 | -$5.64 | -$1.72 | -$6.16 | -$24.17 | -$18.66 | -$24.11 | -$23.65 |
| `blend_obs_edge` | -$24.99 | -$13.00 | -$11.13 | -$3.89 | $3.41 | -$10.21 | -$1.31 | $5.08 | -$25.55 | - | - | - | -$4.01 | -$1.97 | -$14.39 | $4.45 | -$5.70 | -$13.15 | $3.82 | $2.57 | -$5.64 | $2.41 | -$4.25 | -$24.17 | -$13.40 | -$24.00 | -$26.28 |
| `blend_safe_no` | - | -$9.73 | $0.74 | - | -$8.41 | - | $4.21 | - | -$7.44 | - | - | - | - | $0.74 | - | $0.27 | - | $7.78 | $2.52 | - | - | - | - | $1.41 | - | - | - |
| `blend_maker` | -$15.40 | -$15.24 | $8.55 | $1.29 | -$12.10 | -$4.29 | $3.40 | $12.58 | $1.45 | - | - | - | $2.90 | -$4.75 | -$16.90 | -$4.06 | -$2.00 | -$12.77 | $8.16 | $2.40 | $3.80 | $7.85 | $2.19 | -$9.51 | -$10.52 | -$19.36 | -$5.18 |
| `calib_edge` | -$10.24 | -$9.70 | -$7.55 | $2.28 | -$2.97 | -$11.99 | $5.75 | $14.55 | $3.20 | - | - | - | $14.37 | -$12.44 | -$19.03 | $1.35 | -$0.03 | -$6.43 | $5.20 | $6.96 | $4.25 | $5.96 | $0.49 | -$6.33 | -$15.68 | -$16.83 | -$11.46 |
| `fade_nws_edge` | $8.03 | $3.43 | $4.31 | -$12.88 | $10.21 | $11.00 | -$9.73 | -$19.99 | $2.52 | - | - | - | -$15.08 | $11.98 | $12.43 | -$5.76 | -$12.25 | $7.54 | -$15.94 | -$18.21 | $8.61 | -$8.81 | -$5.06 | $2.69 | $12.29 | $9.69 | $6.69 |
| `fade_blend_edge` | $6.43 | $8.14 | $4.31 | -$6.20 | $0.67 | $13.97 | -$16.10 | -$13.12 | $16.44 | - | - | - | -$21.53 | $7.45 | $16.30 | -$5.76 | -$1.86 | $8.10 | -$11.76 | -$10.36 | -$6.53 | -$13.50 | $3.54 | $2.51 | $12.29 | $14.31 | $6.50 |
| `live_dead_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | $9.57 | - | - | - | - | - | - | - | - | - |
| `live_likely_yes` | - | -$0.11 | - | - | - | - | - | - | - | - | - | - | -$6.42 | - | - | - | $0.82 | $10.50 | - | - | - | $1.31 | - | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.06 | $0.01 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 416 | $2,574.50 | $62.20 | $141.95 (314 bets) | 63% | 64% | - | 7.9% |
| `market_safe_no` | 333 | $3,144.80 | $14.00 | $81.50 (250 bets) | 95% | 90% | - | 3.0% |
| `market_safe_no_97` | 286 | $2,811.40 | $4.86 | $41.25 | 98% | 99% | - | 1.6% |
| `nws_edge` | 425 | $1,259.40 | $50.36 | $81.95 (316 bets) | 31% | 21% | 67% | 10.5% |
| `blend_edge` | 421 | $1,283.30 | $50.86 | $82.90 (312 bets) | 32% | 21% | 63% | 10.4% |
| `blend_obs_edge` | 414 | $1,273.50 | $50.66 | $84.75 (305 bets) | 32% | 22% | 62% | 10.6% |
| `blend_safe_no` | 26 | $230.70 | $1.56 | $5.85 (13 bets) | 89% | 81% | 98% | 3.2% |
| `blend_maker` | 178 | $600.60 | $6.98 | -$55.60 | 34% | 27% | 68% | -8.1% |
| `calib_edge` | 290 | $785.90 | $32.79 | $52.25 | 28% | 22% | 41% | 10.8% |
| `fade_nws_edge` | 264 | $1,835.70 | $33.59 | $73.85 | 71% | 71% | 33% | 5.9% |
| `fade_blend_edge` | 279 | $1,953.70 | $34.88 | $74.85 | 71% | 73% | 38% | 5.6% |
| `live_dead_no` | 2 | $9.70 | $0.08 | $0.15 | 49% | 100% | 100% | 2.4% |
| `live_likely_yes` | 10 | $46.40 | $0.66 | $2.45 (7 bets) | 47% | 62% | - | 6.7% |
| `ladder_arb` | 24 | $38.30 | $1.48 | $3.60 | 17% | 17% | - | 13.3% |

Maker orders: 362 placed, 178 filled, 160 expired unfilled, 24 still resting (fill rate 53% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +0.9 | +1.1 | +2.4 | +1.8 |
| CHI | +0.9 | +0.6 | +0.4 | +0.1 |
| MIA | +1.6 | +0.8 | +1.2 | +1.2 |
| AUS | +1.2 | +0.8 | -2.6 | -1.9 |
| DEN | +1.1 | +1.3 | -0.7 | -0.5 |
| LAX | +0.7 | +0.6 | +2.7 | +1.9 |
| PHL | +1.6 | +0.6 | +1.0 | -0.1 |
| HOU | +1.0 | +0.6 | -0.2 | -0.5 |
| DAL | +1.8 | +1.2 | +0.2 | +0.2 |
| PHX | +1.2 | +0.3 | +3.8 | +2.6 |
| SAN | +0.3 | +0.2 | +0.4 | +0.1 |
| SEA | +1.1 | +0.5 | -0.0 | +0.1 |
| SFO | +0.9 | +0.4 | +0.6 | +0.0 |
| ATL | +1.2 | +0.9 | +0.7 | +0.6 |
| BOS | +1.3 | +0.9 | +1.2 | +0.8 |
| DCA | +1.2 | +0.8 | +1.1 | +0.5 |
| LAS | +0.4 | +0.2 | +2.4 | +1.1 |
| MSP | +1.4 | +0.3 | +0.1 | -0.0 |
| MSY | +1.0 | +0.9 | -0.8 | -0.2 |
| OKC | +0.8 | +0.6 | -1.1 | +0.1 |
| SAT | +0.8 | -0.0 | -0.9 | -1.2 |
| EWR | +1.7 | +1.2 | +0.8 | +0.7 |
| SDF | +1.2 | +0.6 | -0.0 | -0.4 |
| TTN | +1.4 | +0.8 | -0.7 | -0.1 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 156 | 1.14 | -0.11 | 53% |
| nws_hourly | D-1_evening | 156 | 1.74 | -0.21 | 19% |
| om_nbm | D-1_evening | 156 | 1.77 | -0.15 | 31% |
| blend_edge (bias-corrected) | D-1_evening | 156 | 1.91 | +0.13 | 32% |
| nws_grid | D-1_evening | 156 | 2.09 | -0.55 | 18% |
| nws_text | D-1_evening | 156 | 2.09 | -0.55 | 18% |
| om_icon | D-1_evening | 156 | 2.23 | +0.32 | 24% |
| nws_edge (bias-corrected) | D-1_evening | 156 | 2.26 | -0.27 | 31% |
| om_best | D-1_evening | 156 | 2.30 | +1.11 | 28% |
| om_gfs | D-1_evening | 156 | 2.30 | +1.11 | 28% |
| om_hrrr | D-1_evening | 156 | 2.30 | +1.11 | 28% |
| om_ecmwf | D-1_evening | 156 | 2.51 | +0.63 | 24% |
| om_gem | D-1_evening | 156 | 3.54 | +2.02 | 25% |
| market (price-implied) | D0_morning | 190 | 0.86 | -0.04 | 68% |
| blend_edge (bias-corrected) | D0_morning | 190 | 1.65 | +0.01 | 40% |
| om_nbm | D0_morning | 190 | 1.72 | -0.34 | 39% |
| nws_grid | D0_morning | 190 | 1.80 | -0.40 | 21% |
| nws_text | D0_morning | 190 | 1.81 | -0.42 | 21% |
| nws_edge (bias-corrected) | D0_morning | 190 | 1.90 | -0.37 | 30% |
| om_best | D0_morning | 190 | 1.96 | +0.73 | 31% |
| om_gfs | D0_morning | 190 | 1.96 | +0.73 | 31% |
| om_hrrr | D0_morning | 190 | 1.96 | +0.73 | 31% |
| om_icon | D0_morning | 190 | 2.01 | +0.20 | 28% |
| om_ecmwf | D0_morning | 190 | 2.66 | +0.50 | 23% |
| om_gem | D0_morning | 190 | 3.27 | +2.15 | 23% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 654 | 0.1345 | 0.0907 | market |
| `blend_edge` | D0_morning | 858 | 0.1218 | 0.0673 | market |
| `blend_maker` | D-1_evening | 570 | 0.1233 | 0.0922 | market |
| `blend_maker` | D0_morning | 570 | 0.1132 | 0.0722 | market |
| `blend_obs_edge` | D-1_evening | 654 | 0.1345 | 0.0907 | market |
| `blend_obs_edge` | D0_morning | 858 | 0.1147 | 0.0673 | market |
| `blend_safe_no` | D-1_evening | 654 | 0.1345 | 0.0907 | market |
| `blend_safe_no` | D0_morning | 858 | 0.1147 | 0.0673 | market |
| `calib_edge` | D-1_evening | 288 | 0.1026 | 0.0929 | market |
| `calib_edge` | D0_morning | 570 | 0.0815 | 0.0710 | market |
| `fade_blend_edge` | D-1_evening | 288 | 0.1226 | 0.0929 | market |
| `fade_blend_edge` | D0_morning | 570 | 0.1196 | 0.0710 | market |
| `fade_nws_edge` | D-1_evening | 288 | 0.1345 | 0.0929 | market |
| `fade_nws_edge` | D0_morning | 570 | 0.1317 | 0.0710 | market |
| `nws_edge` | D-1_evening | 654 | 0.1391 | 0.0907 | market |
| `nws_edge` | D0_morning | 858 | 0.1281 | 0.0673 | market |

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
| kalshi | 5 | 2026-12-15 | 35985 |
| forecasts | 5 | 2026-12-15 | 4127 |
| obs | 5 | 2026-12-15 | 466 |

Kalshi temperature series seen: 126. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8344. Settled Kalshi markets stored: 2298.
