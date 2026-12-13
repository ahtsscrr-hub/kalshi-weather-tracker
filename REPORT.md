# Kalshi weather paper-trading report
_Updated 2026-12-13 15:07 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `market_favorite`**, -$15.03 on $815.03 put in across 125 settled bets (-1.8% ± 7%), not yet distinguishable from breaking even. Buy YES on the bucket the market likes most (baseline: trust the crowd).

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 125 | 80 | 64% | $815.03 | $800.00 | -$15.03 | -1.8% ± 7% | 115 ($731.95) |
| `market_safe_no` | 96 | 89 | 93% | $911.10 | $890.00 | -$21.10 | -2.3% ± 3% | 94 ($889.40) |
| `market_safe_no_97` | 27 | 27 | 100% | $266.22 | $270.00 | $3.78 | +1.4% ± 0% | 85 ($837.22) |
| `nws_edge` | 134 | 26 | 19% | $346.92 | $260.00 | -$86.92 | -25.1% ± 13% | 114 ($356.48) |
| `blend_edge` | 134 | 22 | 16% | $337.65 | $220.00 | -$117.65 | -34.8% ± 12% | 116 ($403.81) |
| `blend_obs_edge` | 132 | 22 | 17% | $327.20 | $220.00 | -$107.20 | -32.8% ± 12% | 114 ($411.39) |
| `blend_safe_no` | 13 | 11 | 85% | $118.99 | $110.00 | -$8.99 | -7.6% ± 12% | 7 ($55.37) |
| `blend_maker` | 41 | 10 | 24% | $150.73 | $100.00 | -$50.73 | -33.7% ± 16% | 70 ($216.10) |
| `calib_edge` | 34 | 5 | 15% | $73.59 | $50.00 | -$23.59 | -32.1% ± 16% | 97 ($274.53) |
| `fade_nws_edge` | 26 | 19 | 73% | $198.46 | $190.00 | -$8.46 | -4.3% ± 12% | 83 ($593.37) |
| `fade_blend_edge` | 26 | 21 | 81% | $193.38 | $210.00 | $16.62 | +8.6% ± 13% | 92 ($651.26) |
| `live_dead_no` | 0 | - | - | $0.00 | $0.00 | $0.00 | - | 0 |
| `live_likely_yes` | 3 | 1 | 33% | $9.29 | $10.00 | $0.71 | +7.6% ± 37% | 1 ($8.69) |
| `ladder_arb` | 18 | 3 | 17% | $29.91 | $30.00 | $0.09 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 50 | 12 | 24% | $135.46 | $120.00 | -$15.46 | -11.4% ± 13% | 58 ($235.57) |
| `blend_edge / D0_morning` | 84 | 10 | 12% | $202.19 | $100.00 | -$102.19 | -50.5% ± 18% | 58 ($168.24) |
| `blend_maker / D-1_evening` | 17 | 7 | 41% | $76.02 | $70.00 | -$6.02 | -7.9% ± 29% | 18 ($79.12) |
| `blend_maker / D0_morning` | 24 | 3 | 12% | $74.71 | $30.00 | -$44.71 | -59.8% ± 16% | 52 ($136.98) |
| `blend_obs_edge / D-1_evening` | 50 | 12 | 24% | $135.46 | $120.00 | -$15.46 | -11.4% ± 13% | 58 ($235.57) |
| `blend_obs_edge / D0_morning` | 82 | 10 | 12% | $191.74 | $100.00 | -$91.74 | -47.8% ± 19% | 56 ($175.82) |
| `blend_safe_no / D-1_evening` | 7 | 6 | 86% | $64.59 | $60.00 | -$4.59 | -7.1% ± 16% | 3 ($26.52) |
| `blend_safe_no / D0_morning` | 6 | 5 | 83% | $54.40 | $50.00 | -$4.40 | -8.1% ± 19% | 4 ($28.85) |
| `calib_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 43 ($138.45) |
| `calib_edge / D0_morning` | 34 | 5 | 15% | $73.59 | $50.00 | -$23.59 | -32.1% ± 16% | 54 ($136.08) |
| `fade_blend_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 43 ($273.44) |
| `fade_blend_edge / D0_morning` | 26 | 21 | 81% | $193.38 | $210.00 | $16.62 | +8.6% ± 13% | 49 ($377.82) |
| `fade_nws_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 39 ($255.08) |
| `fade_nws_edge / D0_morning` | 26 | 19 | 73% | $198.46 | $190.00 | -$8.46 | -4.3% ± 12% | 44 ($338.29) |
| `ladder_arb / ladder` | 18 | 3 | 17% | $29.91 | $30.00 | $0.09 | +0.3% ± 19% | 0 ($0.00) |
| `live_likely_yes / D0_live` | 3 | 1 | 33% | $9.29 | $10.00 | $0.71 | +7.6% ± 37% | 1 ($8.69) |
| `market_favorite / D-1_evening` | 51 | 26 | 51% | $282.70 | $260.00 | -$22.70 | -8.0% ± 14% | 59 ($333.16) |
| `market_favorite / D0_morning` | 74 | 54 | 73% | $532.33 | $540.00 | $7.67 | +1.4% ± 8% | 56 ($398.79) |
| `market_safe_no / D-1_evening` | 42 | 40 | 95% | $398.74 | $400.00 | $1.26 | +0.3% ± 4% | 50 ($473.00) |
| `market_safe_no / D0_morning` | 54 | 49 | 91% | $512.36 | $490.00 | -$22.36 | -4.4% ± 4% | 44 ($416.40) |
| `market_safe_no_97 / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 43 ($423.61) |
| `market_safe_no_97 / D0_morning` | 27 | 27 | 100% | $266.22 | $270.00 | $3.78 | +1.4% ± 0% | 42 ($413.61) |
| `nws_edge / D-1_evening` | 50 | 15 | 30% | $161.94 | $150.00 | -$11.94 | -7.4% ± 15% | 57 ($198.92) |
| `nws_edge / D0_morning` | 84 | 11 | 13% | $184.98 | $110.00 | -$74.98 | -40.5% ± 19% | 57 ($157.56) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXLOWTATL | KXLOWTEWR | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $6.86 | -$1.56 | -$1.38 | -$3.31 | -$9.25 | -$3.78 | $20.27 | $2.48 | $9.91 | - | - | - | $1.88 | -$3.90 | -$0.75 | -$8.94 | $21.40 | $9.45 | -$17.37 | -$9.89 | -$2.96 | $4.52 | -$21.99 | -$2.36 | -$4.39 | -$5.96 | $5.99 |
| `market_safe_no` | $1.38 | -$18.99 | $2.49 | $1.86 | $2.58 | -$8.33 | $2.87 | $3.61 | $4.38 | - | - | - | $0.27 | $2.87 | $0.91 | $1.84 | $2.13 | $2.22 | $2.12 | $1.75 | -$18.44 | $1.76 | -$8.05 | -$6.94 | $1.01 | $1.30 | $2.30 |
| `market_safe_no_97` | $0.18 | $0.18 | - | $0.09 | $0.27 | $0.09 | $0.18 | $0.27 | $0.09 | - | - | - | - | - | $0.18 | $0.27 | $0.27 | $0.27 | $0.45 | - | $0.18 | - | $0.27 | - | - | - | $0.54 |
| `nws_edge` | -$6.69 | -$3.89 | -$10.87 | -$5.34 | $1.57 | $2.77 | -$13.37 | $1.03 | $2.09 | - | - | - | -$13.85 | -$4.83 | $9.49 | $2.41 | -$8.16 | -$11.55 | -$4.44 | -$8.37 | -$3.17 | -$2.79 | $12.74 | -$9.68 | $0.60 | $6.97 | -$19.59 |
| `blend_edge` | -$6.69 | -$7.48 | -$11.30 | -$11.07 | $1.57 | $2.77 | -$13.37 | -$7.00 | -$8.02 | - | - | - | -$5.91 | -$3.92 | -$3.18 | $2.41 | -$3.99 | -$10.41 | $1.09 | -$8.37 | -$3.17 | -$2.79 | $6.37 | -$13.52 | $0.60 | $1.50 | -$13.77 |
| `blend_obs_edge` | -$6.69 | -$7.37 | -$11.20 | -$11.07 | $1.57 | $2.77 | -$13.37 | -$7.00 | -$8.02 | - | - | - | -$5.91 | -$3.92 | -$0.45 | $2.41 | -$3.99 | -$5.32 | $1.09 | -$8.37 | -$3.17 | -$4.80 | $8.28 | -$13.63 | $5.86 | $1.50 | -$16.40 |
| `blend_safe_no` | - | -$9.73 | $0.74 | - | -$8.41 | - | $4.21 | - | - | - | - | - | - | - | - | $0.27 | - | - | $2.52 | - | - | - | - | $1.41 | - | - | - |
| `blend_maker` | -$9.52 | -$7.90 | $2.71 | $0.69 | -$9.30 | -$0.33 | -$8.80 | -$2.24 | $2.95 | - | - | - | - | - | -$9.81 | -$2.94 | -$5.95 | -$13.65 | $11.40 | -$4.76 | $4.52 | - | $5.55 | -$1.22 | - | - | -$2.13 |
| `calib_edge` | $3.32 | -$4.07 | -$7.62 | -$4.90 | -$4.81 | -$2.13 | -$3.36 | -$2.74 | -$0.11 | - | - | - | - | - | -$5.09 | -$2.23 | -$0.54 | -$5.13 | $5.81 | -$3.98 | $6.72 | - | $5.70 | $4.21 | - | - | -$2.64 |
| `fade_nws_edge` | -$4.17 | $3.43 | $6.39 | $4.21 | $3.80 | $1.49 | $2.95 | -$5.36 | $0.56 | - | - | - | - | - | $0.65 | $1.31 | -$5.08 | $3.83 | -$6.57 | $3.04 | -$7.55 | - | -$6.47 | -$5.38 | - | - | $0.46 |
| `fade_blend_edge` | -$4.17 | $3.43 | $6.39 | $4.21 | $3.80 | $4.46 | $2.95 | $1.60 | $5.93 | - | - | - | - | - | $4.52 | $1.31 | $0.27 | $4.39 | -$6.57 | $3.04 | -$7.55 | - | -$6.47 | -$5.38 | - | - | $0.46 |
| `live_dead_no` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `live_likely_yes` | - | -$0.11 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$0.11 | $0.93 | - | - | - | - | - | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.06 | $0.01 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 240 | $1,511.60 | $35.38 | $73.35 (138 bets) | 64% | 64% | - | 7.2% |
| `market_safe_no` | 190 | $1,792.40 | $8.10 | $42.95 (107 bets) | 95% | 93% | - | 2.8% |
| `market_safe_no_97` | 112 | $1,101.60 | $1.84 | $16.40 | 99% | 100% | - | 1.7% |
| `nws_edge` | 248 | $675.50 | $27.90 | $36.40 (139 bets) | 28% | 19% | 65% | 9.5% |
| `blend_edge` | 250 | $712.70 | $28.76 | $40.70 (141 bets) | 30% | 16% | 63% | 9.7% |
| `blend_obs_edge` | 246 | $709.80 | $28.79 | $42.95 (137 bets) | 30% | 17% | 62% | 10.1% |
| `blend_safe_no` | 20 | $173.00 | $1.36 | $4.80 (7 bets) | 87% | 85% | 98% | 3.6% |
| `blend_maker` | 87 | $299.90 | $3.50 | -$32.25 | 35% | 24% | 70% | -9.6% |
| `calib_edge` | 131 | $333.90 | $14.22 | $23.15 | 27% | 15% | 40% | 11.2% |
| `fade_nws_edge` | 109 | $778.50 | $13.33 | $30.80 | 73% | 73% | 43% | 5.7% |
| `fade_blend_edge` | 118 | $829.90 | $14.74 | $34.35 | 72% | 81% | 42% | 5.9% |
| `live_likely_yes` | 4 | $17.80 | $0.18 | $0.15 (1 bets) | 45% | 33% | - | 1.9% |
| `ladder_arb` | 18 | $28.80 | $1.11 | $2.95 | 17% | 17% | - | 14.1% |

Maker orders: 186 placed, 87 filled, 75 expired unfilled, 24 still resting (fill rate 54% of decided orders).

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
| `blend_edge` | D-1_evening | 306 | 0.1472 | 0.0930 | market |
| `blend_edge` | D0_morning | 510 | 0.1235 | 0.0590 | market |
| `blend_maker` | D-1_evening | 222 | 0.1256 | 0.0985 | market |
| `blend_maker` | D0_morning | 222 | 0.1111 | 0.0609 | market |
| `blend_obs_edge` | D-1_evening | 306 | 0.1472 | 0.0930 | market |
| `blend_obs_edge` | D0_morning | 510 | 0.1148 | 0.0590 | market |
| `blend_safe_no` | D-1_evening | 306 | 0.1472 | 0.0930 | market |
| `blend_safe_no` | D0_morning | 510 | 0.1148 | 0.0590 | market |
| `calib_edge` | D0_morning | 222 | 0.0727 | 0.0566 | market |
| `fade_blend_edge` | D0_morning | 222 | 0.1201 | 0.0566 | market |
| `fade_nws_edge` | D0_morning | 222 | 0.1333 | 0.0566 | market |
| `nws_edge` | D-1_evening | 306 | 0.1470 | 0.0930 | market |
| `nws_edge` | D0_morning | 510 | 0.1263 | 0.0590 | market |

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
| 2026-12-12 | LAS | low | `calib_edge` | D0_morning | 42° to 43° | NO | 0.05 | 41% | $0.54 |
| 2026-12-12 | LAS | high | `fade_blend_edge` | D0_morning | 53° to 54° | YES | 0.61 | 72% | $6.27 |
| 2026-12-12 | LAS | low | `fade_blend_edge` | D0_morning | 42° to 43° | YES | 0.99 | 80% | $9.91 |
| 2026-12-12 | LAS | high | `fade_nws_edge` | D0_morning | 53° to 54° | YES | 0.61 | 74% | $6.27 |
| 2026-12-12 | LAS | low | `fade_nws_edge` | D0_morning | 42° to 43° | YES | 0.99 | 66% | $9.91 |
| 2026-12-12 | LAS | low | `live_likely_yes` | D0_live | 42° to 43° | YES | 0.86 | - | $8.69 |
| 2026-12-12 | LAS | high | `market_favorite` | D-1_evening | 53° to 54° | YES | 0.66 | - | $6.76 |
| 2026-12-12 | LAS | low | `market_favorite` | D-1_evening | 40° to 41° | YES | 0.57 | - | $5.88 |
| 2026-12-12 | LAS | high | `market_favorite` | D0_morning | 53° to 54° | YES | 0.59 | - | $6.07 |
| 2026-12-12 | LAS | low | `market_favorite` | D0_morning | 42° to 43° | YES | 0.95 | - | $9.54 |
| 2026-12-12 | LAS | high | `market_safe_no` | D-1_evening | 57° to 58° | NO | 0.97 | - | $9.73 |
| 2026-12-12 | LAS | low | `market_safe_no` | D-1_evening | 38° to 39° | NO | 0.90 | - | $9.07 |
| 2026-12-12 | LAS | low | `market_safe_no` | D0_morning | 40° to 41° | NO | 0.96 | - | $9.63 |
| 2026-12-12 | LAS | high | `market_safe_no_97` | D0_morning | 57° to 58° | NO | 0.97 | - | $9.73 |
| 2026-12-12 | LAS | low | `market_safe_no_97` | D0_morning | 38° to 39° | NO | 0.99 | - | $9.91 |
| 2026-12-12 | LAS | low | `market_safe_no_97` | D0_morning | 40° to 41° | NO | 0.98 | - | $9.82 |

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
| kalshi | 3 | 2026-12-13 | 41437 |
| forecasts | 3 | 2026-12-13 | 4476 |
| obs | 3 | 2026-12-13 | 405 |

Kalshi temperature series seen: 126. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8299. Settled Kalshi markets stored: 1950.
