# Kalshi weather paper-trading report
_Updated 2026-12-28 13:06 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1443 | 888 | 62% | $9,171.64 | $8,880.00 | -$291.64 | -3.2% ± 2% | 186 ($1,130.48) |
| `market_safe_no` | 1173 | 1084 | 92% | $11,114.79 | $10,840.00 | -$274.79 | -2.5% ± 1% | 164 ($1,553.80) |
| `market_safe_no_97` | 1369 | 1340 | 98% | $13,483.09 | $13,400.00 | -$83.09 | -0.6% ± 0% | 178 ($1,753.54) |
| `longshot_no` | 1096 | 1063 | 97% | $10,696.08 | $10,630.00 | -$66.08 | -0.6% ± 1% | 264 ($2,571.96) |
| `nws_edge` | 1467 | 390 | 27% | $4,854.23 | $3,900.00 | -$954.23 | -19.7% ± 5% | 189 ($661.81) |
| `blend_edge` | 1425 | 354 | 25% | $4,502.35 | $3,540.00 | -$962.35 | -21.4% ± 8% | 183 ($630.61) |
| `blend_obs_edge` | 1399 | 353 | 25% | $4,460.69 | $3,530.00 | -$930.69 | -20.9% ± 8% | 180 ($639.49) |
| `blend_safe_no` | 51 | 40 | 78% | $454.18 | $400.00 | -$54.18 | -11.9% ± 10% | 19 ($162.59) |
| `blend_maker` | 690 | 184 | 27% | $2,173.15 | $1,840.00 | -$333.15 | -15.3% ± 6% | 86 ($289.68) |
| `calib_edge` | 1185 | 258 | 22% | $3,224.71 | $2,580.00 | -$644.71 | -20.0% ± 10% | 160 ($479.14) |
| `fade_nws_edge` | 1167 | 799 | 68% | $8,179.39 | $7,990.00 | -$189.39 | -2.3% ± 2% | 163 ($1,099.63) |
| `fade_blend_edge` | 1182 | 849 | 72% | $8,595.14 | $8,490.00 | -$105.14 | -1.2% ± 2% | 165 ($1,142.61) |
| `live_dead_no` | 18 | 17 | 94% | $159.35 | $170.00 | $10.65 | +6.7% ± 124% | 3 ($27.67) |
| `live_likely_yes` | 40 | 16 | 40% | $162.41 | $160.00 | -$2.41 | -1.5% ± 58% | 2 ($17.38) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `fav95_nonweather` | 5 | 5 | 100% | $49.00 | $50.00 | $1.00 | +2.0% ± 1% | 41 ($399.59) |
| `gas_longshot_yes` | 0 | - | - | $0.00 | $0.00 | $0.00 | - | 0 |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 687 | 211 | 31% | $2,625.13 | $2,110.00 | -$515.13 | -19.6% ± 9% | 100 ($409.26) |
| `blend_edge / D0_morning` | 738 | 143 | 19% | $1,877.22 | $1,430.00 | -$447.22 | -23.8% ± 13% | 83 ($221.35) |
| `blend_maker / D-1_evening` | 245 | 92 | 38% | $1,023.30 | $920.00 | -$103.30 | -10.1% ± 8% | 28 ($127.18) |
| `blend_maker / D0_morning` | 445 | 92 | 21% | $1,149.85 | $920.00 | -$229.85 | -20.0% ± 8% | 58 ($162.50) |
| `blend_obs_edge / D-1_evening` | 687 | 211 | 31% | $2,625.13 | $2,110.00 | -$515.13 | -19.6% ± 9% | 100 ($409.26) |
| `blend_obs_edge / D0_morning` | 712 | 142 | 20% | $1,835.56 | $1,420.00 | -$415.56 | -22.6% ± 14% | 80 ($230.23) |
| `blend_safe_no / D-1_evening` | 30 | 23 | 77% | $274.84 | $230.00 | -$44.84 | -16.3% ± 8% | 9 ($79.77) |
| `blend_safe_no / D0_morning` | 21 | 17 | 81% | $179.34 | $170.00 | -$9.34 | -5.2% ± 20% | 10 ($82.82) |
| `calib_edge / D-1_evening` | 554 | 145 | 26% | $1,819.17 | $1,450.00 | -$369.17 | -20.3% ± 11% | 87 ($306.11) |
| `calib_edge / D0_morning` | 631 | 113 | 18% | $1,405.54 | $1,130.00 | -$275.54 | -19.6% ± 16% | 73 ($173.03) |
| `fade_blend_edge / D-1_evening` | 609 | 412 | 68% | $4,103.66 | $4,120.00 | $16.34 | +0.4% ± 3% | 96 ($619.68) |
| `fade_blend_edge / D0_morning` | 573 | 437 | 76% | $4,491.48 | $4,370.00 | -$121.48 | -2.7% ± 3% | 69 ($522.93) |
| `fade_nws_edge / D-1_evening` | 598 | 387 | 65% | $3,890.39 | $3,870.00 | -$20.39 | -0.5% ± 3% | 90 ($568.12) |
| `fade_nws_edge / D0_morning` | 569 | 412 | 72% | $4,289.00 | $4,120.00 | -$169.00 | -3.9% ± 3% | 73 ($531.51) |
| `fav95_nonweather / nonweather` | 5 | 5 | 100% | $49.00 | $50.00 | $1.00 | +2.0% ± 1% | 41 ($399.59) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 18 | 17 | 94% | $159.35 | $170.00 | $10.65 | +6.7% ± 124% | 3 ($27.67) |
| `live_likely_yes / D0_live` | 40 | 16 | 40% | $162.41 | $160.00 | -$2.41 | -1.5% ± 58% | 2 ($17.38) |
| `longshot_no / D-1_evening` | 642 | 621 | 97% | $6,266.91 | $6,210.00 | -$56.91 | -0.9% ± 1% | 182 ($1,773.97) |
| `longshot_no / D0_morning` | 454 | 442 | 97% | $4,429.17 | $4,420.00 | -$9.17 | -0.2% ± 1% | 82 ($797.99) |
| `market_favorite / D-1_evening` | 728 | 400 | 55% | $4,071.33 | $4,000.00 | -$71.33 | -1.8% ± 3% | 102 ($561.59) |
| `market_favorite / D0_morning` | 715 | 488 | 68% | $5,100.31 | $4,880.00 | -$220.31 | -4.3% ± 3% | 84 ($568.89) |
| `market_safe_no / D-1_evening` | 657 | 619 | 94% | $6,228.34 | $6,190.00 | -$38.34 | -0.6% ± 1% | 106 ($1,005.08) |
| `market_safe_no / D0_morning` | 516 | 465 | 90% | $4,886.45 | $4,650.00 | -$236.45 | -4.8% ± 1% | 58 ($548.72) |
| `market_safe_no_97 / D-1_evening` | 794 | 776 | 98% | $7,818.95 | $7,760.00 | -$58.95 | -0.8% ± 1% | 125 ($1,231.28) |
| `market_safe_no_97 / D0_morning` | 575 | 564 | 98% | $5,664.14 | $5,640.00 | -$24.14 | -0.4% ± 1% | 53 ($522.26) |
| `nws_edge / D-1_evening` | 718 | 228 | 32% | $2,756.47 | $2,280.00 | -$476.47 | -17.3% ± 9% | 101 ($397.38) |
| `nws_edge / D0_morning` | 749 | 162 | 22% | $2,097.76 | $1,620.00 | -$477.76 | -22.8% ± 4% | 88 ($264.43) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | Financials | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $40.00 | $18.14 | -$22.34 | -$57.93 | -$28.34 | $68.21 | -$9.38 | -$40.88 | - | -$0.09 | - | - | - | - | - | - | - | $16.80 | $12.90 | $6.70 | -$19.13 | -$55.41 | $56.14 | -$21.12 | -$66.11 | -$65.29 | -$33.40 | -$100.76 | -$6.68 | $5.30 | -$13.19 | $24.22 |
| `market_safe_no` | $7.66 | -$89.02 | $4.29 | $5.18 | -$14.12 | $6.73 | $4.87 | -$43.47 | - | $6.12 | - | - | - | - | - | - | - | -$2.09 | $14.49 | -$10.84 | -$1.47 | -$6.22 | $5.90 | -$47.93 | -$10.14 | -$19.61 | $11.12 | -$60.83 | -$46.51 | $5.01 | $23.48 | -$17.39 |
| `market_safe_no_97` | $8.19 | -$3.25 | -$9.56 | -$2.26 | -$11.63 | $8.73 | -$8.66 | $0.53 | - | $7.29 | - | - | - | - | - | - | - | -$2.44 | $7.11 | -$41.54 | $6.66 | -$10.82 | -$10.46 | -$40.73 | $6.66 | $8.28 | $9.81 | -$10.37 | $0.44 | $8.10 | -$2.89 | -$0.28 |
| `longshot_no` | $11.30 | -$17.90 | -$7.51 | $12.82 | -$26.52 | $13.58 | $0.82 | $7.21 | - | -$0.11 | - | - | - | - | - | - | - | $0.71 | $9.77 | -$35.04 | $0.25 | $10.06 | $9.83 | -$47.00 | $8.88 | $0.40 | $7.26 | -$19.30 | $0.87 | $2.53 | $0.79 | -$9.78 |
| `nws_edge` | -$78.26 | $20.00 | -$39.12 | -$2.28 | -$26.59 | -$70.15 | -$25.59 | -$23.71 | - | -$19.44 | - | - | - | - | - | - | - | -$76.70 | -$76.37 | $0.04 | -$28.05 | -$14.41 | -$90.05 | -$39.22 | $13.39 | -$12.52 | -$65.82 | $1.03 | -$97.11 | -$88.35 | -$4.98 | -$109.97 |
| `blend_edge` | -$62.27 | -$38.14 | -$53.45 | -$9.06 | $2.31 | -$55.13 | -$83.82 | -$14.70 | - | -$39.05 | - | - | - | - | - | - | - | -$75.22 | -$85.94 | -$14.43 | -$31.96 | $19.30 | -$86.20 | -$44.29 | -$3.36 | $18.31 | -$22.50 | $11.12 | -$116.71 | -$68.54 | -$8.21 | -$100.41 |
| `blend_obs_edge` | -$65.57 | -$37.81 | -$53.13 | -$10.65 | $8.57 | -$54.50 | -$86.74 | -$15.55 | - | -$38.94 | - | - | - | - | - | - | - | -$74.27 | -$88.05 | -$14.03 | -$22.29 | $20.85 | -$73.23 | -$45.17 | -$5.02 | $17.45 | -$16.51 | $19.83 | -$121.58 | -$73.33 | -$7.88 | -$93.14 |
| `blend_safe_no` | $1.03 | -$17.23 | $0.74 | - | -$7.95 | $0.27 | -$6.83 | -$4.39 | - | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | -$6.73 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.46 | -$4.77 | $1.39 | $0.27 | - |
| `blend_maker` | -$35.40 | -$29.93 | $8.58 | $32.07 | -$24.12 | -$17.22 | -$41.73 | -$4.58 | - | $11.22 | - | - | - | - | - | - | - | -$10.01 | -$26.63 | -$38.21 | -$36.97 | $21.53 | -$56.84 | -$40.94 | -$11.21 | $6.38 | $5.17 | -$3.84 | -$5.57 | -$36.20 | $14.02 | -$12.72 |
| `calib_edge` | -$58.84 | -$15.97 | -$46.82 | $7.37 | $10.05 | -$54.22 | -$70.29 | -$2.93 | - | -$2.55 | - | - | - | - | - | - | - | -$38.75 | -$76.14 | -$35.17 | -$27.96 | $21.73 | -$51.94 | -$36.34 | -$19.21 | $50.99 | -$16.83 | $33.16 | -$91.89 | -$59.31 | $19.41 | -$82.26 |
| `fade_nws_edge` | $22.66 | -$50.89 | $5.14 | -$39.29 | -$13.10 | $26.01 | -$16.08 | -$23.25 | - | -$12.83 | - | - | - | - | - | - | - | $5.65 | $44.99 | -$32.13 | -$5.22 | -$52.93 | $50.31 | -$7.24 | -$63.76 | -$40.80 | -$2.94 | -$47.00 | $35.53 | $44.40 | -$48.94 | $32.32 |
| `fade_blend_edge` | $14.95 | $0.96 | $16.34 | -$36.56 | -$32.43 | $15.20 | $24.77 | -$29.60 | - | -$2.55 | - | - | - | - | - | - | - | $10.95 | $51.46 | -$19.33 | $3.32 | -$67.77 | $46.98 | $5.42 | -$42.78 | -$68.07 | -$40.31 | -$39.20 | $54.19 | $28.27 | -$39.76 | $40.41 |
| `live_dead_no` | $0.65 | - | - | - | - | - | $0.37 | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.73 | $1.41 | - | $1.10 | - | - | - | $0.55 | - |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | -$0.11 | - | -$1.62 | $2.84 | - | $1.00 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | $3.42 | $1.49 | $1.03 | $1.31 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `fav95_nonweather` | - | - | - | - | - | - | - | - | $1.00 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `gas_longshot_yes` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1629 | $10,058.60 | $243.52 | $665.00 (1527 bets) | 63% | 62% | - | 9.0% |
| `market_safe_no` | 1337 | $12,611.30 | $57.29 | $412.80 (1254 bets) | 95% | 92% | - | 3.7% |
| `market_safe_no_97` | 1547 | $15,210.70 | $25.93 | $249.55 | 98% | 98% | - | 1.8% |
| `longshot_no` | 1360 | $13,236.90 | $31.14 | $213.10 | 98% | 97% | - | 1.8% |
| `nws_edge` | 1656 | $5,309.10 | $206.94 | $411.80 (1547 bets) | 33% | 27% | 69% | 11.7% |
| `blend_edge` | 1608 | $4,936.30 | $196.66 | $379.60 (1499 bets) | 32% | 25% | 60% | 11.7% |
| `blend_obs_edge` | 1579 | $4,904.60 | $195.58 | $378.25 (1470 bets) | 32% | 25% | 59% | 11.7% |
| `blend_safe_no` | 70 | $612.10 | $4.67 | $23.85 (57 bets) | 88% | 78% | 98% | 4.7% |
| `blend_maker` | 758 | $2,392.60 | $28.19 | -$262.15 | 32% | 27% | 66% | -9.8% |
| `calib_edge` | 1345 | $3,552.60 | $151.25 | $257.90 | 28% | 22% | 40% | 11.5% |
| `fade_nws_edge` | 1330 | $9,105.70 | $173.32 | $389.35 | 70% | 68% | 27% | 6.2% |
| `fade_blend_edge` | 1347 | $9,574.10 | $163.65 | $360.15 | 72% | 72% | 38% | 5.5% |
| `live_dead_no` | 21 | $186.00 | $1.02 | $19.30 | 89% | 94% | 100% | 10.9% |
| `live_likely_yes` | 42 | $177.10 | $2.69 | $10.05 (39 bets) | 43% | 40% | - | 7.2% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |
| `fav95_nonweather` | 46 | $447.50 | $1.09 | $18.05 | 98% | 100% | - | 4.3% |

Maker orders: 1578 placed, 758 filled, 802 expired unfilled, 18 still resting (fill rate 49% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.3 | +1.6 | +2.1 | +1.6 |
| CHI | +1.1 | +0.8 | +0.1 | -0.5 |
| MIA | +1.5 | +0.9 | +0.8 | +0.2 |
| AUS | +1.7 | +1.6 | -3.2 | -4.1 |
| DEN | +1.4 | +1.8 | -1.7 | -3.0 |
| LAX | +0.8 | +0.9 | +2.7 | +2.8 |
| PHL | +1.9 | +1.2 | +0.9 | +0.0 |
| HOU | +1.3 | +0.9 | -0.0 | -0.4 |
| DAL | +2.4 | +2.0 | +0.1 | -0.4 |
| PHX | +1.3 | +1.0 | +4.0 | +3.7 |
| SAN | +0.2 | +0.0 | -0.2 | -1.0 |
| SEA | +1.6 | +1.5 | +0.2 | +0.3 |
| SFO | +0.8 | +0.3 | +0.5 | +0.2 |
| ATL | +1.8 | +1.7 | +0.3 | +0.0 |
| BOS | +1.5 | +1.3 | +1.1 | +1.0 |
| DCA | +1.4 | +1.2 | +0.9 | +0.3 |
| LAS | +0.5 | +0.4 | +2.1 | +1.3 |
| MSP | +2.0 | +1.5 | +0.5 | +0.4 |
| MSY | +1.3 | +1.5 | -0.8 | -0.9 |
| OKC | +1.0 | +0.9 | -2.0 | -2.5 |
| SAT | +1.5 | +1.4 | -0.8 | -1.6 |
| EWR | +1.8 | +1.4 | +0.5 | +0.3 |
| SDF | +1.5 | +1.2 | +0.1 | -0.7 |
| TTN | +1.7 | +1.1 | -0.7 | -0.5 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 780 | 1.16 | -0.06 | 55% |
| blend_edge (bias-corrected) | D-1_evening | 780 | 1.73 | -0.08 | 39% |
| nws_hourly | D-1_evening | 780 | 1.96 | -0.02 | 16% |
| om_nbm | D-1_evening | 780 | 2.12 | -0.03 | 29% |
| nws_grid | D-1_evening | 780 | 2.40 | -0.11 | 17% |
| nws_text | D-1_evening | 780 | 2.40 | -0.11 | 17% |
| om_icon | D-1_evening | 780 | 2.42 | +0.31 | 26% |
| nws_edge (bias-corrected) | D-1_evening | 780 | 2.46 | +0.23 | 30% |
| om_hrrr | D-1_evening | 780 | 2.74 | +0.96 | 23% |
| om_best | D-1_evening | 780 | 2.74 | +0.96 | 23% |
| om_gfs | D-1_evening | 780 | 2.74 | +0.96 | 23% |
| om_ecmwf | D-1_evening | 780 | 3.00 | +0.64 | 19% |
| om_gem | D-1_evening | 780 | 3.73 | +2.52 | 20% |
| market (price-implied) | D0_morning | 814 | 0.90 | +0.06 | 70% |
| blend_edge (bias-corrected) | D0_morning | 814 | 1.53 | +0.06 | 45% |
| om_nbm | D0_morning | 814 | 1.96 | -0.46 | 36% |
| om_icon | D0_morning | 814 | 2.15 | +0.25 | 28% |
| om_best | D0_morning | 814 | 2.19 | +0.70 | 29% |
| om_gfs | D0_morning | 814 | 2.19 | +0.70 | 29% |
| om_hrrr | D0_morning | 814 | 2.19 | +0.70 | 29% |
| nws_text | D0_morning | 814 | 2.28 | -0.22 | 19% |
| nws_grid | D0_morning | 814 | 2.28 | -0.23 | 19% |
| nws_edge (bias-corrected) | D0_morning | 814 | 2.30 | +0.06 | 31% |
| om_ecmwf | D0_morning | 814 | 2.86 | +0.34 | 21% |
| om_gem | D0_morning | 814 | 3.38 | +2.33 | 21% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 4368 | 0.1239 | 0.0943 | market |
| `blend_edge` | D0_morning | 4572 | 0.1165 | 0.0672 | market |
| `blend_maker` | D-1_evening | 4284 | 0.1222 | 0.0946 | market |
| `blend_maker` | D0_morning | 4284 | 0.1078 | 0.0679 | market |
| `blend_obs_edge` | D-1_evening | 4368 | 0.1239 | 0.0943 | market |
| `blend_obs_edge` | D0_morning | 4572 | 0.1085 | 0.0672 | market |
| `blend_safe_no` | D-1_evening | 4368 | 0.1239 | 0.0943 | market |
| `blend_safe_no` | D0_morning | 4572 | 0.1085 | 0.0672 | market |
| `calib_edge` | D-1_evening | 4002 | 0.1035 | 0.0948 | market |
| `calib_edge` | D0_morning | 4284 | 0.0791 | 0.0677 | market |
| `fade_blend_edge` | D-1_evening | 4002 | 0.1221 | 0.0948 | market |
| `fade_blend_edge` | D0_morning | 4284 | 0.1158 | 0.0677 | market |
| `fade_nws_edge` | D-1_evening | 4002 | 0.1400 | 0.0948 | market |
| `fade_nws_edge` | D0_morning | 4284 | 0.1359 | 0.0677 | market |
| `nws_edge` | D-1_evening | 4368 | 0.1402 | 0.0943 | market |
| `nws_edge` | D0_morning | 4572 | 0.1349 | 0.0672 | market |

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
- `fav95_nonweather`: Outside weather: in Companies, Elections and Financials markets scheduled to close within 24 hours, buy whichever side is offered at 95-99c (backtest idea). By-category results are in the "Net by city" table.
- `gas_longshot_yes`: Outside weather: buy YES on AAA gas-price brackets priced 5-20c (midpoint) 18-30 hours before their scheduled close (backtest lead from Dec 28).

## Data collected

| Feed | Days stored | Latest file | Rows in latest file |
| :--- | ---: | ---: | ---: |
| kalshi | 18 | 2026-12-28 | 34960 |
| forecasts | 18 | 2026-12-28 | 4372 |
| obs | 18 | 2026-12-28 | 413 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8656. Settled Kalshi markets stored: 7379.
