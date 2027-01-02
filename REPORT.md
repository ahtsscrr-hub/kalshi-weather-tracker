# Kalshi weather paper-trading report
_Updated 2027-01-02 14:01 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `fade_blend_edge`**, $99.08 on $11,820.92 put in across 1644 settled bets (+0.8% ± 2%), not yet distinguishable from breaking even. Take the opposite side of every blend_edge bet, at the ask.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1966 | 1230 | 63% | $12,427.70 | $12,300.00 | -$127.70 | -1.0% ± 2% | 127 ($747.29) |
| `market_safe_no` | 1601 | 1491 | 93% | $15,167.10 | $14,910.00 | -$257.10 | -1.7% ± 1% | 126 ($1,190.10) |
| `market_safe_no_97` | 1808 | 1771 | 98% | $17,808.47 | $17,710.00 | -$98.47 | -0.6% ± 0% | 105 ($1,034.79) |
| `longshot_no` | 1753 | 1704 | 97% | $17,091.08 | $17,040.00 | -$51.08 | -0.3% ± 0% | 162 ($1,576.52) |
| `nws_edge` | 2010 | 527 | 26% | $6,813.58 | $5,270.00 | -$1,543.58 | -22.7% ± 4% | 129 ($436.11) |
| `blend_edge` | 1945 | 473 | 24% | $6,226.05 | $4,730.00 | -$1,496.05 | -24.0% ± 6% | 122 ($400.43) |
| `blend_obs_edge` | 1912 | 473 | 25% | $6,190.23 | $4,730.00 | -$1,460.23 | -23.6% ± 7% | 119 ($399.56) |
| `blend_safe_no` | 66 | 53 | 80% | $585.93 | $530.00 | -$55.93 | -9.5% ± 8% | 12 ($104.13) |
| `blend_maker` | 942 | 247 | 26% | $3,035.08 | $2,470.00 | -$565.08 | -18.6% ± 5% | 62 ($219.29) |
| `calib_edge` | 1656 | 354 | 21% | $4,622.01 | $3,540.00 | -$1,082.01 | -23.4% ± 8% | 105 ($295.02) |
| `fade_nws_edge` | 1638 | 1133 | 69% | $11,301.17 | $11,330.00 | $28.83 | +0.3% ± 2% | 114 ($793.35) |
| `fade_blend_edge` | 1644 | 1192 | 73% | $11,820.92 | $11,920.00 | $99.08 | +0.8% ± 2% | 110 ($781.58) |
| `live_dead_no` | 28 | 27 | 96% | $252.28 | $270.00 | $17.72 | +7.0% ± 79% | 1 ($9.73) |
| `live_likely_yes` | 54 | 21 | 39% | $216.14 | $210.00 | -$6.14 | -2.8% ± 43% | 0 ($0.00) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `fav95_nonweather` | 1021 | 878 | 86% | $9,942.17 | $8,780.00 | -$1,162.17 | -11.7% ± 1% | 4 ($39.18) |
| `gas_longshot_yes` | 21 | 0 | 0% | $22.96 | $0.00 | -$22.96 | -100.0% ± 0% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 946 | 292 | 31% | $3,708.39 | $2,920.00 | -$788.39 | -21.3% ± 7% | 64 ($255.35) |
| `blend_edge / D0_morning` | 999 | 181 | 18% | $2,517.66 | $1,810.00 | -$707.66 | -28.1% ± 11% | 58 ($145.08) |
| `blend_maker / D-1_evening` | 339 | 124 | 37% | $1,454.44 | $1,240.00 | -$214.44 | -14.7% ± 6% | 22 ($100.05) |
| `blend_maker / D0_morning` | 603 | 123 | 20% | $1,580.64 | $1,230.00 | -$350.64 | -22.2% ± 6% | 40 ($119.24) |
| `blend_obs_edge / D-1_evening` | 946 | 292 | 31% | $3,708.39 | $2,920.00 | -$788.39 | -21.3% ± 7% | 64 ($255.35) |
| `blend_obs_edge / D0_morning` | 966 | 181 | 19% | $2,481.84 | $1,810.00 | -$671.84 | -27.1% ± 11% | 55 ($144.21) |
| `blend_safe_no / D-1_evening` | 38 | 31 | 82% | $349.07 | $310.00 | -$39.07 | -11.2% ± 7% | 6 ($50.87) |
| `blend_safe_no / D0_morning` | 28 | 22 | 79% | $236.86 | $220.00 | -$16.86 | -7.1% ± 16% | 6 ($53.26) |
| `calib_edge / D-1_evening` | 785 | 213 | 27% | $2,716.85 | $2,130.00 | -$586.85 | -21.6% ± 8% | 55 ($188.85) |
| `calib_edge / D0_morning` | 871 | 141 | 16% | $1,905.16 | $1,410.00 | -$495.16 | -26.0% ± 13% | 50 ($106.17) |
| `fade_blend_edge / D-1_evening` | 866 | 588 | 68% | $5,750.40 | $5,880.00 | $129.60 | +2.3% ± 3% | 60 ($388.16) |
| `fade_blend_edge / D0_morning` | 778 | 604 | 78% | $6,070.52 | $6,040.00 | -$30.52 | -0.5% ± 2% | 50 ($393.42) |
| `fade_nws_edge / D-1_evening` | 849 | 551 | 65% | $5,413.80 | $5,510.00 | $96.20 | +1.8% ± 3% | 65 ($447.75) |
| `fade_nws_edge / D0_morning` | 789 | 582 | 74% | $5,887.37 | $5,820.00 | -$67.37 | -1.1% ± 2% | 49 ($345.60) |
| `fav95_nonweather / nonweather` | 1021 | 878 | 86% | $9,942.17 | $8,780.00 | -$1,162.17 | -11.7% ± 1% | 4 ($39.18) |
| `gas_longshot_yes / nonweather` | 21 | 0 | 0% | $22.96 | $0.00 | -$22.96 | -100.0% ± 0% | 0 ($0.00) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 28 | 27 | 96% | $252.28 | $270.00 | $17.72 | +7.0% ± 79% | 1 ($9.73) |
| `live_likely_yes / D0_live` | 54 | 21 | 39% | $216.14 | $210.00 | -$6.14 | -2.8% ± 43% | 0 ($0.00) |
| `longshot_no / D-1_evening` | 1064 | 1032 | 97% | $10,380.23 | $10,320.00 | -$60.23 | -0.6% ± 1% | 103 ($1,002.68) |
| `longshot_no / D0_morning` | 689 | 672 | 98% | $6,710.85 | $6,720.00 | $9.15 | +0.1% ± 1% | 59 ($573.84) |
| `market_favorite / D-1_evening` | 1000 | 559 | 56% | $5,572.15 | $5,590.00 | $17.85 | +0.3% ± 3% | 70 ($377.25) |
| `market_favorite / D0_morning` | 966 | 671 | 69% | $6,855.55 | $6,710.00 | -$145.55 | -2.1% ± 2% | 57 ($370.04) |
| `market_safe_no / D-1_evening` | 916 | 863 | 94% | $8,680.26 | $8,630.00 | -$50.26 | -0.6% ± 1% | 80 ($758.00) |
| `market_safe_no / D0_morning` | 685 | 628 | 92% | $6,486.84 | $6,280.00 | -$206.84 | -3.2% ± 1% | 46 ($432.10) |
| `market_safe_no_97 / D-1_evening` | 1085 | 1061 | 98% | $10,686.56 | $10,610.00 | -$76.56 | -0.7% ± 0% | 68 ($669.65) |
| `market_safe_no_97 / D0_morning` | 723 | 710 | 98% | $7,121.91 | $7,100.00 | -$21.91 | -0.3% ± 1% | 37 ($365.14) |
| `nws_edge / D-1_evening` | 989 | 315 | 32% | $3,906.61 | $3,150.00 | -$756.61 | -19.4% ± 7% | 69 ($248.22) |
| `nws_edge / D0_morning` | 1021 | 212 | 21% | $2,906.97 | $2,120.00 | -$786.97 | -27.1% ± 3% | 60 ($187.89) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | Companies | DAL | DCA | DEN | EWR | Elections | Financials | Gas prices | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $19.63 | -$6.39 | -$54.66 | -$66.67 | - | -$35.51 | $110.60 | $25.46 | -$7.66 | - | - | - | -$6.65 | - | - | - | - | - | - | - | $19.48 | $42.50 | $15.04 | -$5.73 | -$59.92 | $34.30 | -$10.10 | -$70.76 | -$80.21 | $8.71 | -$110.11 | -$15.83 | $50.73 | $35.46 | $40.59 |
| `market_safe_no` | $10.90 | -$80.50 | -$9.33 | $14.65 | - | -$8.05 | $15.72 | $18.21 | -$34.25 | - | - | - | -$12.69 | - | - | - | - | - | - | - | -$5.33 | $21.70 | -$3.79 | $6.18 | -$6.14 | -$18.11 | -$47.39 | -$3.21 | -$15.16 | $18.26 | -$73.52 | -$65.68 | $14.19 | $31.98 | -$25.74 |
| `market_safe_no_97` | $11.07 | -$1.27 | -$7.22 | $2.06 | - | -$8.39 | $11.34 | -$6.77 | $4.13 | - | - | - | -$9.11 | - | - | - | - | - | - | - | -$10.73 | $8.91 | -$39.02 | $9.45 | -$18.30 | -$17.22 | -$37.40 | $8.82 | $10.71 | $11.97 | -$27.85 | -$7.85 | $10.80 | -$0.46 | $3.86 |
| `longshot_no` | $9.47 | -$9.63 | -$22.58 | $20.56 | - | -$18.56 | $18.78 | $10.32 | $14.32 | - | - | - | -$10.94 | - | - | - | - | - | - | - | -$15.45 | $15.54 | -$32.70 | $8.13 | $7.49 | $11.97 | -$38.46 | $14.74 | $5.81 | $11.38 | -$40.94 | -$22.62 | $8.86 | $7.58 | -$4.15 |
| `nws_edge` | -$80.24 | $15.18 | -$44.78 | -$31.93 | - | -$28.94 | -$122.50 | -$56.56 | -$84.77 | - | - | - | -$42.10 | - | - | - | - | - | - | - | -$104.15 | -$130.16 | -$10.69 | -$51.61 | -$36.63 | -$97.43 | -$67.41 | $1.42 | -$12.20 | -$117.55 | $3.90 | -$122.96 | -$129.37 | -$42.33 | -$149.77 |
| `blend_edge` | -$77.19 | -$58.69 | -$52.16 | -$18.12 | - | -$5.21 | -$74.97 | -$117.87 | -$50.94 | - | - | - | -$59.09 | - | - | - | - | - | - | - | -$92.30 | -$131.66 | -$41.33 | -$71.40 | $34.16 | -$121.79 | -$67.56 | -$26.59 | $26.44 | -$66.61 | $6.72 | -$136.15 | -$100.61 | -$54.13 | -$139.00 |
| `blend_obs_edge` | -$75.83 | -$58.14 | -$42.04 | -$19.71 | - | $2.59 | -$74.92 | -$120.68 | -$53.47 | - | - | - | -$56.25 | - | - | - | - | - | - | - | -$91.35 | -$136.95 | -$40.30 | -$61.73 | $38.66 | -$107.50 | -$67.28 | -$30.09 | $16.35 | -$62.52 | $16.90 | -$138.31 | -$113.09 | -$53.80 | -$130.77 |
| `blend_safe_no` | $1.03 | -$16.58 | $1.39 | - | - | -$7.95 | $0.73 | -$5.23 | -$4.39 | - | - | - | -$16.05 | - | - | - | - | - | - | - | $0.27 | $0.74 | -$5.62 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.83 | -$10.83 | $1.39 | $0.27 | $0.27 |
| `blend_maker` | -$28.10 | -$31.06 | $1.87 | $32.94 | - | -$25.31 | -$19.57 | -$78.29 | -$29.53 | - | - | - | -$4.89 | - | - | - | - | - | - | - | -$2.45 | -$51.27 | -$49.88 | -$65.99 | $38.37 | -$72.25 | -$51.43 | -$33.70 | $18.85 | -$20.65 | -$8.20 | -$0.33 | -$46.80 | -$18.10 | -$19.31 |
| `calib_edge` | -$67.61 | -$29.04 | -$40.24 | $10.85 | - | -$0.51 | -$76.95 | -$81.32 | -$41.82 | - | - | - | -$19.11 | - | - | - | - | - | - | - | -$48.00 | -$125.04 | -$49.28 | -$68.80 | $22.66 | -$87.29 | -$57.18 | -$44.07 | $63.31 | -$57.26 | $29.70 | -$106.76 | -$78.65 | -$28.14 | -$101.46 |
| `fade_nws_edge` | $2.29 | -$62.10 | -$4.87 | -$20.65 | - | -$27.01 | $62.71 | $4.55 | $19.96 | - | - | - | -$2.03 | - | - | - | - | - | - | - | $19.43 | $84.69 | -$39.57 | $4.82 | -$48.90 | $44.51 | $2.33 | -$67.91 | -$50.79 | $32.36 | -$68.83 | $43.58 | $73.47 | -$23.13 | $49.92 |
| `fade_blend_edge` | $11.52 | $7.23 | -$0.90 | -$40.68 | - | -$39.34 | $19.96 | $48.17 | -$8.64 | - | - | - | $6.01 | - | - | - | - | - | - | - | $14.17 | $88.03 | -$10.34 | $29.76 | -$97.50 | $69.84 | $16.78 | -$34.37 | -$84.49 | -$9.38 | -$51.84 | $61.90 | $48.82 | -$5.58 | $59.95 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | $0.37 | $0.27 | - | - | - | $1.69 | - | - | - | - | - | - | - | - | - | -$6.81 | - | $0.74 | $13.85 | $0.73 | $1.41 | - | $3.53 | - | - | - | $0.55 | $0.74 |
| `live_likely_yes` | $1.12 | -$12.67 | - | - | - | $0.82 | - | -$0.62 | $2.84 | - | - | - | $0.89 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | -$6.04 | $13.68 | $3.31 | $1.38 | $0.92 | $2.24 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `fav95_nonweather` | - | - | - | - | -$95.93 | - | - | - | - | $1.18 | -$1,067.42 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `gas_longshot_yes` | - | - | - | - | - | - | - | - | - | - | - | -$22.96 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 2093 | $12,860.80 | $314.19 | $800.90 (1991 bets) | 63% | 63% | - | 8.7% |
| `market_safe_no` | 1727 | $16,282.80 | $74.40 | $506.95 (1644 bets) | 95% | 93% | - | 3.6% |
| `market_safe_no_97` | 1913 | $18,811.40 | $31.86 | $295.35 | 99% | 98% | - | 1.7% |
| `longshot_no` | 1915 | $18,622.90 | $44.70 | $283.80 | 97% | 97% | - | 1.8% |
| `nws_edge` | 2139 | $6,979.10 | $270.59 | $515.20 (2030 bets) | 34% | 26% | 70% | 11.3% |
| `blend_edge` | 2067 | $6,373.60 | $252.88 | $470.00 (1958 bets) | 32% | 24% | 60% | 11.3% |
| `blend_obs_edge` | 2031 | $6,338.00 | $251.79 | $466.80 (1922 bets) | 32% | 25% | 58% | 11.3% |
| `blend_safe_no` | 78 | $684.90 | $5.16 | $24.95 (65 bets) | 88% | 80% | 98% | 4.4% |
| `blend_maker` | 989 | $3,173.00 | $36.93 | -$331.65 | 32% | 26% | 65% | -9.3% |
| `calib_edge` | 1761 | $4,717.90 | $199.13 | $326.50 | 28% | 21% | 40% | 11.1% |
| `fade_nws_edge` | 1752 | $11,862.50 | $232.02 | $487.95 | 69% | 69% | 26% | 6.1% |
| `fade_blend_edge` | 1754 | $12,387.60 | $214.90 | $446.45 | 72% | 73% | 38% | 5.3% |
| `live_dead_no` | 29 | $260.60 | $1.41 | $30.30 | 90% | 96% | 100% | 12.2% |
| `live_likely_yes` | 54 | $212.90 | $3.24 | $12.00 (51 bets) | 40% | 39% | - | 7.2% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |
| `fav95_nonweather` | 1025 | $9,955.70 | $25.65 | $753.65 | 97% | 86% | - | 7.8% |
| `gas_longshot_yes` | 21 | $21.50 | $1.46 | $10.10 | 11% | 0% | - | 53.8% |

Maker orders: 2042 placed, 989 filled, 1038 expired unfilled, 15 still resting (fill rate 49% of decided orders).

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
| `blend_edge` | D-1_evening | 6000 | 0.1220 | 0.0936 | market |
| `blend_edge` | D0_morning | 6204 | 0.1149 | 0.0642 | market |
| `blend_maker` | D-1_evening | 5916 | 0.1207 | 0.0938 | market |
| `blend_maker` | D0_morning | 5916 | 0.1063 | 0.0645 | market |
| `blend_obs_edge` | D-1_evening | 6000 | 0.1220 | 0.0936 | market |
| `blend_obs_edge` | D0_morning | 6204 | 0.1069 | 0.0642 | market |
| `blend_safe_no` | D-1_evening | 6000 | 0.1220 | 0.0936 | market |
| `blend_safe_no` | D0_morning | 6204 | 0.1069 | 0.0642 | market |
| `calib_edge` | D-1_evening | 5634 | 0.1025 | 0.0939 | market |
| `calib_edge` | D0_morning | 5916 | 0.0768 | 0.0644 | market |
| `fade_blend_edge` | D-1_evening | 5634 | 0.1206 | 0.0939 | market |
| `fade_blend_edge` | D0_morning | 5916 | 0.1144 | 0.0644 | market |
| `fade_nws_edge` | D-1_evening | 5634 | 0.1378 | 0.0939 | market |
| `fade_nws_edge` | D0_morning | 5916 | 0.1375 | 0.0644 | market |
| `nws_edge` | D-1_evening | 6000 | 0.1381 | 0.0936 | market |
| `nws_edge` | D0_morning | 6204 | 0.1367 | 0.0642 | market |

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
| kalshi | 23 | 2027-01-02 | 25873 |
| forecasts | 23 | 2027-01-02 | 4334 |
| obs | 23 | 2027-01-02 | 416 |

Kalshi temperature series seen: 134. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTTPA, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWPB, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTTPA, KXLOWTVABB, KXLOWTVHHH, KXLOWTWPB, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8778. Settled Kalshi markets stored: 10846.
