# Kalshi weather paper-trading report
_Updated 2026-12-20 15:00 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 779 | 487 | 63% | $4,998.15 | $4,870.00 | -$128.15 | -2.6% ± 3% | 118 ($786.43) |
| `market_safe_no` | 610 | 570 | 93% | $5,784.03 | $5,700.00 | -$84.03 | -1.5% ± 1% | 83 ($789.26) |
| `market_safe_no_97` | 682 | 671 | 98% | $6,716.23 | $6,710.00 | -$6.23 | -0.1% ± 0% | 115 ($1,132.45) |
| `longshot_no` | 176 | 172 | 98% | $1,719.97 | $1,720.00 | $0.03 | +0.0% ± 1% | 149 ($1,455.39) |
| `nws_edge` | 795 | 210 | 26% | $2,587.81 | $2,100.00 | -$487.81 | -18.9% ± 6% | 117 ($404.89) |
| `blend_edge` | 779 | 189 | 24% | $2,463.95 | $1,890.00 | -$573.95 | -23.3% ± 13% | 112 ($362.05) |
| `blend_obs_edge` | 766 | 190 | 25% | $2,428.37 | $1,900.00 | -$528.37 | -21.8% ± 13% | 108 ($356.22) |
| `blend_safe_no` | 27 | 21 | 78% | $241.43 | $210.00 | -$31.43 | -13.0% ± 16% | 7 ($61.83) |
| `blend_maker` | 401 | 106 | 26% | $1,258.45 | $1,060.00 | -$198.45 | -15.8% ± 8% | 80 ($243.51) |
| `calib_edge` | 617 | 134 | 22% | $1,660.85 | $1,340.00 | -$320.85 | -19.3% ± 16% | 96 ($275.58) |
| `fade_nws_edge` | 592 | 404 | 68% | $4,171.40 | $4,040.00 | -$131.40 | -3.2% ± 3% | 108 ($774.38) |
| `fade_blend_edge` | 604 | 436 | 72% | $4,392.54 | $4,360.00 | -$32.54 | -0.7% ± 3% | 102 ($739.02) |
| `live_dead_no` | 12 | 11 | 92% | $103.07 | $110.00 | $6.93 | +6.7% ± 186% | 0 ($0.00) |
| `live_likely_yes` | 21 | 7 | 33% | $67.04 | $70.00 | $2.96 | +4.4% ± 110% | 0 ($0.00) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 369 | 110 | 30% | $1,393.51 | $1,100.00 | -$293.51 | -21.1% ± 8% | 57 ($233.21) |
| `blend_edge / D0_morning` | 410 | 79 | 19% | $1,070.44 | $790.00 | -$280.44 | -26.2% ± 23% | 55 ($128.84) |
| `blend_maker / D-1_evening` | 141 | 54 | 38% | $589.26 | $540.00 | -$49.26 | -8.4% ± 10% | 24 ($98.26) |
| `blend_maker / D0_morning` | 260 | 52 | 20% | $669.19 | $520.00 | -$149.19 | -22.3% ± 12% | 56 ($145.25) |
| `blend_obs_edge / D-1_evening` | 369 | 110 | 30% | $1,393.51 | $1,100.00 | -$293.51 | -21.1% ± 8% | 57 ($233.21) |
| `blend_obs_edge / D0_morning` | 397 | 80 | 20% | $1,034.86 | $800.00 | -$234.86 | -22.7% ± 24% | 51 ($123.01) |
| `blend_safe_no / D-1_evening` | 16 | 12 | 75% | $148.16 | $120.00 | -$28.16 | -19.0% ± 12% | 3 ($26.62) |
| `blend_safe_no / D0_morning` | 11 | 9 | 82% | $93.27 | $90.00 | -$3.27 | -3.5% ± 36% | 4 ($35.21) |
| `calib_edge / D-1_evening` | 282 | 73 | 26% | $917.88 | $730.00 | -$187.88 | -20.5% ± 10% | 48 ($176.22) |
| `calib_edge / D0_morning` | 335 | 61 | 18% | $742.97 | $610.00 | -$132.97 | -17.9% ± 29% | 48 ($99.36) |
| `fade_blend_edge / D-1_evening` | 299 | 203 | 68% | $2,007.30 | $2,030.00 | $22.70 | +1.1% ± 5% | 54 ($345.89) |
| `fade_blend_edge / D0_morning` | 305 | 233 | 76% | $2,385.24 | $2,330.00 | -$55.24 | -2.3% ± 3% | 48 ($393.13) |
| `fade_nws_edge / D-1_evening` | 291 | 189 | 65% | $1,880.80 | $1,890.00 | $9.20 | +0.5% ± 5% | 55 ($358.79) |
| `fade_nws_edge / D0_morning` | 301 | 215 | 71% | $2,290.60 | $2,150.00 | -$140.60 | -6.1% ± 4% | 53 ($415.59) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 12 | 11 | 92% | $103.07 | $110.00 | $6.93 | +6.7% ± 186% | 0 ($0.00) |
| `live_likely_yes / D0_live` | 21 | 7 | 33% | $67.04 | $70.00 | $2.96 | +4.4% ± 110% | 0 ($0.00) |
| `longshot_no / D-1_evening` | 80 | 79 | 99% | $781.96 | $790.00 | $8.04 | +1.0% ± 1% | 91 ($888.12) |
| `longshot_no / D0_morning` | 96 | 93 | 97% | $938.01 | $930.00 | -$8.01 | -0.9% ± 2% | 58 ($567.27) |
| `market_favorite / D-1_evening` | 387 | 225 | 58% | $2,183.32 | $2,250.00 | $66.68 | +3.1% ± 5% | 59 ($335.70) |
| `market_favorite / D0_morning` | 392 | 262 | 67% | $2,814.83 | $2,620.00 | -$194.83 | -6.9% ± 4% | 59 ($450.73) |
| `market_safe_no / D-1_evening` | 332 | 319 | 96% | $3,148.42 | $3,190.00 | $41.58 | +1.3% ± 1% | 46 ($436.21) |
| `market_safe_no / D0_morning` | 278 | 251 | 90% | $2,635.61 | $2,510.00 | -$125.61 | -4.8% ± 2% | 37 ($353.05) |
| `market_safe_no_97 / D-1_evening` | 378 | 371 | 98% | $3,721.59 | $3,710.00 | -$11.59 | -0.3% ± 1% | 66 ($650.64) |
| `market_safe_no_97 / D0_morning` | 304 | 300 | 99% | $2,994.64 | $3,000.00 | $5.36 | +0.2% ± 1% | 49 ($481.81) |
| `nws_edge / D-1_evening` | 381 | 119 | 31% | $1,449.24 | $1,190.00 | -$259.24 | -17.9% ± 10% | 58 ($233.59) |
| `nws_edge / D0_morning` | 414 | 91 | 22% | $1,138.57 | $910.00 | -$228.57 | -20.1% ± 7% | 59 ($171.30) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $30.64 | $14.61 | -$22.20 | -$46.99 | $10.26 | $52.80 | -$28.16 | -$36.76 | $18.85 | - | - | - | - | - | - | - | -$20.46 | -$13.22 | $41.09 | -$23.08 | -$24.32 | $32.77 | $14.64 | -$59.51 | -$32.79 | -$8.17 | -$59.79 | -$20.06 | $7.66 | $8.49 | $35.55 |
| `market_safe_no` | $14.46 | -$53.53 | $13.21 | $0.29 | $12.09 | $4.40 | -$6.90 | -$8.64 | $4.53 | - | - | - | - | - | - | - | -$1.60 | $5.63 | $4.25 | $1.56 | -$16.05 | -$5.93 | $6.54 | -$20.42 | -$19.77 | $1.05 | -$21.68 | -$24.83 | $12.08 | $14.08 | $1.15 |
| `market_safe_no_97` | $3.15 | -$6.40 | $4.23 | -$6.85 | $4.41 | $4.95 | -$13.79 | -$5.41 | $4.59 | - | - | - | - | - | - | - | -$6.40 | $3.33 | $4.23 | $3.33 | -$14.42 | -$15.23 | $5.85 | $3.78 | $4.32 | $4.68 | $4.86 | -$4.87 | $3.42 | $2.34 | $5.67 |
| `longshot_no` | $2.65 | -$8.08 | $2.47 | $0.90 | $1.55 | $1.64 | -$8.56 | $0.99 | $1.73 | - | - | - | - | - | - | - | $1.18 | $0.63 | $2.48 | -$7.44 | $2.38 | $1.36 | $2.37 | $1.26 | $1.82 | $0.55 | -$7.23 | $1.46 | $1.65 | $0.92 | $1.35 |
| `nws_edge` | -$51.29 | $19.74 | -$1.10 | -$11.33 | -$31.61 | -$49.45 | -$0.78 | -$2.45 | -$0.71 | - | - | - | - | - | - | - | -$22.56 | -$14.64 | -$25.56 | -$9.69 | $17.43 | -$69.90 | -$51.27 | $24.35 | -$29.35 | -$44.34 | $26.78 | -$31.89 | -$30.67 | -$19.71 | -$77.81 |
| `blend_edge` | -$50.16 | $3.89 | -$25.08 | $1.46 | -$18.51 | -$46.46 | -$27.30 | -$8.49 | -$26.33 | - | - | - | - | - | - | - | -$13.93 | -$21.86 | -$43.89 | -$0.91 | $29.12 | -$73.38 | -$49.55 | $2.02 | -$14.03 | -$14.37 | $13.54 | -$42.08 | -$40.02 | -$24.85 | -$82.78 |
| `blend_obs_edge` | -$53.46 | $4.11 | -$24.87 | $1.46 | -$12.68 | -$51.36 | -$27.08 | -$9.13 | -$26.22 | - | - | - | - | - | - | - | -$13.93 | -$21.86 | -$41.16 | $3.76 | $30.56 | -$63.54 | -$44.60 | $2.02 | -$14.03 | -$6.48 | $22.14 | -$42.08 | -$34.76 | -$24.74 | -$80.44 |
| `blend_safe_no` | $1.03 | -$17.50 | $0.74 | - | -$8.41 | $0.27 | $4.48 | -$9.44 | -$7.44 | - | - | - | - | - | - | - | - | $0.74 | - | $0.27 | - | -$0.83 | $2.52 | $0.27 | - | - | - | $1.87 | - | - | - |
| `blend_maker` | -$21.18 | -$24.49 | $21.99 | -$2.32 | -$24.55 | -$24.41 | -$7.15 | $0.51 | -$2.07 | - | - | - | - | - | - | - | $11.26 | $9.39 | -$32.96 | -$12.51 | $14.31 | -$51.03 | -$20.53 | $2.83 | -$8.77 | $4.85 | $7.17 | $14.69 | -$24.26 | -$18.45 | -$10.77 |
| `calib_edge` | -$47.08 | $15.43 | -$18.55 | $9.65 | -$7.21 | -$44.66 | -$18.62 | $6.56 | $6.92 | - | - | - | - | - | - | - | $10.05 | -$25.19 | -$43.52 | -$2.02 | $34.48 | -$50.43 | -$38.48 | -$7.65 | $7.71 | -$16.56 | $36.78 | -$22.50 | -$24.82 | -$11.89 | -$69.25 |
| `fade_nws_edge` | $22.23 | -$33.35 | -$20.63 | -$12.08 | $11.82 | $26.95 | -$19.44 | -$24.06 | -$12.78 | - | - | - | - | - | - | - | -$22.44 | $5.13 | $14.52 | -$7.07 | -$57.24 | $43.65 | $21.82 | -$55.60 | -$2.90 | $5.23 | -$49.29 | -$7.39 | $12.17 | -$1.51 | $30.86 |
| `fade_blend_edge` | $21.26 | -$22.52 | $5.46 | -$25.37 | $4.26 | $27.12 | -$10.83 | -$19.02 | $3.60 | - | - | - | - | - | - | - | -$25.26 | $9.25 | $28.76 | -$12.79 | -$58.65 | $49.11 | $26.58 | -$32.07 | -$17.39 | -$22.99 | -$24.33 | -$0.00 | $16.72 | $0.36 | $46.20 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $12.55 | - | - | - | $0.45 | - | - | - | $0.55 | - |
| `live_likely_yes` | - | -$3.38 | - | - | -$0.11 | - | -$0.76 | -$0.11 | -$0.11 | - | - | - | - | - | - | - | -$6.42 | - | -$1.49 | - | $0.82 | $11.72 | - | $1.60 | - | $1.31 | -$0.11 | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 897 | $5,652.30 | $132.28 | $360.95 (795 bets) | 64% | 63% | - | 8.7% |
| `market_safe_no` | 693 | $6,544.00 | $29.29 | $189.35 (610 bets) | 95% | 93% | - | 3.3% |
| `market_safe_no_97` | 797 | $7,835.20 | $13.48 | $112.90 | 98% | 98% | - | 1.6% |
| `longshot_no` | 325 | $3,168.20 | $7.16 | $44.70 | 98% | 98% | - | 1.6% |
| `nws_edge` | 912 | $2,879.00 | $113.70 | $222.10 (803 bets) | 33% | 26% | 69% | 11.7% |
| `blend_edge` | 891 | $2,716.60 | $109.40 | $210.50 (782 bets) | 32% | 24% | 61% | 11.8% |
| `blend_obs_edge` | 874 | $2,676.60 | $107.99 | $204.95 (765 bets) | 32% | 25% | 59% | 11.7% |
| `blend_safe_no` | 34 | $301.10 | $2.16 | $7.10 (21 bets) | 89% | 78% | 98% | 3.1% |
| `blend_maker` | 459 | $1,427.80 | $17.07 | -$170.15 | 31% | 26% | 66% | -10.7% |
| `calib_edge` | 713 | $1,856.60 | $79.83 | $130.90 | 27% | 22% | 39% | 11.4% |
| `fade_nws_edge` | 700 | $4,856.40 | $89.38 | $209.80 | 71% | 68% | 29% | 6.2% |
| `fade_blend_edge` | 706 | $5,045.60 | $85.96 | $198.70 | 73% | 72% | 38% | 5.6% |
| `live_dead_no` | 12 | $102.50 | $0.57 | $7.30 | 86% | 92% | 100% | 7.7% |
| `live_likely_yes` | 21 | $66.00 | $1.04 | $3.85 (18 bets) | 32% | 33% | - | 7.4% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 842 placed, 459 filled, 361 expired unfilled, 22 still resting (fill rate 56% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.1 | +1.5 | +2.1 | +1.3 |
| CHI | +1.0 | +0.6 | +0.2 | -0.3 |
| MIA | +1.5 | +0.7 | +1.0 | +0.7 |
| AUS | +1.6 | +1.4 | -3.1 | -3.6 |
| DEN | +1.4 | +2.0 | -1.3 | -2.3 |
| LAX | +0.7 | +0.8 | +2.6 | +2.5 |
| PHL | +1.7 | +0.7 | +0.9 | -0.2 |
| HOU | +1.3 | +0.7 | -0.0 | -0.4 |
| DAL | +2.3 | +1.8 | +0.2 | -0.1 |
| PHX | +1.3 | +0.6 | +4.0 | +3.5 |
| SAN | +0.2 | -0.2 | -0.3 | -1.1 |
| SEA | +1.2 | +0.8 | +0.0 | +0.0 |
| SFO | +0.8 | +0.1 | +0.5 | +0.2 |
| ATL | +1.6 | +1.5 | +0.3 | -0.2 |
| BOS | +1.5 | +1.2 | +1.0 | +0.7 |
| DCA | +1.4 | +1.0 | +0.9 | +0.4 |
| LAS | +0.5 | +0.4 | +2.1 | +1.0 |
| MSP | +1.6 | +0.6 | +0.3 | +0.1 |
| MSY | +1.4 | +1.4 | -0.9 | -1.0 |
| OKC | +1.0 | +0.8 | -1.5 | -1.2 |
| SAT | +1.4 | +1.0 | -0.9 | -1.7 |
| EWR | +1.7 | +1.1 | +0.5 | +0.3 |
| SDF | +1.3 | +0.8 | -0.0 | -0.6 |
| TTN | +1.5 | +0.8 | -0.7 | -0.4 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 398 | 1.09 | -0.16 | 56% |
| blend_edge (bias-corrected) | D-1_evening | 398 | 1.74 | -0.16 | 38% |
| nws_hourly | D-1_evening | 398 | 1.83 | -0.13 | 18% |
| om_nbm | D-1_evening | 398 | 1.96 | -0.03 | 33% |
| nws_grid | D-1_evening | 398 | 2.24 | -0.36 | 17% |
| nws_text | D-1_evening | 398 | 2.24 | -0.36 | 17% |
| nws_edge (bias-corrected) | D-1_evening | 398 | 2.33 | +0.06 | 28% |
| om_icon | D-1_evening | 398 | 2.38 | +0.29 | 26% |
| om_best | D-1_evening | 398 | 2.56 | +0.57 | 24% |
| om_gfs | D-1_evening | 398 | 2.56 | +0.57 | 24% |
| om_hrrr | D-1_evening | 398 | 2.56 | +0.57 | 24% |
| om_ecmwf | D-1_evening | 398 | 2.90 | +0.46 | 19% |
| om_gem | D-1_evening | 398 | 3.53 | +2.48 | 24% |
| market (price-implied) | D0_morning | 432 | 0.85 | -0.03 | 71% |
| blend_edge (bias-corrected) | D0_morning | 432 | 1.52 | -0.02 | 45% |
| om_nbm | D0_morning | 432 | 1.90 | -0.50 | 39% |
| om_best | D0_morning | 432 | 2.06 | +0.56 | 31% |
| om_gfs | D0_morning | 432 | 2.06 | +0.56 | 31% |
| om_hrrr | D0_morning | 432 | 2.06 | +0.56 | 31% |
| nws_edge (bias-corrected) | D0_morning | 432 | 2.08 | -0.14 | 32% |
| nws_grid | D0_morning | 432 | 2.08 | -0.41 | 18% |
| nws_text | D0_morning | 432 | 2.08 | -0.41 | 18% |
| om_icon | D0_morning | 432 | 2.12 | +0.22 | 29% |
| om_ecmwf | D0_morning | 432 | 2.79 | +0.17 | 22% |
| om_gem | D0_morning | 432 | 3.25 | +2.34 | 24% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 2322 | 0.1263 | 0.0931 | market |
| `blend_edge` | D0_morning | 2526 | 0.1185 | 0.0688 | market |
| `blend_maker` | D-1_evening | 2238 | 0.1232 | 0.0936 | market |
| `blend_maker` | D0_morning | 2238 | 0.1086 | 0.0702 | market |
| `blend_obs_edge` | D-1_evening | 2322 | 0.1263 | 0.0931 | market |
| `blend_obs_edge` | D0_morning | 2526 | 0.1096 | 0.0688 | market |
| `blend_safe_no` | D-1_evening | 2322 | 0.1263 | 0.0931 | market |
| `blend_safe_no` | D0_morning | 2526 | 0.1096 | 0.0688 | market |
| `calib_edge` | D-1_evening | 1956 | 0.1033 | 0.0939 | market |
| `calib_edge` | D0_morning | 2238 | 0.0805 | 0.0699 | market |
| `fade_blend_edge` | D-1_evening | 1956 | 0.1230 | 0.0939 | market |
| `fade_blend_edge` | D0_morning | 2238 | 0.1175 | 0.0699 | market |
| `fade_nws_edge` | D-1_evening | 1956 | 0.1382 | 0.0939 | market |
| `fade_nws_edge` | D0_morning | 2238 | 0.1340 | 0.0699 | market |
| `nws_edge` | D-1_evening | 2322 | 0.1389 | 0.0931 | market |
| `nws_edge` | D0_morning | 2526 | 0.1325 | 0.0688 | market |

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
| kalshi | 10 | 2026-12-20 | 32367 |
| forecasts | 10 | 2026-12-20 | 5046 |
| obs | 10 | 2026-12-20 | 398 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8467. Settled Kalshi markets stored: 4374.
