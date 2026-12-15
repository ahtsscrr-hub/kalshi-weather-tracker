# Kalshi weather paper-trading report
_Updated 2026-12-15 15:26 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `market_safe_no_97`**, $6.73 on $1,793.27 put in across 182 settled bets (+0.4% ± 1%), not yet distinguishable from breaking even. Stricter safe NO: buy NO only on buckets priced 97-99c (no model).

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 313 | 200 | 64% | $2,004.76 | $2,000.00 | -$4.76 | -0.2% ± 5% | 116 ($723.63) |
| `market_safe_no` | 247 | 228 | 92% | $2,340.83 | $2,280.00 | -$60.83 | -2.6% ± 2% | 95 ($902.70) |
| `market_safe_no_97` | 182 | 180 | 99% | $1,793.27 | $1,800.00 | $6.73 | +0.4% ± 1% | 113 ($1,111.55) |
| `nws_edge` | 321 | 75 | 23% | $964.77 | $750.00 | -$214.77 | -22.3% ± 7% | 118 ($385.10) |
| `blend_edge` | 322 | 72 | 22% | $979.33 | $720.00 | -$259.33 | -26.5% ± 7% | 113 ($395.17) |
| `blend_obs_edge` | 317 | 74 | 23% | $982.56 | $740.00 | -$242.56 | -24.7% ± 7% | 110 ($378.07) |
| `blend_safe_no` | 17 | 14 | 82% | $147.45 | $140.00 | -$7.45 | -5.1% ± 24% | 9 ($84.81) |
| `blend_maker` | 136 | 38 | 28% | $465.63 | $380.00 | -$85.63 | -18.4% ± 19% | 79 ($229.95) |
| `calib_edge` | 198 | 43 | 22% | $531.54 | $430.00 | -$101.54 | -19.1% ± 12% | 103 ($318.08) |
| `fade_nws_edge` | 172 | 118 | 69% | $1,216.05 | $1,180.00 | -$36.05 | -3.0% ± 6% | 102 ($726.02) |
| `fade_blend_edge` | 184 | 132 | 72% | $1,318.20 | $1,320.00 | $1.80 | +0.1% ± 5% | 106 ($754.46) |
| `live_dead_no` | 2 | 2 | 100% | $9.78 | $20.00 | $10.22 | +104.5% ± 1109% | 0 ($0.00) |
| `live_likely_yes` | 10 | 5 | 50% | $47.06 | $50.00 | $2.94 | +6.2% ± 228% | 0 ($0.00) |
| `ladder_arb` | 24 | 4 | 17% | $39.78 | $40.00 | $0.22 | +0.6% ± 15% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 144 | 40 | 28% | $512.19 | $400.00 | -$112.19 | -21.9% ± 8% | 56 ($233.10) |
| `blend_edge / D0_morning` | 178 | 32 | 18% | $467.14 | $320.00 | -$147.14 | -31.5% ± 11% | 57 ($162.07) |
| `blend_maker / D-1_evening` | 51 | 22 | 43% | $226.78 | $220.00 | -$6.78 | -3.0% ± 16% | 24 ($91.00) |
| `blend_maker / D0_morning` | 85 | 16 | 19% | $238.85 | $160.00 | -$78.85 | -33.0% ± 28% | 55 ($138.95) |
| `blend_obs_edge / D-1_evening` | 144 | 40 | 28% | $512.19 | $400.00 | -$112.19 | -21.9% ± 8% | 56 ($233.10) |
| `blend_obs_edge / D0_morning` | 173 | 34 | 20% | $470.37 | $340.00 | -$130.37 | -27.7% ± 11% | 54 ($144.97) |
| `blend_safe_no / D-1_evening` | 9 | 7 | 78% | $81.57 | $70.00 | -$11.57 | -14.2% ± 16% | 6 ($58.00) |
| `blend_safe_no / D0_morning` | 8 | 7 | 88% | $65.88 | $70.00 | $4.12 | +6.3% ± 47% | 3 ($26.81) |
| `calib_edge / D-1_evening` | 79 | 20 | 25% | $246.20 | $200.00 | -$46.20 | -18.8% ± 11% | 51 ($192.11) |
| `calib_edge / D0_morning` | 119 | 23 | 19% | $285.34 | $230.00 | -$55.34 | -19.4% ± 18% | 52 ($125.97) |
| `fade_blend_edge / D-1_evening` | 78 | 52 | 67% | $507.51 | $520.00 | $12.49 | +2.5% ± 9% | 55 ($360.62) |
| `fade_blend_edge / D0_morning` | 106 | 80 | 75% | $810.69 | $800.00 | -$10.69 | -1.3% ± 6% | 51 ($393.84) |
| `fade_nws_edge / D-1_evening` | 71 | 46 | 65% | $446.08 | $460.00 | $13.92 | +3.1% ± 10% | 52 ($337.07) |
| `fade_nws_edge / D0_morning` | 101 | 72 | 71% | $769.97 | $720.00 | -$49.97 | -6.5% ± 6% | 50 ($388.95) |
| `ladder_arb / ladder` | 24 | 4 | 17% | $39.78 | $40.00 | $0.22 | +0.6% ± 15% | 0 ($0.00) |
| `live_dead_no / D0_live` | 2 | 2 | 100% | $9.78 | $20.00 | $10.22 | +104.5% ± 1109% | 0 ($0.00) |
| `live_likely_yes / D0_live` | 10 | 5 | 50% | $47.06 | $50.00 | $2.94 | +6.2% ± 228% | 0 ($0.00) |
| `market_favorite / D-1_evening` | 147 | 85 | 58% | $816.11 | $850.00 | $33.89 | +4.2% ± 8% | 59 ($327.66) |
| `market_favorite / D0_morning` | 166 | 115 | 69% | $1,188.65 | $1,150.00 | -$38.65 | -3.3% ± 6% | 57 ($395.97) |
| `market_safe_no / D-1_evening` | 124 | 119 | 96% | $1,174.37 | $1,190.00 | $15.63 | +1.3% ± 2% | 55 ($523.21) |
| `market_safe_no / D0_morning` | 123 | 109 | 89% | $1,166.46 | $1,090.00 | -$76.46 | -6.6% ± 3% | 40 ($379.49) |
| `market_safe_no_97 / D-1_evening` | 80 | 80 | 100% | $788.39 | $800.00 | $11.61 | +1.5% ± 0% | 63 ($619.47) |
| `market_safe_no_97 / D0_morning` | 102 | 100 | 98% | $1,004.88 | $1,000.00 | -$4.88 | -0.5% ± 1% | 50 ($492.08) |
| `nws_edge / D-1_evening` | 144 | 41 | 28% | $515.37 | $410.00 | -$105.37 | -20.4% ± 9% | 59 ($225.85) |
| `nws_edge / D0_morning` | 177 | 34 | 19% | $449.40 | $340.00 | -$109.40 | -24.3% ± 11% | 59 ($159.25) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTTTN | KXLOWTATL | KXLOWTEWR | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $26.33 | $30.73 | -$15.58 | -$2.66 | $7.86 | $1.38 | -$22.21 | -$12.53 | $22.37 | - | - | - | - | -$11.72 | -$4.84 | $20.23 | -$6.21 | $27.76 | $1.51 | -$24.54 | -$27.98 | -$33.40 | -$13.13 | -$24.44 | $3.40 | $15.77 | $16.96 | $20.18 |
| `market_safe_no` | $3.61 | -$14.27 | $4.24 | -$4.34 | $5.80 | -$5.02 | -$4.64 | $6.56 | -$2.95 | - | - | - | - | -$7.79 | -$2.62 | $5.81 | $4.17 | $6.39 | -$4.25 | -$2.88 | -$16.58 | -$26.12 | -$5.48 | -$2.13 | -$12.68 | $5.09 | $4.08 | $5.17 |
| `market_safe_no_97` | $0.81 | $0.99 | $0.99 | $0.63 | $1.08 | $1.71 | -$7.84 | $1.53 | $1.35 | - | - | - | - | -$9.01 | $0.63 | $1.35 | $0.99 | $0.90 | $1.17 | $1.53 | $0.27 | $0.90 | $1.08 | $1.62 | $1.35 | $0.72 | $0.63 | $1.35 |
| `nws_edge` | -$22.83 | -$5.90 | $3.54 | $3.82 | -$22.51 | -$13.23 | $12.39 | $13.22 | $4.53 | - | - | - | - | -$17.60 | -$7.74 | -$18.38 | -$10.90 | -$8.26 | -$14.39 | -$5.02 | $4.56 | -$12.47 | -$9.14 | $8.71 | -$27.60 | -$18.66 | -$13.58 | -$37.33 |
| `blend_edge` | -$19.57 | -$9.26 | $3.11 | -$13.26 | -$4.34 | -$8.03 | $17.83 | $4.87 | -$25.74 | - | - | - | - | -$4.01 | -$1.97 | -$31.05 | -$5.86 | -$12.12 | -$17.25 | -$4.46 | -$3.11 | $2.85 | -$1.72 | -$12.59 | -$35.27 | -$18.66 | -$24.11 | -$35.61 |
| `blend_obs_edge` | -$24.31 | -$9.15 | $3.21 | -$13.26 | -$4.98 | -$8.03 | $17.83 | $4.23 | -$25.74 | - | - | - | - | -$4.01 | -$1.97 | -$28.32 | -$5.86 | -$10.68 | -$12.16 | -$4.35 | -$3.11 | $2.85 | $2.41 | -$6.25 | -$35.27 | -$13.40 | -$24.00 | -$38.24 |
| `blend_safe_no` | - | -$9.73 | $0.74 | - | -$8.41 | - | $4.21 | - | -$7.44 | - | - | - | - | - | $0.74 | - | $0.27 | - | $7.78 | $2.52 | - | - | - | - | $1.87 | - | - | - |
| `blend_maker` | -$12.06 | -$19.69 | $24.39 | -$13.46 | -$19.50 | -$4.71 | $18.36 | $16.93 | -$1.70 | - | - | - | - | $2.90 | -$4.75 | -$24.41 | -$8.51 | -$7.15 | -$9.92 | $1.17 | $2.29 | $9.44 | $7.85 | -$0.95 | -$10.83 | -$10.52 | -$19.36 | -$1.44 |
| `calib_edge` | -$9.56 | -$5.21 | $2.35 | -$0.62 | -$10.61 | -$9.81 | $16.12 | $16.75 | $3.01 | - | - | - | - | $14.37 | -$12.44 | -$30.24 | -$8.96 | $2.97 | -$5.01 | -$2.97 | -$2.35 | $13.90 | $5.96 | -$5.83 | -$17.43 | -$15.68 | -$16.83 | -$23.42 |
| `fade_nws_edge` | $4.53 | $3.01 | -$12.23 | -$11.13 | $23.56 | $11.40 | -$29.91 | -$24.93 | -$4.79 | - | - | - | - | -$15.08 | $11.98 | $21.63 | $6.82 | -$14.94 | $0.78 | -$9.37 | -$15.05 | -$3.94 | -$8.81 | -$7.48 | $6.18 | $12.29 | $9.69 | $9.74 |
| `fade_blend_edge` | $4.15 | $3.13 | -$12.23 | -$0.06 | $6.56 | $9.51 | -$39.53 | -$18.06 | $14.58 | - | - | - | - | -$21.53 | $7.45 | $25.50 | $3.14 | -$1.68 | $5.36 | -$4.82 | -$7.20 | -$18.43 | -$13.50 | $8.85 | $9.34 | $12.29 | $14.31 | $14.67 |
| `live_dead_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | $10.22 | - | - | - | - | - | - | - | - | - |
| `live_likely_yes` | - | -$3.16 | - | - | - | - | -$0.11 | - | - | - | - | - | - | -$6.42 | - | - | - | $0.82 | $10.50 | - | - | - | $1.31 | - | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.13 | $0.06 | $0.01 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 429 | $2,664.40 | $63.99 | $150.40 (327 bets) | 64% | 64% | - | 8.0% |
| `market_safe_no` | 342 | $3,229.10 | $14.43 | $84.15 (259 bets) | 95% | 92% | - | 3.1% |
| `market_safe_no_97` | 295 | $2,899.80 | $5.02 | $43.40 | 98% | 99% | - | 1.7% |
| `nws_edge` | 439 | $1,297.90 | $51.97 | $86.95 (330 bets) | 31% | 23% | 67% | 10.7% |
| `blend_edge` | 435 | $1,322.00 | $52.50 | $88.65 (326 bets) | 32% | 22% | 63% | 10.7% |
| `blend_obs_edge` | 427 | $1,308.50 | $52.13 | $88.80 (318 bets) | 32% | 23% | 61% | 10.8% |
| `blend_safe_no` | 26 | $230.70 | $1.56 | $5.85 (13 bets) | 89% | 82% | 98% | 3.2% |
| `blend_maker` | 192 | $622.90 | $7.33 | -$63.00 | 33% | 28% | 68% | -8.9% |
| `calib_edge` | 301 | $815.50 | $34.12 | $55.90 | 28% | 22% | 41% | 11.0% |
| `fade_nws_edge` | 274 | $1,907.20 | $34.87 | $78.60 | 71% | 69% | 33% | 5.9% |
| `fade_blend_edge` | 290 | $2,036.50 | $36.16 | $80.30 | 71% | 72% | 38% | 5.7% |
| `live_dead_no` | 2 | $9.70 | $0.08 | $0.15 | 49% | 100% | 100% | 2.4% |
| `live_likely_yes` | 10 | $46.40 | $0.66 | $2.45 (7 bets) | 47% | 50% | - | 6.7% |
| `ladder_arb` | 24 | $38.30 | $1.48 | $3.60 | 17% | 17% | - | 13.3% |

Maker orders: 375 placed, 192 filled, 160 expired unfilled, 23 still resting (fill rate 55% of decided orders).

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
| `blend_edge` | D-1_evening | 882 | 0.1305 | 0.0902 | market |
| `blend_edge` | D0_morning | 1086 | 0.1197 | 0.0668 | market |
| `blend_maker` | D-1_evening | 798 | 0.1221 | 0.0912 | market |
| `blend_maker` | D0_morning | 798 | 0.1097 | 0.0702 | market |
| `blend_obs_edge` | D-1_evening | 882 | 0.1305 | 0.0902 | market |
| `blend_obs_edge` | D0_morning | 1086 | 0.1118 | 0.0668 | market |
| `blend_safe_no` | D-1_evening | 882 | 0.1305 | 0.0902 | market |
| `blend_safe_no` | D0_morning | 1086 | 0.1118 | 0.0668 | market |
| `calib_edge` | D-1_evening | 516 | 0.1010 | 0.0911 | market |
| `calib_edge` | D0_morning | 798 | 0.0797 | 0.0693 | market |
| `fade_blend_edge` | D-1_evening | 516 | 0.1210 | 0.0911 | market |
| `fade_blend_edge` | D0_morning | 798 | 0.1173 | 0.0693 | market |
| `fade_nws_edge` | D-1_evening | 516 | 0.1316 | 0.0911 | market |
| `fade_nws_edge` | D0_morning | 798 | 0.1283 | 0.0693 | market |
| `nws_edge` | D-1_evening | 882 | 0.1362 | 0.0902 | market |
| `nws_edge` | D0_morning | 1086 | 0.1263 | 0.0668 | market |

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
| kalshi | 5 | 2026-12-15 | 43791 |
| forecasts | 5 | 2026-12-15 | 4992 |
| obs | 5 | 2026-12-15 | 538 |

Kalshi temperature series seen: 126. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8347. Settled Kalshi markets stored: 2526.
