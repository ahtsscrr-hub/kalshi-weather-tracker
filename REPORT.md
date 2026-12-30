# Kalshi weather paper-trading report
_Updated 2026-12-30 14:21 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `fav95_nonweather`**, $7.82 on $3,442.18 put in across 354 settled bets (+0.2% ± 1%), not yet distinguishable from breaking even. Outside weather: in Companies, Elections and Financials markets scheduled to close within 24 hours, buy whichever side is offered at 95-99c (backtest idea). By-category results are in the "Net by city" table.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1692 | 1051 | 62% | $10,703.20 | $10,510.00 | -$193.20 | -1.8% ± 2% | 127 ($795.85) |
| `market_safe_no` | 1391 | 1289 | 93% | $13,179.16 | $12,890.00 | -$289.16 | -2.2% ± 1% | 84 ($794.20) |
| `market_safe_no_97` | 1584 | 1552 | 98% | $15,601.77 | $15,520.00 | -$81.77 | -0.5% ± 0% | 122 ($1,203.08) |
| `longshot_no` | 1429 | 1388 | 97% | $13,936.87 | $13,880.00 | -$56.87 | -0.4% ± 0% | 161 ($1,573.04) |
| `nws_edge` | 1722 | 456 | 26% | $5,782.50 | $4,560.00 | -$1,222.50 | -21.1% ± 4% | 130 ($451.66) |
| `blend_edge` | 1670 | 415 | 25% | $5,342.20 | $4,150.00 | -$1,192.20 | -22.3% ± 7% | 125 ($411.32) |
| `blend_obs_edge` | 1638 | 415 | 25% | $5,314.84 | $4,150.00 | -$1,164.84 | -21.9% ± 7% | 124 ($414.64) |
| `blend_safe_no` | 61 | 48 | 79% | $539.65 | $480.00 | -$59.65 | -11.1% ± 8% | 9 ($77.12) |
| `blend_maker` | 796 | 214 | 27% | $2,541.88 | $2,140.00 | -$401.88 | -15.8% ± 5% | 61 ($211.85) |
| `calib_edge` | 1398 | 306 | 22% | $3,873.73 | $3,060.00 | -$813.73 | -21.0% ± 8% | 115 ($335.07) |
| `fade_nws_edge` | 1389 | 955 | 69% | $9,647.75 | $9,550.00 | -$97.75 | -1.0% ± 2% | 114 ($775.90) |
| `fade_blend_edge` | 1404 | 1010 | 72% | $10,136.94 | $10,100.00 | -$36.94 | -0.4% ± 2% | 111 ($780.94) |
| `live_dead_no` | 23 | 22 | 96% | $204.49 | $220.00 | $15.51 | +7.6% ± 97% | 1 ($9.73) |
| `live_likely_yes` | 45 | 18 | 40% | $180.12 | $180.00 | -$0.12 | -0.1% ± 51% | 0 ($0.00) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `fav95_nonweather` | 354 | 345 | 97% | $3,442.18 | $3,450.00 | $7.82 | +0.2% ± 1% | 39 ($378.20) |
| `gas_longshot_yes` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 21 ($22.96) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 811 | 251 | 31% | $3,130.65 | $2,510.00 | -$620.65 | -19.8% ± 7% | 68 ($274.04) |
| `blend_edge / D0_morning` | 859 | 164 | 19% | $2,211.55 | $1,640.00 | -$571.55 | -25.8% ± 12% | 57 ($137.28) |
| `blend_maker / D-1_evening` | 284 | 106 | 37% | $1,194.78 | $1,060.00 | -$134.78 | -11.3% ± 7% | 22 ($100.76) |
| `blend_maker / D0_morning` | 512 | 108 | 21% | $1,347.10 | $1,080.00 | -$267.10 | -19.8% ± 7% | 39 ($111.09) |
| `blend_obs_edge / D-1_evening` | 811 | 251 | 31% | $3,130.65 | $2,510.00 | -$620.65 | -19.8% ± 7% | 68 ($274.04) |
| `blend_obs_edge / D0_morning` | 827 | 164 | 20% | $2,184.19 | $1,640.00 | -$544.19 | -24.9% ± 12% | 56 ($140.60) |
| `blend_safe_no / D-1_evening` | 35 | 28 | 80% | $321.49 | $280.00 | -$41.49 | -12.9% ± 7% | 4 ($33.12) |
| `blend_safe_no / D0_morning` | 26 | 20 | 77% | $218.16 | $200.00 | -$18.16 | -8.3% ± 17% | 5 ($44.00) |
| `calib_edge / D-1_evening` | 663 | 179 | 27% | $2,229.39 | $1,790.00 | -$439.39 | -19.7% ± 9% | 60 ($217.23) |
| `calib_edge / D0_morning` | 735 | 127 | 17% | $1,644.34 | $1,270.00 | -$374.34 | -22.8% ± 14% | 55 ($117.84) |
| `fade_blend_edge / D-1_evening` | 731 | 494 | 68% | $4,898.21 | $4,940.00 | $41.79 | +0.9% ± 3% | 66 ($430.15) |
| `fade_blend_edge / D0_morning` | 673 | 516 | 77% | $5,238.73 | $5,160.00 | -$78.73 | -1.5% ± 2% | 45 ($350.79) |
| `fade_nws_edge / D-1_evening` | 714 | 464 | 65% | $4,594.48 | $4,640.00 | $45.52 | +1.0% ± 3% | 65 ($413.58) |
| `fade_nws_edge / D0_morning` | 675 | 491 | 73% | $5,053.27 | $4,910.00 | -$143.27 | -2.8% ± 3% | 49 ($362.32) |
| `fav95_nonweather / nonweather` | 354 | 345 | 97% | $3,442.18 | $3,450.00 | $7.82 | +0.2% ± 1% | 39 ($378.20) |
| `gas_longshot_yes / nonweather` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 21 ($22.96) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 23 | 22 | 96% | $204.49 | $220.00 | $15.51 | +7.6% ± 97% | 1 ($9.73) |
| `live_likely_yes / D0_live` | 45 | 18 | 40% | $180.12 | $180.00 | -$0.12 | -0.1% ± 51% | 0 ($0.00) |
| `longshot_no / D-1_evening` | 861 | 835 | 97% | $8,401.33 | $8,350.00 | -$51.33 | -0.6% ± 1% | 108 ($1,055.78) |
| `longshot_no / D0_morning` | 568 | 553 | 97% | $5,535.54 | $5,530.00 | -$5.54 | -0.1% ± 1% | 53 ($517.26) |
| `market_favorite / D-1_evening` | 856 | 478 | 56% | $4,778.66 | $4,780.00 | $1.34 | +0.0% ± 3% | 70 ($398.26) |
| `market_favorite / D0_morning` | 836 | 573 | 69% | $5,924.54 | $5,730.00 | -$194.54 | -3.3% ± 3% | 57 ($397.59) |
| `market_safe_no / D-1_evening` | 791 | 745 | 94% | $7,497.69 | $7,450.00 | -$47.69 | -0.6% ± 1% | 52 ($492.82) |
| `market_safe_no / D0_morning` | 600 | 544 | 91% | $5,681.47 | $5,440.00 | -$241.47 | -4.3% ± 1% | 32 ($301.38) |
| `market_safe_no_97 / D-1_evening` | 942 | 922 | 98% | $9,277.53 | $9,220.00 | -$57.53 | -0.6% ± 0% | 82 ($808.57) |
| `market_safe_no_97 / D0_morning` | 642 | 630 | 98% | $6,324.24 | $6,300.00 | -$24.24 | -0.4% ± 1% | 40 ($394.51) |
| `nws_edge / D-1_evening` | 845 | 267 | 32% | $3,292.50 | $2,670.00 | -$622.50 | -18.9% ± 8% | 70 ($278.00) |
| `nws_edge / D0_morning` | 877 | 189 | 22% | $2,490.00 | $1,890.00 | -$600.00 | -24.1% ± 4% | 60 ($173.66) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | Financials | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $26.89 | $15.70 | -$48.59 | -$44.88 | -$24.98 | $71.01 | $2.90 | -$38.67 | - | $1.43 | - | - | - | - | - | - | - | $31.67 | $34.05 | $3.01 | -$4.63 | -$47.53 | $43.61 | -$7.28 | -$55.81 | -$53.43 | -$19.33 | -$106.57 | -$25.44 | $36.72 | -$7.58 | $24.53 |
| `market_safe_no` | $4.87 | -$84.94 | $6.70 | $10.44 | -$10.35 | $10.06 | $9.97 | -$37.93 | - | $11.77 | - | - | - | - | - | - | - | $1.80 | $17.80 | -$11.02 | $2.39 | -$1.69 | -$25.50 | -$52.29 | -$5.71 | -$18.41 | $11.96 | -$74.72 | -$69.92 | $9.10 | $25.98 | -$19.52 |
| `market_safe_no_97` | $9.27 | -$1.45 | -$8.84 | -$0.55 | -$9.83 | $10.35 | -$8.21 | $2.42 | - | $9.36 | - | - | - | - | - | - | - | -$1.90 | $8.28 | -$40.28 | $8.91 | -$19.47 | -$19.38 | -$39.02 | $7.56 | $9.54 | $10.17 | -$8.93 | -$8.75 | $9.09 | -$2.17 | $2.06 |
| `longshot_no` | $5.15 | -$12.67 | -$5.59 | $16.19 | -$21.76 | $16.96 | $4.70 | $11.41 | - | $4.47 | - | - | - | - | - | - | - | $1.62 | $13.71 | -$38.69 | $5.28 | $4.01 | $5.63 | -$42.97 | $12.18 | $2.59 | $7.62 | -$23.22 | -$25.82 | $4.64 | $3.74 | -$6.05 |
| `nws_edge` | -$73.84 | $22.04 | -$28.47 | -$15.30 | -$35.95 | -$80.75 | -$35.42 | -$54.19 | - | -$34.18 | - | - | - | - | - | - | - | -$104.61 | -$101.75 | $9.17 | -$51.68 | -$29.64 | -$90.44 | -$55.79 | -$5.33 | -$29.63 | -$85.32 | -$3.69 | -$87.93 | -$120.12 | -$6.54 | -$123.14 |
| `blend_edge` | -$50.24 | -$64.16 | -$36.27 | -$5.83 | -$11.67 | -$41.16 | -$100.93 | -$25.21 | - | -$56.94 | - | - | - | - | - | - | - | -$102.48 | -$102.39 | -$23.50 | -$53.68 | $15.45 | -$102.31 | -$60.91 | -$22.08 | $7.31 | -$37.94 | $10.80 | -$107.21 | -$94.36 | -$17.13 | -$109.36 |
| `blend_obs_edge` | -$53.54 | -$63.61 | -$35.95 | -$7.42 | -$3.76 | -$41.11 | -$103.74 | -$27.85 | - | -$54.10 | - | - | - | - | - | - | - | -$101.53 | -$104.50 | -$23.10 | -$44.01 | $17.11 | -$93.17 | -$61.68 | -$25.58 | $1.38 | -$33.85 | $20.98 | -$109.26 | -$99.15 | -$16.80 | -$100.60 |
| `blend_safe_no` | $1.03 | -$17.23 | $1.39 | - | -$7.95 | $0.73 | -$5.23 | -$4.39 | - | -$16.05 | - | - | - | - | - | - | - | - | $0.74 | -$6.27 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.83 | -$12.98 | $1.39 | $0.27 | $0.27 |
| `blend_maker` | -$27.23 | -$48.35 | $16.66 | $35.06 | -$29.63 | -$5.19 | -$42.23 | -$18.07 | - | $5.42 | - | - | - | - | - | - | - | -$16.59 | -$30.90 | -$37.63 | -$44.35 | $17.88 | -$60.91 | -$49.88 | -$26.69 | $8.18 | -$5.46 | -$7.41 | $20.29 | -$49.51 | $2.74 | -$8.08 |
| `calib_edge` | -$45.32 | -$32.20 | -$28.81 | $10.60 | -$1.44 | -$43.14 | -$76.92 | -$21.78 | - | -$16.96 | - | - | - | - | - | - | - | -$58.18 | -$92.59 | -$32.08 | -$44.85 | $6.34 | -$66.99 | -$51.58 | -$34.62 | $48.34 | -$28.59 | $32.06 | -$89.98 | -$74.93 | $7.06 | -$77.17 |
| `fade_nws_edge` | $9.55 | -$60.93 | -$12.12 | -$32.60 | -$14.58 | $28.17 | -$10.76 | -$3.82 | - | -$3.95 | - | - | - | - | - | - | - | $27.28 | $66.14 | -$51.25 | $10.37 | -$46.30 | $44.06 | $0.37 | -$52.96 | -$27.19 | $11.13 | -$52.81 | $19.39 | $70.67 | -$51.45 | $35.84 |
| `fade_blend_edge` | -$4.20 | $19.67 | -$8.59 | -$46.77 | -$29.07 | -$4.66 | $37.40 | -$26.86 | - | $8.30 | - | - | - | - | - | - | - | $31.07 | $64.16 | -$19.62 | $18.28 | -$71.41 | $57.42 | $15.38 | -$31.98 | -$60.13 | -$27.74 | -$48.85 | $40.92 | $49.21 | -$35.54 | $36.67 |
| `live_dead_no` | $0.65 | - | - | - | - | - | $0.37 | - | - | $1.69 | - | - | - | - | - | - | - | - | - | -$7.27 | - | $0.74 | $13.11 | $0.73 | $1.41 | - | $2.79 | - | - | - | $0.55 | $0.74 |
| `live_likely_yes` | $1.12 | -$12.56 | - | - | $0.82 | - | $0.07 | $2.84 | - | $1.00 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | $3.31 | $1.49 | $0.92 | $1.31 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `fav95_nonweather` | - | - | - | - | - | - | - | - | $7.82 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `gas_longshot_yes` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1819 | $11,226.50 | $272.55 | $718.80 (1717 bets) | 63% | 62% | - | 8.8% |
| `market_safe_no` | 1475 | $13,910.00 | $63.36 | $441.25 (1392 bets) | 95% | 93% | - | 3.6% |
| `market_safe_no_97` | 1706 | $16,776.50 | $28.35 | $267.70 | 99% | 98% | - | 1.8% |
| `longshot_no` | 1590 | $15,473.50 | $36.41 | $240.75 | 98% | 97% | - | 1.8% |
| `nws_edge` | 1852 | $6,000.50 | $233.66 | $452.40 (1743 bets) | 34% | 26% | 70% | 11.4% |
| `blend_edge` | 1795 | $5,532.60 | $220.92 | $416.65 (1686 bets) | 32% | 25% | 60% | 11.5% |
| `blend_obs_edge` | 1762 | $5,509.30 | $220.18 | $416.80 (1653 bets) | 33% | 25% | 58% | 11.6% |
| `blend_safe_no` | 70 | $612.10 | $4.67 | $23.85 (57 bets) | 88% | 79% | 98% | 4.7% |
| `blend_maker` | 849 | $2,691.70 | $31.70 | -$289.05 | 32% | 27% | 65% | -9.6% |
| `calib_edge` | 1513 | $4,036.90 | $171.90 | $285.45 | 28% | 22% | 40% | 11.3% |
| `fade_nws_edge` | 1503 | $10,225.50 | $198.15 | $428.65 | 69% | 69% | 27% | 6.1% |
| `fade_blend_edge` | 1515 | $10,731.90 | $185.98 | $396.05 | 72% | 72% | 38% | 5.4% |
| `live_dead_no` | 24 | $213.00 | $1.22 | $20.75 | 89% | 96% | 100% | 10.3% |
| `live_likely_yes` | 45 | $177.40 | $2.72 | $10.20 (42 bets) | 40% | 40% | - | 7.3% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |
| `fav95_nonweather` | 393 | $3,810.00 | $10.38 | $140.80 | 97% | 97% | - | 4.0% |
| `gas_longshot_yes` | 21 | $21.50 | $1.46 | $10.10 | 11% | - | - | 53.8% |

Maker orders: 1767 placed, 849 filled, 910 expired unfilled, 8 still resting (fill rate 48% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.1 | +1.4 | +1.9 | +1.3 |
| CHI | +1.1 | +0.8 | +0.0 | -0.5 |
| MIA | +1.3 | +0.6 | +0.9 | +0.5 |
| AUS | +1.6 | +1.5 | -3.4 | -4.3 |
| DEN | +1.3 | +1.8 | -1.9 | -3.1 |
| LAX | +0.7 | +0.8 | +2.7 | +2.8 |
| PHL | +1.8 | +1.1 | +1.0 | +0.1 |
| HOU | +1.3 | +0.9 | +0.1 | +0.6 |
| DAL | +2.4 | +2.0 | +0.0 | -0.4 |
| PHX | +1.3 | +1.0 | +4.0 | +3.7 |
| SAN | +0.3 | +0.0 | -0.1 | -0.8 |
| SEA | +1.7 | +1.7 | +0.2 | +0.4 |
| SFO | +0.8 | +0.3 | +0.5 | +0.2 |
| ATL | +1.7 | +1.7 | +0.3 | +0.0 |
| BOS | +1.5 | +1.2 | +1.0 | +0.8 |
| DCA | +1.5 | +1.2 | +1.0 | +0.3 |
| LAS | +0.5 | +0.3 | +2.0 | +1.3 |
| MSP | +1.9 | +1.4 | +0.6 | +0.4 |
| MSY | +1.4 | +1.6 | -0.8 | -1.0 |
| OKC | +1.0 | +0.9 | -2.1 | -2.6 |
| SAT | +1.5 | +1.5 | -0.9 | -1.7 |
| EWR | +1.7 | +1.3 | +0.5 | +0.3 |
| SDF | +1.6 | +1.3 | +0.0 | -0.8 |
| TTN | +1.6 | +1.0 | -0.6 | -0.4 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 874 | 1.17 | -0.08 | 54% |
| blend_edge (bias-corrected) | D-1_evening | 874 | 1.74 | -0.13 | 38% |
| nws_hourly | D-1_evening | 874 | 1.97 | -0.07 | 16% |
| om_nbm | D-1_evening | 874 | 2.12 | -0.07 | 28% |
| nws_grid | D-1_evening | 874 | 2.38 | -0.15 | 16% |
| nws_text | D-1_evening | 874 | 2.38 | -0.15 | 16% |
| om_icon | D-1_evening | 874 | 2.40 | +0.32 | 26% |
| nws_edge (bias-corrected) | D-1_evening | 874 | 2.45 | +0.16 | 30% |
| om_hrrr | D-1_evening | 874 | 2.75 | +0.91 | 23% |
| om_best | D-1_evening | 874 | 2.75 | +0.91 | 23% |
| om_gfs | D-1_evening | 874 | 2.75 | +0.91 | 23% |
| om_ecmwf | D-1_evening | 874 | 3.01 | +0.61 | 20% |
| om_gem | D-1_evening | 874 | 3.67 | +2.50 | 20% |
| market (price-implied) | D0_morning | 908 | 0.91 | +0.05 | 69% |
| blend_edge (bias-corrected) | D0_morning | 908 | 1.54 | +0.05 | 45% |
| om_nbm | D0_morning | 908 | 1.98 | -0.49 | 35% |
| om_icon | D0_morning | 908 | 2.14 | +0.24 | 28% |
| om_best | D0_morning | 908 | 2.18 | +0.67 | 29% |
| om_gfs | D0_morning | 908 | 2.18 | +0.67 | 29% |
| om_hrrr | D0_morning | 908 | 2.18 | +0.67 | 29% |
| nws_text | D0_morning | 908 | 2.40 | -0.07 | 19% |
| nws_grid | D0_morning | 908 | 2.41 | -0.08 | 19% |
| nws_edge (bias-corrected) | D0_morning | 908 | 2.42 | +0.19 | 31% |
| om_ecmwf | D0_morning | 908 | 2.87 | +0.30 | 21% |
| om_gem | D0_morning | 908 | 3.34 | +2.31 | 22% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 5136 | 0.1230 | 0.0937 | market |
| `blend_edge` | D0_morning | 5340 | 0.1156 | 0.0663 | market |
| `blend_maker` | D-1_evening | 5052 | 0.1215 | 0.0939 | market |
| `blend_maker` | D0_morning | 5052 | 0.1071 | 0.0668 | market |
| `blend_obs_edge` | D-1_evening | 5136 | 0.1230 | 0.0937 | market |
| `blend_obs_edge` | D0_morning | 5340 | 0.1077 | 0.0663 | market |
| `blend_safe_no` | D-1_evening | 5136 | 0.1230 | 0.0937 | market |
| `blend_safe_no` | D0_morning | 5340 | 0.1077 | 0.0663 | market |
| `calib_edge` | D-1_evening | 4770 | 0.1028 | 0.0941 | market |
| `calib_edge` | D0_morning | 5052 | 0.0784 | 0.0667 | market |
| `fade_blend_edge` | D-1_evening | 4770 | 0.1214 | 0.0941 | market |
| `fade_blend_edge` | D0_morning | 5052 | 0.1150 | 0.0667 | market |
| `fade_nws_edge` | D-1_evening | 4770 | 0.1388 | 0.0941 | market |
| `fade_nws_edge` | D0_morning | 5052 | 0.1356 | 0.0667 | market |
| `nws_edge` | D-1_evening | 5136 | 0.1391 | 0.0937 | market |
| `nws_edge` | D0_morning | 5340 | 0.1348 | 0.0663 | market |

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
| kalshi | 20 | 2026-12-30 | 38227 |
| forecasts | 20 | 2026-12-30 | 4676 |
| obs | 20 | 2026-12-30 | 437 |

Kalshi temperature series seen: 134. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTTPA, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWPB, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTTPA, KXLOWTVABB, KXLOWTVHHH, KXLOWTWPB, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8707. Settled Kalshi markets stored: 8856.
