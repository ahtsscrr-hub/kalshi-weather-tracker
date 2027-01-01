# Kalshi weather paper-trading report
_Updated 2027-01-01 14:20 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `fade_blend_edge`**, $62.80 on $11,277.20 put in across 1568 settled bets (+0.6% ± 2%), not yet distinguishable from breaking even. Take the opposite side of every blend_edge bet, at the ask.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1876 | 1176 | 63% | $11,876.78 | $11,760.00 | -$116.78 | -1.0% ± 2% | 122 ($715.98) |
| `market_safe_no` | 1516 | 1407 | 93% | $14,360.31 | $14,070.00 | -$290.31 | -2.0% ± 1% | 115 ($1,089.18) |
| `market_safe_no_97` | 1743 | 1709 | 98% | $17,169.45 | $17,090.00 | -$79.45 | -0.5% ± 0% | 93 ($915.06) |
| `longshot_no` | 1648 | 1602 | 97% | $16,073.00 | $16,020.00 | -$53.00 | -0.3% ± 0% | 143 ($1,389.02) |
| `nws_edge` | 1914 | 505 | 26% | $6,494.49 | $5,050.00 | -$1,444.49 | -22.2% ± 4% | 129 ($397.66) |
| `blend_edge` | 1854 | 455 | 25% | $5,955.77 | $4,550.00 | -$1,405.77 | -23.6% ± 6% | 125 ($366.37) |
| `blend_obs_edge` | 1820 | 455 | 25% | $5,917.91 | $4,550.00 | -$1,367.91 | -23.1% ± 6% | 126 ($376.11) |
| `blend_safe_no` | 63 | 50 | 79% | $558.35 | $500.00 | -$58.35 | -10.5% ± 8% | 13 ($114.33) |
| `blend_maker` | 899 | 236 | 26% | $2,886.44 | $2,360.00 | -$526.44 | -18.2% ± 5% | 61 ($218.93) |
| `calib_edge` | 1568 | 338 | 22% | $4,375.12 | $3,380.00 | -$995.12 | -22.7% ± 8% | 119 ($323.89) |
| `fade_nws_edge` | 1559 | 1076 | 69% | $10,769.43 | $10,760.00 | -$9.43 | -0.1% ± 2% | 104 ($722.71) |
| `fade_blend_edge` | 1568 | 1134 | 72% | $11,277.20 | $11,340.00 | $62.80 | +0.6% ± 2% | 102 ($728.83) |
| `live_dead_no` | 26 | 25 | 96% | $233.20 | $250.00 | $16.80 | +7.2% ± 86% | 2 ($18.99) |
| `live_likely_yes` | 48 | 19 | 40% | $196.16 | $190.00 | -$6.16 | -3.1% ± 48% | 2 ($10.58) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `fav95_nonweather` | 1007 | 864 | 86% | $9,804.26 | $8,640.00 | -$1,164.26 | -11.9% ± 1% | 18 ($177.09) |
| `gas_longshot_yes` | 21 | 0 | 0% | $22.96 | $0.00 | -$22.96 | -100.0% ± 0% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 902 | 278 | 31% | $3,525.18 | $2,780.00 | -$745.18 | -21.1% ± 7% | 66 ($259.28) |
| `blend_edge / D0_morning` | 952 | 177 | 19% | $2,430.59 | $1,770.00 | -$660.59 | -27.2% ± 10% | 59 ($107.09) |
| `blend_maker / D-1_evening` | 323 | 119 | 37% | $1,382.22 | $1,190.00 | -$192.22 | -13.9% ± 7% | 25 ($116.70) |
| `blend_maker / D0_morning` | 576 | 117 | 20% | $1,504.22 | $1,170.00 | -$334.22 | -22.2% ± 6% | 36 ($102.23) |
| `blend_obs_edge / D-1_evening` | 902 | 278 | 31% | $3,525.18 | $2,780.00 | -$745.18 | -21.1% ± 7% | 66 ($259.28) |
| `blend_obs_edge / D0_morning` | 918 | 177 | 19% | $2,392.73 | $1,770.00 | -$622.73 | -26.0% ± 11% | 60 ($116.83) |
| `blend_safe_no / D-1_evening` | 37 | 30 | 81% | $340.19 | $300.00 | -$40.19 | -11.8% ± 7% | 6 ($51.63) |
| `blend_safe_no / D0_morning` | 26 | 20 | 77% | $218.16 | $200.00 | -$18.16 | -8.3% ± 17% | 7 ($62.70) |
| `calib_edge / D-1_evening` | 744 | 201 | 27% | $2,550.83 | $2,010.00 | -$540.83 | -21.2% ± 9% | 61 ($227.68) |
| `calib_edge / D0_morning` | 824 | 137 | 17% | $1,824.29 | $1,370.00 | -$454.29 | -24.9% ± 12% | 58 ($96.21) |
| `fade_blend_edge / D-1_evening` | 822 | 558 | 68% | $5,466.95 | $5,580.00 | $113.05 | +2.1% ± 3% | 63 ($412.04) |
| `fade_blend_edge / D0_morning` | 746 | 576 | 77% | $5,810.25 | $5,760.00 | -$50.25 | -0.9% ± 2% | 39 ($316.79) |
| `fade_nws_edge / D-1_evening` | 804 | 522 | 65% | $5,133.91 | $5,220.00 | $86.09 | +1.7% ± 3% | 63 ($417.37) |
| `fade_nws_edge / D0_morning` | 755 | 554 | 73% | $5,635.52 | $5,540.00 | -$95.52 | -1.7% ± 2% | 41 ($305.34) |
| `fav95_nonweather / nonweather` | 1007 | 864 | 86% | $9,804.26 | $8,640.00 | -$1,164.26 | -11.9% ± 1% | 18 ($177.09) |
| `gas_longshot_yes / nonweather` | 21 | 0 | 0% | $22.96 | $0.00 | -$22.96 | -100.0% ± 0% | 0 ($0.00) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 26 | 25 | 96% | $233.20 | $250.00 | $16.80 | +7.2% ± 86% | 2 ($18.99) |
| `live_likely_yes / D0_live` | 48 | 19 | 40% | $196.16 | $190.00 | -$6.16 | -3.1% ± 48% | 2 ($10.58) |
| `longshot_no / D-1_evening` | 1001 | 971 | 97% | $9,769.50 | $9,710.00 | -$59.50 | -0.6% ± 1% | 94 ($913.22) |
| `longshot_no / D0_morning` | 647 | 631 | 98% | $6,303.50 | $6,310.00 | $6.50 | +0.1% ± 1% | 49 ($475.80) |
| `market_favorite / D-1_evening` | 952 | 534 | 56% | $5,316.85 | $5,340.00 | $23.15 | +0.4% ± 3% | 70 ($362.81) |
| `market_favorite / D0_morning` | 924 | 642 | 69% | $6,559.93 | $6,420.00 | -$139.93 | -2.1% ± 2% | 52 ($353.17) |
| `market_safe_no / D-1_evening` | 865 | 813 | 94% | $8,197.06 | $8,130.00 | -$67.06 | -0.8% ± 1% | 72 ($681.53) |
| `market_safe_no / D0_morning` | 651 | 594 | 91% | $6,163.25 | $5,940.00 | -$223.25 | -3.6% ± 1% | 43 ($407.65) |
| `market_safe_no_97 / D-1_evening` | 1047 | 1025 | 98% | $10,312.95 | $10,250.00 | -$62.95 | -0.6% ± 0% | 60 ($590.64) |
| `market_safe_no_97 / D0_morning` | 696 | 684 | 98% | $6,856.50 | $6,840.00 | -$16.50 | -0.2% ± 1% | 33 ($324.42) |
| `nws_edge / D-1_evening` | 941 | 299 | 32% | $3,707.69 | $2,990.00 | -$717.69 | -19.4% ± 7% | 69 ($253.19) |
| `nws_edge / D0_morning` | 973 | 206 | 21% | $2,786.80 | $2,060.00 | -$726.80 | -26.1% ± 4% | 60 ($144.47) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | Companies | DAL | DCA | DEN | EWR | Elections | Financials | Gas prices | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $34.53 | $6.83 | -$67.86 | -$46.37 | - | -$31.08 | $99.44 | $17.08 | -$20.97 | - | - | - | -$2.31 | - | - | - | - | - | - | - | $24.93 | $38.93 | $14.76 | -$5.05 | -$56.48 | $24.10 | $3.75 | -$51.54 | -$76.73 | -$4.98 | -$104.99 | -$3.93 | $31.62 | $20.86 | $38.68 |
| `market_safe_no` | $8.69 | -$82.25 | -$9.33 | $12.45 | - | -$8.88 | $13.22 | $15.61 | -$35.26 | - | - | - | -$5.18 | - | - | - | - | - | - | - | -$7.55 | $19.84 | -$6.66 | $3.87 | -$9.09 | -$19.32 | -$49.15 | -$4.04 | -$15.72 | $16.33 | -$73.98 | -$67.43 | $11.24 | $29.86 | -$27.58 |
| `market_safe_no_97` | $10.08 | -$1.36 | -$7.49 | $0.98 | - | -$8.93 | $10.89 | -$7.04 | $3.77 | - | - | - | $0.62 | - | - | - | - | - | - | - | -$11.27 | $8.82 | -$39.20 | $9.45 | -$18.57 | -$17.49 | -$37.76 | $8.37 | $10.35 | $11.07 | -$8.21 | -$8.39 | $9.72 | -$0.91 | $3.05 |
| `longshot_no` | $7.92 | -$11.47 | -$22.85 | $18.09 | - | -$19.66 | $18.33 | $8.56 | $13.22 | - | - | - | -$2.69 | - | - | - | - | - | - | - | -$17.10 | $15.45 | -$35.29 | $5.82 | $5.28 | $10.49 | -$39.38 | $13.73 | $4.89 | $10.48 | -$21.76 | -$24.08 | $7.41 | $6.67 | -$5.06 |
| `nws_edge` | -$89.13 | $4.10 | -$26.17 | -$30.52 | - | -$32.29 | -$110.52 | -$48.75 | -$69.75 | - | - | - | -$34.85 | - | - | - | - | - | - | - | -$102.68 | -$122.88 | -$6.48 | -$51.02 | -$29.38 | -$84.69 | -$72.06 | -$15.53 | -$10.30 | -$108.56 | $5.30 | -$124.64 | -$111.63 | -$24.61 | -$147.45 |
| `blend_edge` | -$71.30 | -$61.20 | -$33.55 | -$26.27 | - | -$9.61 | -$62.90 | -$104.26 | -$45.92 | - | - | - | -$52.96 | - | - | - | - | - | - | - | -$90.27 | -$128.04 | -$37.12 | -$73.80 | $37.37 | -$109.05 | -$72.51 | -$26.52 | $26.64 | -$56.21 | $2.28 | -$141.54 | -$91.99 | -$45.83 | -$131.21 |
| `blend_obs_edge` | -$69.94 | -$60.65 | -$27.89 | -$27.86 | - | -$1.81 | -$62.85 | -$107.07 | -$48.45 | - | - | - | -$50.12 | - | - | - | - | - | - | - | -$89.32 | -$133.11 | -$36.09 | -$64.13 | $41.87 | -$94.76 | -$72.23 | -$30.02 | $20.71 | -$52.12 | $12.46 | -$143.70 | -$102.88 | -$45.50 | -$122.45 |
| `blend_safe_no` | $1.03 | -$16.58 | $1.39 | - | - | -$7.95 | $0.73 | -$5.23 | -$4.39 | - | - | - | -$16.05 | - | - | - | - | - | - | - | - | $0.74 | -$5.62 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.83 | -$12.98 | $1.39 | $0.27 | $0.27 |
| `blend_maker` | -$32.32 | -$40.16 | $15.83 | $17.39 | - | -$25.31 | -$18.35 | -$66.38 | -$21.02 | - | - | - | $1.46 | - | - | - | - | - | - | - | -$7.50 | -$43.78 | -$46.64 | -$65.38 | $38.37 | -$68.71 | -$54.75 | -$33.49 | $21.89 | -$13.16 | -$8.20 | -$4.78 | -$41.85 | -$12.42 | -$17.18 |
| `calib_edge` | -$61.72 | -$31.55 | -$26.09 | $2.70 | - | -$4.91 | -$64.88 | -$74.37 | -$36.80 | - | - | - | -$12.98 | - | - | - | - | - | - | - | -$45.97 | -$121.20 | -$45.07 | -$64.97 | $25.87 | -$74.55 | -$62.13 | -$44.00 | $67.67 | -$46.86 | $25.26 | -$112.15 | -$71.64 | -$21.64 | -$93.14 |
| `fade_nws_edge` | $17.19 | -$48.88 | -$18.07 | -$21.48 | - | -$22.18 | $52.67 | -$1.21 | $7.58 | - | - | - | -$7.69 | - | - | - | - | - | - | - | $20.54 | $81.12 | -$39.85 | $5.50 | -$55.25 | $34.31 | $11.40 | -$48.69 | -$50.49 | $25.48 | -$67.88 | $46.79 | $57.40 | -$37.73 | $49.99 |
| `fade_blend_edge` | $9.58 | $10.80 | -$14.10 | -$30.05 | - | -$34.26 | $12.50 | $36.74 | -$11.43 | - | - | - | $0.62 | - | - | - | - | - | - | - | $14.34 | $86.34 | -$10.62 | $34.21 | -$99.18 | $59.64 | $23.32 | -$32.73 | -$83.43 | -$17.81 | -$45.75 | $69.12 | $42.34 | -$11.56 | $54.17 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | $0.37 | $0.27 | - | - | - | $1.69 | - | - | - | - | - | - | - | - | - | -$6.81 | - | $0.74 | $13.67 | $0.73 | $1.41 | - | $2.79 | - | - | - | $0.55 | $0.74 |
| `live_likely_yes` | $1.12 | -$12.56 | - | - | - | $0.82 | - | -$0.04 | $2.84 | - | - | - | $1.00 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | -$6.04 | $12.75 | $3.31 | $1.49 | $0.92 | $2.24 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `fav95_nonweather` | - | - | - | - | -$96.20 | - | - | - | - | $0.55 | -$1,068.61 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `gas_longshot_yes` | - | - | - | - | - | - | - | - | - | - | - | -$22.96 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1998 | $12,293.30 | $299.46 | $772.95 (1896 bets) | 63% | 63% | - | 8.7% |
| `market_safe_no` | 1631 | $15,379.30 | $70.19 | $479.60 (1548 bets) | 95% | 93% | - | 3.6% |
| `market_safe_no_97` | 1836 | $18,053.90 | $30.61 | $283.40 | 98% | 98% | - | 1.7% |
| `longshot_no` | 1791 | $17,420.40 | $41.62 | $264.05 | 97% | 97% | - | 1.8% |
| `nws_edge` | 2043 | $6,634.50 | $257.65 | $492.75 (1934 bets) | 34% | 26% | 70% | 11.3% |
| `blend_edge` | 1979 | $6,080.60 | $241.54 | $450.45 (1870 bets) | 32% | 25% | 60% | 11.4% |
| `blend_obs_edge` | 1946 | $6,053.30 | $240.72 | $448.15 (1837 bets) | 32% | 25% | 58% | 11.4% |
| `blend_safe_no` | 76 | $667.70 | $4.98 | $24.45 (63 bets) | 89% | 79% | 98% | 4.4% |
| `blend_maker` | 953 | $3,051.30 | $35.56 | -$325.15 | 32% | 26% | 65% | -9.5% |
| `calib_edge` | 1687 | $4,508.70 | $190.31 | $312.75 | 28% | 22% | 40% | 11.2% |
| `fade_nws_edge` | 1663 | $11,272.20 | $219.94 | $465.85 | 69% | 69% | 27% | 6.1% |
| `fade_blend_edge` | 1670 | $11,801.50 | $204.53 | $427.10 | 72% | 72% | 38% | 5.4% |
| `live_dead_no` | 28 | $250.80 | $1.39 | $30.25 | 90% | 96% | 100% | 12.6% |
| `live_likely_yes` | 50 | $203.60 | $3.14 | $11.60 (47 bets) | 41% | 40% | - | 7.2% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |
| `fav95_nonweather` | 1025 | $9,955.70 | $25.65 | $753.65 | 97% | 86% | - | 7.8% |
| `gas_longshot_yes` | 21 | $21.50 | $1.46 | $10.10 | 11% | 0% | - | 53.8% |

Maker orders: 1947 placed, 953 filled, 987 expired unfilled, 7 still resting (fill rate 49% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.2 | +1.6 | +1.9 | +1.3 |
| CHI | +1.1 | +1.0 | -0.0 | -0.5 |
| MIA | +1.3 | +0.6 | +1.0 | +0.5 |
| AUS | +1.6 | +1.5 | -3.3 | -4.3 |
| DEN | +1.3 | +1.8 | -1.9 | -3.2 |
| LAX | +0.7 | +0.9 | +2.7 | +2.7 |
| PHL | +1.8 | +1.2 | +1.0 | +0.2 |
| HOU | +1.3 | +0.9 | +0.0 | +0.5 |
| DAL | +2.4 | +2.0 | +0.0 | -0.4 |
| PHX | +1.4 | +1.1 | +4.0 | +3.7 |
| SAN | +0.3 | +0.1 | +0.1 | -0.6 |
| SEA | +1.7 | +1.7 | +0.2 | +0.5 |
| SFO | +0.8 | +0.4 | +0.6 | +0.3 |
| ATL | +1.7 | +1.7 | +0.3 | +0.2 |
| BOS | +1.5 | +1.4 | +0.9 | +0.9 |
| DCA | +1.5 | +1.3 | +1.0 | +0.5 |
| LAS | +0.5 | +0.2 | +2.2 | +1.6 |
| MSP | +1.8 | +1.3 | +0.5 | +0.4 |
| MSY | +1.4 | +1.7 | -0.8 | -1.1 |
| OKC | +1.0 | +0.9 | -2.1 | -2.7 |
| SAT | +1.5 | +1.6 | -0.7 | -1.4 |
| EWR | +1.8 | +1.5 | +0.5 | +0.3 |
| SDF | +1.4 | +1.2 | -0.0 | -0.8 |
| TTN | +1.6 | +1.1 | -0.6 | -0.4 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 970 | 1.16 | -0.05 | 55% |
| blend_edge (bias-corrected) | D-1_evening | 970 | 1.72 | -0.09 | 39% |
| nws_hourly | D-1_evening | 970 | 1.98 | -0.02 | 16% |
| om_nbm | D-1_evening | 970 | 2.14 | -0.04 | 29% |
| nws_grid | D-1_evening | 970 | 2.34 | -0.09 | 16% |
| nws_text | D-1_evening | 970 | 2.34 | -0.09 | 16% |
| om_icon | D-1_evening | 970 | 2.38 | +0.33 | 26% |
| nws_edge (bias-corrected) | D-1_evening | 970 | 2.39 | +0.20 | 31% |
| om_hrrr | D-1_evening | 970 | 2.76 | +0.97 | 22% |
| om_best | D-1_evening | 970 | 2.76 | +0.97 | 22% |
| om_gfs | D-1_evening | 970 | 2.76 | +0.97 | 22% |
| om_ecmwf | D-1_evening | 970 | 3.02 | +0.69 | 19% |
| om_gem | D-1_evening | 970 | 3.65 | +2.52 | 20% |
| market (price-implied) | D0_morning | 1004 | 0.90 | +0.07 | 70% |
| blend_edge (bias-corrected) | D0_morning | 1004 | 1.51 | +0.09 | 45% |
| om_nbm | D0_morning | 1004 | 1.99 | -0.45 | 35% |
| om_icon | D0_morning | 1004 | 2.13 | +0.26 | 28% |
| om_best | D0_morning | 1004 | 2.17 | +0.73 | 28% |
| om_gfs | D0_morning | 1004 | 2.17 | +0.73 | 28% |
| om_hrrr | D0_morning | 1004 | 2.17 | +0.73 | 28% |
| nws_text | D0_morning | 1004 | 2.32 | -0.03 | 19% |
| nws_grid | D0_morning | 1004 | 2.32 | -0.03 | 19% |
| nws_edge (bias-corrected) | D0_morning | 1004 | 2.34 | +0.22 | 33% |
| om_ecmwf | D0_morning | 1004 | 2.88 | +0.37 | 21% |
| om_gem | D0_morning | 1004 | 3.32 | +2.32 | 21% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 5712 | 0.1222 | 0.0936 | market |
| `blend_edge` | D0_morning | 5916 | 0.1150 | 0.0648 | market |
| `blend_maker` | D-1_evening | 5628 | 0.1209 | 0.0938 | market |
| `blend_maker` | D0_morning | 5628 | 0.1062 | 0.0651 | market |
| `blend_obs_edge` | D-1_evening | 5712 | 0.1222 | 0.0936 | market |
| `blend_obs_edge` | D0_morning | 5916 | 0.1067 | 0.0648 | market |
| `blend_safe_no` | D-1_evening | 5712 | 0.1222 | 0.0936 | market |
| `blend_safe_no` | D0_morning | 5916 | 0.1067 | 0.0648 | market |
| `calib_edge` | D-1_evening | 5346 | 0.1025 | 0.0939 | market |
| `calib_edge` | D0_morning | 5628 | 0.0772 | 0.0650 | market |
| `fade_blend_edge` | D-1_evening | 5346 | 0.1207 | 0.0939 | market |
| `fade_blend_edge` | D0_morning | 5628 | 0.1144 | 0.0650 | market |
| `fade_nws_edge` | D-1_evening | 5346 | 0.1381 | 0.0939 | market |
| `fade_nws_edge` | D0_morning | 5628 | 0.1370 | 0.0650 | market |
| `nws_edge` | D-1_evening | 5712 | 0.1384 | 0.0936 | market |
| `nws_edge` | D0_morning | 5916 | 0.1362 | 0.0648 | market |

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
| kalshi | 22 | 2027-01-01 | 37816 |
| forecasts | 22 | 2027-01-01 | 4632 |
| obs | 22 | 2027-01-01 | 405 |

Kalshi temperature series seen: 134. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTTPA, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWPB, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTTPA, KXLOWTVABB, KXLOWTVHHH, KXLOWTWPB, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8755. Settled Kalshi markets stored: 10388.
