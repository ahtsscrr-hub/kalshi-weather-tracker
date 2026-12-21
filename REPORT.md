# Kalshi weather paper-trading report
_Updated 2026-12-21 15:09 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 875 | 547 | 63% | $5,643.44 | $5,470.00 | -$173.44 | -3.1% ± 3% | 116 ($722.19) |
| `market_safe_no` | 675 | 627 | 93% | $6,400.76 | $6,270.00 | -$130.76 | -2.0% ± 1% | 100 ($949.55) |
| `market_safe_no_97` | 782 | 767 | 98% | $7,701.47 | $7,670.00 | -$31.47 | -0.4% ± 0% | 124 ($1,220.74) |
| `longshot_no` | 301 | 292 | 97% | $2,942.61 | $2,920.00 | -$22.61 | -0.8% ± 1% | 165 ($1,609.50) |
| `nws_edge` | 891 | 236 | 26% | $2,927.27 | $2,360.00 | -$567.27 | -19.4% ± 5% | 117 ($399.54) |
| `blend_edge` | 869 | 212 | 24% | $2,772.97 | $2,120.00 | -$652.97 | -23.5% ± 12% | 111 ($352.90) |
| `blend_obs_edge` | 853 | 212 | 25% | $2,732.73 | $2,120.00 | -$612.73 | -22.4% ± 12% | 110 ($346.95) |
| `blend_safe_no` | 30 | 23 | 77% | $266.81 | $230.00 | -$36.81 | -13.8% ± 15% | 6 ($48.50) |
| `blend_maker` | 461 | 121 | 26% | $1,444.20 | $1,210.00 | -$234.20 | -16.2% ± 7% | 52 ($161.14) |
| `calib_edge` | 694 | 148 | 21% | $1,886.60 | $1,480.00 | -$406.60 | -21.6% ± 14% | 99 ($277.29) |
| `fade_nws_edge` | 683 | 469 | 69% | $4,826.00 | $4,690.00 | -$136.00 | -2.8% ± 3% | 104 ($736.24) |
| `fade_blend_edge` | 687 | 496 | 72% | $4,980.66 | $4,960.00 | -$20.66 | -0.4% ± 3% | 102 ($754.31) |
| `live_dead_no` | 14 | 13 | 93% | $122.24 | $130.00 | $7.76 | +6.3% ± 159% | 0 ($0.00) |
| `live_likely_yes` | 23 | 8 | 35% | $75.46 | $80.00 | $4.54 | +6.0% ± 100% | 1 ($7.05) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 415 | 124 | 30% | $1,595.09 | $1,240.00 | -$355.09 | -22.3% ± 8% | 54 ($195.98) |
| `blend_edge / D0_morning` | 454 | 88 | 19% | $1,177.88 | $880.00 | -$297.88 | -25.3% ± 21% | 57 ($156.92) |
| `blend_maker / D-1_evening` | 163 | 61 | 37% | $677.82 | $610.00 | -$67.82 | -10.0% ± 10% | 11 ($49.44) |
| `blend_maker / D0_morning` | 298 | 60 | 20% | $766.38 | $600.00 | -$166.38 | -21.7% ± 10% | 41 ($111.70) |
| `blend_obs_edge / D-1_evening` | 415 | 124 | 30% | $1,595.09 | $1,240.00 | -$355.09 | -22.3% ± 8% | 54 ($195.98) |
| `blend_obs_edge / D0_morning` | 438 | 88 | 20% | $1,137.64 | $880.00 | -$257.64 | -22.6% ± 22% | 56 ($150.97) |
| `blend_safe_no / D-1_evening` | 17 | 12 | 71% | $155.70 | $120.00 | -$35.70 | -22.9% ± 12% | 3 ($25.45) |
| `blend_safe_no / D0_morning` | 13 | 11 | 85% | $111.11 | $110.00 | -$1.11 | -1.0% ± 30% | 3 ($23.05) |
| `calib_edge / D-1_evening` | 320 | 82 | 26% | $1,063.96 | $820.00 | -$243.96 | -22.9% ± 9% | 46 ($143.96) |
| `calib_edge / D0_morning` | 374 | 66 | 18% | $822.64 | $660.00 | -$162.64 | -19.8% ± 26% | 53 ($133.33) |
| `fade_blend_edge / D-1_evening` | 344 | 234 | 68% | $2,287.29 | $2,340.00 | $52.71 | +2.3% ± 4% | 50 ($346.10) |
| `fade_blend_edge / D0_morning` | 343 | 262 | 76% | $2,693.37 | $2,620.00 | -$73.37 | -2.7% ± 3% | 52 ($408.21) |
| `fade_nws_edge / D-1_evening` | 339 | 222 | 65% | $2,197.61 | $2,220.00 | $22.39 | +1.0% ± 4% | 52 ($340.98) |
| `fade_nws_edge / D0_morning` | 344 | 247 | 72% | $2,628.39 | $2,470.00 | -$158.39 | -6.0% ± 3% | 52 ($395.26) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 14 | 13 | 93% | $122.24 | $130.00 | $7.76 | +6.3% ± 159% | 0 ($0.00) |
| `live_likely_yes / D0_live` | 23 | 8 | 35% | $75.46 | $80.00 | $4.54 | +6.0% ± 100% | 1 ($7.05) |
| `longshot_no / D-1_evening` | 155 | 150 | 97% | $1,515.04 | $1,500.00 | -$15.04 | -1.0% ± 1% | 93 ($905.66) |
| `longshot_no / D0_morning` | 146 | 142 | 97% | $1,427.57 | $1,420.00 | -$7.57 | -0.5% ± 1% | 72 ($703.84) |
| `market_favorite / D-1_evening` | 435 | 252 | 58% | $2,458.65 | $2,520.00 | $61.35 | +2.5% ± 4% | 59 ($328.44) |
| `market_favorite / D0_morning` | 440 | 295 | 67% | $3,184.79 | $2,950.00 | -$234.79 | -7.4% ± 3% | 57 ($393.75) |
| `market_safe_no / D-1_evening` | 366 | 349 | 95% | $3,469.61 | $3,490.00 | $20.39 | +0.6% ± 1% | 60 ($570.15) |
| `market_safe_no / D0_morning` | 309 | 278 | 90% | $2,931.15 | $2,780.00 | -$151.15 | -5.2% ± 2% | 40 ($379.40) |
| `market_safe_no_97 / D-1_evening` | 435 | 425 | 98% | $4,283.94 | $4,250.00 | -$33.94 | -0.8% ± 1% | 65 ($639.47) |
| `market_safe_no_97 / D0_morning` | 347 | 342 | 99% | $3,417.53 | $3,420.00 | $2.47 | +0.1% ± 1% | 59 ($581.27) |
| `nws_edge / D-1_evening` | 429 | 134 | 31% | $1,647.49 | $1,340.00 | -$307.49 | -18.7% ± 9% | 58 ($225.21) |
| `nws_edge / D0_morning` | 462 | 102 | 22% | $1,279.78 | $1,020.00 | -$259.78 | -20.3% ± 6% | 59 ($174.33) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $31.87 | $23.69 | -$19.41 | -$51.68 | -$6.40 | $45.55 | -$50.90 | -$42.31 | $11.16 | - | - | - | - | - | - | - | -$20.73 | -$16.58 | $27.88 | -$20.49 | -$39.57 | $32.58 | $8.15 | -$50.47 | -$20.12 | $5.77 | -$62.23 | -$17.10 | $15.36 | $15.07 | $27.47 |
| `market_safe_no` | $15.66 | -$52.89 | $14.41 | $1.39 | $4.58 | $5.23 | -$6.16 | -$16.69 | $5.36 | - | - | - | - | - | - | - | $0.25 | $6.28 | -$13.63 | $2.94 | -$14.37 | -$5.29 | -$10.31 | -$20.05 | -$17.73 | $2.15 | -$28.25 | -$23.71 | $12.81 | $14.08 | -$6.82 |
| `market_safe_no_97` | $3.69 | -$5.50 | $5.22 | -$6.04 | -$4.51 | $5.67 | -$13.25 | -$5.14 | $4.68 | - | - | - | - | - | - | - | -$5.86 | $3.78 | -$24.96 | $4.05 | -$14.06 | -$14.51 | $6.48 | $4.23 | $4.86 | $5.49 | $5.58 | -$4.42 | $4.05 | $2.88 | $6.12 |
| `longshot_no` | $4.39 | -$6.81 | $3.46 | $2.17 | -$6.26 | $2.36 | -$7.28 | $1.63 | $2.65 | - | - | - | - | - | - | - | $2.84 | $1.73 | -$25.13 | -$6.72 | $2.74 | $2.45 | -$6.63 | $2.08 | $2.82 | $1.82 | -$5.12 | $2.47 | $2.28 | $1.46 | $1.99 |
| `nws_edge` | -$69.75 | $14.48 | -$13.12 | -$9.27 | -$22.49 | -$44.42 | $18.69 | -$7.62 | $4.98 | - | - | - | - | - | - | - | -$31.64 | -$24.42 | -$11.70 | -$11.91 | $27.66 | -$73.29 | -$50.20 | $12.42 | -$39.30 | -$64.96 | $15.84 | -$41.91 | -$39.76 | -$25.07 | -$80.51 |
| `blend_edge` | -$58.27 | -$5.54 | -$37.10 | $3.52 | -$9.39 | -$41.43 | -$13.71 | -$8.95 | -$20.64 | - | - | - | - | - | - | - | -$23.01 | -$33.85 | -$30.03 | -$10.41 | $28.66 | -$76.77 | -$48.48 | -$7.39 | -$23.98 | -$30.52 | $9.11 | -$52.10 | -$49.00 | -$17.62 | -$96.07 |
| `blend_obs_edge` | -$61.57 | -$5.32 | -$36.89 | $3.52 | -$1.97 | -$46.33 | -$13.49 | -$9.59 | -$20.53 | - | - | - | - | - | - | - | -$23.01 | -$38.61 | -$28.68 | -$5.74 | $30.10 | -$66.93 | -$49.36 | -$7.39 | -$23.98 | -$22.52 | $17.71 | -$52.10 | -$43.74 | -$17.51 | -$88.80 |
| `blend_safe_no` | $1.03 | -$17.50 | $0.74 | - | -$8.41 | $0.27 | $4.48 | -$9.44 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | $0.37 | $0.27 | - | -$0.83 | $2.52 | $0.27 | - | - | - | $3.66 | - | - | - |
| `blend_maker` | -$28.99 | -$27.60 | $10.96 | $2.51 | -$18.81 | -$12.91 | $7.06 | -$3.44 | $4.99 | - | - | - | - | - | - | - | $9.02 | $7.85 | -$36.71 | -$19.35 | $23.40 | -$48.83 | -$30.83 | -$4.98 | -$15.96 | -$9.81 | $6.04 | $6.49 | -$24.47 | -$13.17 | -$16.66 |
| `calib_edge` | -$55.19 | $13.73 | -$30.57 | $11.71 | $3.50 | -$39.63 | -$11.57 | $2.17 | $7.65 | - | - | - | - | - | - | - | $0.97 | -$35.40 | -$34.45 | -$11.52 | $32.13 | -$52.77 | -$45.80 | -$16.84 | -$2.24 | -$22.29 | $32.57 | -$31.98 | -$33.69 | -$4.66 | -$82.43 |
| `fade_nws_edge` | $34.25 | -$30.62 | -$11.49 | -$16.77 | $0.31 | $19.70 | -$42.18 | -$22.17 | -$20.47 | - | - | - | - | - | - | - | -$17.17 | $13.57 | -$2.22 | -$7.54 | -$72.49 | $43.46 | $15.33 | -$46.56 | $4.74 | $19.17 | -$43.92 | $0.44 | $16.13 | -$0.68 | $31.18 |
| `fade_blend_edge` | $27.23 | -$15.81 | $14.60 | -$30.06 | -$7.25 | $19.87 | -$26.01 | -$20.18 | -$4.09 | - | - | - | - | - | - | - | -$19.99 | $16.09 | $12.02 | -$4.47 | -$62.39 | $48.92 | $20.09 | -$24.72 | -$9.75 | -$9.23 | -$23.23 | $7.83 | $23.68 | -$11.44 | $57.63 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.27 | - | - | $0.45 | - | - | - | $0.55 | - |
| `live_likely_yes` | - | -$3.38 | - | - | -$0.11 | - | $0.82 | -$0.11 | -$0.11 | - | - | - | - | - | - | - | -$6.42 | - | -$1.49 | - | $0.82 | $11.72 | - | $1.60 | - | $1.31 | -$0.11 | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 991 | $6,218.90 | $146.73 | $401.60 (889 bets) | 64% | 63% | - | 8.8% |
| `market_safe_no` | 775 | $7,317.50 | $32.81 | $214.70 (692 bets) | 95% | 93% | - | 3.4% |
| `market_safe_no_97` | 906 | $8,906.90 | $15.31 | $131.15 | 98% | 98% | - | 1.6% |
| `longshot_no` | 466 | $4,541.80 | $10.31 | $67.90 | 98% | 97% | - | 1.7% |
| `nws_edge` | 1008 | $3,200.40 | $126.41 | $250.40 (899 bets) | 33% | 26% | 68% | 11.8% |
| `blend_edge` | 980 | $3,004.70 | $121.17 | $236.15 (871 bets) | 32% | 24% | 61% | 11.9% |
| `blend_obs_edge` | 963 | $2,960.10 | $119.58 | $230.80 (854 bets) | 32% | 25% | 59% | 11.8% |
| `blend_safe_no` | 36 | $312.80 | $2.51 | $8.05 (23 bets) | 88% | 77% | 98% | 3.4% |
| `blend_maker` | 496 | $1,542.50 | $18.49 | -$183.45 | 31% | 26% | 66% | -10.7% |
| `calib_edge` | 793 | $2,074.70 | $89.19 | $149.85 | 27% | 21% | 39% | 11.5% |
| `fade_nws_edge` | 787 | $5,461.60 | $100.64 | $237.50 | 71% | 69% | 29% | 6.2% |
| `fade_blend_edge` | 789 | $5,638.80 | $96.17 | $224.00 | 73% | 72% | 38% | 5.7% |
| `live_dead_no` | 14 | $121.60 | $0.64 | $7.45 | 87% | 93% | 100% | 6.7% |
| `live_likely_yes` | 24 | $81.20 | $1.31 | $4.60 (21 bets) | 34% | 35% | - | 7.3% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 937 placed, 496 filled, 424 expired unfilled, 17 still resting (fill rate 54% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.1 | +1.5 | +2.1 | +1.4 |
| CHI | +1.1 | +0.8 | +0.2 | -0.2 |
| MIA | +1.4 | +0.6 | +1.1 | +0.9 |
| AUS | +1.6 | +1.4 | -2.9 | -3.4 |
| DEN | +1.4 | +1.9 | -1.4 | -2.4 |
| LAX | +0.7 | +0.8 | +2.6 | +2.5 |
| PHL | +1.7 | +0.8 | +0.9 | -0.2 |
| HOU | +1.2 | +0.4 | +0.0 | -0.3 |
| DAL | +2.2 | +1.8 | +0.1 | -0.5 |
| PHX | +1.2 | +0.7 | +4.0 | +3.6 |
| SAN | +0.2 | -0.1 | -0.4 | -1.2 |
| SEA | +1.2 | +0.8 | -0.1 | -0.1 |
| SFO | +0.8 | +0.3 | +0.5 | +0.1 |
| ATL | +1.7 | +1.6 | +0.3 | -0.1 |
| BOS | +1.5 | +1.2 | +1.1 | +0.8 |
| DCA | +1.4 | +1.1 | +1.0 | +0.5 |
| LAS | +0.5 | +0.5 | +2.0 | +1.0 |
| MSP | +1.7 | +0.8 | +0.3 | +0.2 |
| MSY | +1.3 | +1.3 | -0.9 | -1.0 |
| OKC | +1.0 | +0.8 | -1.7 | -1.6 |
| SAT | +1.3 | +0.8 | -0.8 | -1.5 |
| EWR | +1.7 | +1.2 | +0.6 | +0.5 |
| SDF | +1.4 | +1.1 | -0.0 | -0.7 |
| TTN | +1.5 | +0.8 | -0.7 | -0.4 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 446 | 1.10 | -0.16 | 56% |
| blend_edge (bias-corrected) | D-1_evening | 446 | 1.74 | -0.17 | 38% |
| nws_hourly | D-1_evening | 446 | 1.86 | -0.11 | 17% |
| om_nbm | D-1_evening | 446 | 1.97 | -0.03 | 33% |
| nws_grid | D-1_evening | 446 | 2.21 | -0.32 | 16% |
| nws_text | D-1_evening | 446 | 2.21 | -0.32 | 16% |
| nws_edge (bias-corrected) | D-1_evening | 446 | 2.31 | +0.11 | 29% |
| om_icon | D-1_evening | 446 | 2.40 | +0.28 | 26% |
| om_best | D-1_evening | 446 | 2.57 | +0.57 | 24% |
| om_gfs | D-1_evening | 446 | 2.57 | +0.57 | 24% |
| om_hrrr | D-1_evening | 446 | 2.57 | +0.57 | 24% |
| om_ecmwf | D-1_evening | 446 | 2.90 | +0.45 | 19% |
| om_gem | D-1_evening | 446 | 3.55 | +2.51 | 24% |
| market (price-implied) | D0_morning | 480 | 0.86 | -0.02 | 70% |
| blend_edge (bias-corrected) | D0_morning | 480 | 1.53 | -0.01 | 45% |
| om_nbm | D0_morning | 480 | 1.90 | -0.53 | 39% |
| nws_grid | D0_morning | 480 | 2.07 | -0.39 | 19% |
| nws_text | D0_morning | 480 | 2.07 | -0.39 | 19% |
| nws_edge (bias-corrected) | D0_morning | 480 | 2.08 | -0.10 | 32% |
| om_best | D0_morning | 480 | 2.09 | +0.59 | 30% |
| om_gfs | D0_morning | 480 | 2.09 | +0.59 | 30% |
| om_hrrr | D0_morning | 480 | 2.09 | +0.59 | 30% |
| om_icon | D0_morning | 480 | 2.12 | +0.24 | 29% |
| om_ecmwf | D0_morning | 480 | 2.80 | +0.14 | 22% |
| om_gem | D0_morning | 480 | 3.25 | +2.35 | 25% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 2610 | 0.1260 | 0.0932 | market |
| `blend_edge` | D0_morning | 2814 | 0.1184 | 0.0683 | market |
| `blend_maker` | D-1_evening | 2526 | 0.1232 | 0.0936 | market |
| `blend_maker` | D0_morning | 2526 | 0.1085 | 0.0695 | market |
| `blend_obs_edge` | D-1_evening | 2610 | 0.1260 | 0.0932 | market |
| `blend_obs_edge` | D0_morning | 2814 | 0.1094 | 0.0683 | market |
| `blend_safe_no` | D-1_evening | 2610 | 0.1260 | 0.0932 | market |
| `blend_safe_no` | D0_morning | 2814 | 0.1094 | 0.0683 | market |
| `calib_edge` | D-1_evening | 2244 | 0.1033 | 0.0939 | market |
| `calib_edge` | D0_morning | 2526 | 0.0800 | 0.0693 | market |
| `fade_blend_edge` | D-1_evening | 2244 | 0.1231 | 0.0939 | market |
| `fade_blend_edge` | D0_morning | 2526 | 0.1175 | 0.0693 | market |
| `fade_nws_edge` | D-1_evening | 2244 | 0.1375 | 0.0939 | market |
| `fade_nws_edge` | D0_morning | 2526 | 0.1333 | 0.0693 | market |
| `nws_edge` | D-1_evening | 2610 | 0.1382 | 0.0932 | market |
| `nws_edge` | D0_morning | 2814 | 0.1320 | 0.0683 | market |

## Recent settled bets

| Day | City | High/low | Strategy | Window | Bucket | Side | Price | In | Out | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 43° or below | NO | 0.45 | $4.68 | $10.00 | won |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 44° to 45° | NO | 0.71 | $7.25 | $0.00 | lost |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 46° to 47° | NO | 0.86 | $8.69 | $10.00 | won |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 48° to 49° | NO | 0.97 | $9.73 | $10.00 | won |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 50° to 51° | NO | 0.98 | $9.82 | $10.00 | won |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 52° or above | NO | 0.98 | $9.82 | $10.00 | won |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 43° or below | YES | 0.24 | $2.53 | $0.00 | lost |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 44° to 45° | YES | 0.25 | $2.64 | $10.00 | won |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 46° to 47° | YES | 0.32 | $3.36 | $0.00 | lost |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 48° to 49° | YES | 0.08 | $0.86 | $0.00 | lost |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 50° to 51° | YES | 0.04 | $0.43 | $0.00 | lost |
| 26DEC18 | KXLOWTSAN | ladder | `ladder_arb` | ladder | 52° or above | YES | 0.01 | $0.11 | $0.00 | lost |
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
| kalshi | 11 | 2026-12-21 | 31338 |
| forecasts | 11 | 2026-12-21 | 4853 |
| obs | 11 | 2026-12-21 | 444 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8491. Settled Kalshi markets stored: 4788.
