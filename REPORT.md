# Kalshi weather paper-trading report
_Updated 2027-01-02 13:18 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `fade_blend_edge`**, $95.58 on $11,434.42 put in across 1591 settled bets (+0.8% ± 2%), not yet distinguishable from breaking even. Take the opposite side of every blend_edge bet, at the ask.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1904 | 1198 | 63% | $12,046.36 | $11,980.00 | -$66.36 | -0.6% ± 2% | 185 ($1,100.78) |
| `market_safe_no` | 1543 | 1434 | 93% | $14,616.07 | $14,340.00 | -$276.07 | -1.9% ± 1% | 180 ($1,703.16) |
| `market_safe_no_97` | 1765 | 1731 | 98% | $17,385.76 | $17,310.00 | -$75.76 | -0.4% ± 0% | 144 ($1,418.13) |
| `longshot_no` | 1679 | 1633 | 97% | $16,375.32 | $16,330.00 | -$45.32 | -0.3% ± 0% | 229 ($2,224.67) |
| `nws_edge` | 1942 | 509 | 26% | $6,597.40 | $5,090.00 | -$1,507.40 | -22.8% ± 4% | 193 ($643.14) |
| `blend_edge` | 1880 | 459 | 24% | $6,042.55 | $4,590.00 | -$1,452.55 | -24.0% ± 6% | 183 ($579.88) |
| `blend_obs_edge` | 1847 | 459 | 25% | $6,010.66 | $4,590.00 | -$1,420.66 | -23.6% ± 6% | 180 ($575.08) |
| `blend_safe_no` | 64 | 51 | 80% | $568.08 | $510.00 | -$58.08 | -10.2% ± 8% | 14 ($121.98) |
| `blend_maker` | 913 | 237 | 26% | $2,931.95 | $2,370.00 | -$561.95 | -19.2% ± 5% | 91 ($323.54) |
| `calib_edge` | 1592 | 341 | 21% | $4,446.21 | $3,410.00 | -$1,036.21 | -23.3% ± 7% | 166 ($467.84) |
| `fade_nws_edge` | 1583 | 1096 | 69% | $10,923.96 | $10,960.00 | $36.04 | +0.3% ± 2% | 166 ($1,147.49) |
| `fade_blend_edge` | 1591 | 1153 | 72% | $11,434.42 | $11,530.00 | $95.58 | +0.8% ± 2% | 160 ($1,139.93) |
| `live_dead_no` | 27 | 26 | 96% | $242.46 | $260.00 | $17.54 | +7.2% ± 82% | 2 ($19.55) |
| `live_likely_yes` | 50 | 20 | 40% | $206.74 | $200.00 | -$6.74 | -3.3% ± 46% | 4 ($9.40) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `fav95_nonweather` | 1021 | 878 | 86% | $9,942.17 | $8,780.00 | -$1,162.17 | -11.7% ± 1% | 4 ($39.18) |
| `gas_longshot_yes` | 21 | 0 | 0% | $22.96 | $0.00 | -$22.96 | -100.0% ± 0% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 915 | 282 | 31% | $3,590.29 | $2,820.00 | -$770.29 | -21.5% ± 7% | 95 ($373.45) |
| `blend_edge / D0_morning` | 965 | 177 | 18% | $2,452.26 | $1,770.00 | -$682.26 | -27.8% ± 10% | 88 ($206.43) |
| `blend_maker / D-1_evening` | 328 | 119 | 36% | $1,402.73 | $1,190.00 | -$212.73 | -15.2% ± 6% | 33 ($151.76) |
| `blend_maker / D0_morning` | 585 | 118 | 20% | $1,529.22 | $1,180.00 | -$349.22 | -22.8% ± 6% | 58 ($171.78) |
| `blend_obs_edge / D-1_evening` | 915 | 282 | 31% | $3,590.29 | $2,820.00 | -$770.29 | -21.5% ± 7% | 95 ($373.45) |
| `blend_obs_edge / D0_morning` | 932 | 177 | 19% | $2,420.37 | $1,770.00 | -$650.37 | -26.9% ± 11% | 85 ($201.63) |
| `blend_safe_no / D-1_evening` | 37 | 30 | 81% | $340.19 | $300.00 | -$40.19 | -11.8% ± 7% | 7 ($59.75) |
| `blend_safe_no / D0_morning` | 27 | 21 | 78% | $227.89 | $210.00 | -$17.89 | -7.9% ± 16% | 7 ($62.23) |
| `calib_edge / D-1_evening` | 755 | 204 | 27% | $2,602.52 | $2,040.00 | -$562.52 | -21.6% ± 8% | 85 ($303.18) |
| `calib_edge / D0_morning` | 837 | 137 | 16% | $1,843.69 | $1,370.00 | -$473.69 | -25.7% ± 12% | 81 ($164.66) |
| `fade_blend_edge / D-1_evening` | 835 | 567 | 68% | $5,539.63 | $5,670.00 | $130.37 | +2.4% ± 3% | 91 ($598.93) |
| `fade_blend_edge / D0_morning` | 756 | 586 | 78% | $5,894.79 | $5,860.00 | -$34.79 | -0.6% ± 2% | 69 ($541.00) |
| `fade_nws_edge / D-1_evening` | 816 | 532 | 65% | $5,208.11 | $5,320.00 | $111.89 | +2.1% ± 3% | 98 ($653.44) |
| `fade_nws_edge / D0_morning` | 767 | 564 | 74% | $5,715.85 | $5,640.00 | -$75.85 | -1.3% ± 2% | 68 ($494.05) |
| `fav95_nonweather / nonweather` | 1021 | 878 | 86% | $9,942.17 | $8,780.00 | -$1,162.17 | -11.7% ± 1% | 4 ($39.18) |
| `gas_longshot_yes / nonweather` | 21 | 0 | 0% | $22.96 | $0.00 | -$22.96 | -100.0% ± 0% | 0 ($0.00) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 27 | 26 | 96% | $242.46 | $260.00 | $17.54 | +7.2% ± 82% | 2 ($19.55) |
| `live_likely_yes / D0_live` | 50 | 20 | 40% | $206.74 | $200.00 | -$6.74 | -3.3% ± 46% | 4 ($9.40) |
| `longshot_no / D-1_evening` | 1017 | 987 | 97% | $9,925.19 | $9,870.00 | -$55.19 | -0.6% ± 1% | 150 ($1,457.72) |
| `longshot_no / D0_morning` | 662 | 646 | 98% | $6,450.13 | $6,460.00 | $9.87 | +0.2% ± 1% | 79 ($766.95) |
| `market_favorite / D-1_evening` | 966 | 544 | 56% | $5,387.65 | $5,440.00 | $52.35 | +1.0% ± 3% | 104 ($561.75) |
| `market_favorite / D0_morning` | 938 | 654 | 70% | $6,658.71 | $6,540.00 | -$118.71 | -1.8% ± 2% | 81 ($539.03) |
| `market_safe_no / D-1_evening` | 880 | 828 | 94% | $8,338.16 | $8,280.00 | -$58.16 | -0.7% ± 1% | 116 ($1,100.10) |
| `market_safe_no / D0_morning` | 663 | 606 | 91% | $6,277.91 | $6,060.00 | -$217.91 | -3.5% ± 1% | 64 ($603.06) |
| `market_safe_no_97 / D-1_evening` | 1057 | 1035 | 98% | $10,411.33 | $10,350.00 | -$61.33 | -0.6% ± 0% | 96 ($944.88) |
| `market_safe_no_97 / D0_morning` | 708 | 696 | 98% | $6,974.43 | $6,960.00 | -$14.43 | -0.2% ± 0% | 48 ($473.25) |
| `nws_edge / D-1_evening` | 955 | 301 | 32% | $3,760.49 | $3,010.00 | -$750.49 | -20.0% ± 7% | 103 ($394.34) |
| `nws_edge / D0_morning` | 987 | 208 | 21% | $2,836.91 | $2,080.00 | -$756.91 | -26.7% ± 4% | 90 ($248.80) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | Companies | DAL | DCA | DEN | EWR | Elections | Financials | Gas prices | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $34.53 | $6.83 | -$67.86 | -$46.37 | - | -$31.08 | $99.44 | $25.46 | -$20.97 | - | - | - | -$2.31 | - | - | - | - | - | - | - | $19.48 | $42.50 | $14.76 | -$5.05 | -$56.48 | $24.10 | $3.75 | -$51.54 | -$80.21 | $8.71 | -$104.99 | -$3.93 | $50.73 | $35.46 | $38.68 |
| `market_safe_no` | $8.69 | -$82.25 | -$9.33 | $12.45 | - | -$8.88 | $13.22 | $18.21 | -$35.26 | - | - | - | -$5.18 | - | - | - | - | - | - | - | -$5.33 | $21.70 | -$6.66 | $3.87 | -$9.09 | -$19.32 | -$49.15 | -$4.04 | -$15.16 | $18.26 | -$73.98 | -$67.43 | $14.19 | $31.98 | -$27.58 |
| `market_safe_no_97` | $10.08 | -$1.36 | -$7.49 | $0.98 | - | -$8.93 | $10.89 | -$6.77 | $3.77 | - | - | - | $0.62 | - | - | - | - | - | - | - | -$10.73 | $8.91 | -$39.20 | $9.45 | -$18.57 | -$17.49 | -$37.76 | $8.37 | $10.71 | $11.97 | -$8.21 | -$8.39 | $10.80 | -$0.46 | $3.05 |
| `longshot_no` | $7.92 | -$11.47 | -$22.85 | $18.09 | - | -$19.66 | $18.33 | $10.32 | $13.22 | - | - | - | -$2.69 | - | - | - | - | - | - | - | -$15.45 | $15.54 | -$35.29 | $5.82 | $5.28 | $10.49 | -$39.38 | $13.73 | $5.81 | $11.38 | -$21.76 | -$24.08 | $8.86 | $7.58 | -$5.06 |
| `nws_edge` | -$89.13 | $4.10 | -$26.17 | -$30.52 | - | -$32.29 | -$110.52 | -$56.56 | -$69.75 | - | - | - | -$34.85 | - | - | - | - | - | - | - | -$104.15 | -$130.16 | -$6.48 | -$51.02 | -$29.38 | -$84.69 | -$72.06 | -$15.53 | -$12.20 | -$117.55 | $5.30 | -$124.64 | -$129.37 | -$42.33 | -$147.45 |
| `blend_edge` | -$71.30 | -$61.20 | -$33.55 | -$26.27 | - | -$9.61 | -$62.90 | -$117.87 | -$45.92 | - | - | - | -$52.96 | - | - | - | - | - | - | - | -$92.30 | -$131.66 | -$37.12 | -$73.80 | $37.37 | -$109.05 | -$72.51 | -$26.52 | $26.44 | -$66.61 | $2.28 | -$141.54 | -$100.61 | -$54.13 | -$131.21 |
| `blend_obs_edge` | -$69.94 | -$60.65 | -$27.89 | -$27.86 | - | -$1.81 | -$62.85 | -$120.68 | -$48.45 | - | - | - | -$50.12 | - | - | - | - | - | - | - | -$91.35 | -$136.95 | -$36.09 | -$64.13 | $41.87 | -$94.76 | -$72.23 | -$30.02 | $16.35 | -$62.52 | $12.46 | -$143.70 | -$113.09 | -$53.80 | -$122.45 |
| `blend_safe_no` | $1.03 | -$16.58 | $1.39 | - | - | -$7.95 | $0.73 | -$5.23 | -$4.39 | - | - | - | -$16.05 | - | - | - | - | - | - | - | $0.27 | $0.74 | -$5.62 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.83 | -$12.98 | $1.39 | $0.27 | $0.27 |
| `blend_maker` | -$32.32 | -$40.16 | $15.83 | $17.39 | - | -$25.31 | -$18.35 | -$78.29 | -$21.02 | - | - | - | $1.46 | - | - | - | - | - | - | - | -$2.45 | -$51.27 | -$46.64 | -$65.38 | $38.37 | -$68.71 | -$54.75 | -$33.49 | $18.85 | -$20.65 | -$8.20 | -$4.78 | -$46.80 | -$18.10 | -$17.18 |
| `calib_edge` | -$61.72 | -$31.55 | -$26.09 | $2.70 | - | -$4.91 | -$64.88 | -$81.32 | -$36.80 | - | - | - | -$12.98 | - | - | - | - | - | - | - | -$48.00 | -$125.04 | -$45.07 | -$64.97 | $25.87 | -$74.55 | -$62.13 | -$44.00 | $63.31 | -$57.26 | $25.26 | -$112.15 | -$78.65 | -$28.14 | -$93.14 |
| `fade_nws_edge` | $17.19 | -$48.88 | -$18.07 | -$21.48 | - | -$22.18 | $52.67 | $4.55 | $7.58 | - | - | - | -$7.69 | - | - | - | - | - | - | - | $19.43 | $84.69 | -$39.85 | $5.50 | -$55.25 | $34.31 | $11.40 | -$48.69 | -$50.79 | $32.36 | -$67.88 | $46.79 | $73.47 | -$23.13 | $49.99 |
| `fade_blend_edge` | $9.58 | $10.80 | -$14.10 | -$30.05 | - | -$34.26 | $12.50 | $48.17 | -$11.43 | - | - | - | $0.62 | - | - | - | - | - | - | - | $14.17 | $88.03 | -$10.62 | $34.21 | -$99.18 | $59.64 | $23.32 | -$32.73 | -$84.49 | -$9.38 | -$45.75 | $69.12 | $48.82 | -$5.58 | $54.17 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | $0.37 | $0.27 | - | - | - | $1.69 | - | - | - | - | - | - | - | - | - | -$6.81 | - | $0.74 | $13.67 | $0.73 | $1.41 | - | $3.53 | - | - | - | $0.55 | $0.74 |
| `live_likely_yes` | $1.12 | -$12.56 | - | - | - | $0.82 | - | -$0.62 | $2.84 | - | - | - | $1.00 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | -$6.04 | $12.75 | $3.31 | $1.49 | $0.92 | $2.24 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `fav95_nonweather` | - | - | - | - | -$95.93 | - | - | - | - | $1.18 | -$1,067.42 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `gas_longshot_yes` | - | - | - | - | - | - | - | - | - | - | - | -$22.96 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 2089 | $12,833.40 | $313.74 | $799.85 (1987 bets) | 63% | 63% | - | 8.7% |
| `market_safe_no` | 1723 | $16,245.00 | $74.23 | $506.35 (1640 bets) | 95% | 93% | - | 3.6% |
| `market_safe_no_97` | 1909 | $18,772.10 | $31.79 | $294.95 | 99% | 98% | - | 1.7% |
| `longshot_no` | 1908 | $18,555.50 | $44.49 | $283.05 | 97% | 97% | - | 1.8% |
| `nws_edge` | 2135 | $6,970.30 | $270.24 | $514.40 (2026 bets) | 34% | 26% | 70% | 11.3% |
| `blend_edge` | 2063 | $6,369.80 | $252.63 | $469.10 (1954 bets) | 32% | 24% | 60% | 11.3% |
| `blend_obs_edge` | 2027 | $6,334.20 | $251.54 | $465.90 (1918 bets) | 32% | 25% | 58% | 11.3% |
| `blend_safe_no` | 78 | $684.90 | $5.16 | $24.95 (65 bets) | 88% | 80% | 98% | 4.4% |
| `blend_maker` | 986 | $3,172.00 | $36.90 | -$330.90 | 33% | 26% | 65% | -9.3% |
| `calib_edge` | 1758 | $4,715.10 | $198.95 | $325.75 | 28% | 21% | 40% | 11.1% |
| `fade_nws_edge` | 1749 | $11,839.70 | $231.75 | $487.20 | 69% | 69% | 26% | 6.1% |
| `fade_blend_edge` | 1751 | $12,359.60 | $214.75 | $445.60 | 72% | 72% | 38% | 5.3% |
| `live_dead_no` | 29 | $260.60 | $1.41 | $30.30 | 90% | 96% | 100% | 12.2% |
| `live_likely_yes` | 54 | $212.90 | $3.24 | $12.00 (51 bets) | 40% | 40% | - | 7.2% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |
| `fav95_nonweather` | 1025 | $9,955.70 | $25.65 | $753.65 | 97% | 86% | - | 7.8% |
| `gas_longshot_yes` | 21 | $21.50 | $1.46 | $10.10 | 11% | 0% | - | 53.8% |

Maker orders: 2038 placed, 986 filled, 1034 expired unfilled, 18 still resting (fill rate 49% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.2 | +1.6 | +1.9 | +1.4 |
| CHI | +1.1 | +0.9 | +0.0 | -0.5 |
| MIA | +1.4 | +0.6 | +1.0 | +0.5 |
| AUS | +1.6 | +1.6 | -3.2 | -4.2 |
| DEN | +1.4 | +2.0 | -2.0 | -3.3 |
| LAX | +0.7 | +0.9 | +2.7 | +2.7 |
| PHL | +1.8 | +1.2 | +1.0 | +0.2 |
| HOU | +1.3 | +0.9 | -0.0 | +0.3 |
| DAL | +2.4 | +2.0 | +0.0 | -0.4 |
| PHX | +1.4 | +1.2 | +4.0 | +3.7 |
| SAN | +0.4 | +0.3 | +0.1 | -0.5 |
| SEA | +1.7 | +1.8 | +0.3 | +0.5 |
| SFO | +0.9 | +0.5 | +0.6 | +0.4 |
| ATL | +1.8 | +1.8 | +0.4 | +0.2 |
| BOS | +1.5 | +1.4 | +1.0 | +0.9 |
| DCA | +1.5 | +1.3 | +1.0 | +0.5 |
| LAS | +0.5 | +0.3 | +2.2 | +1.6 |
| MSP | +1.7 | +1.2 | +0.5 | +0.4 |
| MSY | +1.4 | +1.7 | -0.8 | -1.1 |
| OKC | +1.0 | +1.0 | -2.1 | -2.7 |
| SAT | +1.6 | +1.7 | -0.6 | -1.2 |
| EWR | +1.8 | +1.6 | +0.5 | +0.3 |
| SDF | +1.5 | +1.2 | -0.0 | -0.8 |
| TTN | +1.6 | +1.2 | -0.6 | -0.4 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 1016 | 1.16 | -0.03 | 55% |
| blend_edge (bias-corrected) | D-1_evening | 1016 | 1.71 | -0.07 | 39% |
| nws_hourly | D-1_evening | 1016 | 1.98 | +0.00 | 16% |
| om_nbm | D-1_evening | 1016 | 2.15 | -0.02 | 29% |
| nws_grid | D-1_evening | 1016 | 2.32 | -0.06 | 16% |
| nws_text | D-1_evening | 1016 | 2.32 | -0.06 | 16% |
| nws_edge (bias-corrected) | D-1_evening | 1016 | 2.37 | +0.23 | 31% |
| om_icon | D-1_evening | 1016 | 2.39 | +0.35 | 26% |
| om_hrrr | D-1_evening | 1016 | 2.75 | +1.00 | 23% |
| om_best | D-1_evening | 1016 | 2.75 | +1.00 | 23% |
| om_gfs | D-1_evening | 1016 | 2.75 | +1.00 | 23% |
| om_ecmwf | D-1_evening | 1016 | 3.03 | +0.73 | 19% |
| om_gem | D-1_evening | 1016 | 3.65 | +2.52 | 19% |
| market (price-implied) | D0_morning | 1050 | 0.89 | +0.09 | 70% |
| blend_edge (bias-corrected) | D0_morning | 1050 | 1.51 | +0.12 | 45% |
| om_nbm | D0_morning | 1050 | 2.01 | -0.42 | 35% |
| om_icon | D0_morning | 1050 | 2.14 | +0.28 | 28% |
| om_best | D0_morning | 1050 | 2.20 | +0.78 | 28% |
| om_gfs | D0_morning | 1050 | 2.20 | +0.78 | 28% |
| om_hrrr | D0_morning | 1050 | 2.20 | +0.78 | 28% |
| nws_text | D0_morning | 1050 | 2.30 | +0.00 | 19% |
| nws_grid | D0_morning | 1050 | 2.30 | -0.01 | 19% |
| nws_edge (bias-corrected) | D0_morning | 1050 | 2.31 | +0.24 | 33% |
| om_ecmwf | D0_morning | 1050 | 2.88 | +0.41 | 21% |
| om_gem | D0_morning | 1050 | 3.32 | +2.32 | 21% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 5796 | 0.1221 | 0.0934 | market |
| `blend_edge` | D0_morning | 6000 | 0.1149 | 0.0646 | market |
| `blend_maker` | D-1_evening | 5712 | 0.1208 | 0.0936 | market |
| `blend_maker` | D0_morning | 5712 | 0.1062 | 0.0649 | market |
| `blend_obs_edge` | D-1_evening | 5796 | 0.1221 | 0.0934 | market |
| `blend_obs_edge` | D0_morning | 6000 | 0.1067 | 0.0646 | market |
| `blend_safe_no` | D-1_evening | 5796 | 0.1221 | 0.0934 | market |
| `blend_safe_no` | D0_morning | 6000 | 0.1067 | 0.0646 | market |
| `calib_edge` | D-1_evening | 5430 | 0.1024 | 0.0937 | market |
| `calib_edge` | D0_morning | 5712 | 0.0770 | 0.0648 | market |
| `fade_blend_edge` | D-1_evening | 5430 | 0.1206 | 0.0937 | market |
| `fade_blend_edge` | D0_morning | 5712 | 0.1143 | 0.0648 | market |
| `fade_nws_edge` | D-1_evening | 5430 | 0.1380 | 0.0937 | market |
| `fade_nws_edge` | D0_morning | 5712 | 0.1370 | 0.0648 | market |
| `nws_edge` | D-1_evening | 5796 | 0.1383 | 0.0934 | market |
| `nws_edge` | D0_morning | 6000 | 0.1362 | 0.0646 | market |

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
| kalshi | 23 | 2027-01-02 | 24636 |
| forecasts | 23 | 2027-01-02 | 4190 |
| obs | 23 | 2027-01-02 | 384 |

Kalshi temperature series seen: 134. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTTPA, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWPB, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTTPA, KXLOWTVABB, KXLOWTVHHH, KXLOWTWPB, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8775. Settled Kalshi markets stored: 10522.
