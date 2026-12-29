# Kalshi weather paper-trading report
_Updated 2026-12-29 14:08 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1603 | 995 | 62% | $10,168.04 | $9,950.00 | -$218.04 | -2.1% ± 2% | 122 ($721.15) |
| `market_safe_no` | 1308 | 1209 | 92% | $12,396.01 | $12,090.00 | -$306.01 | -2.5% ± 1% | 109 ($1,027.11) |
| `market_safe_no_97` | 1519 | 1488 | 98% | $14,960.95 | $14,880.00 | -$80.95 | -0.5% ± 0% | 102 ($1,005.42) |
| `longshot_no` | 1320 | 1281 | 97% | $12,879.32 | $12,810.00 | -$69.32 | -0.5% ± 0% | 154 ($1,497.88) |
| `nws_edge` | 1630 | 430 | 26% | $5,438.91 | $4,300.00 | -$1,138.91 | -20.9% ± 4% | 126 ($441.86) |
| `blend_edge` | 1582 | 396 | 25% | $5,063.38 | $3,960.00 | -$1,103.38 | -21.8% ± 7% | 122 ($376.70) |
| `blend_obs_edge` | 1553 | 395 | 25% | $5,022.90 | $3,950.00 | -$1,072.90 | -21.4% ± 7% | 119 ($397.52) |
| `blend_safe_no` | 61 | 48 | 79% | $539.65 | $480.00 | -$59.65 | -11.1% ± 8% | 9 ($77.12) |
| `blend_maker` | 761 | 203 | 27% | $2,411.49 | $2,030.00 | -$381.49 | -15.8% ± 5% | 51 ($198.17) |
| `calib_edge` | 1322 | 289 | 22% | $3,647.95 | $2,890.00 | -$757.95 | -20.8% ± 9% | 108 ($312.97) |
| `fade_nws_edge` | 1309 | 901 | 69% | $9,128.48 | $9,010.00 | -$118.48 | -1.3% ± 2% | 107 ($712.18) |
| `fade_blend_edge` | 1326 | 951 | 72% | $9,578.42 | $9,510.00 | -$68.42 | -0.7% ± 2% | 106 ($762.51) |
| `live_dead_no` | 20 | 19 | 95% | $177.29 | $190.00 | $12.71 | +7.2% ± 111% | 3 ($28.62) |
| `live_likely_yes` | 42 | 18 | 43% | $179.79 | $180.00 | $0.21 | +0.1% ± 55% | 1 ($0.11) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `fav95_nonweather` | 181 | 175 | 97% | $1,761.26 | $1,750.00 | -$11.26 | -0.6% ± 1% | 40 ($387.35) |
| `gas_longshot_yes` | 0 | - | - | $0.00 | $0.00 | $0.00 | - | 0 |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 767 | 239 | 31% | $2,977.25 | $2,390.00 | -$587.25 | -19.7% ± 8% | 66 ($231.56) |
| `blend_edge / D0_morning` | 815 | 157 | 19% | $2,086.13 | $1,570.00 | -$516.13 | -24.7% ± 12% | 56 ($145.14) |
| `blend_maker / D-1_evening` | 270 | 101 | 37% | $1,133.34 | $1,010.00 | -$123.34 | -10.9% ± 7% | 18 ($81.24) |
| `blend_maker / D0_morning` | 491 | 102 | 21% | $1,278.15 | $1,020.00 | -$258.15 | -20.2% ± 7% | 33 ($116.93) |
| `blend_obs_edge / D-1_evening` | 767 | 239 | 31% | $2,977.25 | $2,390.00 | -$587.25 | -19.7% ± 8% | 66 ($231.56) |
| `blend_obs_edge / D0_morning` | 786 | 156 | 20% | $2,045.65 | $1,560.00 | -$485.65 | -23.7% ± 13% | 53 ($165.96) |
| `blend_safe_no / D-1_evening` | 35 | 28 | 80% | $321.49 | $280.00 | -$41.49 | -12.9% ± 7% | 4 ($33.12) |
| `blend_safe_no / D0_morning` | 26 | 20 | 77% | $218.16 | $200.00 | -$18.16 | -8.3% ± 17% | 5 ($44.00) |
| `calib_edge / D-1_evening` | 623 | 167 | 27% | $2,077.14 | $1,670.00 | -$407.14 | -19.6% ± 10% | 61 ($224.40) |
| `calib_edge / D0_morning` | 699 | 122 | 17% | $1,570.81 | $1,220.00 | -$350.81 | -22.3% ± 14% | 47 ($88.57) |
| `fade_blend_edge / D-1_evening` | 688 | 463 | 67% | $4,595.55 | $4,630.00 | $34.45 | +0.7% ± 3% | 63 ($440.21) |
| `fade_blend_edge / D0_morning` | 638 | 488 | 76% | $4,982.87 | $4,880.00 | -$102.87 | -2.1% ± 2% | 43 ($322.30) |
| `fade_nws_edge / D-1_evening` | 671 | 437 | 65% | $4,340.17 | $4,370.00 | $29.83 | +0.7% ± 3% | 62 ($384.56) |
| `fade_nws_edge / D0_morning` | 638 | 464 | 73% | $4,788.31 | $4,640.00 | -$148.31 | -3.1% ± 3% | 45 ($327.62) |
| `fav95_nonweather / nonweather` | 181 | 175 | 97% | $1,761.26 | $1,750.00 | -$11.26 | -0.6% ± 1% | 40 ($387.35) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 20 | 19 | 95% | $177.29 | $190.00 | $12.71 | +7.2% ± 111% | 3 ($28.62) |
| `live_likely_yes / D0_live` | 42 | 18 | 43% | $179.79 | $180.00 | $0.21 | +0.1% ± 55% | 1 ($0.11) |
| `longshot_no / D-1_evening` | 789 | 764 | 97% | $7,701.44 | $7,640.00 | -$61.44 | -0.8% ± 1% | 108 ($1,051.94) |
| `longshot_no / D0_morning` | 531 | 517 | 97% | $5,177.88 | $5,170.00 | -$7.88 | -0.2% ± 1% | 46 ($445.94) |
| `market_favorite / D-1_evening` | 810 | 451 | 56% | $4,531.03 | $4,510.00 | -$21.03 | -0.5% ± 3% | 68 ($366.19) |
| `market_favorite / D0_morning` | 793 | 544 | 69% | $5,637.01 | $5,440.00 | -$197.01 | -3.5% ± 3% | 54 ($354.96) |
| `market_safe_no / D-1_evening` | 739 | 694 | 94% | $7,007.12 | $6,940.00 | -$67.12 | -1.0% ± 1% | 71 ($668.89) |
| `market_safe_no / D0_morning` | 569 | 515 | 91% | $5,388.89 | $5,150.00 | -$238.89 | -4.4% ± 1% | 38 ($358.22) |
| `market_safe_no_97 / D-1_evening` | 896 | 877 | 98% | $8,823.83 | $8,770.00 | -$53.83 | -0.6% ± 0% | 75 ($739.65) |
| `market_safe_no_97 / D0_morning` | 623 | 611 | 98% | $6,137.12 | $6,110.00 | -$27.12 | -0.4% ± 1% | 27 ($265.77) |
| `nws_edge / D-1_evening` | 799 | 251 | 31% | $3,088.73 | $2,510.00 | -$578.73 | -18.7% ± 8% | 68 ($277.20) |
| `nws_edge / D0_morning` | 831 | 179 | 22% | $2,350.18 | $1,790.00 | -$560.18 | -23.8% ± 4% | 58 ($164.66) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | Financials | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $32.58 | $36.18 | -$30.87 | -$50.60 | -$40.02 | $75.39 | -$0.48 | -$36.56 | - | -$9.75 | - | - | - | - | - | - | - | $18.83 | $29.22 | $4.21 | -$9.45 | -$52.77 | $64.73 | $0.76 | -$72.50 | -$57.80 | -$19.33 | -$109.83 | -$28.45 | $19.69 | -$6.95 | $25.73 |
| `market_safe_no` | $0.70 | -$86.33 | $6.24 | $8.68 | -$11.92 | $9.32 | $7.84 | -$40.14 | - | $9.26 | - | - | - | - | - | - | - | -$0.71 | $15.96 | -$13.90 | $0.83 | -$3.36 | -$8.55 | -$53.40 | -$7.74 | -$18.97 | $11.96 | -$76.66 | -$63.45 | $6.78 | $23.94 | -$22.39 |
| `market_safe_no_97` | $8.73 | -$1.72 | -$9.02 | -$0.64 | -$10.46 | $10.08 | -$8.66 | $1.52 | - | $9.00 | - | - | - | - | - | - | - | -$1.99 | $7.74 | -$40.64 | $8.19 | -$19.65 | -$9.83 | -$39.20 | $7.11 | $9.00 | $10.17 | -$9.56 | -$8.84 | $8.55 | -$2.44 | $1.61 |
| `longshot_no` | $4.61 | -$14.33 | -$6.23 | $15.27 | -$23.69 | $16.69 | $2.12 | $10.14 | - | $2.90 | - | - | - | - | - | - | - | $1.53 | $11.60 | -$41.00 | $3.54 | $2.81 | $13.33 | -$43.52 | $10.53 | $1.49 | $7.62 | -$25.52 | -$17.02 | $2.98 | $1.70 | -$6.87 |
| `nws_edge` | -$76.80 | $4.86 | -$25.82 | -$7.12 | -$22.48 | -$81.35 | -$39.37 | -$42.15 | - | -$20.19 | - | - | - | - | - | - | - | -$92.11 | -$95.17 | $2.66 | -$44.42 | -$20.44 | -$103.59 | -$60.69 | $14.59 | -$23.40 | -$85.32 | $3.53 | -$90.64 | -$105.89 | $2.80 | -$130.40 |
| `blend_edge` | -$56.91 | -$61.60 | -$51.33 | -$2.86 | $6.42 | -$47.03 | -$96.00 | -$23.12 | - | -$42.95 | - | - | - | - | - | - | - | -$85.32 | -$101.46 | -$14.81 | -$48.44 | $15.59 | -$99.74 | -$65.81 | -$2.16 | $7.21 | -$37.94 | $22.64 | -$104.34 | -$86.08 | -$16.86 | -$110.48 |
| `blend_obs_edge` | -$60.21 | -$61.16 | -$51.01 | -$4.45 | $14.33 | -$41.71 | -$98.92 | -$23.86 | - | -$40.11 | - | - | - | - | - | - | - | -$84.37 | -$103.57 | -$14.41 | -$38.77 | $17.14 | -$94.54 | -$66.58 | -$5.66 | $1.28 | -$33.85 | $32.82 | -$106.17 | -$90.87 | -$16.53 | -$101.72 |
| `blend_safe_no` | $1.03 | -$17.23 | $1.39 | - | -$7.95 | $0.73 | -$5.23 | -$4.39 | - | -$16.05 | - | - | - | - | - | - | - | - | $0.74 | -$6.27 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.83 | -$12.98 | $1.39 | $0.27 | $0.27 |
| `blend_maker` | -$27.23 | -$43.10 | $16.66 | $36.00 | -$22.44 | -$13.96 | -$47.08 | -$13.31 | - | $9.37 | - | - | - | - | - | - | - | -$11.23 | -$30.90 | -$33.38 | -$44.35 | $17.88 | -$64.93 | -$49.47 | -$12.84 | $2.73 | -$5.46 | -$6.90 | $16.14 | -$47.12 | $1.51 | -$8.08 |
| `calib_edge` | -$51.99 | -$39.32 | -$39.54 | $13.57 | $16.65 | -$49.01 | -$72.10 | -$15.76 | - | -$2.97 | - | - | - | - | - | - | - | -$48.85 | -$91.66 | -$25.69 | -$39.61 | $10.86 | -$73.25 | -$57.75 | -$20.08 | $43.45 | -$28.59 | $42.62 | -$88.18 | -$66.65 | $10.76 | -$84.86 |
| `fade_nws_edge` | $15.24 | -$40.45 | -$13.19 | -$38.32 | -$24.78 | $32.55 | -$4.34 | -$13.03 | - | -$15.13 | - | - | - | - | - | - | - | $18.28 | $61.31 | -$40.55 | $5.55 | -$51.54 | $58.90 | $8.41 | -$69.65 | -$31.56 | $11.13 | -$56.07 | $23.05 | $58.79 | -$58.55 | $45.47 |
| `fade_blend_edge` | $4.78 | $19.00 | $9.13 | -$47.53 | -$44.11 | $3.06 | $33.98 | -$26.49 | - | -$2.88 | - | - | - | - | - | - | - | $18.23 | $64.66 | -$24.11 | $14.19 | -$69.13 | $55.57 | $23.42 | -$48.67 | -$58.65 | -$27.74 | -$56.65 | $39.05 | $42.66 | -$33.52 | $43.33 |
| `live_dead_no` | $0.65 | - | - | - | - | - | $0.37 | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.73 | $1.41 | - | $2.79 | - | - | - | $0.55 | $0.37 |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | $0.82 | - | $0.07 | $2.84 | - | $1.00 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | $3.42 | $1.49 | $1.03 | $1.31 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `fav95_nonweather` | - | - | - | - | - | - | - | - | -$11.26 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `gas_longshot_yes` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1725 | $10,630.70 | $258.49 | $690.85 (1623 bets) | 63% | 62% | - | 8.9% |
| `market_safe_no` | 1417 | $13,362.20 | $60.92 | $429.15 (1334 bets) | 95% | 92% | - | 3.7% |
| `market_safe_no_97` | 1621 | $15,939.30 | $27.07 | $257.25 | 98% | 98% | - | 1.8% |
| `longshot_no` | 1474 | $14,343.30 | $33.90 | $226.05 | 98% | 97% | - | 1.8% |
| `nws_edge` | 1756 | $5,660.50 | $220.27 | $432.10 (1647 bets) | 33% | 26% | 69% | 11.5% |
| `blend_edge` | 1704 | $5,231.50 | $208.58 | $398.30 (1595 bets) | 32% | 25% | 60% | 11.6% |
| `blend_obs_edge` | 1672 | $5,212.50 | $207.92 | $398.80 (1563 bets) | 32% | 25% | 58% | 11.6% |
| `blend_safe_no` | 70 | $612.10 | $4.67 | $23.85 (57 bets) | 88% | 79% | 98% | 4.7% |
| `blend_maker` | 802 | $2,541.80 | $29.90 | -$276.20 | 32% | 27% | 66% | -9.7% |
| `calib_edge` | 1430 | $3,799.40 | $161.52 | $270.75 | 28% | 22% | 40% | 11.4% |
| `fade_nws_edge` | 1416 | $9,654.90 | $185.76 | $408.95 | 69% | 69% | 27% | 6.2% |
| `fade_blend_edge` | 1432 | $10,166.30 | $174.63 | $378.25 | 72% | 72% | 39% | 5.4% |
| `live_dead_no` | 23 | $204.80 | $1.11 | $20.20 | 90% | 95% | 100% | 10.4% |
| `live_likely_yes` | 43 | $177.20 | $2.70 | $10.10 (40 bets) | 42% | 43% | - | 7.2% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |
| `fav95_nonweather` | 221 | $2,142.80 | $5.81 | $65.50 | 97% | 97% | - | 3.3% |

Maker orders: 1674 placed, 802 filled, 862 expired unfilled, 10 still resting (fill rate 48% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.2 | +1.5 | +2.0 | +1.4 |
| CHI | +1.1 | +0.8 | +0.0 | -0.5 |
| MIA | +1.4 | +0.8 | +0.8 | +0.3 |
| AUS | +1.7 | +1.6 | -3.3 | -4.2 |
| DEN | +1.4 | +1.9 | -1.9 | -3.2 |
| LAX | +0.8 | +0.9 | +2.7 | +2.9 |
| PHL | +1.8 | +1.1 | +1.0 | +0.0 |
| HOU | +1.3 | +0.9 | +0.0 | +0.5 |
| DAL | +2.4 | +2.0 | +0.1 | -0.4 |
| PHX | +1.3 | +1.0 | +4.0 | +3.6 |
| SAN | +0.2 | -0.0 | -0.2 | -1.0 |
| SEA | +1.7 | +1.7 | +0.2 | +0.4 |
| SFO | +0.7 | +0.2 | +0.5 | +0.2 |
| ATL | +1.7 | +1.7 | +0.3 | +0.1 |
| BOS | +1.5 | +1.2 | +1.1 | +0.9 |
| DCA | +1.4 | +1.1 | +0.9 | +0.3 |
| LAS | +0.5 | +0.4 | +2.1 | +1.3 |
| MSP | +1.9 | +1.5 | +0.5 | +0.4 |
| MSY | +1.3 | +1.5 | -0.7 | -0.9 |
| OKC | +1.0 | +0.9 | -2.1 | -2.6 |
| SAT | +1.5 | +1.5 | -0.8 | -1.7 |
| EWR | +1.7 | +1.3 | +0.5 | +0.2 |
| SDF | +1.6 | +1.2 | +0.0 | -0.8 |
| TTN | +1.6 | +1.0 | -0.6 | -0.5 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 826 | 1.16 | -0.07 | 55% |
| blend_edge (bias-corrected) | D-1_evening | 826 | 1.74 | -0.12 | 39% |
| nws_hourly | D-1_evening | 826 | 1.96 | -0.04 | 16% |
| om_nbm | D-1_evening | 826 | 2.13 | -0.04 | 28% |
| nws_grid | D-1_evening | 826 | 2.40 | -0.13 | 16% |
| nws_text | D-1_evening | 826 | 2.40 | -0.13 | 16% |
| om_icon | D-1_evening | 826 | 2.42 | +0.30 | 26% |
| nws_edge (bias-corrected) | D-1_evening | 826 | 2.46 | +0.19 | 30% |
| om_hrrr | D-1_evening | 826 | 2.76 | +0.90 | 22% |
| om_best | D-1_evening | 826 | 2.76 | +0.90 | 22% |
| om_gfs | D-1_evening | 826 | 2.76 | +0.90 | 22% |
| om_ecmwf | D-1_evening | 826 | 3.02 | +0.63 | 19% |
| om_gem | D-1_evening | 826 | 3.72 | +2.52 | 20% |
| market (price-implied) | D0_morning | 860 | 0.90 | +0.04 | 70% |
| blend_edge (bias-corrected) | D0_morning | 860 | 1.55 | +0.05 | 45% |
| om_nbm | D0_morning | 860 | 1.98 | -0.50 | 36% |
| om_icon | D0_morning | 860 | 2.15 | +0.22 | 28% |
| om_best | D0_morning | 860 | 2.19 | +0.67 | 29% |
| om_gfs | D0_morning | 860 | 2.19 | +0.67 | 29% |
| om_hrrr | D0_morning | 860 | 2.19 | +0.67 | 29% |
| nws_text | D0_morning | 860 | 2.43 | -0.08 | 19% |
| nws_grid | D0_morning | 860 | 2.43 | -0.09 | 19% |
| nws_edge (bias-corrected) | D0_morning | 860 | 2.45 | +0.20 | 31% |
| om_ecmwf | D0_morning | 860 | 2.87 | +0.32 | 21% |
| om_gem | D0_morning | 860 | 3.36 | +2.32 | 22% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 4860 | 0.1231 | 0.0937 | market |
| `blend_edge` | D0_morning | 5064 | 0.1160 | 0.0665 | market |
| `blend_maker` | D-1_evening | 4776 | 0.1216 | 0.0940 | market |
| `blend_maker` | D0_morning | 4776 | 0.1074 | 0.0670 | market |
| `blend_obs_edge` | D-1_evening | 4860 | 0.1231 | 0.0937 | market |
| `blend_obs_edge` | D0_morning | 5064 | 0.1080 | 0.0665 | market |
| `blend_safe_no` | D-1_evening | 4860 | 0.1231 | 0.0937 | market |
| `blend_safe_no` | D0_morning | 5064 | 0.1080 | 0.0665 | market |
| `calib_edge` | D-1_evening | 4494 | 0.1028 | 0.0941 | market |
| `calib_edge` | D0_morning | 4776 | 0.0786 | 0.0669 | market |
| `fade_blend_edge` | D-1_evening | 4494 | 0.1214 | 0.0941 | market |
| `fade_blend_edge` | D0_morning | 4776 | 0.1154 | 0.0669 | market |
| `fade_nws_edge` | D-1_evening | 4494 | 0.1392 | 0.0941 | market |
| `fade_nws_edge` | D0_morning | 4776 | 0.1356 | 0.0669 | market |
| `nws_edge` | D-1_evening | 4860 | 0.1395 | 0.0937 | market |
| `nws_edge` | D0_morning | 5064 | 0.1348 | 0.0665 | market |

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
| kalshi | 19 | 2026-12-29 | 36977 |
| forecasts | 19 | 2026-12-29 | 3892 |
| obs | 19 | 2026-12-29 | 418 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8683. Settled Kalshi markets stored: 8275.
