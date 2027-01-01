# Kalshi weather paper-trading report
_Updated 2027-01-01 13:08 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `fade_blend_edge`**, $35.14 on $10,884.86 put in across 1510 settled bets (+0.3% ± 2%), not yet distinguishable from breaking even. Take the opposite side of every blend_edge bet, at the ask.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1813 | 1138 | 63% | $11,485.55 | $11,380.00 | -$105.55 | -0.9% ± 2% | 182 ($1,087.23) |
| `market_safe_no` | 1465 | 1360 | 93% | $13,879.94 | $13,600.00 | -$279.94 | -2.0% ± 1% | 162 ($1,531.77) |
| `market_safe_no_97` | 1692 | 1658 | 98% | $16,667.10 | $16,580.00 | -$87.10 | -0.5% ± 0% | 143 ($1,407.68) |
| `longshot_no` | 1575 | 1531 | 97% | $15,362.90 | $15,310.00 | -$52.90 | -0.3% ± 0% | 214 ($2,079.95) |
| `nws_edge` | 1846 | 485 | 26% | $6,232.23 | $4,850.00 | -$1,382.23 | -22.2% ± 4% | 193 ($653.62) |
| `blend_edge` | 1789 | 439 | 25% | $5,728.46 | $4,390.00 | -$1,338.46 | -23.4% ± 7% | 186 ($586.32) |
| `blend_obs_edge` | 1756 | 439 | 25% | $5,698.62 | $4,390.00 | -$1,308.62 | -23.0% ± 7% | 186 ($588.04) |
| `blend_safe_no` | 61 | 48 | 79% | $539.65 | $480.00 | -$59.65 | -11.1% ± 8% | 15 ($133.03) |
| `blend_maker` | 858 | 227 | 26% | $2,748.08 | $2,270.00 | -$478.08 | -17.4% ± 5% | 103 ($360.64) |
| `calib_edge` | 1509 | 326 | 22% | $4,196.33 | $3,260.00 | -$936.33 | -22.3% ± 8% | 174 ($495.32) |
| `fade_nws_edge` | 1499 | 1036 | 69% | $10,381.34 | $10,360.00 | -$21.34 | -0.2% ± 2% | 162 ($1,094.89) |
| `fade_blend_edge` | 1510 | 1092 | 72% | $10,884.86 | $10,920.00 | $35.14 | +0.3% ± 2% | 157 ($1,096.19) |
| `live_dead_no` | 24 | 23 | 96% | $213.93 | $230.00 | $16.07 | +7.5% ± 93% | 4 ($38.26) |
| `live_likely_yes` | 48 | 19 | 40% | $196.16 | $190.00 | -$6.16 | -3.1% ± 48% | 2 ($10.58) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `fav95_nonweather` | 1007 | 864 | 86% | $9,804.26 | $8,640.00 | -$1,164.26 | -11.9% ± 1% | 18 ($177.09) |
| `gas_longshot_yes` | 21 | 0 | 0% | $22.96 | $0.00 | -$22.96 | -100.0% ± 0% | 0 ($0.00) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 871 | 266 | 31% | $3,377.79 | $2,660.00 | -$717.79 | -21.3% ± 7% | 97 ($406.67) |
| `blend_edge / D0_morning` | 918 | 173 | 19% | $2,350.67 | $1,730.00 | -$620.67 | -26.4% ± 11% | 89 ($179.65) |
| `blend_maker / D-1_evening` | 306 | 112 | 37% | $1,295.54 | $1,120.00 | -$175.54 | -13.5% ± 7% | 42 ($203.38) |
| `blend_maker / D0_morning` | 552 | 115 | 21% | $1,452.54 | $1,150.00 | -$302.54 | -20.8% ± 7% | 61 ($157.26) |
| `blend_obs_edge / D-1_evening` | 871 | 266 | 31% | $3,377.79 | $2,660.00 | -$717.79 | -21.3% ± 7% | 97 ($406.67) |
| `blend_obs_edge / D0_morning` | 885 | 173 | 20% | $2,320.83 | $1,730.00 | -$590.83 | -25.5% ± 11% | 89 ($181.37) |
| `blend_safe_no / D-1_evening` | 35 | 28 | 80% | $321.49 | $280.00 | -$41.49 | -12.9% ± 7% | 8 ($70.33) |
| `blend_safe_no / D0_morning` | 26 | 20 | 77% | $218.16 | $200.00 | -$18.16 | -8.3% ± 17% | 7 ($62.70) |
| `calib_edge / D-1_evening` | 716 | 191 | 27% | $2,425.73 | $1,910.00 | -$515.73 | -21.3% ± 9% | 89 ($352.78) |
| `calib_edge / D0_morning` | 793 | 135 | 17% | $1,770.60 | $1,350.00 | -$420.60 | -23.8% ± 13% | 85 ($142.54) |
| `fade_blend_edge / D-1_evening` | 791 | 539 | 68% | $5,286.19 | $5,390.00 | $103.81 | +2.0% ± 3% | 94 ($592.80) |
| `fade_blend_edge / D0_morning` | 719 | 553 | 77% | $5,598.67 | $5,530.00 | -$68.67 | -1.2% ± 2% | 63 ($503.39) |
| `fade_nws_edge / D-1_evening` | 773 | 505 | 65% | $4,952.66 | $5,050.00 | $97.34 | +2.0% ± 3% | 94 ($598.62) |
| `fade_nws_edge / D0_morning` | 726 | 531 | 73% | $5,428.68 | $5,310.00 | -$118.68 | -2.2% ± 2% | 68 ($496.27) |
| `fav95_nonweather / nonweather` | 1007 | 864 | 86% | $9,804.26 | $8,640.00 | -$1,164.26 | -11.9% ± 1% | 18 ($177.09) |
| `gas_longshot_yes / nonweather` | 21 | 0 | 0% | $22.96 | $0.00 | -$22.96 | -100.0% ± 0% | 0 ($0.00) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 24 | 23 | 96% | $213.93 | $230.00 | $16.07 | +7.5% ± 93% | 4 ($38.26) |
| `live_likely_yes / D0_live` | 48 | 19 | 40% | $196.16 | $190.00 | -$6.16 | -3.1% ± 48% | 2 ($10.58) |
| `longshot_no / D-1_evening` | 955 | 926 | 97% | $9,320.76 | $9,260.00 | -$60.76 | -0.7% ± 1% | 140 ($1,361.96) |
| `longshot_no / D0_morning` | 620 | 605 | 98% | $6,042.14 | $6,050.00 | $7.86 | +0.1% ± 1% | 74 ($717.99) |
| `market_favorite / D-1_evening` | 918 | 518 | 56% | $5,137.89 | $5,180.00 | $42.11 | +0.8% ± 3% | 104 ($541.77) |
| `market_favorite / D0_morning` | 895 | 620 | 69% | $6,347.66 | $6,200.00 | -$147.66 | -2.3% ± 2% | 78 ($545.46) |
| `market_safe_no / D-1_evening` | 833 | 784 | 94% | $7,895.77 | $7,840.00 | -$55.77 | -0.7% ± 1% | 104 ($982.82) |
| `market_safe_no / D0_morning` | 632 | 576 | 91% | $5,984.17 | $5,760.00 | -$224.17 | -3.7% ± 1% | 58 ($548.95) |
| `market_safe_no_97 / D-1_evening` | 1013 | 991 | 98% | $9,977.99 | $9,910.00 | -$67.99 | -0.7% ± 0% | 94 ($925.60) |
| `market_safe_no_97 / D0_morning` | 679 | 667 | 98% | $6,689.11 | $6,670.00 | -$19.11 | -0.3% ± 1% | 49 ($482.08) |
| `nws_edge / D-1_evening` | 907 | 285 | 31% | $3,559.65 | $2,850.00 | -$709.65 | -19.9% ± 7% | 103 ($401.23) |
| `nws_edge / D0_morning` | 939 | 200 | 21% | $2,672.58 | $2,000.00 | -$672.58 | -25.2% ± 4% | 90 ($252.39) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | Companies | DAL | DCA | DEN | EWR | Elections | Financials | Gas prices | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $21.74 | $20.92 | -$52.87 | -$50.14 | - | -$31.60 | $87.71 | $17.08 | -$25.80 | - | - | - | $2.92 | - | - | - | - | - | - | - | $24.93 | $38.93 | $10.52 | -$4.41 | -$50.42 | $29.18 | $6.31 | -$39.69 | -$76.73 | -$4.98 | -$103.10 | -$18.20 | $31.62 | $20.86 | $39.67 |
| `market_safe_no` | $6.36 | -$84.57 | $8.37 | $11.25 | - | -$9.52 | $11.08 | $15.61 | -$37.19 | - | - | - | $2.31 | - | - | - | - | - | - | - | -$7.55 | $19.84 | -$9.35 | $3.87 | -$10.39 | -$23.66 | -$50.82 | -$4.97 | -$15.72 | $16.33 | -$74.35 | -$69.46 | $11.24 | $29.86 | -$18.51 |
| `market_safe_no_97` | $9.72 | -$1.36 | -$8.39 | $0.62 | - | -$9.47 | $10.62 | -$7.04 | $3.05 | - | - | - | $0.35 | - | - | - | - | - | - | - | -$11.27 | $8.82 | -$40.10 | $9.27 | -$19.11 | -$18.48 | -$38.30 | $7.92 | $10.35 | $11.07 | -$8.21 | -$8.48 | $9.72 | -$0.91 | $2.51 |
| `longshot_no` | $6.16 | -$12.21 | -$4.77 | $17.36 | - | -$20.57 | $17.60 | $8.56 | $12.04 | - | - | - | -$4.54 | - | - | - | - | - | - | - | -$17.10 | $15.45 | -$37.68 | $5.64 | $4.74 | $7.83 | -$41.32 | $13.28 | $4.89 | $10.48 | -$22.13 | -$25.09 | $7.41 | $6.67 | -$5.60 |
| `nws_edge` | -$71.94 | $8.99 | -$39.27 | -$12.39 | - | -$30.20 | -$95.59 | -$48.75 | -$62.87 | - | - | - | -$37.81 | - | - | - | - | - | - | - | -$102.68 | -$122.88 | -$0.27 | -$53.59 | -$31.02 | -$83.56 | -$72.49 | -$24.22 | -$10.30 | -$108.56 | $0.16 | -$103.93 | -$111.63 | -$24.61 | -$142.82 |
| `blend_edge` | -$54.11 | -$73.90 | -$41.61 | -$8.14 | - | -$5.92 | -$51.82 | -$104.26 | -$39.04 | - | - | - | -$60.57 | - | - | - | - | - | - | - | -$90.27 | -$128.04 | -$29.79 | -$55.59 | $27.00 | -$106.37 | -$70.46 | -$35.21 | $26.64 | -$56.21 | $8.38 | -$128.48 | -$91.99 | -$45.83 | -$122.87 |
| `blend_obs_edge` | -$57.41 | -$73.35 | -$35.95 | -$9.73 | - | $1.88 | -$51.77 | -$107.07 | -$41.57 | - | - | - | -$57.73 | - | - | - | - | - | - | - | -$89.32 | -$133.11 | -$29.39 | -$45.92 | $28.66 | -$92.08 | -$70.18 | -$38.71 | $20.71 | -$52.12 | $18.56 | -$130.53 | -$102.88 | -$45.50 | -$114.11 |
| `blend_safe_no` | $1.03 | -$17.23 | $1.39 | - | - | -$7.95 | $0.73 | -$5.23 | -$4.39 | - | - | - | -$16.05 | - | - | - | - | - | - | - | - | $0.74 | -$6.27 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.83 | -$12.98 | $1.39 | $0.27 | $0.27 |
| `blend_maker` | -$23.51 | -$53.62 | $16.66 | $29.18 | - | -$25.31 | -$9.64 | -$66.38 | -$21.21 | - | - | - | $1.67 | - | - | - | - | - | - | - | -$7.50 | -$43.78 | -$41.68 | -$48.92 | $24.23 | -$57.49 | -$54.14 | -$38.42 | $21.89 | -$13.16 | -$0.76 | $1.61 | -$41.85 | -$12.42 | -$13.53 |
| `calib_edge` | -$49.19 | -$39.63 | -$34.15 | $8.29 | - | -$1.22 | -$53.80 | -$74.37 | -$29.92 | - | - | - | -$20.59 | - | - | - | - | - | - | - | -$45.97 | -$121.20 | -$38.37 | -$46.76 | $17.89 | -$71.87 | -$60.08 | -$47.75 | $67.67 | -$46.86 | $34.90 | -$105.27 | -$71.64 | -$21.64 | -$84.80 |
| `fade_nws_edge` | $4.40 | -$52.39 | -$3.08 | -$37.86 | - | -$22.70 | $40.94 | -$1.21 | $2.75 | - | - | - | -$2.46 | - | - | - | - | - | - | - | $20.54 | $81.12 | -$43.74 | $10.59 | -$49.19 | $34.61 | $13.96 | -$36.84 | -$50.49 | $25.48 | -$58.94 | $32.52 | $57.40 | -$37.73 | $50.98 |
| `fade_blend_edge` | -$3.21 | $24.89 | -$4.58 | -$46.43 | - | -$37.19 | $4.21 | $36.74 | -$16.26 | - | - | - | $9.79 | - | - | - | - | - | - | - | $14.34 | $86.34 | -$14.86 | $18.50 | -$84.35 | $58.91 | $22.22 | -$20.88 | -$83.43 | -$17.81 | -$49.14 | $58.77 | $42.34 | -$11.56 | $47.79 |
| `live_dead_no` | $0.65 | - | - | - | - | - | - | $0.37 | - | - | - | - | $1.69 | - | - | - | - | - | - | - | - | - | -$7.27 | - | $0.74 | $13.67 | $0.73 | $1.41 | - | $2.79 | - | - | - | $0.55 | $0.74 |
| `live_likely_yes` | $1.12 | -$12.56 | - | - | - | $0.82 | - | -$0.04 | $2.84 | - | - | - | $1.00 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | -$6.04 | $12.75 | $3.31 | $1.49 | $0.92 | $2.24 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `fav95_nonweather` | - | - | - | - | -$96.20 | - | - | - | - | $0.55 | -$1,068.61 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `gas_longshot_yes` | - | - | - | - | - | - | - | - | - | - | - | -$22.96 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1995 | $12,273.70 | $299.08 | $771.95 (1893 bets) | 63% | 63% | - | 8.7% |
| `market_safe_no` | 1627 | $15,341.70 | $70.01 | $478.90 (1544 bets) | 95% | 93% | - | 3.6% |
| `market_safe_no_97` | 1835 | $18,044.20 | $30.58 | $283.35 | 99% | 98% | - | 1.7% |
| `longshot_no` | 1789 | $17,401.30 | $41.55 | $263.95 | 98% | 97% | - | 1.8% |
| `nws_edge` | 2039 | $6,628.50 | $257.35 | $491.90 (1930 bets) | 34% | 26% | 70% | 11.3% |
| `blend_edge` | 1975 | $6,073.60 | $241.18 | $449.60 (1866 bets) | 32% | 25% | 60% | 11.4% |
| `blend_obs_edge` | 1942 | $6,046.30 | $240.36 | $447.30 (1833 bets) | 32% | 25% | 58% | 11.4% |
| `blend_safe_no` | 76 | $667.70 | $4.98 | $24.45 (63 bets) | 89% | 79% | 98% | 4.4% |
| `blend_maker` | 943 | $3,014.40 | $35.14 | -$322.40 | 32% | 26% | 65% | -9.5% |
| `calib_edge` | 1683 | $4,501.70 | $189.95 | $311.90 | 28% | 22% | 40% | 11.1% |
| `fade_nws_edge` | 1661 | $11,256.50 | $219.73 | $465.10 | 69% | 69% | 27% | 6.1% |
| `fade_blend_edge` | 1667 | $11,776.80 | $204.25 | $426.30 | 72% | 72% | 38% | 5.4% |
| `live_dead_no` | 28 | $250.80 | $1.39 | $30.25 | 90% | 96% | 100% | 12.6% |
| `live_likely_yes` | 50 | $203.60 | $3.14 | $11.60 (47 bets) | 41% | 40% | - | 7.2% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |
| `fav95_nonweather` | 1025 | $9,955.70 | $25.65 | $753.65 | 97% | 86% | - | 7.8% |
| `gas_longshot_yes` | 21 | $21.50 | $1.46 | $10.10 | 11% | 0% | - | 53.8% |

Maker orders: 1944 placed, 943 filled, 983 expired unfilled, 18 still resting (fill rate 49% of decided orders).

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
| `blend_edge` | D-1_evening | 5508 | 0.1222 | 0.0932 | market |
| `blend_edge` | D0_morning | 5712 | 0.1150 | 0.0654 | market |
| `blend_maker` | D-1_evening | 5424 | 0.1208 | 0.0934 | market |
| `blend_maker` | D0_morning | 5424 | 0.1063 | 0.0658 | market |
| `blend_obs_edge` | D-1_evening | 5508 | 0.1222 | 0.0932 | market |
| `blend_obs_edge` | D0_morning | 5712 | 0.1069 | 0.0654 | market |
| `blend_safe_no` | D-1_evening | 5508 | 0.1222 | 0.0932 | market |
| `blend_safe_no` | D0_morning | 5712 | 0.1069 | 0.0654 | market |
| `calib_edge` | D-1_evening | 5142 | 0.1023 | 0.0935 | market |
| `calib_edge` | D0_morning | 5424 | 0.0776 | 0.0656 | market |
| `fade_blend_edge` | D-1_evening | 5142 | 0.1206 | 0.0935 | market |
| `fade_blend_edge` | D0_morning | 5424 | 0.1144 | 0.0656 | market |
| `fade_nws_edge` | D-1_evening | 5142 | 0.1382 | 0.0935 | market |
| `fade_nws_edge` | D0_morning | 5424 | 0.1364 | 0.0656 | market |
| `nws_edge` | D-1_evening | 5508 | 0.1385 | 0.0932 | market |
| `nws_edge` | D0_morning | 5712 | 0.1357 | 0.0654 | market |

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
| kalshi | 22 | 2027-01-01 | 35427 |
| forecasts | 22 | 2027-01-01 | 4077 |
| obs | 22 | 2027-01-01 | 374 |

Kalshi temperature series seen: 134. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTTPA, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWPB, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTTPA, KXLOWTVABB, KXLOWTVHHH, KXLOWTWPB, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8752. Settled Kalshi markets stored: 10088.
