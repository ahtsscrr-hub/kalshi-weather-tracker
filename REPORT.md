# Kalshi weather paper-trading report
_Updated 2026-12-19 14:12 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.36 on $69.64 put in across 42 settled bets (+0.5% ± 22%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 680 | 429 | 63% | $4,372.54 | $4,290.00 | -$82.54 | -1.9% ± 3% | 111 ($687.92) |
| `market_safe_no` | 529 | 493 | 93% | $5,014.45 | $4,930.00 | -$84.45 | -1.7% ± 1% | 88 ($835.87) |
| `market_safe_no_97` | 567 | 557 | 98% | $5,584.32 | $5,570.00 | -$14.32 | -0.3% ± 1% | 130 ($1,280.11) |
| `longshot_no` | 40 | 39 | 98% | $390.98 | $390.00 | -$0.98 | -0.3% ± 3% | 155 ($1,514.96) |
| `nws_edge` | 693 | 177 | 26% | $2,224.04 | $1,770.00 | -$454.04 | -20.4% ± 7% | 114 ($396.83) |
| `blend_edge` | 681 | 160 | 23% | $2,125.13 | $1,600.00 | -$525.13 | -24.7% ± 14% | 110 ($389.62) |
| `blend_obs_edge` | 669 | 161 | 24% | $2,097.75 | $1,610.00 | -$487.75 | -23.3% ± 15% | 109 ($381.42) |
| `blend_safe_no` | 25 | 20 | 80% | $222.73 | $200.00 | -$22.73 | -10.2% ± 17% | 6 ($55.15) |
| `blend_maker` | 349 | 92 | 26% | $1,084.34 | $920.00 | -$164.34 | -15.2% ± 9% | 66 ($217.02) |
| `calib_edge` | 529 | 114 | 22% | $1,411.11 | $1,140.00 | -$271.11 | -19.2% ± 18% | 99 ($287.25) |
| `fade_nws_edge` | 502 | 347 | 69% | $3,558.53 | $3,470.00 | -$88.53 | -2.5% ± 3% | 101 ($698.11) |
| `fade_blend_edge` | 512 | 373 | 73% | $3,732.34 | $3,730.00 | -$2.34 | -0.1% ± 3% | 103 ($729.15) |
| `live_dead_no` | 12 | 11 | 92% | $103.07 | $110.00 | $6.93 | +6.7% ± 186% | 0 ($0.00) |
| `live_likely_yes` | 19 | 7 | 37% | $66.39 | $70.00 | $3.61 | +5.4% ± 121% | 0 ($0.00) |
| `ladder_arb` | 42 | 7 | 17% | $69.64 | $70.00 | $0.36 | +0.5% ± 22% | 12 ($59.92) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 319 | 93 | 29% | $1,194.88 | $930.00 | -$264.88 | -22.2% ± 6% | 61 ($247.63) |
| `blend_edge / D0_morning` | 362 | 67 | 19% | $930.25 | $670.00 | -$260.25 | -28.0% ± 26% | 49 ($141.99) |
| `blend_maker / D-1_evening` | 124 | 48 | 39% | $516.15 | $480.00 | -$36.15 | -7.0% ± 11% | 21 ($94.01) |
| `blend_maker / D0_morning` | 225 | 44 | 20% | $568.19 | $440.00 | -$128.19 | -22.6% ± 13% | 45 ($123.01) |
| `blend_obs_edge / D-1_evening` | 319 | 93 | 29% | $1,194.88 | $930.00 | -$264.88 | -22.2% ± 6% | 61 ($247.63) |
| `blend_obs_edge / D0_morning` | 350 | 68 | 19% | $902.87 | $680.00 | -$222.87 | -24.7% ± 27% | 48 ($133.79) |
| `blend_safe_no / D-1_evening` | 14 | 11 | 79% | $129.46 | $110.00 | -$19.46 | -15.0% ± 12% | 4 ($37.78) |
| `blend_safe_no / D0_morning` | 11 | 9 | 82% | $93.27 | $90.00 | -$3.27 | -3.5% ± 36% | 2 ($17.37) |
| `calib_edge / D-1_evening` | 238 | 60 | 25% | $769.68 | $600.00 | -$169.68 | -22.0% ± 6% | 54 ($183.91) |
| `calib_edge / D0_morning` | 291 | 54 | 19% | $641.43 | $540.00 | -$101.43 | -15.8% ± 33% | 45 ($103.34) |
| `fade_blend_edge / D-1_evening` | 249 | 170 | 68% | $1,665.59 | $1,700.00 | $34.41 | +2.1% ± 5% | 60 ($401.78) |
| `fade_blend_edge / D0_morning` | 263 | 203 | 77% | $2,066.75 | $2,030.00 | -$36.75 | -1.8% ± 4% | 43 ($327.37) |
| `fade_nws_edge / D-1_evening` | 243 | 161 | 66% | $1,577.71 | $1,610.00 | $32.29 | +2.0% ± 5% | 58 ($378.79) |
| `fade_nws_edge / D0_morning` | 259 | 186 | 72% | $1,980.82 | $1,860.00 | -$120.82 | -6.1% ± 4% | 43 ($319.32) |
| `ladder_arb / ladder` | 42 | 7 | 17% | $69.64 | $70.00 | $0.36 | +0.5% ± 22% | 12 ($59.92) |
| `live_dead_no / D0_live` | 12 | 11 | 92% | $103.07 | $110.00 | $6.93 | +6.7% ± 186% | 0 ($0.00) |
| `live_likely_yes / D0_live` | 19 | 7 | 37% | $66.39 | $70.00 | $3.61 | +5.4% ± 121% | 0 ($0.00) |
| `longshot_no / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 99 ($967.93) |
| `longshot_no / D0_morning` | 40 | 39 | 98% | $390.98 | $390.00 | -$0.98 | -0.3% ± 3% | 56 ($547.03) |
| `market_favorite / D-1_evening` | 335 | 196 | 59% | $1,887.28 | $1,960.00 | $72.72 | +3.9% ± 5% | 63 ($355.10) |
| `market_favorite / D0_morning` | 345 | 233 | 68% | $2,485.26 | $2,330.00 | -$155.26 | -6.2% ± 4% | 48 ($332.82) |
| `market_safe_no / D-1_evening` | 283 | 270 | 95% | $2,682.68 | $2,700.00 | $17.32 | +0.6% ± 1% | 55 ($522.59) |
| `market_safe_no / D0_morning` | 246 | 223 | 91% | $2,331.77 | $2,230.00 | -$101.77 | -4.4% ± 2% | 33 ($313.28) |
| `market_safe_no_97 / D-1_evening` | 308 | 302 | 98% | $3,033.11 | $3,020.00 | -$13.11 | -0.4% ± 1% | 85 ($836.68) |
| `market_safe_no_97 / D0_morning` | 259 | 255 | 98% | $2,551.21 | $2,550.00 | -$1.21 | -0.0% ± 1% | 45 ($443.43) |
| `nws_edge / D-1_evening` | 330 | 99 | 30% | $1,237.08 | $990.00 | -$247.08 | -20.0% ± 11% | 62 ($243.63) |
| `nws_edge / D0_morning` | 363 | 78 | 21% | $986.96 | $780.00 | -$206.96 | -21.0% ± 7% | 52 ($153.20) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $27.62 | $19.13 | $0.50 | -$59.96 | $6.61 | $42.82 | -$35.57 | -$40.72 | $25.55 | - | - | - | - | - | - | - | -$2.24 | $2.77 | $33.87 | -$6.35 | -$30.53 | $27.22 | $3.15 | -$31.54 | -$36.40 | -$1.04 | -$64.22 | -$13.25 | $3.53 | $10.05 | $36.46 |
| `market_safe_no` | $12.53 | -$56.04 | $10.90 | $0.02 | $10.33 | $1.99 | -$8.82 | -$10.10 | $2.22 | - | - | - | - | - | - | - | -$2.79 | $3.49 | $3.69 | $9.72 | -$17.62 | -$8.15 | $4.14 | -$11.34 | -$22.16 | $0.22 | -$13.91 | -$17.05 | $10.51 | $12.89 | $0.88 |
| `market_safe_no_97` | $2.61 | -$6.94 | $3.51 | -$7.57 | $3.60 | $4.77 | -$5.68 | -$6.22 | $3.87 | - | - | - | - | - | - | - | -$7.21 | $2.97 | $3.33 | $2.70 | -$15.05 | -$16.13 | $4.86 | $3.06 | $2.52 | $4.32 | $4.50 | -$5.68 | $2.70 | $1.98 | $4.86 |
| `longshot_no` | $0.45 | -$9.36 | $1.01 | $0.18 | $0.18 | $0.54 | - | $0.18 | $0.55 | - | - | - | - | - | - | - | - | - | $1.02 | $0.36 | $0.72 | $0.46 | $0.45 | $0.54 | - | - | $0.83 | $0.37 | - | - | $0.54 |
| `nws_edge` | -$43.89 | $20.34 | -$15.23 | $4.33 | -$34.80 | -$36.52 | $7.01 | $1.26 | -$6.14 | - | - | - | - | - | - | - | -$33.23 | -$23.98 | -$24.00 | -$23.94 | $23.65 | -$57.99 | -$41.28 | $1.95 | -$28.28 | -$24.83 | $35.95 | -$27.55 | -$30.12 | -$21.16 | -$75.59 |
| `blend_edge` | -$42.76 | $4.49 | -$28.98 | $12.13 | -$21.70 | -$33.53 | -$7.66 | $0.65 | -$31.76 | - | - | - | - | - | - | - | -$24.60 | -$30.35 | -$42.33 | -$15.16 | $35.23 | -$61.47 | -$39.56 | -$14.94 | -$12.96 | -$17.93 | $22.71 | -$36.53 | -$30.40 | -$26.41 | -$81.31 |
| `blend_obs_edge` | -$48.25 | $4.71 | -$28.77 | $12.13 | -$15.87 | -$38.43 | -$7.55 | $0.01 | -$31.65 | - | - | - | - | - | - | - | -$24.60 | -$30.35 | -$39.60 | -$10.49 | $36.67 | -$54.90 | -$35.57 | -$14.94 | -$12.96 | -$10.04 | $29.64 | -$36.53 | -$25.14 | -$26.30 | -$78.97 |
| `blend_safe_no` | $1.03 | -$8.53 | $0.74 | - | -$8.41 | $0.27 | $4.21 | -$9.44 | -$7.44 | - | - | - | - | - | - | - | - | $0.74 | - | $0.27 | - | -$0.83 | $2.52 | $0.27 | - | - | - | $1.87 | - | - | - |
| `blend_maker` | -$16.12 | -$24.26 | $15.84 | $5.98 | -$24.44 | -$24.41 | $12.75 | $11.74 | -$7.60 | - | - | - | - | - | - | - | -$1.14 | -$5.84 | -$28.79 | -$17.86 | $22.41 | -$47.77 | -$13.44 | -$10.09 | -$0.13 | $4.85 | $16.37 | $14.69 | -$25.76 | -$15.20 | -$6.12 |
| `calib_edge` | -$41.87 | $16.03 | -$24.04 | $20.32 | -$9.68 | -$31.73 | -$6.73 | $14.00 | $1.49 | - | - | - | - | - | - | - | -$0.62 | -$33.68 | -$43.97 | -$16.27 | $43.73 | -$43.80 | -$29.45 | -$6.36 | $8.78 | -$10.02 | $37.71 | -$16.95 | -$23.58 | -$10.27 | -$64.15 |
| `fade_nws_edge` | $19.21 | -$28.83 | -$3.90 | -$25.05 | $17.67 | $17.90 | -$22.73 | -$24.88 | -$4.76 | - | - | - | - | - | - | - | -$9.87 | $16.64 | $15.22 | $9.66 | -$58.33 | $33.23 | $14.88 | -$27.63 | -$0.10 | -$10.75 | -$53.72 | -$9.27 | $12.08 | $4.18 | $30.62 |
| `fade_blend_edge` | $18.24 | -$18.00 | $11.29 | -$33.49 | $10.11 | $18.07 | -$24.20 | -$25.18 | $11.62 | - | - | - | - | - | - | - | -$12.69 | $20.02 | $29.46 | $3.94 | -$59.74 | $38.69 | $19.64 | -$9.87 | -$14.59 | -$15.86 | -$28.76 | -$3.70 | $12.59 | $4.11 | $45.96 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $12.55 | - | - | - | $0.45 | - | - | - | $0.55 | - |
| `live_likely_yes` | - | -$3.27 | - | - | -$0.11 | - | -$0.22 | -$0.11 | -$0.11 | - | - | - | - | - | - | - | -$6.42 | - | -$1.49 | - | $0.82 | $11.72 | - | $1.60 | - | $1.31 | -$0.11 | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.12 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 791 | $4,942.50 | $117.96 | $308.75 (689 bets) | 64% | 63% | - | 8.6% |
| `market_safe_no` | 617 | $5,824.10 | $26.22 | $162.20 (534 bets) | 95% | 93% | - | 3.2% |
| `market_safe_no_97` | 697 | $6,852.70 | $11.73 | $95.60 | 98% | 98% | - | 1.6% |
| `longshot_no` | 195 | $1,901.70 | $4.24 | $25.00 | 98% | 98% | - | 1.5% |
| `nws_edge` | 807 | $2,520.90 | $99.97 | $189.50 (698 bets) | 32% | 26% | 68% | 11.5% |
| `blend_edge` | 791 | $2,417.40 | $97.35 | $186.15 (682 bets) | 32% | 23% | 61% | 11.7% |
| `blend_obs_edge` | 778 | $2,383.00 | $96.17 | $182.10 (669 bets) | 32% | 24% | 59% | 11.7% |
| `blend_safe_no` | 31 | $276.00 | $1.88 | $6.90 (18 bets) | 90% | 80% | 98% | 3.2% |
| `blend_maker` | 399 | $1,245.20 | $14.92 | -$143.20 | 32% | 26% | 66% | -10.3% |
| `calib_edge` | 628 | $1,628.50 | $69.86 | $114.95 | 27% | 22% | 39% | 11.3% |
| `fade_nws_edge` | 603 | $4,179.30 | $77.34 | $178.40 | 71% | 69% | 30% | 6.1% |
| `fade_blend_edge` | 615 | $4,386.10 | $75.39 | $175.25 | 73% | 73% | 38% | 5.7% |
| `live_dead_no` | 12 | $102.50 | $0.57 | $7.30 | 86% | 92% | 100% | 7.7% |
| `live_likely_yes` | 19 | $65.40 | $0.99 | $3.55 (16 bets) | 35% | 37% | - | 6.9% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 17% | - | 11.2% |

Maker orders: 737 placed, 399 filled, 322 expired unfilled, 16 still resting (fill rate 55% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.1 | +1.5 | +2.1 | +1.4 |
| CHI | +1.0 | +0.4 | +0.2 | -0.4 |
| MIA | +1.5 | +0.8 | +1.0 | +0.7 |
| AUS | +1.6 | +1.4 | -2.9 | -3.3 |
| DEN | +1.4 | +2.0 | -1.3 | -2.0 |
| LAX | +0.8 | +0.9 | +2.7 | +2.5 |
| PHL | +1.7 | +0.8 | +0.8 | -0.2 |
| HOU | +1.3 | +0.9 | -0.1 | -0.5 |
| DAL | +2.2 | +1.8 | +0.2 | -0.1 |
| PHX | +1.2 | +0.5 | +4.0 | +3.4 |
| SAN | +0.2 | -0.2 | -0.2 | -0.9 |
| SEA | +1.2 | +0.7 | +0.0 | +0.1 |
| SFO | +0.8 | +0.3 | +0.5 | +0.1 |
| ATL | +1.5 | +1.3 | +0.3 | -0.1 |
| BOS | +1.4 | +1.1 | +0.9 | +0.6 |
| DCA | +1.3 | +1.1 | +0.9 | +0.4 |
| LAS | +0.6 | +0.5 | +2.2 | +1.1 |
| MSP | +1.6 | +0.7 | +0.2 | +0.0 |
| MSY | +1.4 | +1.6 | -0.9 | -1.0 |
| OKC | +1.0 | +0.6 | -1.4 | -1.0 |
| SAT | +1.3 | +1.1 | -0.9 | -1.6 |
| EWR | +1.7 | +1.1 | +0.5 | +0.2 |
| SDF | +1.2 | +0.7 | -0.0 | -0.6 |
| TTN | +1.5 | +0.9 | -0.8 | -0.5 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 350 | 1.13 | -0.16 | 55% |
| blend_edge (bias-corrected) | D-1_evening | 350 | 1.77 | -0.14 | 37% |
| nws_hourly | D-1_evening | 350 | 1.84 | -0.14 | 19% |
| om_nbm | D-1_evening | 350 | 1.95 | -0.07 | 34% |
| nws_grid | D-1_evening | 350 | 2.30 | -0.39 | 17% |
| nws_text | D-1_evening | 350 | 2.30 | -0.39 | 17% |
| nws_edge (bias-corrected) | D-1_evening | 350 | 2.38 | +0.04 | 29% |
| om_icon | D-1_evening | 350 | 2.40 | +0.26 | 25% |
| om_best | D-1_evening | 350 | 2.54 | +0.66 | 25% |
| om_gfs | D-1_evening | 350 | 2.54 | +0.66 | 25% |
| om_hrrr | D-1_evening | 350 | 2.54 | +0.66 | 25% |
| om_ecmwf | D-1_evening | 350 | 2.86 | +0.44 | 19% |
| om_gem | D-1_evening | 350 | 3.52 | +2.40 | 24% |
| market (price-implied) | D0_morning | 384 | 0.87 | -0.03 | 70% |
| blend_edge (bias-corrected) | D0_morning | 384 | 1.56 | -0.00 | 44% |
| om_nbm | D0_morning | 384 | 1.91 | -0.48 | 37% |
| om_best | D0_morning | 384 | 2.07 | +0.61 | 30% |
| om_gfs | D0_morning | 384 | 2.07 | +0.61 | 30% |
| om_hrrr | D0_morning | 384 | 2.07 | +0.61 | 30% |
| nws_grid | D0_morning | 384 | 2.10 | -0.40 | 18% |
| nws_text | D0_morning | 384 | 2.10 | -0.41 | 18% |
| nws_edge (bias-corrected) | D0_morning | 384 | 2.11 | -0.15 | 32% |
| om_icon | D0_morning | 384 | 2.15 | +0.22 | 27% |
| om_ecmwf | D0_morning | 384 | 2.78 | +0.19 | 21% |
| om_gem | D0_morning | 384 | 3.25 | +2.34 | 24% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 2010 | 0.1271 | 0.0931 | market |
| `blend_edge` | D0_morning | 2214 | 0.1188 | 0.0676 | market |
| `blend_maker` | D-1_evening | 1926 | 0.1235 | 0.0937 | market |
| `blend_maker` | D0_morning | 1926 | 0.1089 | 0.0691 | market |
| `blend_obs_edge` | D-1_evening | 2010 | 0.1271 | 0.0931 | market |
| `blend_obs_edge` | D0_morning | 2214 | 0.1100 | 0.0676 | market |
| `blend_safe_no` | D-1_evening | 2010 | 0.1271 | 0.0931 | market |
| `blend_safe_no` | D0_morning | 2214 | 0.1100 | 0.0676 | market |
| `calib_edge` | D-1_evening | 1644 | 0.1035 | 0.0941 | market |
| `calib_edge` | D0_morning | 1926 | 0.0797 | 0.0687 | market |
| `fade_blend_edge` | D-1_evening | 1644 | 0.1233 | 0.0941 | market |
| `fade_blend_edge` | D0_morning | 1926 | 0.1177 | 0.0687 | market |
| `fade_nws_edge` | D-1_evening | 1644 | 0.1392 | 0.0941 | market |
| `fade_nws_edge` | D0_morning | 1926 | 0.1347 | 0.0687 | market |
| `nws_edge` | D-1_evening | 2010 | 0.1398 | 0.0931 | market |
| `nws_edge` | D0_morning | 2214 | 0.1329 | 0.0676 | market |

## Recent settled bets

| Day | City | High/low | Strategy | Window | Bucket | Side | Price | In | Out | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 26DEC17 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 43° or below | YES | 0.11 | $1.17 | $0.00 | lost |
| 26DEC17 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 44° to 45° | YES | 0.11 | $1.17 | $10.00 | won |
| 26DEC17 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 46° to 47° | YES | 0.47 | $4.88 | $0.00 | lost |
| 26DEC17 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 48° to 49° | YES | 0.15 | $1.59 | $0.00 | lost |
| 26DEC17 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 50° to 51° | YES | 0.04 | $0.43 | $0.00 | lost |
| 26DEC17 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 52° or above | YES | 0.06 | $0.64 | $0.00 | lost |
| 26DEC17 | KXHIGHTSATX | ladder | `ladder_arb` | ladder | 60° or below | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC17 | KXHIGHTSATX | ladder | `ladder_arb` | ladder | 61° to 62° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC17 | KXHIGHTSATX | ladder | `ladder_arb` | ladder | 63° to 64° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC17 | KXHIGHTSATX | ladder | `ladder_arb` | ladder | 65° to 66° | YES | 0.94 | $9.44 | $10.00 | won |
| 26DEC17 | KXHIGHTSATX | ladder | `ladder_arb` | ladder | 67° to 68° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC17 | KXHIGHTSATX | ladder | `ladder_arb` | ladder | 69° or above | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 31° or below | YES | 0.03 | $0.33 | $0.00 | lost |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 32° to 33° | YES | 0.06 | $0.64 | $0.00 | lost |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 34° to 35° | YES | 0.86 | $8.69 | $10.00 | won |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 36° to 37° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 38° to 39° | YES | 0.01 | $0.11 | $0.00 | lost |
| 26DEC16 | KXLOWTBOS | ladder | `ladder_arb` | ladder | 40° or above | YES | 0.01 | $0.11 | $0.00 | lost |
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
- `longshot_no`: Long-shot fade: buy NO on every bracket whose YES midpoint is under 10c (no model), at up to 99c.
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
| kalshi | 9 | 2026-12-19 | 28888 |
| forecasts | 9 | 2026-12-19 | 4363 |
| obs | 9 | 2026-12-19 | 350 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8443. Settled Kalshi markets stored: 3930.
