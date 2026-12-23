# Kalshi weather paper-trading report
_Updated 2026-12-23 13:57 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1050 | 640 | 61% | $6,739.65 | $6,400.00 | -$339.65 | -5.0% ± 3% | 112 ($659.34) |
| `market_safe_no` | 824 | 757 | 92% | $7,814.43 | $7,570.00 | -$244.43 | -3.1% ± 1% | 109 ($1,029.44) |
| `market_safe_no_97` | 975 | 952 | 98% | $9,602.22 | $9,520.00 | -$82.22 | -0.9% ± 0% | 104 ($1,022.90) |
| `longshot_no` | 558 | 536 | 96% | $5,448.68 | $5,360.00 | -$88.68 | -1.6% ± 1% | 142 ($1,382.23) |
| `nws_edge` | 1068 | 296 | 28% | $3,536.37 | $2,960.00 | -$576.37 | -16.3% ± 5% | 117 ($393.52) |
| `blend_edge` | 1036 | 270 | 26% | $3,314.06 | $2,700.00 | -$614.06 | -18.5% ± 10% | 111 ($344.30) |
| `blend_obs_edge` | 1019 | 270 | 26% | $3,267.87 | $2,700.00 | -$567.87 | -17.4% ± 10% | 108 ($348.11) |
| `blend_safe_no` | 35 | 26 | 74% | $307.48 | $260.00 | -$47.48 | -15.4% ± 13% | 11 ($96.11) |
| `blend_maker` | 531 | 147 | 28% | $1,679.48 | $1,470.00 | -$209.48 | -12.5% ± 7% | 51 ($157.54) |
| `calib_edge` | 843 | 192 | 23% | $2,309.13 | $1,920.00 | -$389.13 | -16.9% ± 13% | 95 ($254.96) |
| `fade_nws_edge` | 841 | 567 | 67% | $5,938.87 | $5,670.00 | -$268.87 | -4.5% ± 3% | 98 ($674.71) |
| `fade_blend_edge` | 843 | 594 | 70% | $6,126.53 | $5,940.00 | -$186.53 | -3.0% ± 2% | 97 ($708.01) |
| `live_dead_no` | 14 | 13 | 93% | $122.24 | $130.00 | $7.76 | +6.3% ± 159% | 1 ($9.35) |
| `live_likely_yes` | 28 | 10 | 36% | $108.11 | $100.00 | -$8.11 | -7.5% ± 82% | 1 ($8.12) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 497 | 158 | 32% | $1,894.86 | $1,580.00 | -$314.86 | -16.6% ± 7% | 60 ($234.40) |
| `blend_edge / D0_morning` | 539 | 112 | 21% | $1,419.20 | $1,120.00 | -$299.20 | -21.1% ± 18% | 51 ($109.90) |
| `blend_maker / D-1_evening` | 184 | 71 | 39% | $776.74 | $710.00 | -$66.74 | -8.6% ± 9% | 21 ($82.74) |
| `blend_maker / D0_morning` | 347 | 76 | 22% | $902.74 | $760.00 | -$142.74 | -15.8% ± 10% | 30 ($74.80) |
| `blend_obs_edge / D-1_evening` | 497 | 158 | 32% | $1,894.86 | $1,580.00 | -$314.86 | -16.6% ± 7% | 60 ($234.40) |
| `blend_obs_edge / D0_morning` | 522 | 112 | 21% | $1,373.01 | $1,120.00 | -$253.01 | -18.4% ± 19% | 48 ($113.71) |
| `blend_safe_no / D-1_evening` | 20 | 14 | 70% | $180.96 | $140.00 | -$40.96 | -22.6% ± 11% | 6 ($52.11) |
| `blend_safe_no / D0_morning` | 15 | 12 | 80% | $126.52 | $120.00 | -$6.52 | -5.2% ± 27% | 5 ($44.00) |
| `calib_edge / D-1_evening` | 390 | 107 | 27% | $1,291.85 | $1,070.00 | -$221.85 | -17.2% ± 10% | 49 ($157.84) |
| `calib_edge / D0_morning` | 453 | 85 | 19% | $1,017.28 | $850.00 | -$167.28 | -16.4% ± 22% | 46 ($97.12) |
| `fade_blend_edge / D-1_evening` | 423 | 279 | 66% | $2,838.90 | $2,790.00 | -$48.90 | -1.7% ± 4% | 58 ($390.39) |
| `fade_blend_edge / D0_morning` | 420 | 315 | 75% | $3,287.63 | $3,150.00 | -$137.63 | -4.2% ± 3% | 39 ($317.62) |
| `fade_nws_edge / D-1_evening` | 419 | 266 | 63% | $2,717.90 | $2,660.00 | -$57.90 | -2.1% ± 4% | 60 ($393.31) |
| `fade_nws_edge / D0_morning` | 422 | 301 | 71% | $3,220.97 | $3,010.00 | -$210.97 | -6.5% ± 3% | 38 ($281.40) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 14 | 13 | 93% | $122.24 | $130.00 | $7.76 | +6.3% ± 159% | 1 ($9.35) |
| `live_likely_yes / D0_live` | 28 | 10 | 36% | $108.11 | $100.00 | -$8.11 | -7.5% ± 82% | 1 ($8.12) |
| `longshot_no / D-1_evening` | 299 | 286 | 96% | $2,918.63 | $2,860.00 | -$58.63 | -2.0% ± 1% | 94 ($915.52) |
| `longshot_no / D0_morning` | 259 | 250 | 97% | $2,530.05 | $2,500.00 | -$30.05 | -1.2% ± 1% | 48 ($466.71) |
| `market_favorite / D-1_evening` | 524 | 289 | 55% | $2,951.03 | $2,890.00 | -$61.03 | -2.1% ± 4% | 66 ($358.10) |
| `market_favorite / D0_morning` | 526 | 351 | 67% | $3,788.62 | $3,510.00 | -$278.62 | -7.4% ± 3% | 46 ($301.24) |
| `market_safe_no / D-1_evening` | 451 | 424 | 94% | $4,276.90 | $4,240.00 | -$36.90 | -0.9% ± 1% | 70 ($660.62) |
| `market_safe_no / D0_morning` | 373 | 333 | 89% | $3,537.53 | $3,330.00 | -$207.53 | -5.9% ± 2% | 39 ($368.82) |
| `market_safe_no_97 / D-1_evening` | 538 | 524 | 97% | $5,298.01 | $5,240.00 | -$58.01 | -1.1% ± 1% | 69 ($678.57) |
| `market_safe_no_97 / D0_morning` | 437 | 428 | 98% | $4,304.21 | $4,280.00 | -$24.21 | -0.6% ± 1% | 35 ($344.33) |
| `nws_edge / D-1_evening` | 517 | 170 | 33% | $1,995.60 | $1,700.00 | -$295.60 | -14.8% ± 8% | 66 ($256.79) |
| `nws_edge / D0_morning` | 551 | 126 | 23% | $1,540.77 | $1,260.00 | -$280.77 | -18.2% ± 5% | 51 ($136.73) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $20.10 | $5.40 | -$28.06 | -$65.25 | -$34.53 | $41.07 | -$32.02 | -$35.47 | $13.71 | - | - | - | - | - | - | - | -$22.41 | -$3.91 | $15.89 | -$19.64 | -$69.10 | $47.73 | -$13.92 | -$74.78 | -$15.88 | -$8.43 | -$79.71 | -$13.21 | $20.04 | $1.34 | $11.39 |
| `market_safe_no` | $0.74 | -$78.08 | -$1.80 | -$3.80 | -$12.83 | $8.29 | -$5.35 | -$13.01 | $9.62 | - | - | - | - | - | - | - | $1.74 | $9.04 | -$20.66 | $5.54 | -$11.60 | -$1.68 | -$47.00 | -$17.73 | -$15.98 | $5.10 | -$44.73 | -$19.55 | $17.52 | $16.01 | -$24.23 |
| `market_safe_no_97` | $5.04 | -$4.60 | -$12.62 | -$4.60 | -$3.79 | $6.57 | -$11.72 | -$2.80 | $5.76 | - | - | - | - | - | - | - | -$5.23 | $4.59 | -$23.70 | $5.22 | -$12.17 | -$12.71 | -$22.53 | $4.68 | $5.40 | $6.93 | -$13.16 | -$3.34 | $5.40 | $4.05 | -$2.89 |
| `longshot_no` | $6.85 | -$24.52 | -$12.98 | $4.91 | -$23.32 | $5.48 | -$5.75 | $3.88 | $5.86 | - | - | - | - | - | - | - | $4.96 | $4.11 | -$21.83 | -$2.95 | $6.30 | $5.83 | -$34.07 | $3.93 | $4.84 | $3.91 | -$22.93 | $4.01 | $6.50 | $4.02 | -$15.72 |
| `nws_edge` | -$65.82 | $34.69 | -$24.21 | -$2.68 | -$16.70 | -$47.10 | $12.12 | -$20.21 | -$19.14 | - | - | - | - | - | - | - | -$34.11 | -$45.76 | -$5.80 | -$8.39 | $42.91 | -$77.78 | -$39.32 | $25.07 | -$42.73 | -$67.89 | $21.98 | -$44.86 | -$60.83 | -$20.67 | -$69.14 |
| `blend_edge` | -$50.39 | -$0.16 | -$47.85 | $10.11 | $15.27 | -$42.75 | -$32.63 | -$22.09 | -$27.04 | - | - | - | - | - | - | - | -$32.84 | -$55.19 | -$14.12 | -$0.93 | $40.22 | -$81.68 | -$31.10 | $2.82 | -$22.89 | -$34.20 | $27.79 | -$53.50 | -$51.56 | -$20.20 | -$89.15 |
| `blend_obs_edge` | -$53.69 | $0.06 | -$47.64 | $10.11 | $22.69 | -$46.17 | -$32.41 | -$22.62 | -$26.93 | - | - | - | - | - | - | - | -$31.78 | -$55.61 | -$11.39 | $3.74 | $41.66 | -$71.84 | -$31.98 | $2.82 | -$19.69 | -$26.09 | $36.39 | -$58.48 | -$47.05 | -$20.09 | -$81.88 |
| `blend_safe_no` | $1.03 | -$17.23 | $0.74 | - | -$8.41 | $0.27 | -$7.57 | -$9.44 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | $0.37 | $0.27 | - | -$0.83 | $2.52 | $0.27 | - | - | - | $4.77 | - | - | - |
| `blend_maker` | -$25.40 | -$12.81 | $7.21 | $26.24 | -$13.76 | -$14.86 | -$4.86 | -$10.83 | $8.94 | - | - | - | - | - | - | - | -$0.69 | -$8.86 | -$25.22 | -$24.30 | $32.27 | -$50.56 | -$26.58 | -$4.80 | -$9.00 | -$14.48 | $9.75 | $3.95 | -$30.34 | -$3.52 | -$16.97 |
| `calib_edge` | -$49.61 | $15.92 | -$42.39 | $22.75 | $21.62 | -$38.09 | -$30.49 | -$13.51 | $6.93 | - | - | - | - | - | - | - | -$11.73 | -$50.07 | -$32.03 | -$1.93 | $43.69 | -$57.28 | -$23.15 | -$6.63 | $2.05 | -$28.65 | $44.86 | -$42.85 | -$45.21 | $2.18 | -$75.51 |
| `fade_nws_edge` | $22.48 | -$57.30 | -$3.92 | -$30.34 | -$12.08 | $15.22 | -$37.09 | -$14.68 | -$2.16 | - | - | - | - | - | - | - | -$21.70 | $31.15 | -$14.21 | -$15.36 | -$94.18 | $43.58 | $1.94 | -$65.70 | $4.83 | $16.02 | -$59.19 | -$5.37 | $33.90 | -$14.41 | $9.70 |
| `fade_blend_edge` | $11.75 | -$28.57 | $18.00 | -$43.63 | -$36.35 | $15.51 | -$10.53 | -$11.86 | -$2.31 | - | - | - | - | - | - | - | -$16.51 | $33.67 | -$8.30 | -$17.31 | -$79.50 | $49.62 | $0.70 | -$40.34 | -$13.33 | -$12.76 | -$50.62 | $4.94 | $23.41 | -$16.81 | $44.60 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.27 | - | - | $0.45 | - | - | - | $0.55 | - |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | -$0.11 | - | $0.82 | $2.84 | -$0.11 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $11.72 | - | $1.60 | - | $1.31 | -$7.65 | - | - | - | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1162 | $7,226.30 | $172.69 | $474.25 (1060 bets) | 64% | 61% | - | 9.0% |
| `market_safe_no` | 933 | $8,804.00 | $39.87 | $269.90 (850 bets) | 95% | 92% | - | 3.5% |
| `market_safe_no_97` | 1079 | $10,606.80 | $18.32 | $168.20 | 98% | 98% | - | 1.8% |
| `longshot_no` | 700 | $6,814.90 | $16.01 | $104.85 | 98% | 96% | - | 1.8% |
| `nws_edge` | 1185 | $3,781.80 | $148.09 | $297.10 (1076 bets) | 33% | 28% | 69% | 11.8% |
| `blend_edge` | 1147 | $3,517.30 | $141.06 | $278.65 (1038 bets) | 32% | 26% | 61% | 11.9% |
| `blend_obs_edge` | 1127 | $3,476.40 | $139.58 | $273.15 (1018 bets) | 32% | 26% | 59% | 11.9% |
| `blend_safe_no` | 46 | $400.40 | $3.19 | $15.50 (33 bets) | 88% | 74% | 98% | 4.7% |
| `blend_maker` | 572 | $1,784.00 | $21.18 | -$206.00 | 32% | 28% | 66% | -10.4% |
| `calib_edge` | 938 | $2,458.70 | $105.39 | $181.70 | 27% | 23% | 40% | 11.7% |
| `fade_nws_edge` | 939 | $6,493.60 | $119.98 | $280.40 | 70% | 67% | 29% | 6.2% |
| `fade_blend_edge` | 940 | $6,721.20 | $113.34 | $262.80 | 73% | 70% | 38% | 5.6% |
| `live_dead_no` | 15 | $130.90 | $0.69 | $10.60 | 88% | 93% | 100% | 8.6% |
| `live_likely_yes` | 29 | $114.50 | $1.73 | $7.15 (26 bets) | 40% | 36% | - | 7.8% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 1110 placed, 572 filled, 528 expired unfilled, 10 still resting (fill rate 52% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.2 | +1.5 | +2.2 | +1.7 |
| CHI | +1.2 | +0.8 | +0.3 | -0.1 |
| MIA | +1.6 | +1.0 | +1.1 | +0.9 |
| AUS | +1.6 | +1.4 | -2.9 | -3.5 |
| DEN | +1.3 | +1.6 | -1.7 | -3.1 |
| LAX | +0.7 | +0.9 | +2.7 | +2.6 |
| PHL | +1.8 | +1.1 | +0.9 | -0.2 |
| HOU | +1.2 | +0.5 | +0.1 | -0.2 |
| DAL | +2.2 | +1.8 | +0.2 | -0.2 |
| PHX | +1.3 | +0.8 | +4.1 | +3.7 |
| SAN | +0.2 | -0.0 | -0.1 | -0.9 |
| SEA | +1.3 | +1.0 | +0.1 | +0.3 |
| SFO | +0.9 | +0.5 | +0.5 | +0.2 |
| ATL | +1.7 | +1.7 | +0.3 | +0.0 |
| BOS | +1.5 | +1.3 | +1.2 | +1.2 |
| DCA | +1.5 | +1.2 | +1.0 | +0.4 |
| LAS | +0.6 | +0.5 | +2.2 | +1.4 |
| MSP | +1.6 | +0.8 | +0.5 | +0.3 |
| MSY | +1.3 | +1.2 | -0.7 | -0.8 |
| OKC | +1.1 | +0.8 | -1.9 | -2.3 |
| SAT | +1.3 | +0.8 | -0.7 | -1.4 |
| EWR | +1.8 | +1.4 | +0.7 | +0.6 |
| SDF | +1.5 | +1.4 | +0.1 | -0.6 |
| TTN | +1.6 | +1.0 | -0.6 | -0.4 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 542 | 1.16 | -0.06 | 54% |
| blend_edge (bias-corrected) | D-1_evening | 542 | 1.76 | -0.01 | 38% |
| nws_hourly | D-1_evening | 542 | 1.92 | +0.03 | 16% |
| om_nbm | D-1_evening | 542 | 2.02 | +0.08 | 31% |
| nws_grid | D-1_evening | 542 | 2.20 | -0.15 | 17% |
| nws_text | D-1_evening | 542 | 2.20 | -0.15 | 17% |
| nws_edge (bias-corrected) | D-1_evening | 542 | 2.32 | +0.26 | 30% |
| om_icon | D-1_evening | 542 | 2.42 | +0.37 | 26% |
| om_hrrr | D-1_evening | 542 | 2.78 | +0.96 | 22% |
| om_best | D-1_evening | 542 | 2.78 | +0.96 | 23% |
| om_gfs | D-1_evening | 542 | 2.78 | +0.96 | 23% |
| om_ecmwf | D-1_evening | 542 | 2.97 | +0.68 | 18% |
| om_gem | D-1_evening | 542 | 3.60 | +2.46 | 22% |
| market (price-implied) | D0_morning | 576 | 0.90 | +0.03 | 69% |
| blend_edge (bias-corrected) | D0_morning | 576 | 1.55 | +0.08 | 45% |
| om_nbm | D0_morning | 576 | 1.91 | -0.43 | 38% |
| nws_grid | D0_morning | 576 | 2.04 | -0.29 | 19% |
| nws_text | D0_morning | 576 | 2.05 | -0.29 | 19% |
| nws_edge (bias-corrected) | D0_morning | 576 | 2.08 | +0.00 | 32% |
| om_icon | D0_morning | 576 | 2.13 | +0.25 | 29% |
| om_best | D0_morning | 576 | 2.18 | +0.74 | 29% |
| om_gfs | D0_morning | 576 | 2.18 | +0.74 | 29% |
| om_hrrr | D0_morning | 576 | 2.18 | +0.74 | 29% |
| om_ecmwf | D0_morning | 576 | 2.84 | +0.36 | 21% |
| om_gem | D0_morning | 576 | 3.27 | +2.30 | 23% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 3144 | 0.1251 | 0.0951 | market |
| `blend_edge` | D0_morning | 3348 | 0.1178 | 0.0691 | market |
| `blend_maker` | D-1_evening | 3060 | 0.1228 | 0.0955 | market |
| `blend_maker` | D0_morning | 3060 | 0.1085 | 0.0702 | market |
| `blend_obs_edge` | D-1_evening | 3144 | 0.1251 | 0.0951 | market |
| `blend_obs_edge` | D0_morning | 3348 | 0.1093 | 0.0691 | market |
| `blend_safe_no` | D-1_evening | 3144 | 0.1251 | 0.0951 | market |
| `blend_safe_no` | D0_morning | 3348 | 0.1093 | 0.0691 | market |
| `calib_edge` | D-1_evening | 2778 | 0.1042 | 0.0959 | market |
| `calib_edge` | D0_morning | 3060 | 0.0804 | 0.0700 | market |
| `fade_blend_edge` | D-1_evening | 2778 | 0.1227 | 0.0959 | market |
| `fade_blend_edge` | D0_morning | 3060 | 0.1170 | 0.0700 | market |
| `fade_nws_edge` | D-1_evening | 2778 | 0.1368 | 0.0959 | market |
| `fade_nws_edge` | D0_morning | 3060 | 0.1321 | 0.0700 | market |
| `nws_edge` | D-1_evening | 3144 | 0.1375 | 0.0951 | market |
| `nws_edge` | D0_morning | 3348 | 0.1312 | 0.0691 | market |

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
| kalshi | 13 | 2026-12-23 | 35823 |
| forecasts | 13 | 2026-12-23 | 4256 |
| obs | 13 | 2026-12-23 | 411 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8536. Settled Kalshi markets stored: 5586.
