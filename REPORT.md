# Kalshi weather paper-trading report
_Updated 2026-12-15 14:26 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `market_safe_no_97`**, $14.75 on $1,645.25 put in across 167 settled bets (+0.9% ± 1%), not yet distinguishable from breaking even. Stricter safe NO: buy NO only on buckets priced 97-99c (no model).

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 297 | 194 | 65% | $1,906.61 | $1,940.00 | $33.39 | +1.8% ± 5% | 122 ($749.77) |
| `market_safe_no` | 236 | 218 | 92% | $2,236.47 | $2,180.00 | -$56.47 | -2.5% ± 2% | 98 ($932.06) |
| `market_safe_no_97` | 167 | 166 | 99% | $1,645.25 | $1,660.00 | $14.75 | +0.9% ± 1% | 123 ($1,210.47) |
| `nws_edge` | 305 | 69 | 23% | $924.09 | $690.00 | -$234.09 | -25.3% ± 7% | 124 ($399.79) |
| `blend_edge` | 306 | 65 | 21% | $924.98 | $650.00 | -$274.98 | -29.7% ± 7% | 119 ($418.04) |
| `blend_obs_edge` | 302 | 67 | 22% | $928.32 | $670.00 | -$258.32 | -27.8% ± 7% | 115 ($404.59) |
| `blend_safe_no` | 16 | 13 | 81% | $137.91 | $130.00 | -$7.91 | -5.7% ± 25% | 10 ($94.35) |
| `blend_maker` | 131 | 34 | 26% | $446.23 | $340.00 | -$106.23 | -23.8% ± 19% | 74 ($218.47) |
| `calib_edge` | 183 | 38 | 21% | $489.69 | $380.00 | -$109.69 | -22.4% ± 12% | 110 ($337.75) |
| `fade_nws_edge` | 163 | 115 | 71% | $1,155.60 | $1,150.00 | -$5.60 | -0.5% ± 6% | 104 ($733.37) |
| `fade_blend_edge` | 171 | 126 | 74% | $1,228.86 | $1,260.00 | $31.14 | +2.5% ± 5% | 111 ($784.13) |
| `live_dead_no` | 2 | 2 | 100% | $9.78 | $20.00 | $10.22 | +104.5% ± 1109% | 0 ($0.00) |
| `live_likely_yes` | 9 | 5 | 56% | $46.95 | $50.00 | $3.05 | +6.5% ± 253% | 1 ($0.11) |
| `ladder_arb` | 18 | 3 | 17% | $29.91 | $30.00 | $0.09 | +0.3% ± 19% | 6 ($9.87) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 136 | 36 | 26% | $482.13 | $360.00 | -$122.13 | -25.3% ± 8% | 64 ($263.16) |
| `blend_edge / D0_morning` | 170 | 29 | 17% | $442.85 | $290.00 | -$152.85 | -34.5% ± 11% | 55 ($154.88) |
| `blend_maker / D-1_evening` | 48 | 19 | 40% | $212.04 | $190.00 | -$22.04 | -10.4% ± 16% | 27 ($105.74) |
| `blend_maker / D0_morning` | 83 | 15 | 18% | $234.19 | $150.00 | -$84.19 | -35.9% ± 29% | 47 ($112.73) |
| `blend_obs_edge / D-1_evening` | 136 | 36 | 26% | $482.13 | $360.00 | -$122.13 | -25.3% ± 8% | 64 ($263.16) |
| `blend_obs_edge / D0_morning` | 166 | 31 | 19% | $446.19 | $310.00 | -$136.19 | -30.5% ± 11% | 51 ($141.43) |
| `blend_safe_no / D-1_evening` | 8 | 6 | 75% | $72.03 | $60.00 | -$12.03 | -16.7% ± 18% | 7 ($67.54) |
| `blend_safe_no / D0_morning` | 8 | 7 | 88% | $65.88 | $70.00 | $4.12 | +6.3% ± 47% | 3 ($26.81) |
| `calib_edge / D-1_evening` | 71 | 17 | 24% | $224.81 | $170.00 | -$54.81 | -24.4% ± 11% | 59 ($213.50) |
| `calib_edge / D0_morning` | 112 | 21 | 19% | $264.88 | $210.00 | -$54.88 | -20.7% ± 19% | 51 ($124.25) |
| `fade_blend_edge / D-1_evening` | 71 | 49 | 69% | $461.49 | $490.00 | $28.51 | +6.2% ± 10% | 62 ($406.64) |
| `fade_blend_edge / D0_morning` | 100 | 77 | 77% | $767.37 | $770.00 | $2.63 | +0.3% ± 6% | 49 ($377.49) |
| `fade_nws_edge / D-1_evening` | 67 | 45 | 67% | $422.29 | $450.00 | $27.71 | +6.6% ± 10% | 56 ($360.86) |
| `fade_nws_edge / D0_morning` | 96 | 70 | 73% | $733.31 | $700.00 | -$33.31 | -4.5% ± 6% | 48 ($372.51) |
| `ladder_arb / ladder` | 18 | 3 | 17% | $29.91 | $30.00 | $0.09 | +0.3% ± 19% | 6 ($9.87) |
| `live_dead_no / D0_live` | 2 | 2 | 100% | $9.78 | $20.00 | $10.22 | +104.5% ± 1109% | 0 ($0.00) |
| `live_likely_yes / D0_live` | 9 | 5 | 56% | $46.95 | $50.00 | $3.05 | +6.5% ± 253% | 1 ($0.11) |
| `market_favorite / D-1_evening` | 139 | 82 | 59% | $773.23 | $820.00 | $46.77 | +6.0% ± 8% | 67 ($370.54) |
| `market_favorite / D0_morning` | 158 | 112 | 71% | $1,133.38 | $1,120.00 | -$13.38 | -1.2% ± 6% | 55 ($379.23) |
| `market_safe_no / D-1_evening` | 116 | 111 | 96% | $1,098.34 | $1,110.00 | $11.66 | +1.1% ± 2% | 63 ($599.24) |
| `market_safe_no / D0_morning` | 120 | 107 | 89% | $1,138.13 | $1,070.00 | -$68.13 | -6.0% ± 3% | 35 ($332.82) |
| `market_safe_no_97 / D-1_evening` | 72 | 72 | 100% | $709.56 | $720.00 | $10.44 | +1.5% ± 0% | 71 ($698.30) |
| `market_safe_no_97 / D0_morning` | 95 | 94 | 99% | $935.69 | $940.00 | $4.31 | +0.5% ± 1% | 52 ($512.17) |
| `nws_edge / D-1_evening` | 136 | 38 | 28% | $494.51 | $380.00 | -$114.51 | -23.2% ± 9% | 67 ($246.71) |
| `nws_edge / D0_morning` | 169 | 31 | 18% | $429.58 | $310.00 | -$119.58 | -27.8% ± 11% | 57 ($153.08) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXLOWTATL | KXLOWTEWR | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $26.33 | $30.73 | -$15.58 | -$2.66 | $7.86 | $1.38 | $1.22 | -$12.53 | $32.93 | - | - | - | -$11.72 | -$4.84 | $20.23 | -$6.21 | $27.76 | $1.51 | -$13.79 | -$27.98 | -$24.87 | -$13.13 | -$24.44 | -$4.66 | $15.77 | $16.96 | $13.12 |
| `market_safe_no` | $3.61 | -$14.27 | $4.24 | -$4.34 | $5.80 | -$5.02 | -$5.75 | $6.56 | $6.04 | - | - | - | -$7.79 | -$2.62 | $5.81 | $4.17 | $6.39 | -$4.25 | -$4.08 | -$16.58 | -$26.77 | -$5.48 | -$2.13 | -$13.98 | $5.09 | $4.08 | $4.80 |
| `market_safe_no_97` | $0.81 | $0.99 | $0.99 | $0.63 | $1.08 | $1.71 | $1.80 | $1.53 | $0.99 | - | - | - | -$9.01 | $0.63 | $1.35 | $0.99 | $0.90 | $1.17 | $1.26 | $0.27 | $0.18 | $1.08 | $1.62 | $1.26 | $0.72 | $0.63 | $1.17 |
| `nws_edge` | -$22.83 | -$5.90 | $3.54 | $3.82 | -$22.51 | -$13.23 | -$4.26 | $13.22 | $0.71 | - | - | - | -$17.60 | -$7.74 | -$18.38 | -$10.90 | -$8.26 | -$14.39 | -$4.80 | $4.56 | -$22.12 | -$9.14 | $8.71 | -$27.38 | -$18.66 | -$13.58 | -$26.97 |
| `blend_edge` | -$19.57 | -$9.26 | $3.11 | -$13.26 | -$4.34 | -$8.03 | -$1.31 | $4.87 | -$29.56 | - | - | - | -$4.01 | -$1.97 | -$31.05 | -$5.86 | -$12.12 | -$17.25 | -$3.71 | -$3.11 | -$5.64 | -$1.72 | -$12.59 | -$30.58 | -$18.66 | -$24.11 | -$25.25 |
| `blend_obs_edge` | -$24.31 | -$9.15 | $3.21 | -$13.26 | -$4.98 | -$8.03 | -$1.31 | $4.23 | -$29.56 | - | - | - | -$4.01 | -$1.97 | -$28.32 | -$5.86 | -$10.68 | -$12.16 | -$3.71 | -$3.11 | -$5.64 | $2.41 | -$6.25 | -$30.58 | -$13.40 | -$24.00 | -$27.88 |
| `blend_safe_no` | - | -$9.73 | $0.74 | - | -$8.41 | - | $4.21 | - | -$7.44 | - | - | - | - | $0.74 | - | $0.27 | - | $7.78 | $2.52 | - | - | - | - | $1.41 | - | - | - |
| `blend_maker` | -$12.06 | -$19.69 | $24.39 | -$13.46 | -$19.50 | -$4.71 | $3.40 | $16.93 | -$1.70 | - | - | - | $2.90 | -$4.75 | -$24.41 | -$8.51 | -$7.15 | -$9.92 | $1.17 | $2.29 | $3.80 | $7.85 | -$0.95 | -$10.83 | -$10.52 | -$19.36 | -$1.44 |
| `calib_edge` | -$9.56 | -$5.21 | $2.35 | -$0.62 | -$10.61 | -$9.81 | $5.75 | $16.75 | -$0.81 | - | - | - | $14.37 | -$12.44 | -$30.24 | -$8.96 | $2.97 | -$5.01 | -$2.33 | -$2.35 | $4.25 | $5.96 | -$5.83 | -$12.74 | -$15.68 | -$16.83 | -$13.06 |
| `fade_nws_edge` | $4.53 | $3.01 | -$12.23 | -$11.13 | $23.56 | $11.40 | -$9.73 | -$24.93 | -$0.01 | - | - | - | -$15.08 | $11.98 | $21.63 | $6.82 | -$14.94 | $0.78 | -$9.37 | -$15.05 | $8.61 | -$8.81 | -$7.48 | $6.18 | $12.29 | $9.69 | $2.68 |
| `fade_blend_edge` | $4.15 | $3.13 | -$12.23 | -$0.06 | $6.56 | $9.51 | -$16.10 | -$18.06 | $19.36 | - | - | - | -$21.53 | $7.45 | $25.50 | $3.14 | -$1.68 | $5.36 | -$5.19 | -$7.20 | -$6.53 | -$13.50 | $8.85 | $6.00 | $12.29 | $14.31 | $7.61 |
| `live_dead_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | $10.22 | - | - | - | - | - | - | - | - | - |
| `live_likely_yes` | - | -$3.16 | - | - | - | - | - | - | - | - | - | - | -$6.42 | - | - | - | $0.82 | $10.50 | - | - | - | $1.31 | - | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.06 | $0.01 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 419 | $2,593.70 | $62.68 | $143.30 (317 bets) | 63% | 65% | - | 7.9% |
| `market_safe_no` | 334 | $3,154.50 | $14.03 | $81.55 (251 bets) | 95% | 92% | - | 3.0% |
| `market_safe_no_97` | 290 | $2,850.80 | $4.92 | $41.45 | 98% | 99% | - | 1.6% |
| `nws_edge` | 429 | $1,273.00 | $50.88 | $83.35 (320 bets) | 31% | 23% | 67% | 10.5% |
| `blend_edge` | 425 | $1,291.80 | $51.22 | $84.20 (316 bets) | 32% | 21% | 63% | 10.5% |
| `blend_obs_edge` | 417 | $1,281.90 | $51.01 | $86.00 (308 bets) | 32% | 22% | 61% | 10.7% |
| `blend_safe_no` | 26 | $230.70 | $1.56 | $5.85 (13 bets) | 89% | 81% | 98% | 3.2% |
| `blend_maker` | 185 | $611.90 | $7.15 | -$57.50 | 33% | 26% | 68% | -8.2% |
| `calib_edge` | 293 | $794.30 | $33.14 | $53.50 | 28% | 21% | 41% | 10.9% |
| `fade_nws_edge` | 267 | $1,854.90 | $34.07 | $75.20 | 71% | 71% | 33% | 5.9% |
| `fade_blend_edge` | 282 | $1,977.80 | $35.19 | $76.10 | 71% | 74% | 38% | 5.6% |
| `live_dead_no` | 2 | $9.70 | $0.08 | $0.15 | 49% | 100% | 100% | 2.4% |
| `live_likely_yes` | 10 | $46.40 | $0.66 | $2.45 (7 bets) | 47% | 56% | - | 6.7% |
| `ladder_arb` | 24 | $38.30 | $1.48 | $3.60 | 17% | 17% | - | 13.3% |

Maker orders: 365 placed, 185 filled, 160 expired unfilled, 20 still resting (fill rate 54% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +0.9 | +1.0 | +2.4 | +1.8 |
| CHI | +0.9 | +0.6 | +0.4 | +0.1 |
| MIA | +1.6 | +0.8 | +1.2 | +1.2 |
| AUS | +1.2 | +0.8 | -2.6 | -1.9 |
| DEN | +1.1 | +1.3 | -0.7 | -0.5 |
| LAX | +0.7 | +0.6 | +2.7 | +1.8 |
| PHL | +1.6 | +0.6 | +1.0 | -0.1 |
| HOU | +1.0 | +0.6 | -0.2 | -0.5 |
| DAL | +1.8 | +1.2 | +0.2 | +0.2 |
| PHX | +1.2 | +0.3 | +3.8 | +2.6 |
| SAN | +0.3 | +0.0 | +0.3 | -0.1 |
| SEA | +1.1 | +0.5 | -0.0 | +0.0 |
| SFO | +0.9 | +0.4 | +0.6 | +0.0 |
| ATL | +1.2 | +0.9 | +0.7 | +0.6 |
| BOS | +1.3 | +0.9 | +1.2 | +0.8 |
| DCA | +1.2 | +0.8 | +1.1 | +0.5 |
| LAS | +0.4 | +0.2 | +2.4 | +1.1 |
| MSP | +1.4 | +0.3 | +0.1 | -0.0 |
| MSY | +1.0 | +0.9 | -0.8 | -0.2 |
| OKC | +0.8 | +0.6 | -1.1 | +0.0 |
| SAT | +0.8 | -0.1 | -0.9 | -1.2 |
| EWR | +1.7 | +1.2 | +0.8 | +0.7 |
| SDF | +1.2 | +0.6 | -0.0 | -0.5 |
| TTN | +1.4 | +0.8 | -0.7 | -0.1 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 158 | 1.13 | -0.11 | 54% |
| nws_hourly | D-1_evening | 158 | 1.75 | -0.24 | 19% |
| om_nbm | D-1_evening | 158 | 1.77 | -0.17 | 32% |
| blend_edge (bias-corrected) | D-1_evening | 158 | 1.92 | +0.09 | 32% |
| nws_grid | D-1_evening | 158 | 2.09 | -0.58 | 18% |
| nws_text | D-1_evening | 158 | 2.09 | -0.58 | 18% |
| om_icon | D-1_evening | 158 | 2.22 | +0.33 | 25% |
| nws_edge (bias-corrected) | D-1_evening | 158 | 2.25 | -0.29 | 31% |
| om_best | D-1_evening | 158 | 2.34 | +1.03 | 27% |
| om_gfs | D-1_evening | 158 | 2.34 | +1.03 | 27% |
| om_hrrr | D-1_evening | 158 | 2.34 | +1.03 | 27% |
| om_ecmwf | D-1_evening | 158 | 2.53 | +0.58 | 23% |
| om_gem | D-1_evening | 158 | 3.52 | +2.00 | 25% |
| market (price-implied) | D0_morning | 192 | 0.86 | -0.04 | 69% |
| blend_edge (bias-corrected) | D0_morning | 192 | 1.65 | -0.00 | 40% |
| om_nbm | D0_morning | 192 | 1.73 | -0.36 | 39% |
| nws_grid | D0_morning | 192 | 1.81 | -0.42 | 21% |
| nws_text | D0_morning | 192 | 1.81 | -0.44 | 21% |
| nws_edge (bias-corrected) | D0_morning | 192 | 1.90 | -0.39 | 30% |
| om_best | D0_morning | 192 | 1.95 | +0.71 | 31% |
| om_gfs | D0_morning | 192 | 1.95 | +0.71 | 31% |
| om_hrrr | D0_morning | 192 | 1.95 | +0.71 | 31% |
| om_icon | D0_morning | 192 | 2.01 | +0.21 | 28% |
| om_ecmwf | D0_morning | 192 | 2.67 | +0.45 | 22% |
| om_gem | D0_morning | 192 | 3.25 | +2.13 | 23% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 834 | 0.1307 | 0.0888 | market |
| `blend_edge` | D0_morning | 1038 | 0.1193 | 0.0652 | market |
| `blend_maker` | D-1_evening | 750 | 0.1218 | 0.0898 | market |
| `blend_maker` | D0_morning | 750 | 0.1086 | 0.0681 | market |
| `blend_obs_edge` | D-1_evening | 834 | 0.1307 | 0.0888 | market |
| `blend_obs_edge` | D0_morning | 1038 | 0.1111 | 0.0652 | market |
| `blend_safe_no` | D-1_evening | 834 | 0.1307 | 0.0888 | market |
| `blend_safe_no` | D0_morning | 1038 | 0.1111 | 0.0652 | market |
| `calib_edge` | D-1_evening | 468 | 0.0995 | 0.0887 | market |
| `calib_edge` | D0_morning | 750 | 0.0780 | 0.0672 | market |
| `fade_blend_edge` | D-1_evening | 468 | 0.1205 | 0.0887 | market |
| `fade_blend_edge` | D0_morning | 750 | 0.1166 | 0.0672 | market |
| `fade_nws_edge` | D-1_evening | 468 | 0.1297 | 0.0887 | market |
| `fade_nws_edge` | D0_morning | 750 | 0.1272 | 0.0672 | market |
| `nws_edge` | D-1_evening | 834 | 0.1354 | 0.0888 | market |
| `nws_edge` | D0_morning | 1038 | 0.1254 | 0.0652 | market |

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
| 2026-12-14 | MIA | high | `nws_edge` | D-1_evening | 85° to 86° | NO | 0.25 | $2.64 | $0.00 | lost |
| 2026-12-14 | NYC | high | `nws_edge` | D-1_evening | 61° to 62° | NO | 0.66 | $6.76 | $10.00 | won |
| 2026-12-14 | PHL | high | `nws_edge` | D-1_evening | 64° to 65° | NO | 0.43 | $4.48 | $0.00 | lost |
| 2026-12-14 | ATL | high | `nws_edge` | D-1_evening | 64° to 65° | NO | 0.66 | $6.76 | $10.00 | won |
| 2026-12-14 | BOS | high | `nws_edge` | D-1_evening | 61° to 62° | NO | 0.41 | $4.27 | $10.00 | won |
| 2026-12-14 | DCA | high | `nws_edge` | D-1_evening | 63° to 64° | NO | 0.55 | $5.68 | $10.00 | won |
| 2026-12-14 | EWR | high | `nws_edge` | D-1_evening | 62° to 63° | NO | 0.57 | $5.88 | $10.00 | won |
| 2026-12-14 | SDF | high | `nws_edge` | D-1_evening | 52° or below | NO | 0.36 | $3.77 | $0.00 | lost |
| 2026-12-14 | ATL | low | `nws_edge` | D-1_evening | 59° to 60° | YES | 0.05 | $0.54 | $0.00 | lost |
| 2026-12-14 | BOS | low | `nws_edge` | D-1_evening | 44° to 45° | NO | 0.56 | $5.78 | $10.00 | won |
| 2026-12-14 | DCA | low | `nws_edge` | D-1_evening | 48° to 49° | NO | 0.62 | $6.37 | $0.00 | lost |
| 2026-12-14 | EWR | low | `nws_edge` | D-1_evening | 46° to 47° | NO | 0.60 | $6.17 | $0.00 | lost |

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
| kalshi | 5 | 2026-12-15 | 38560 |
| forecasts | 5 | 2026-12-15 | 4720 |
| obs | 5 | 2026-12-15 | 504 |

Kalshi temperature series seen: 126. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8347. Settled Kalshi markets stored: 2478.
