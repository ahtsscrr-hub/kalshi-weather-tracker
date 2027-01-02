# Kalshi weather paper-trading report
_Updated 2027-01-02 15:35 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `fade_blend_edge`**, $118.86 on $11,961.14 put in across 1664 settled bets (+1.0% ± 2%), not yet distinguishable from breaking even. Take the opposite side of every blend_edge bet, at the ask.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1987 | 1242 | 63% | $12,541.70 | $12,420.00 | -$121.70 | -1.0% ± 2% | 116 ($704.09) |
| `market_safe_no` | 1617 | 1507 | 93% | $15,318.58 | $15,070.00 | -$248.58 | -1.6% ± 1% | 116 ($1,095.66) |
| `market_safe_no_97` | 1822 | 1785 | 98% | $17,946.76 | $17,850.00 | -$96.76 | -0.5% ± 0% | 96 ($945.51) |
| `longshot_no` | 1774 | 1725 | 97% | $17,296.22 | $17,250.00 | -$46.22 | -0.3% ± 0% | 151 ($1,467.70) |
| `nws_edge` | 2031 | 530 | 26% | $6,885.11 | $5,300.00 | -$1,585.11 | -23.0% ± 4% | 118 ($402.44) |
| `blend_edge` | 1966 | 477 | 24% | $6,298.72 | $4,770.00 | -$1,528.72 | -24.3% ± 6% | 111 ($365.14) |
| `blend_obs_edge` | 1932 | 476 | 25% | $6,258.02 | $4,760.00 | -$1,498.02 | -23.9% ± 7% | 109 ($363.63) |
| `blend_safe_no` | 66 | 53 | 80% | $585.93 | $530.00 | -$55.93 | -9.5% ± 8% | 12 ($104.13) |
| `blend_maker` | 954 | 249 | 26% | $3,090.68 | $2,490.00 | -$600.68 | -19.4% ± 4% | 54 ($173.20) |
| `calib_edge` | 1673 | 356 | 21% | $4,676.75 | $3,560.00 | -$1,116.75 | -23.9% ± 8% | 98 ($267.46) |
| `fade_nws_edge` | 1655 | 1147 | 69% | $11,412.35 | $11,470.00 | $57.65 | +0.5% ± 2% | 107 ($752.97) |
| `fade_blend_edge` | 1664 | 1208 | 73% | $11,961.14 | $12,080.00 | $118.86 | +1.0% ± 2% | 100 ($712.58) |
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
| `blend_edge / D-1_evening` | 957 | 295 | 31% | $3,752.52 | $2,950.00 | -$802.52 | -21.4% ± 6% | 53 ($211.22) |
| `blend_edge / D0_morning` | 1009 | 182 | 18% | $2,546.20 | $1,820.00 | -$726.20 | -28.5% ± 11% | 58 ($153.92) |
| `blend_maker / D-1_evening` | 345 | 125 | 36% | $1,488.30 | $1,250.00 | -$238.30 | -16.0% ± 6% | 16 ($66.19) |
| `blend_maker / D0_morning` | 609 | 124 | 20% | $1,602.38 | $1,240.00 | -$362.38 | -22.6% ± 6% | 38 ($107.01) |
| `blend_obs_edge / D-1_evening` | 957 | 295 | 31% | $3,752.52 | $2,950.00 | -$802.52 | -21.4% ± 6% | 53 ($211.22) |
| `blend_obs_edge / D0_morning` | 975 | 181 | 19% | $2,505.50 | $1,810.00 | -$695.50 | -27.8% ± 11% | 56 ($152.41) |
| `blend_safe_no / D-1_evening` | 38 | 31 | 82% | $349.07 | $310.00 | -$39.07 | -11.2% ± 7% | 6 ($50.87) |
| `blend_safe_no / D0_morning` | 28 | 22 | 79% | $236.86 | $220.00 | -$16.86 | -7.1% ± 16% | 6 ($53.26) |
| `calib_edge / D-1_evening` | 795 | 215 | 27% | $2,752.58 | $2,150.00 | -$602.58 | -21.9% ± 8% | 45 ($153.12) |
| `calib_edge / D0_morning` | 878 | 141 | 16% | $1,924.17 | $1,410.00 | -$514.17 | -26.7% ± 13% | 53 ($114.34) |
| `fade_blend_edge / D-1_evening` | 877 | 596 | 68% | $5,821.10 | $5,960.00 | $138.90 | +2.4% ± 3% | 49 ($317.46) |
| `fade_blend_edge / D0_morning` | 787 | 612 | 78% | $6,140.04 | $6,120.00 | -$20.04 | -0.3% ± 2% | 51 ($395.12) |
| `fade_nws_edge / D-1_evening` | 858 | 559 | 65% | $5,475.68 | $5,590.00 | $114.32 | +2.1% ± 3% | 56 ($385.87) |
| `fade_nws_edge / D0_morning` | 797 | 588 | 74% | $5,936.67 | $5,880.00 | -$56.67 | -1.0% ± 2% | 51 ($367.10) |
| `fav95_nonweather / nonweather` | 1021 | 878 | 86% | $9,942.17 | $8,780.00 | -$1,162.17 | -11.7% ± 1% | 4 ($39.18) |
| `gas_longshot_yes / nonweather` | 21 | 0 | 0% | $22.96 | $0.00 | -$22.96 | -100.0% ± 0% | 0 ($0.00) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 28 | 27 | 96% | $252.28 | $270.00 | $17.72 | +7.0% ± 79% | 1 ($9.73) |
| `live_likely_yes / D0_live` | 54 | 21 | 39% | $216.14 | $210.00 | -$6.14 | -2.8% ± 43% | 0 ($0.00) |
| `longshot_no / D-1_evening` | 1078 | 1046 | 97% | $10,517.48 | $10,460.00 | -$57.48 | -0.5% ± 1% | 89 ($865.43) |
| `longshot_no / D0_morning` | 696 | 679 | 98% | $6,778.74 | $6,790.00 | $11.26 | +0.2% ± 1% | 62 ($602.27) |
| `market_favorite / D-1_evening` | 1011 | 565 | 56% | $5,625.40 | $5,650.00 | $24.60 | +0.4% ± 3% | 59 ($324.00) |
| `market_favorite / D0_morning` | 976 | 677 | 69% | $6,916.30 | $6,770.00 | -$146.30 | -2.1% ± 2% | 57 ($380.09) |
| `market_safe_no / D-1_evening` | 923 | 870 | 94% | $8,746.45 | $8,700.00 | -$46.45 | -0.5% ± 1% | 73 ($691.81) |
| `market_safe_no / D0_morning` | 694 | 637 | 92% | $6,572.13 | $6,370.00 | -$202.13 | -3.1% ± 1% | 43 ($403.85) |
| `market_safe_no_97 / D-1_evening` | 1095 | 1071 | 98% | $10,785.57 | $10,710.00 | -$75.57 | -0.7% ± 0% | 58 ($570.64) |
| `market_safe_no_97 / D0_morning` | 727 | 714 | 98% | $7,161.19 | $7,140.00 | -$21.19 | -0.3% ± 1% | 38 ($374.87) |
| `nws_edge / D-1_evening` | 999 | 316 | 32% | $3,938.83 | $3,160.00 | -$778.83 | -19.8% ± 6% | 59 ($216.00) |
| `nws_edge / D0_morning` | 1032 | 214 | 21% | $2,946.28 | $2,140.00 | -$806.28 | -27.4% ± 3% | 59 ($186.44) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | Companies | DAL | DCA | DEN | EWR | Elections | Financials | Gas prices | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $19.63 | -$6.39 | -$54.66 | -$66.67 | - | -$35.51 | $110.60 | $24.37 | -$7.66 | - | - | - | -$6.65 | - | - | - | - | - | - | - | $23.60 | $42.50 | $15.04 | -$5.73 | -$59.92 | $34.30 | -$10.10 | -$70.76 | -$68.46 | $14.79 | -$110.11 | -$15.83 | $39.43 | $31.90 | $40.59 |
| `market_safe_no` | $10.90 | -$80.50 | -$9.33 | $14.65 | - | -$8.05 | $15.72 | $21.36 | -$34.25 | - | - | - | -$12.69 | - | - | - | - | - | - | - | -$4.22 | $21.70 | -$3.79 | $6.18 | -$6.14 | -$18.11 | -$47.39 | -$3.21 | -$14.14 | $18.72 | -$73.52 | -$65.68 | $16.60 | $32.35 | -$25.74 |
| `market_safe_no_97` | $11.07 | -$1.27 | -$7.22 | $2.06 | - | -$8.39 | $11.34 | -$6.50 | $4.13 | - | - | - | -$9.11 | - | - | - | - | - | - | - | -$10.37 | $8.91 | -$39.02 | $9.45 | -$18.30 | -$17.22 | -$37.40 | $8.82 | $10.89 | $12.06 | -$27.85 | -$7.85 | $11.25 | -$0.10 | $3.86 |
| `longshot_no` | $9.47 | -$9.63 | -$22.58 | $20.56 | - | -$18.56 | $18.78 | $11.98 | $14.32 | - | - | - | -$10.94 | - | - | - | - | - | - | - | -$15.09 | $15.54 | -$32.70 | $8.13 | $7.49 | $11.97 | -$38.46 | $14.74 | $6.55 | $11.93 | -$40.94 | -$22.62 | $9.68 | $8.31 | -$4.15 |
| `nws_edge` | -$80.24 | $15.18 | -$44.78 | -$31.93 | - | -$28.94 | -$122.50 | -$57.53 | -$84.77 | - | - | - | -$42.10 | - | - | - | - | - | - | - | -$117.32 | -$130.16 | -$10.69 | -$51.61 | -$36.63 | -$97.43 | -$67.41 | $1.42 | -$26.92 | -$117.46 | $3.90 | -$122.96 | -$138.31 | -$46.15 | -$149.77 |
| `blend_edge` | -$77.19 | -$58.69 | -$52.16 | -$18.12 | - | -$5.21 | -$74.97 | -$126.55 | -$50.94 | - | - | - | -$59.09 | - | - | - | - | - | - | - | -$92.70 | -$131.66 | -$41.33 | -$71.40 | $34.16 | -$121.79 | -$67.56 | -$26.59 | $11.72 | -$66.94 | $6.72 | -$136.15 | -$109.97 | -$53.31 | -$139.00 |
| `blend_obs_edge` | -$75.83 | -$58.14 | -$42.04 | -$19.71 | - | $2.59 | -$74.92 | -$129.36 | -$53.47 | - | - | - | -$56.25 | - | - | - | - | - | - | - | -$91.75 | -$136.95 | -$40.30 | -$61.73 | $38.66 | -$107.50 | -$67.28 | -$30.09 | $1.63 | -$62.85 | $16.90 | -$138.31 | -$122.45 | -$58.10 | -$130.77 |
| `blend_safe_no` | $1.03 | -$16.58 | $1.39 | - | - | -$7.95 | $0.73 | -$5.23 | -$4.39 | - | - | - | -$16.05 | - | - | - | - | - | - | - | $0.27 | $0.74 | -$5.62 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.83 | -$10.83 | $1.39 | $0.27 | $0.27 |
| `blend_maker` | -$28.10 | -$31.06 | $1.87 | $32.94 | - | -$25.31 | -$19.57 | -$81.08 | -$29.53 | - | - | - | -$4.89 | - | - | - | - | - | - | - | $0.51 | -$51.27 | -$49.88 | -$65.99 | $38.37 | -$72.25 | -$51.43 | -$33.70 | $9.74 | -$27.14 | -$8.20 | -$0.33 | -$59.39 | -$25.68 | -$19.31 |
| `calib_edge` | -$67.61 | -$29.04 | -$40.24 | $10.85 | - | -$0.51 | -$76.95 | -$90.00 | -$41.82 | - | - | - | -$19.11 | - | - | - | - | - | - | - | -$47.99 | -$125.04 | -$49.28 | -$68.80 | $22.66 | -$87.29 | -$57.18 | -$44.07 | $48.59 | -$57.59 | $29.70 | -$106.76 | -$85.37 | -$32.44 | -$101.46 |
| `fade_nws_edge` | $2.29 | -$62.10 | -$4.87 | -$20.65 | - | -$27.01 | $62.71 | $5.11 | $19.96 | - | - | - | -$2.03 | - | - | - | - | - | - | - | $31.18 | $84.69 | -$39.57 | $4.82 | -$48.90 | $44.51 | $2.33 | -$67.91 | -$39.04 | $31.24 | -$68.83 | $43.58 | $77.74 | -$21.52 | $49.92 |
| `fade_blend_edge` | $11.52 | $7.23 | -$0.90 | -$40.68 | - | -$39.34 | $19.96 | $55.91 | -$8.64 | - | - | - | $6.01 | - | - | - | - | - | - | - | $11.97 | $88.03 | -$10.34 | $29.76 | -$97.50 | $69.84 | $16.78 | -$34.37 | -$72.74 | -$9.29 | -$51.84 | $61.90 | $54.78 | -$9.14 | $59.95 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | $0.37 | $0.27 | - | - | - | $1.69 | - | - | - | - | - | - | - | - | - | -$6.81 | - | $0.74 | $13.85 | $0.73 | $1.41 | - | $3.53 | - | - | - | $0.55 | $0.74 |
| `live_likely_yes` | $1.12 | -$12.67 | - | - | - | $0.82 | - | -$0.62 | $2.84 | - | - | - | $0.89 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | -$6.04 | $13.68 | $3.31 | $1.38 | $0.92 | $2.24 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `fav95_nonweather` | - | - | - | - | -$95.93 | - | - | - | - | $1.18 | -$1,067.42 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `gas_longshot_yes` | - | - | - | - | - | - | - | - | - | - | - | -$22.96 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 2103 | $12,930.30 | $315.49 | $803.85 (2001 bets) | 63% | 63% | - | 8.7% |
| `market_safe_no` | 1733 | $16,339.60 | $74.64 | $507.65 (1650 bets) | 95% | 93% | - | 3.6% |
| `market_safe_no_97` | 1918 | $18,860.30 | $31.97 | $296.15 | 98% | 98% | - | 1.7% |
| `longshot_no` | 1925 | $18,718.90 | $45.02 | $285.20 | 97% | 97% | - | 1.8% |
| `nws_edge` | 2149 | $7,015.50 | $272.05 | $518.15 (2040 bets) | 34% | 26% | 70% | 11.3% |
| `blend_edge` | 2077 | $6,409.60 | $254.26 | $473.00 (1968 bets) | 32% | 24% | 60% | 11.3% |
| `blend_obs_edge` | 2041 | $6,368.60 | $253.05 | $469.75 (1932 bets) | 32% | 25% | 58% | 11.3% |
| `blend_safe_no` | 78 | $684.90 | $5.16 | $24.95 (65 bets) | 88% | 80% | 98% | 4.4% |
| `blend_maker` | 1000 | $3,203.80 | $37.30 | -$334.80 | 32% | 26% | 65% | -9.3% |
| `calib_edge` | 1771 | $4,743.90 | $200.31 | $329.40 | 28% | 21% | 40% | 11.2% |
| `fade_nws_edge` | 1762 | $11,932.00 | $233.32 | $490.90 | 69% | 69% | 26% | 6.1% |
| `fade_blend_edge` | 1764 | $12,457.60 | $216.12 | $449.45 | 72% | 73% | 38% | 5.3% |
| `live_dead_no` | 29 | $260.60 | $1.41 | $30.30 | 90% | 96% | 100% | 12.2% |
| `live_likely_yes` | 54 | $212.90 | $3.24 | $12.00 (51 bets) | 40% | 39% | - | 7.2% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |
| `fav95_nonweather` | 1025 | $9,955.70 | $25.65 | $753.65 | 97% | 86% | - | 7.8% |
| `gas_longshot_yes` | 21 | $21.50 | $1.46 | $10.10 | 11% | 0% | - | 53.8% |

Maker orders: 2052 placed, 1000 filled, 1044 expired unfilled, 8 still resting (fill rate 49% of decided orders).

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
| `blend_edge` | D-1_evening | 6066 | 0.1220 | 0.0936 | market |
| `blend_edge` | D0_morning | 6270 | 0.1150 | 0.0642 | market |
| `blend_maker` | D-1_evening | 5982 | 0.1207 | 0.0938 | market |
| `blend_maker` | D0_morning | 5982 | 0.1065 | 0.0645 | market |
| `blend_obs_edge` | D-1_evening | 6066 | 0.1220 | 0.0936 | market |
| `blend_obs_edge` | D0_morning | 6270 | 0.1070 | 0.0642 | market |
| `blend_safe_no` | D-1_evening | 6066 | 0.1220 | 0.0936 | market |
| `blend_safe_no` | D0_morning | 6270 | 0.1070 | 0.0642 | market |
| `calib_edge` | D-1_evening | 5700 | 0.1025 | 0.0939 | market |
| `calib_edge` | D0_morning | 5982 | 0.0769 | 0.0644 | market |
| `fade_blend_edge` | D-1_evening | 5700 | 0.1206 | 0.0939 | market |
| `fade_blend_edge` | D0_morning | 5982 | 0.1145 | 0.0644 | market |
| `fade_nws_edge` | D-1_evening | 5700 | 0.1377 | 0.0939 | market |
| `fade_nws_edge` | D0_morning | 5982 | 0.1375 | 0.0644 | market |
| `nws_edge` | D-1_evening | 6066 | 0.1380 | 0.0936 | market |
| `nws_edge` | D0_morning | 6270 | 0.1367 | 0.0642 | market |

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
| kalshi | 23 | 2027-01-02 | 32009 |
| forecasts | 23 | 2027-01-02 | 4854 |
| obs | 23 | 2027-01-02 | 447 |

Kalshi temperature series seen: 134. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTTPA, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWPB, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTTPA, KXLOWTVABB, KXLOWTVHHH, KXLOWTWPB, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8778. Settled Kalshi markets stored: 10912.
