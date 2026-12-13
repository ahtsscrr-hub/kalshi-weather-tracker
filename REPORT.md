# Kalshi weather paper-trading report
_Updated 2026-12-13 14:06 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `market_safe_no`**, -$2.11 on $882.11 put in across 93 settled bets (-0.2% ± 2%), not yet distinguishable from breaking even. Buy NO on every bucket priced 90-97c, no model (baseline for high-probability bets).

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 119 | 76 | 64% | $773.29 | $760.00 | -$13.29 | -1.7% ± 8% | 112 ($709.33) |
| `market_safe_no` | 93 | 88 | 95% | $882.11 | $880.00 | -$2.11 | -0.2% ± 2% | 91 ($861.34) |
| `market_safe_no_97` | 24 | 24 | 100% | $236.58 | $240.00 | $3.42 | +1.4% ± 0% | 79 ($778.03) |
| `nws_edge` | 128 | 24 | 19% | $323.33 | $240.00 | -$83.33 | -25.8% ± 13% | 110 ($345.79) |
| `blend_edge` | 128 | 20 | 16% | $314.06 | $200.00 | -$114.06 | -36.3% ± 12% | 112 ($393.12) |
| `blend_obs_edge` | 126 | 20 | 16% | $303.61 | $200.00 | -$103.61 | -34.1% ± 13% | 110 ($396.84) |
| `blend_safe_no` | 13 | 11 | 85% | $118.99 | $110.00 | -$8.99 | -7.6% ± 12% | 6 ($46.11) |
| `blend_maker` | 37 | 9 | 24% | $136.45 | $90.00 | -$46.45 | -34.0% ± 15% | 65 ($203.11) |
| `calib_edge` | 31 | 4 | 13% | $66.95 | $40.00 | -$26.95 | -40.3% ± 13% | 91 ($257.81) |
| `fade_nws_edge` | 23 | 17 | 74% | $173.86 | $170.00 | -$3.86 | -2.2% ± 13% | 78 ($561.73) |
| `fade_blend_edge` | 23 | 19 | 83% | $168.78 | $190.00 | $21.22 | +12.6% ± 13% | 87 ($619.62) |
| `live_dead_no` | 0 | - | - | $0.00 | $0.00 | $0.00 | - | 0 |
| `live_likely_yes` | 3 | 1 | 33% | $9.29 | $10.00 | $0.71 | +7.6% ± 37% | 1 ($8.69) |
| `ladder_arb` | 12 | 2 | 17% | $19.93 | $20.00 | $0.07 | +0.4% ± 26% | 6 ($9.98) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 47 | 11 | 23% | $123.57 | $110.00 | -$13.57 | -11.0% ± 12% | 61 ($247.46) |
| `blend_edge / D0_morning` | 81 | 9 | 11% | $190.49 | $90.00 | -$100.49 | -52.8% ± 18% | 51 ($145.66) |
| `blend_maker / D-1_evening` | 15 | 6 | 40% | $68.83 | $60.00 | -$8.83 | -12.8% ± 26% | 20 ($86.31) |
| `blend_maker / D0_morning` | 22 | 3 | 14% | $67.62 | $30.00 | -$37.62 | -55.6% ± 18% | 45 ($116.80) |
| `blend_obs_edge / D-1_evening` | 47 | 11 | 23% | $123.57 | $110.00 | -$13.57 | -11.0% ± 12% | 61 ($247.46) |
| `blend_obs_edge / D0_morning` | 79 | 9 | 11% | $180.04 | $90.00 | -$90.04 | -50.0% ± 19% | 49 ($149.38) |
| `blend_safe_no / D-1_evening` | 7 | 6 | 86% | $64.59 | $60.00 | -$4.59 | -7.1% ± 16% | 3 ($26.52) |
| `blend_safe_no / D0_morning` | 6 | 5 | 83% | $54.40 | $50.00 | -$4.40 | -8.1% ± 19% | 3 ($19.59) |
| `calib_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 43 ($138.45) |
| `calib_edge / D0_morning` | 31 | 4 | 13% | $66.95 | $40.00 | -$26.95 | -40.3% ± 13% | 48 ($119.36) |
| `fade_blend_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 43 ($273.44) |
| `fade_blend_edge / D0_morning` | 23 | 19 | 83% | $168.78 | $190.00 | $21.22 | +12.6% ± 13% | 44 ($346.18) |
| `fade_nws_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 39 ($255.08) |
| `fade_nws_edge / D0_morning` | 23 | 17 | 74% | $173.86 | $170.00 | -$3.86 | -2.2% ± 13% | 39 ($306.65) |
| `ladder_arb / ladder` | 12 | 2 | 17% | $19.93 | $20.00 | $0.07 | +0.4% ± 26% | 6 ($9.98) |
| `live_likely_yes / D0_live` | 3 | 1 | 33% | $9.29 | $10.00 | $0.71 | +7.6% ± 37% | 1 ($8.69) |
| `market_favorite / D-1_evening` | 48 | 24 | 50% | $262.22 | $240.00 | -$22.22 | -8.5% ± 14% | 62 ($353.64) |
| `market_favorite / D0_morning` | 71 | 52 | 73% | $511.07 | $520.00 | $8.93 | +1.7% ± 8% | 50 ($355.69) |
| `market_safe_no / D-1_evening` | 40 | 39 | 98% | $379.38 | $390.00 | $10.62 | +2.8% ± 3% | 52 ($492.36) |
| `market_safe_no / D0_morning` | 53 | 49 | 92% | $502.73 | $490.00 | -$12.73 | -2.5% ± 4% | 39 ($368.98) |
| `market_safe_no_97 / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 43 ($423.61) |
| `market_safe_no_97 / D0_morning` | 24 | 24 | 100% | $236.58 | $240.00 | $3.42 | +1.4% ± 0% | 36 ($354.42) |
| `nws_edge / D-1_evening` | 47 | 14 | 30% | $150.05 | $140.00 | -$10.05 | -6.7% ± 14% | 60 ($210.81) |
| `nws_edge / D0_morning` | 81 | 10 | 12% | $173.28 | $100.00 | -$73.28 | -42.3% ± 19% | 50 ($134.98) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXLOWTATL | KXLOWTEWR | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $6.86 | -$1.56 | -$1.38 | -$3.31 | -$9.25 | -$3.78 | $13.01 | $2.48 | $9.91 | - | - | $1.88 | -$3.90 | -$0.75 | -$8.94 | $21.40 | $9.45 | -$17.37 | -$9.89 | $6.04 | $4.52 | -$21.99 | -$2.36 | -$4.39 | -$5.96 | $5.99 |
| `market_safe_no` | $1.38 | -$18.99 | $2.49 | $1.86 | $2.58 | -$8.33 | $2.50 | $3.61 | $4.38 | - | - | $0.27 | $2.87 | $0.91 | $1.84 | $2.13 | $2.22 | $2.12 | $1.75 | $0.92 | $1.76 | -$8.05 | -$6.94 | $1.01 | $1.30 | $2.30 |
| `market_safe_no_97` | $0.18 | $0.18 | - | $0.09 | $0.27 | $0.09 | - | $0.27 | $0.09 | - | - | - | - | $0.18 | $0.27 | $0.27 | $0.27 | $0.45 | - | - | - | $0.27 | - | - | - | $0.54 |
| `nws_edge` | -$6.69 | -$3.89 | -$10.87 | -$5.34 | $1.57 | $2.77 | -$5.23 | $1.03 | $2.09 | - | - | -$13.85 | -$4.83 | $9.49 | $2.41 | -$8.16 | -$11.55 | -$4.44 | -$8.37 | -$7.72 | -$2.79 | $12.74 | -$9.68 | $0.60 | $6.97 | -$19.59 |
| `blend_edge` | -$6.69 | -$7.48 | -$11.30 | -$11.07 | $1.57 | $2.77 | -$5.23 | -$7.00 | -$8.02 | - | - | -$5.91 | -$3.92 | -$3.18 | $2.41 | -$3.99 | -$10.41 | $1.09 | -$8.37 | -$7.72 | -$2.79 | $6.37 | -$13.52 | $0.60 | $1.50 | -$13.77 |
| `blend_obs_edge` | -$6.69 | -$7.37 | -$11.20 | -$11.07 | $1.57 | $2.77 | -$5.23 | -$7.00 | -$8.02 | - | - | -$5.91 | -$3.92 | -$0.45 | $2.41 | -$3.99 | -$5.32 | $1.09 | -$8.37 | -$7.72 | -$4.80 | $8.28 | -$13.63 | $5.86 | $1.50 | -$16.40 |
| `blend_safe_no` | - | -$9.73 | $0.74 | - | -$8.41 | - | $4.21 | - | - | - | - | - | - | - | $0.27 | - | - | $2.52 | - | - | - | - | $1.41 | - | - | - |
| `blend_maker` | -$9.52 | -$7.90 | $2.71 | $0.69 | -$9.30 | -$0.33 | - | -$2.24 | $2.95 | - | - | - | - | -$9.81 | -$2.94 | -$5.95 | -$13.65 | $11.40 | -$4.76 | - | - | $5.55 | -$1.22 | - | - | -$2.13 |
| `calib_edge` | $3.32 | -$4.07 | -$7.62 | -$4.90 | -$4.81 | -$2.13 | - | -$2.74 | -$0.11 | - | - | - | - | -$5.09 | -$2.23 | -$0.54 | -$5.13 | $5.81 | -$3.98 | - | - | $5.70 | $4.21 | - | - | -$2.64 |
| `fade_nws_edge` | -$4.17 | $3.43 | $6.39 | $4.21 | $3.80 | $1.49 | - | -$5.36 | $0.56 | - | - | - | - | $0.65 | $1.31 | -$5.08 | $3.83 | -$6.57 | $3.04 | - | - | -$6.47 | -$5.38 | - | - | $0.46 |
| `fade_blend_edge` | -$4.17 | $3.43 | $6.39 | $4.21 | $3.80 | $4.46 | - | $1.60 | $5.93 | - | - | - | - | $4.52 | $1.31 | $0.27 | $4.39 | -$6.57 | $3.04 | - | - | -$6.47 | -$5.38 | - | - | $0.46 |
| `live_dead_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `live_likely_yes` | - | -$0.11 | - | - | - | - | - | - | - | - | - | - | - | - | - | -$0.11 | $0.93 | - | - | - | - | - | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.06 | $0.01 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 231 | $1,448.50 | $34.12 | $67.20 (129 bets) | 64% | 64% | - | 7.0% |
| `market_safe_no` | 184 | $1,735.60 | $7.85 | $39.20 (101 bets) | 95% | 95% | - | 2.7% |
| `market_safe_no_97` | 103 | $1,012.90 | $1.71 | $15.05 | 99% | 100% | - | 1.7% |
| `nws_edge` | 238 | $642.50 | $26.62 | $32.35 (129 bets) | 28% | 19% | 65% | 9.2% |
| `blend_edge` | 240 | $679.70 | $27.48 | $36.65 (131 bets) | 29% | 16% | 63% | 9.4% |
| `blend_obs_edge` | 236 | $673.10 | $27.35 | $37.30 (127 bets) | 30% | 16% | 61% | 9.6% |
| `blend_safe_no` | 19 | $163.80 | $1.30 | $3.25 (6 bets) | 87% | 85% | 98% | 2.8% |
| `blend_maker` | 82 | $288.10 | $3.33 | -$29.90 | 36% | 24% | 71% | -9.2% |
| `calib_edge` | 122 | $311.50 | $13.26 | $22.00 | 27% | 13% | 40% | 11.3% |
| `fade_nws_edge` | 101 | $723.40 | $12.19 | $26.85 | 73% | 74% | 44% | 5.4% |
| `fade_blend_edge` | 110 | $774.80 | $13.60 | $30.40 | 72% | 83% | 43% | 5.7% |
| `live_likely_yes` | 4 | $17.80 | $0.18 | $0.15 (1 bets) | 45% | 33% | - | 1.9% |
| `ladder_arb` | 18 | $28.80 | $1.11 | $2.95 | 17% | 17% | - | 14.1% |

Maker orders: 177 placed, 82 filled, 75 expired unfilled, 20 still resting (fill rate 52% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +0.8 | +1.0 | +2.2 | +1.0 |
| CHI | +1.3 | +1.3 | +0.6 | +0.4 |
| MIA | +1.7 | +1.0 | +1.0 | +1.0 |
| AUS | +1.4 | +1.5 | -2.6 | -1.6 |
| DEN | +1.2 | +1.5 | -0.8 | -0.1 |
| LAX | +0.7 | +0.7 | +2.6 | +1.1 |
| PHL | +1.8 | +1.0 | +1.3 | +0.4 |
| HOU | +1.2 | +1.0 | +0.1 | +0.0 |
| DAL | +2.1 | +1.7 | +0.2 | +0.3 |
| PHX | +1.5 | +0.8 | +3.6 | +1.8 |
| SAN | +0.5 | +0.8 | +0.5 | +0.3 |
| SEA | +1.3 | +0.8 | -0.1 | +0.2 |
| SFO | +1.0 | +1.0 | +0.6 | +0.1 |
| ATL | +1.5 | +1.3 | +0.7 | +0.4 |
| BOS | +1.5 | +1.4 | +1.4 | +1.0 |
| DCA | +1.4 | +1.3 | +1.2 | +0.6 |
| LAS | +0.6 | +0.7 | +2.4 | +0.6 |
| MSP | +1.5 | +0.8 | +0.0 | -0.1 |
| MSY | +1.1 | +1.2 | -0.5 | +0.2 |
| OKC | +1.0 | +1.0 | -1.3 | -0.2 |
| SAT | +1.0 | +0.6 | -0.7 | -0.8 |
| EWR | +1.7 | +1.3 | +0.7 | +0.8 |
| SDF | +1.8 | +1.9 | +0.3 | +0.2 |
| TTN | +1.5 | +0.9 | -0.6 | +0.3 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 62 | 1.12 | -0.01 | 61% |
| nws_hourly | D-1_evening | 62 | 1.68 | +0.13 | 21% |
| om_nbm | D-1_evening | 62 | 1.86 | +0.22 | 34% |
| nws_grid | D-1_evening | 62 | 1.98 | -0.11 | 16% |
| nws_text | D-1_evening | 62 | 1.98 | -0.11 | 16% |
| nws_edge (bias-corrected) | D-1_evening | 62 | 2.25 | +0.24 | 27% |
| blend_edge (bias-corrected) | D-1_evening | 62 | 2.27 | +1.29 | 32% |
| om_best | D-1_evening | 62 | 2.43 | +1.40 | 24% |
| om_gfs | D-1_evening | 62 | 2.43 | +1.40 | 24% |
| om_hrrr | D-1_evening | 62 | 2.43 | +1.40 | 24% |
| om_icon | D-1_evening | 62 | 2.47 | +0.93 | 23% |
| om_ecmwf | D-1_evening | 62 | 2.52 | +0.97 | 26% |
| om_gem | D-1_evening | 62 | 3.97 | +2.85 | 23% |
| market (price-implied) | D0_morning | 96 | 0.74 | +0.14 | 78% |
| nws_grid | D0_morning | 96 | 1.61 | +0.01 | 23% |
| nws_text | D0_morning | 96 | 1.62 | -0.02 | 23% |
| blend_edge (bias-corrected) | D0_morning | 96 | 1.63 | +0.48 | 45% |
| nws_edge (bias-corrected) | D0_morning | 96 | 1.63 | -0.07 | 30% |
| om_nbm | D0_morning | 96 | 1.76 | -0.03 | 41% |
| om_best | D0_morning | 96 | 1.91 | +0.96 | 30% |
| om_gfs | D0_morning | 96 | 1.91 | +0.96 | 30% |
| om_hrrr | D0_morning | 96 | 1.91 | +0.96 | 30% |
| om_icon | D0_morning | 96 | 1.99 | +0.52 | 27% |
| om_ecmwf | D0_morning | 96 | 2.76 | +0.89 | 22% |
| om_gem | D0_morning | 96 | 3.43 | +2.44 | 23% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 288 | 0.1476 | 0.0916 | market |
| `blend_edge` | D0_morning | 492 | 0.1236 | 0.0569 | market |
| `blend_maker` | D-1_evening | 204 | 0.1261 | 0.0957 | market |
| `blend_maker` | D0_morning | 204 | 0.1093 | 0.0560 | market |
| `blend_obs_edge` | D-1_evening | 288 | 0.1476 | 0.0916 | market |
| `blend_obs_edge` | D0_morning | 492 | 0.1142 | 0.0569 | market |
| `blend_safe_no` | D-1_evening | 288 | 0.1476 | 0.0916 | market |
| `blend_safe_no` | D0_morning | 492 | 0.1142 | 0.0569 | market |
| `calib_edge` | D0_morning | 204 | 0.0708 | 0.0533 | market |
| `fade_blend_edge` | D0_morning | 204 | 0.1201 | 0.0533 | market |
| `fade_nws_edge` | D0_morning | 204 | 0.1300 | 0.0533 | market |
| `nws_edge` | D-1_evening | 288 | 0.1469 | 0.0916 | market |
| `nws_edge` | D0_morning | 492 | 0.1247 | 0.0569 | market |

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
| 2026-12-12 | EWR | low | `nws_edge` | D-1_evening | 38° or above | YES | 0.29 | $3.05 | $10.00 | won |
| 2026-12-12 | MIA | low | `nws_edge` | D-1_evening | 61° or above | YES | 0.02 | $0.22 | $0.00 | lost |
| 2026-12-12 | NYC | low | `nws_edge` | D-1_evening | 42° or above | YES | 0.03 | $0.33 | $0.00 | lost |
| 2026-12-12 | PHL | low | `nws_edge` | D-1_evening | 37° to 38° | NO | 0.62 | $6.37 | $10.00 | won |
| 2026-12-12 | SDF | low | `nws_edge` | D-1_evening | 36° to 37° | NO | 0.61 | $6.27 | $0.00 | lost |
| 2026-12-12 | TTN | low | `nws_edge` | D-1_evening | 32° to 33° | NO | 0.64 | $6.57 | $0.00 | lost |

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
| 2026-12-12 | DEN | high | `blend_edge` | D-1_evening | 36° to 37° | NO | 0.35 | 89% | $3.66 |
| 2026-12-12 | DEN | low | `blend_edge` | D-1_evening | 24° or above | YES | 0.14 | 44% | $1.49 |
| 2026-12-12 | DEN | high | `blend_edge` | D0_morning | 36° to 37° | NO | 0.43 | 71% | $4.48 |
| 2026-12-12 | DEN | low | `blend_edge` | D0_morning | 22° to 23° | YES | 0.17 | 35% | $1.80 |
| 2026-12-12 | DEN | high | `blend_maker` | D-1_evening | 36° to 37° | NO | 0.45 | 78% | $4.55 |
| 2026-12-12 | DEN | low | `blend_maker` | D-1_evening | 15° or below | NO | 0.69 | 99% | $0.00 |
| 2026-12-12 | DEN | high | `blend_maker` | D0_morning | 36° to 37° | NO | 0.42 | 67% | $4.25 |
| 2026-12-12 | DEN | low | `blend_maker` | D0_morning | 22° to 23° | YES | 0.12 | 36% | $0.00 |
| 2026-12-12 | DEN | high | `blend_obs_edge` | D-1_evening | 36° to 37° | NO | 0.35 | 89% | $3.66 |
| 2026-12-12 | DEN | low | `blend_obs_edge` | D-1_evening | 24° or above | YES | 0.14 | 44% | $1.49 |
| 2026-12-12 | DEN | high | `blend_obs_edge` | D0_morning | 36° to 37° | NO | 0.43 | 67% | $4.48 |
| 2026-12-12 | DEN | low | `blend_obs_edge` | D0_morning | 22° to 23° | YES | 0.17 | 36% | $1.80 |
| 2026-12-12 | DEN | low | `blend_safe_no` | D-1_evening | 15° or below | NO | 0.95 | 99% | $9.54 |
| 2026-12-12 | DEN | low | `blend_safe_no` | D-1_evening | 16° to 17° | NO | 0.95 | 97% | $9.54 |
| 2026-12-12 | DEN | low | `blend_safe_no` | D0_morning | 15° or below | NO | 0.87 | 100% | $8.78 |
| 2026-12-12 | DEN | low | `blend_safe_no` | D0_morning | 16° to 17° | NO | 0.85 | 98% | $8.59 |
| 2026-12-12 | DEN | high | `calib_edge` | D0_morning | 36° to 37° | NO | 0.32 | 48% | $3.36 |
| 2026-12-12 | DEN | low | `calib_edge` | D0_morning | 22° to 23° | YES | 0.17 | 26% | $1.80 |
| 2026-12-12 | DEN | high | `fade_blend_edge` | D0_morning | 36° to 37° | YES | 0.69 | 69% | $7.05 |
| 2026-12-12 | DEN | low | `fade_blend_edge` | D0_morning | 22° to 23° | NO | 0.88 | 36% | $8.88 |
| 2026-12-12 | DEN | high | `fade_nws_edge` | D0_morning | 36° to 37° | YES | 0.69 | 85% | $7.05 |
| 2026-12-12 | DEN | low | `fade_nws_edge` | D0_morning | 24° or above | NO | 0.95 | 51% | $9.54 |
| 2026-12-12 | DEN | high | `market_favorite` | D-1_evening | 36° to 37° | YES | 0.66 | - | $6.76 |
| 2026-12-12 | DEN | low | `market_favorite` | D-1_evening | 20° to 21° | YES | 0.28 | - | $2.95 |
| 2026-12-12 | DEN | high | `market_favorite` | D0_morning | 36° to 37° | YES | 0.58 | - | $5.98 |
| 2026-12-12 | DEN | low | `market_favorite` | D0_morning | 20° to 21° | YES | 0.31 | - | $3.25 |
| 2026-12-12 | DEN | high | `market_safe_no` | D-1_evening | 38° or above | NO | 0.96 | - | $9.63 |
| 2026-12-12 | DEN | low | `market_safe_no` | D-1_evening | 15° or below | NO | 0.95 | - | $9.54 |
| 2026-12-12 | DEN | low | `market_safe_no` | D-1_evening | 16° to 17° | NO | 0.95 | - | $9.54 |
| 2026-12-12 | DEN | low | `market_safe_no` | D0_morning | 24° or above | NO | 0.94 | - | $9.44 |
| 2026-12-12 | DEN | high | `market_safe_no_97` | D0_morning | 32° to 33° | NO | 0.99 | - | $9.91 |
| 2026-12-12 | DEN | high | `market_safe_no_97` | D0_morning | 38° or above | NO | 0.99 | - | $9.91 |
| 2026-12-12 | DEN | high | `nws_edge` | D-1_evening | 36° to 37° | NO | 0.35 | 96% | $3.66 |
| 2026-12-12 | DEN | low | `nws_edge` | D-1_evening | 24° or above | YES | 0.14 | 72% | $1.49 |
| 2026-12-12 | DEN | high | `nws_edge` | D0_morning | 36° to 37° | NO | 0.43 | 85% | $4.48 |
| 2026-12-12 | DEN | low | `nws_edge` | D0_morning | 24° or above | YES | 0.15 | 51% | $1.59 |
| 2026-12-12 | EWR | low | `blend_maker` | D-1_evening | 36° to 37° | NO | 0.49 | 74% | $0.00 |
| 2026-12-12 | EWR | high | `blend_maker` | D0_morning | 49° to 50° | NO | 0.18 | 64% | $0.00 |
| 2026-12-12 | EWR | low | `blend_maker` | D0_morning | 38° or above | NO | 0.07 | 84% | $0.00 |
| 2026-12-12 | LAS | high | `blend_edge` | D-1_evening | 53° to 54° | NO | 0.35 | 76% | $3.66 |
| 2026-12-12 | LAS | low | `blend_edge` | D-1_evening | 40° to 41° | NO | 0.54 | 80% | $5.58 |
| 2026-12-12 | LAS | high | `blend_edge` | D0_morning | 53° to 54° | NO | 0.42 | 72% | $4.38 |
| 2026-12-12 | LAS | low | `blend_edge` | D0_morning | 42° to 43° | NO | 0.38 | 78% | $3.97 |
| 2026-12-12 | LAS | high | `blend_maker` | D-1_evening | 53° to 54° | NO | 0.33 | 77% | $0.00 |
| 2026-12-12 | LAS | low | `blend_maker` | D-1_evening | 40° to 41° | NO | 0.46 | 74% | $0.00 |
| 2026-12-12 | LAS | high | `blend_maker` | D0_morning | 53° to 54° | NO | 0.41 | 72% | $4.15 |
| 2026-12-12 | LAS | low | `blend_maker` | D0_morning | 42° to 43° | NO | 0.05 | 76% | $0.51 |
| 2026-12-12 | LAS | high | `blend_obs_edge` | D-1_evening | 53° to 54° | NO | 0.35 | 76% | $3.66 |
| 2026-12-12 | LAS | low | `blend_obs_edge` | D-1_evening | 40° to 41° | NO | 0.54 | 80% | $5.58 |
| 2026-12-12 | LAS | high | `blend_obs_edge` | D0_morning | 53° to 54° | NO | 0.42 | 72% | $4.38 |
| 2026-12-12 | LAS | low | `blend_obs_edge` | D0_morning | 42° to 43° | NO | 0.38 | 76% | $3.97 |
| 2026-12-12 | LAS | high | `calib_edge` | D0_morning | 53° to 54° | NO | 0.40 | 56% | $4.17 |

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
| kalshi | 3 | 2026-12-13 | 38268 |
| forecasts | 3 | 2026-12-13 | 4172 |
| obs | 3 | 2026-12-13 | 377 |

Kalshi temperature series seen: 126. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8297. Settled Kalshi markets stored: 1932.
