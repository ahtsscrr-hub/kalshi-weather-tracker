# Kalshi weather paper-trading report
_Updated 2026-12-25 13:02 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1172 | 713 | 61% | $7,480.44 | $7,130.00 | -$350.44 | -4.7% ± 2% | 177 ($1,070.59) |
| `market_safe_no` | 937 | 862 | 92% | $8,881.18 | $8,620.00 | -$261.18 | -2.9% ± 1% | 162 ($1,530.23) |
| `market_safe_no_97` | 1083 | 1060 | 98% | $10,664.76 | $10,600.00 | -$64.76 | -0.6% ± 0% | 200 ($1,971.11) |
| `longshot_no` | 709 | 686 | 97% | $6,917.49 | $6,860.00 | -$57.49 | -0.8% ± 1% | 257 ($2,511.46) |
| `nws_edge` | 1195 | 323 | 27% | $3,965.00 | $3,230.00 | -$735.00 | -18.5% ± 4% | 176 ($529.59) |
| `blend_edge` | 1157 | 293 | 25% | $3,673.73 | $2,930.00 | -$743.73 | -20.2% ± 9% | 175 ($515.07) |
| `blend_obs_edge` | 1136 | 293 | 26% | $3,639.33 | $2,930.00 | -$709.33 | -19.5% ± 9% | 172 ($511.58) |
| `blend_safe_no` | 39 | 29 | 74% | $345.17 | $290.00 | -$55.17 | -16.0% ± 12% | 19 ($166.67) |
| `blend_maker` | 583 | 158 | 27% | $1,835.16 | $1,580.00 | -$255.16 | -13.9% ± 7% | 76 ($231.20) |
| `calib_edge` | 946 | 207 | 22% | $2,574.92 | $2,070.00 | -$504.92 | -19.6% ± 11% | 157 ($397.95) |
| `fade_nws_edge` | 947 | 646 | 68% | $6,667.86 | $6,460.00 | -$207.86 | -3.1% ± 2% | 140 ($993.30) |
| `fade_blend_edge` | 947 | 675 | 71% | $6,890.43 | $6,750.00 | -$140.43 | -2.0% ± 2% | 150 ($1,102.17) |
| `live_dead_no` | 15 | 14 | 93% | $131.59 | $140.00 | $8.41 | +6.4% ± 149% | 4 ($37.49) |
| `live_likely_yes` | 34 | 14 | 41% | $141.05 | $140.00 | -$1.05 | -0.7% ± 68% | 2 ($8.89) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 555 | 173 | 31% | $2,122.89 | $1,730.00 | -$392.89 | -18.5% ± 6% | 94 ($337.44) |
| `blend_edge / D0_morning` | 602 | 120 | 20% | $1,550.84 | $1,200.00 | -$350.84 | -22.6% ± 16% | 81 ($177.63) |
| `blend_maker / D-1_evening` | 205 | 79 | 39% | $859.48 | $790.00 | -$69.48 | -8.1% ± 8% | 29 ($116.73) |
| `blend_maker / D0_morning` | 378 | 79 | 21% | $975.68 | $790.00 | -$185.68 | -19.0% ± 9% | 47 ($114.47) |
| `blend_obs_edge / D-1_evening` | 555 | 173 | 31% | $2,122.89 | $1,730.00 | -$392.89 | -18.5% ± 6% | 94 ($337.44) |
| `blend_obs_edge / D0_morning` | 581 | 120 | 21% | $1,516.44 | $1,200.00 | -$316.44 | -20.9% ± 17% | 78 ($174.14) |
| `blend_safe_no / D-1_evening` | 23 | 17 | 74% | $209.11 | $170.00 | -$39.11 | -18.7% ± 10% | 10 ($89.12) |
| `blend_safe_no / D0_morning` | 16 | 12 | 75% | $136.06 | $120.00 | -$16.06 | -11.8% ± 26% | 9 ($77.55) |
| `calib_edge / D-1_evening` | 438 | 115 | 26% | $1,444.81 | $1,150.00 | -$294.81 | -20.4% ± 9% | 85 ($260.31) |
| `calib_edge / D0_morning` | 508 | 92 | 18% | $1,130.11 | $920.00 | -$210.11 | -18.6% ± 19% | 72 ($137.64) |
| `fade_blend_edge / D-1_evening` | 480 | 321 | 67% | $3,221.75 | $3,210.00 | -$11.75 | -0.4% ± 4% | 90 ($630.12) |
| `fade_blend_edge / D0_morning` | 467 | 354 | 76% | $3,668.68 | $3,540.00 | -$128.68 | -3.5% ± 3% | 60 ($472.05) |
| `fade_nws_edge / D-1_evening` | 478 | 308 | 64% | $3,103.67 | $3,080.00 | -$23.67 | -0.8% ± 4% | 85 ($589.47) |
| `fade_nws_edge / D0_morning` | 469 | 338 | 72% | $3,564.19 | $3,380.00 | -$184.19 | -5.2% ± 3% | 55 ($403.83) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 15 | 14 | 93% | $131.59 | $140.00 | $8.41 | +6.4% ± 149% | 4 ($37.49) |
| `live_likely_yes / D0_live` | 34 | 14 | 41% | $141.05 | $140.00 | -$1.05 | -0.7% ± 68% | 2 ($8.89) |
| `longshot_no / D-1_evening` | 392 | 378 | 96% | $3,824.42 | $3,780.00 | -$44.42 | -1.2% ± 1% | 180 ($1,759.59) |
| `longshot_no / D0_morning` | 317 | 308 | 97% | $3,093.07 | $3,080.00 | -$13.07 | -0.4% ± 1% | 77 ($751.87) |
| `market_favorite / D-1_evening` | 588 | 321 | 55% | $3,298.64 | $3,210.00 | -$88.64 | -2.7% ± 4% | 98 ($532.40) |
| `market_favorite / D0_morning` | 584 | 392 | 67% | $4,181.80 | $3,920.00 | -$261.80 | -6.3% ± 3% | 79 ($538.19) |
| `market_safe_no / D-1_evening` | 517 | 485 | 94% | $4,899.64 | $4,850.00 | -$49.64 | -1.0% ± 1% | 103 ($976.06) |
| `market_safe_no / D0_morning` | 420 | 377 | 90% | $3,981.54 | $3,770.00 | -$211.54 | -5.3% ± 2% | 59 ($554.17) |
| `market_safe_no_97 / D-1_evening` | 606 | 592 | 98% | $5,966.85 | $5,920.00 | -$46.85 | -0.8% ± 1% | 141 ($1,389.21) |
| `market_safe_no_97 / D0_morning` | 477 | 468 | 98% | $4,697.91 | $4,680.00 | -$17.91 | -0.4% ± 1% | 59 ($581.90) |
| `nws_edge / D-1_evening` | 581 | 187 | 32% | $2,246.02 | $1,870.00 | -$376.02 | -16.7% ± 7% | 96 ($328.63) |
| `nws_edge / D0_morning` | 614 | 136 | 22% | $1,718.98 | $1,360.00 | -$358.98 | -20.9% ± 5% | 80 ($200.96) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $38.14 | -$5.29 | -$21.01 | -$52.20 | -$29.77 | $36.03 | -$25.25 | -$30.24 | $8.53 | - | - | - | - | - | - | - | -$3.33 | $4.32 | $18.31 | -$16.27 | -$76.36 | $43.16 | -$19.74 | -$89.46 | -$29.94 | -$11.64 | -$94.34 | -$21.13 | $12.10 | -$1.41 | $16.35 |
| `market_safe_no` | $2.77 | -$95.40 | $0.32 | $0.37 | -$10.04 | $1.35 | -$1.86 | -$20.69 | $10.91 | - | - | - | - | - | - | - | $3.50 | $11.72 | -$18.62 | -$2.14 | -$9.37 | $1.55 | -$45.90 | -$14.58 | -$12.65 | $8.80 | -$53.80 | -$34.67 | $19.93 | $19.89 | -$22.57 |
| `market_safe_no_97` | $5.76 | -$4.15 | -$11.90 | -$4.15 | -$3.34 | $6.84 | -$10.46 | -$2.08 | $6.12 | - | - | - | - | - | - | - | -$4.69 | $5.49 | -$22.98 | $5.58 | -$11.81 | -$11.90 | -$21.90 | $5.04 | $6.30 | $8.01 | -$12.44 | -$1.36 | $6.48 | $5.04 | -$2.26 |
| `longshot_no` | $7.57 | -$22.59 | -$11.61 | $7.03 | -$20.08 | $7.23 | -$2.73 | $4.60 | $6.59 | - | - | - | - | - | - | - | $6.33 | $6.95 | -$20.00 | -$1.94 | $7.40 | $7.47 | -$32.61 | $5.59 | $7.22 | $5.09 | -$22.21 | -$3.72 | $8.88 | $6.68 | -$14.63 |
| `nws_edge` | -$71.66 | $32.86 | -$27.79 | -$4.36 | -$19.38 | -$39.53 | $8.83 | -$29.56 | -$22.86 | - | - | - | - | - | - | - | -$63.35 | -$61.31 | -$3.83 | -$13.35 | $24.80 | -$79.72 | -$36.20 | $26.19 | -$48.04 | -$72.90 | $20.78 | -$63.82 | -$84.68 | -$24.69 | -$81.43 |
| `blend_edge` | -$47.41 | -$1.88 | -$52.53 | $6.36 | $12.06 | -$33.09 | -$51.25 | -$25.28 | -$36.90 | - | - | - | - | - | - | - | -$62.08 | -$77.82 | -$16.59 | -$9.94 | $39.25 | -$83.62 | -$35.51 | $10.70 | -$17.21 | -$38.99 | $32.23 | -$73.30 | -$69.23 | -$13.00 | -$98.70 |
| `blend_obs_edge` | -$50.71 | -$1.66 | -$52.32 | $6.36 | $19.48 | -$36.51 | -$54.17 | -$25.28 | -$36.79 | - | - | - | - | - | - | - | -$61.02 | -$78.24 | -$13.86 | -$5.27 | $40.69 | -$73.78 | -$36.39 | $10.70 | -$14.01 | -$30.88 | $40.83 | -$78.06 | -$74.34 | -$12.67 | -$91.43 |
| `blend_safe_no` | $1.03 | -$17.23 | $0.74 | - | -$7.95 | $0.27 | -$7.57 | -$9.44 | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | $0.37 | $0.27 | - | -$0.56 | $2.52 | $0.27 | - | - | - | -$4.77 | $1.12 | - | - |
| `blend_maker` | -$30.14 | -$13.02 | $3.84 | $29.37 | -$14.48 | -$14.97 | -$19.20 | -$11.34 | $7.92 | - | - | - | - | - | - | - | -$5.86 | -$28.55 | -$32.11 | -$27.14 | $32.27 | -$45.82 | -$30.12 | $0.35 | -$9.14 | -$17.12 | $15.29 | -$1.51 | -$30.94 | -$0.02 | -$12.72 |
| `calib_edge` | -$50.00 | $14.20 | -$47.07 | $19.00 | $18.41 | -$38.95 | -$50.50 | -$13.62 | -$2.93 | - | - | - | - | - | - | - | -$36.23 | -$69.61 | -$38.82 | -$10.94 | $42.83 | -$53.98 | -$27.56 | -$3.49 | $11.13 | -$27.86 | $49.30 | -$54.44 | -$67.55 | $9.60 | -$75.84 |
| `fade_nws_edge` | $25.39 | -$57.12 | -$2.81 | -$30.00 | -$11.16 | $4.45 | -$39.29 | -$9.05 | -$0.48 | - | - | - | - | - | - | - | $1.45 | $40.60 | -$21.69 | -$11.97 | -$81.53 | $43.98 | -$1.83 | -$70.17 | $4.82 | $12.25 | -$58.83 | $11.28 | $46.78 | -$17.59 | $14.66 |
| `fade_blend_edge` | $6.37 | -$28.01 | $21.07 | -$44.07 | -$35.43 | $1.79 | $3.13 | -$10.48 | $4.45 | - | - | - | - | - | - | - | $6.64 | $49.95 | -$10.81 | -$10.28 | -$80.93 | $50.02 | $4.04 | -$50.54 | -$22.45 | -$16.53 | -$56.23 | $21.68 | $34.92 | -$27.75 | $49.02 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.27 | - | - | $1.10 | - | - | - | $0.55 | - |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | -$0.11 | - | $4.16 | $2.84 | -$0.11 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | - | $1.49 | $1.03 | $1.31 | -$7.76 | - | - | $1.88 | - |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1349 | $8,349.90 | $201.13 | $570.95 (1247 bets) | 63% | 61% | - | 9.2% |
| `market_safe_no` | 1099 | $10,364.10 | $47.31 | $354.30 (1016 bets) | 95% | 92% | - | 3.9% |
| `market_safe_no_97` | 1283 | $12,614.30 | $21.57 | $208.55 | 98% | 98% | - | 1.8% |
| `longshot_no` | 966 | $9,407.10 | $21.85 | $149.35 | 98% | 97% | - | 1.8% |
| `nws_edge` | 1371 | $4,325.20 | $169.39 | $343.15 (1262 bets) | 33% | 27% | 69% | 11.9% |
| `blend_edge` | 1332 | $4,027.20 | $161.60 | $318.50 (1223 bets) | 31% | 25% | 60% | 11.9% |
| `blend_obs_edge` | 1308 | $3,990.60 | $160.31 | $315.90 (1199 bets) | 32% | 26% | 58% | 11.9% |
| `blend_safe_no` | 58 | $507.90 | $3.94 | $21.25 (45 bets) | 88% | 74% | 99% | 5.0% |
| `blend_maker` | 641 | $2,001.90 | $23.71 | -$229.30 | 32% | 27% | 66% | -10.3% |
| `calib_edge` | 1103 | $2,850.40 | $122.47 | $213.60 | 27% | 22% | 39% | 11.8% |
| `fade_nws_edge` | 1087 | $7,522.30 | $138.86 | $323.40 | 70% | 68% | 28% | 6.1% |
| `fade_blend_edge` | 1097 | $7,861.00 | $131.60 | $300.65 | 73% | 71% | 39% | 5.5% |
| `live_dead_no` | 19 | $168.20 | $0.88 | $14.90 | 89% | 93% | 100% | 9.4% |
| `live_likely_yes` | 36 | $147.80 | $2.14 | $8.15 (33 bets) | 42% | 41% | - | 7.0% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |

Maker orders: 1297 placed, 641 filled, 638 expired unfilled, 18 still resting (fill rate 50% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.2 | +1.6 | +2.2 | +1.6 |
| CHI | +1.1 | +0.8 | -0.0 | -0.5 |
| MIA | +1.6 | +1.1 | +0.9 | +0.3 |
| AUS | +1.7 | +1.5 | -2.9 | -3.3 |
| DEN | +1.3 | +1.6 | -1.7 | -3.0 |
| LAX | +0.7 | +0.9 | +2.7 | +2.7 |
| PHL | +1.8 | +1.1 | +0.8 | -0.3 |
| HOU | +1.3 | +0.7 | -0.0 | -0.3 |
| DAL | +2.3 | +1.9 | +0.1 | -0.3 |
| PHX | +1.2 | +0.8 | +4.1 | +3.7 |
| SAN | +0.2 | -0.1 | -0.1 | -0.9 |
| SEA | +1.4 | +1.2 | +0.1 | +0.2 |
| SFO | +0.9 | +0.5 | +0.5 | +0.3 |
| ATL | +1.8 | +1.7 | +0.3 | +0.0 |
| BOS | +1.5 | +1.3 | +1.2 | +1.1 |
| DCA | +1.4 | +1.2 | +0.8 | +0.1 |
| LAS | +0.5 | +0.4 | +2.1 | +1.4 |
| MSP | +1.6 | +0.8 | +0.3 | +0.1 |
| MSY | +1.4 | +1.4 | -0.8 | -1.0 |
| OKC | +1.0 | +0.7 | -2.1 | -2.5 |
| SAT | +1.4 | +1.0 | -0.8 | -1.5 |
| EWR | +1.8 | +1.4 | +0.6 | +0.4 |
| SDF | +1.5 | +1.2 | -0.1 | -1.0 |
| TTN | +1.6 | +1.0 | -0.7 | -0.5 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 636 | 1.15 | -0.07 | 55% |
| blend_edge (bias-corrected) | D-1_evening | 636 | 1.76 | -0.12 | 38% |
| nws_hourly | D-1_evening | 636 | 1.93 | -0.04 | 17% |
| om_nbm | D-1_evening | 636 | 2.04 | -0.05 | 31% |
| om_icon | D-1_evening | 636 | 2.38 | +0.25 | 26% |
| nws_grid | D-1_evening | 636 | 2.41 | -0.25 | 17% |
| nws_text | D-1_evening | 636 | 2.41 | -0.24 | 17% |
| nws_edge (bias-corrected) | D-1_evening | 636 | 2.50 | +0.12 | 29% |
| om_hrrr | D-1_evening | 636 | 2.73 | +0.98 | 23% |
| om_best | D-1_evening | 636 | 2.73 | +0.98 | 23% |
| om_gfs | D-1_evening | 636 | 2.73 | +0.98 | 23% |
| om_ecmwf | D-1_evening | 636 | 2.94 | +0.61 | 19% |
| om_gem | D-1_evening | 636 | 3.60 | +2.31 | 22% |
| market (price-implied) | D0_morning | 670 | 0.90 | +0.02 | 69% |
| blend_edge (bias-corrected) | D0_morning | 670 | 1.54 | +0.02 | 45% |
| om_nbm | D0_morning | 670 | 1.92 | -0.47 | 38% |
| om_icon | D0_morning | 670 | 2.09 | +0.20 | 30% |
| om_best | D0_morning | 670 | 2.16 | +0.70 | 29% |
| om_gfs | D0_morning | 670 | 2.16 | +0.70 | 29% |
| om_hrrr | D0_morning | 670 | 2.16 | +0.70 | 29% |
| nws_text | D0_morning | 670 | 2.28 | -0.35 | 19% |
| nws_grid | D0_morning | 670 | 2.28 | -0.36 | 19% |
| nws_edge (bias-corrected) | D0_morning | 670 | 2.30 | -0.07 | 31% |
| om_ecmwf | D0_morning | 670 | 2.80 | +0.35 | 22% |
| om_gem | D0_morning | 670 | 3.27 | +2.21 | 23% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 3528 | 0.1250 | 0.0950 | market |
| `blend_edge` | D0_morning | 3732 | 0.1176 | 0.0684 | market |
| `blend_maker` | D-1_evening | 3444 | 0.1229 | 0.0954 | market |
| `blend_maker` | D0_morning | 3444 | 0.1089 | 0.0693 | market |
| `blend_obs_edge` | D-1_evening | 3528 | 0.1250 | 0.0950 | market |
| `blend_obs_edge` | D0_morning | 3732 | 0.1096 | 0.0684 | market |
| `blend_safe_no` | D-1_evening | 3528 | 0.1250 | 0.0950 | market |
| `blend_safe_no` | D0_morning | 3732 | 0.1096 | 0.0684 | market |
| `calib_edge` | D-1_evening | 3162 | 0.1042 | 0.0957 | market |
| `calib_edge` | D0_morning | 3444 | 0.0801 | 0.0691 | market |
| `fade_blend_edge` | D-1_evening | 3162 | 0.1228 | 0.0957 | market |
| `fade_blend_edge` | D0_morning | 3444 | 0.1169 | 0.0691 | market |
| `fade_nws_edge` | D-1_evening | 3162 | 0.1396 | 0.0957 | market |
| `fade_nws_edge` | D0_morning | 3444 | 0.1352 | 0.0691 | market |
| `nws_edge` | D-1_evening | 3528 | 0.1399 | 0.0950 | market |
| `nws_edge` | D0_morning | 3732 | 0.1341 | 0.0684 | market |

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
| kalshi | 15 | 2026-12-25 | 36852 |
| forecasts | 15 | 2026-12-25 | 4672 |
| obs | 15 | 2026-12-25 | 424 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8584. Settled Kalshi markets stored: 6138.
