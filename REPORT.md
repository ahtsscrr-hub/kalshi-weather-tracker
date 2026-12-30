# Kalshi weather paper-trading report
_Updated 2026-12-30 15:14 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `fav95_nonweather`**, $12.93 on $3,627.07 put in across 373 settled bets (+0.4% ± 1%), not yet distinguishable from breaking even. Outside weather: in Companies, Elections and Financials markets scheduled to close within 24 hours, buy whichever side is offered at 95-99c (backtest idea). By-category results are in the "Net by city" table.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1700 | 1056 | 62% | $10,757.63 | $10,560.00 | -$197.63 | -1.8% ± 2% | 128 ($804.52) |
| `market_safe_no` | 1397 | 1295 | 93% | $13,235.73 | $12,950.00 | -$285.73 | -2.2% ± 1% | 83 ($785.23) |
| `market_safe_no_97` | 1591 | 1559 | 98% | $15,670.60 | $15,590.00 | -$80.60 | -0.5% ± 0% | 117 ($1,153.89) |
| `longshot_no` | 1439 | 1398 | 97% | $14,034.21 | $13,980.00 | -$54.21 | -0.4% ± 0% | 155 ($1,514.32) |
| `nws_edge` | 1730 | 459 | 27% | $5,800.75 | $4,590.00 | -$1,210.75 | -20.9% ± 4% | 132 ($460.33) |
| `blend_edge` | 1678 | 418 | 25% | $5,360.89 | $4,180.00 | -$1,180.89 | -22.0% ± 7% | 127 ($407.13) |
| `blend_obs_edge` | 1646 | 418 | 25% | $5,333.53 | $4,180.00 | -$1,153.53 | -21.6% ± 7% | 126 ($412.35) |
| `blend_safe_no` | 61 | 48 | 79% | $539.65 | $480.00 | -$59.65 | -11.1% ± 8% | 9 ($77.12) |
| `blend_maker` | 801 | 215 | 27% | $2,558.26 | $2,150.00 | -$408.26 | -16.0% ± 5% | 64 ($220.26) |
| `calib_edge` | 1406 | 309 | 22% | $3,892.42 | $3,090.00 | -$802.42 | -20.6% ± 8% | 117 ($332.78) |
| `fade_nws_edge` | 1395 | 958 | 69% | $9,692.82 | $9,580.00 | -$112.82 | -1.2% ± 2% | 115 ($781.50) |
| `fade_blend_edge` | 1412 | 1015 | 72% | $10,201.65 | $10,150.00 | -$51.65 | -0.5% ± 2% | 108 ($756.92) |
| `live_dead_no` | 23 | 22 | 96% | $204.49 | $220.00 | $15.51 | +7.6% ± 97% | 1 ($9.73) |
| `live_likely_yes` | 45 | 18 | 40% | $180.12 | $180.00 | -$0.12 | -0.1% ± 51% | 0 ($0.00) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `fav95_nonweather` | 373 | 364 | 98% | $3,627.07 | $3,640.00 | $12.93 | +0.4% ± 1% | 51 ($494.35) |
| `gas_longshot_yes` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 21 ($22.96) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 815 | 253 | 31% | $3,142.28 | $2,530.00 | -$612.28 | -19.5% ± 7% | 64 ($262.41) |
| `blend_edge / D0_morning` | 863 | 165 | 19% | $2,218.61 | $1,650.00 | -$568.61 | -25.6% ± 12% | 63 ($144.72) |
| `blend_maker / D-1_evening` | 285 | 106 | 37% | $1,200.43 | $1,060.00 | -$140.43 | -11.7% ± 7% | 21 ($95.11) |
| `blend_maker / D0_morning` | 516 | 109 | 21% | $1,357.83 | $1,090.00 | -$267.83 | -19.7% ± 7% | 43 ($125.15) |
| `blend_obs_edge / D-1_evening` | 815 | 253 | 31% | $3,142.28 | $2,530.00 | -$612.28 | -19.5% ± 7% | 64 ($262.41) |
| `blend_obs_edge / D0_morning` | 831 | 165 | 20% | $2,191.25 | $1,650.00 | -$541.25 | -24.7% ± 12% | 62 ($149.94) |
| `blend_safe_no / D-1_evening` | 35 | 28 | 80% | $321.49 | $280.00 | -$41.49 | -12.9% ± 7% | 4 ($33.12) |
| `blend_safe_no / D0_morning` | 26 | 20 | 77% | $218.16 | $200.00 | -$18.16 | -8.3% ± 17% | 5 ($44.00) |
| `calib_edge / D-1_evening` | 667 | 181 | 27% | $2,241.02 | $1,810.00 | -$431.02 | -19.2% ± 9% | 56 ($205.60) |
| `calib_edge / D0_morning` | 739 | 128 | 17% | $1,651.40 | $1,280.00 | -$371.40 | -22.5% ± 14% | 61 ($127.18) |
| `fade_blend_edge / D-1_evening` | 735 | 496 | 67% | $4,928.02 | $4,960.00 | $31.98 | +0.6% ± 3% | 62 ($400.34) |
| `fade_blend_edge / D0_morning` | 677 | 519 | 77% | $5,273.63 | $5,190.00 | -$83.63 | -1.6% ± 2% | 46 ($356.58) |
| `fade_nws_edge / D-1_evening` | 717 | 465 | 65% | $4,614.47 | $4,650.00 | $35.53 | +0.8% ± 3% | 62 ($393.59) |
| `fade_nws_edge / D0_morning` | 678 | 493 | 73% | $5,078.35 | $4,930.00 | -$148.35 | -2.9% ± 3% | 53 ($387.91) |
| `fav95_nonweather / nonweather` | 373 | 364 | 98% | $3,627.07 | $3,640.00 | $12.93 | +0.4% ± 1% | 51 ($494.35) |
| `gas_longshot_yes / nonweather` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 21 ($22.96) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 23 | 22 | 96% | $204.49 | $220.00 | $15.51 | +7.6% ± 97% | 1 ($9.73) |
| `live_likely_yes / D0_live` | 45 | 18 | 40% | $180.12 | $180.00 | -$0.12 | -0.1% ± 51% | 0 ($0.00) |
| `longshot_no / D-1_evening` | 867 | 841 | 97% | $8,459.67 | $8,410.00 | -$49.67 | -0.6% ± 1% | 102 ($997.44) |
| `longshot_no / D0_morning` | 572 | 557 | 97% | $5,574.54 | $5,570.00 | -$4.54 | -0.1% ± 1% | 53 ($516.88) |
| `market_favorite / D-1_evening` | 860 | 480 | 56% | $4,803.23 | $4,800.00 | -$3.23 | -0.1% ± 3% | 66 ($373.69) |
| `market_favorite / D0_morning` | 840 | 576 | 69% | $5,954.40 | $5,760.00 | -$194.40 | -3.3% ± 3% | 62 ($430.83) |
| `market_safe_no / D-1_evening` | 795 | 749 | 94% | $7,534.90 | $7,490.00 | -$44.90 | -0.6% ± 1% | 48 ($455.61) |
| `market_safe_no / D0_morning` | 602 | 546 | 91% | $5,700.83 | $5,460.00 | -$240.83 | -4.2% ± 1% | 35 ($329.62) |
| `market_safe_no_97 / D-1_evening` | 946 | 926 | 98% | $9,316.99 | $9,260.00 | -$56.99 | -0.6% ± 0% | 78 ($769.11) |
| `market_safe_no_97 / D0_morning` | 645 | 633 | 98% | $6,353.61 | $6,330.00 | -$23.61 | -0.4% ± 1% | 39 ($384.78) |
| `nws_edge / D-1_evening` | 849 | 269 | 32% | $3,303.91 | $2,690.00 | -$613.91 | -18.6% ± 7% | 66 ($266.59) |
| `nws_edge / D0_morning` | 881 | 190 | 22% | $2,496.84 | $1,900.00 | -$596.84 | -23.9% ± 4% | 66 ($193.74) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | Financials | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $26.89 | $15.70 | -$48.59 | -$44.88 | -$24.98 | $71.01 | $11.18 | -$38.67 | - | $1.43 | - | - | - | - | - | - | - | $31.67 | $34.05 | $3.01 | -$4.63 | -$47.53 | $43.61 | -$7.28 | -$55.81 | -$66.14 | -$19.33 | -$106.57 | -$25.44 | $36.72 | -$7.58 | $24.53 |
| `market_safe_no` | $4.87 | -$84.94 | $6.70 | $10.44 | -$10.35 | $10.06 | $11.54 | -$37.93 | - | $11.77 | - | - | - | - | - | - | - | $1.80 | $17.80 | -$11.02 | $2.39 | -$1.69 | -$25.50 | -$52.29 | -$5.71 | -$16.55 | $11.96 | -$74.72 | -$69.92 | $9.10 | $25.98 | -$19.52 |
| `market_safe_no_97` | $9.27 | -$1.45 | -$8.84 | -$0.55 | -$9.83 | $10.35 | -$7.40 | $2.42 | - | $9.36 | - | - | - | - | - | - | - | -$1.90 | $8.28 | -$40.28 | $8.91 | -$19.47 | -$19.38 | -$39.02 | $7.56 | $9.90 | $10.17 | -$8.93 | -$8.75 | $9.09 | -$2.17 | $2.06 |
| `longshot_no` | $5.15 | -$12.67 | -$5.59 | $16.19 | -$21.76 | $16.96 | $6.07 | $11.41 | - | $4.47 | - | - | - | - | - | - | - | $1.62 | $13.71 | -$38.69 | $5.28 | $4.01 | $5.63 | -$42.97 | $12.18 | $3.88 | $7.62 | -$23.22 | -$25.82 | $4.64 | $3.74 | -$6.05 |
| `nws_edge` | -$73.84 | $22.04 | -$28.47 | -$15.30 | -$35.95 | -$80.75 | -$34.73 | -$54.19 | - | -$34.18 | - | - | - | - | - | - | - | -$104.61 | -$101.75 | $9.17 | -$51.68 | -$29.64 | -$90.44 | -$55.79 | -$5.33 | -$18.57 | -$85.32 | -$3.69 | -$87.93 | -$120.12 | -$6.54 | -$123.14 |
| `blend_edge` | -$50.24 | -$64.16 | -$36.27 | -$5.83 | -$11.67 | -$41.16 | -$100.68 | -$25.21 | - | -$56.94 | - | - | - | - | - | - | - | -$102.48 | -$102.39 | -$23.50 | -$53.68 | $15.45 | -$102.31 | -$60.91 | -$22.08 | $18.37 | -$37.94 | $10.80 | -$107.21 | -$94.36 | -$17.13 | -$109.36 |
| `blend_obs_edge` | -$53.54 | -$63.61 | -$35.95 | -$7.42 | -$3.76 | -$41.11 | -$103.49 | -$27.85 | - | -$54.10 | - | - | - | - | - | - | - | -$101.53 | -$104.50 | -$23.10 | -$44.01 | $17.11 | -$93.17 | -$61.68 | -$25.58 | $12.44 | -$33.85 | $20.98 | -$109.26 | -$99.15 | -$16.80 | -$100.60 |
| `blend_safe_no` | $1.03 | -$17.23 | $1.39 | - | -$7.95 | $0.73 | -$5.23 | -$4.39 | - | -$16.05 | - | - | - | - | - | - | - | - | $0.74 | -$6.27 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.83 | -$12.98 | $1.39 | $0.27 | $0.27 |
| `blend_maker` | -$27.23 | -$48.35 | $16.66 | $35.06 | -$29.63 | -$5.19 | -$54.86 | -$18.07 | - | $5.42 | - | - | - | - | - | - | - | -$16.59 | -$30.90 | -$37.63 | -$44.35 | $17.88 | -$60.91 | -$49.88 | -$26.69 | $14.43 | -$5.46 | -$7.41 | $20.29 | -$49.51 | $2.74 | -$8.08 |
| `calib_edge` | -$45.32 | -$32.20 | -$28.81 | $10.60 | -$1.44 | -$43.14 | -$76.67 | -$21.78 | - | -$16.96 | - | - | - | - | - | - | - | -$58.18 | -$92.59 | -$32.08 | -$44.85 | $6.34 | -$66.99 | -$51.58 | -$34.62 | $59.40 | -$28.59 | $32.06 | -$89.98 | -$74.93 | $7.06 | -$77.17 |
| `fade_nws_edge` | $9.55 | -$60.93 | -$12.12 | -$32.60 | -$14.58 | $28.17 | -$13.12 | -$3.82 | - | -$3.95 | - | - | - | - | - | - | - | $27.28 | $66.14 | -$51.25 | $10.37 | -$46.30 | $44.06 | $0.37 | -$52.96 | -$39.90 | $11.13 | -$52.81 | $19.39 | $70.67 | -$51.45 | $35.84 |
| `fade_blend_edge` | -$4.20 | $19.67 | -$8.59 | -$46.77 | -$29.07 | -$4.66 | $35.40 | -$26.86 | - | $8.30 | - | - | - | - | - | - | - | $31.07 | $64.16 | -$19.62 | $18.28 | -$71.41 | $57.42 | $15.38 | -$31.98 | -$72.84 | -$27.74 | -$48.85 | $40.92 | $49.21 | -$35.54 | $36.67 |
| `live_dead_no` | $0.65 | - | - | - | - | - | $0.37 | - | - | $1.69 | - | - | - | - | - | - | - | - | - | -$7.27 | - | $0.74 | $13.11 | $0.73 | $1.41 | - | $2.79 | - | - | - | $0.55 | $0.74 |
| `live_likely_yes` | $1.12 | -$12.56 | - | - | $0.82 | - | $0.07 | $2.84 | - | $1.00 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | $3.31 | $1.49 | $0.92 | $1.31 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `fav95_nonweather` | - | - | - | - | - | - | - | - | $12.93 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `gas_longshot_yes` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1828 | $11,288.40 | $273.75 | $723.30 (1726 bets) | 63% | 62% | - | 8.8% |
| `market_safe_no` | 1480 | $13,957.40 | $63.56 | $442.65 (1397 bets) | 95% | 93% | - | 3.6% |
| `market_safe_no_97` | 1708 | $16,796.10 | $28.39 | $267.90 | 99% | 98% | - | 1.8% |
| `longshot_no` | 1594 | $15,512.00 | $36.53 | $241.15 | 98% | 97% | - | 1.8% |
| `nws_edge` | 1862 | $6,026.30 | $234.78 | $455.20 (1753 bets) | 34% | 27% | 70% | 11.4% |
| `blend_edge` | 1805 | $5,546.40 | $221.62 | $418.65 (1696 bets) | 32% | 25% | 60% | 11.5% |
| `blend_obs_edge` | 1772 | $5,524.90 | $220.98 | $419.00 (1663 bets) | 32% | 25% | 58% | 11.6% |
| `blend_safe_no` | 70 | $612.10 | $4.67 | $23.85 (57 bets) | 88% | 79% | 98% | 4.7% |
| `blend_maker` | 853 | $2,705.60 | $31.86 | -$289.55 | 32% | 27% | 65% | -9.5% |
| `calib_edge` | 1523 | $4,052.50 | $172.70 | $287.65 | 28% | 22% | 40% | 11.4% |
| `fade_nws_edge` | 1510 | $10,275.30 | $199.02 | $431.05 | 69% | 69% | 27% | 6.1% |
| `fade_blend_edge` | 1520 | $10,772.10 | $186.47 | $397.50 | 72% | 72% | 38% | 5.4% |
| `live_dead_no` | 24 | $213.00 | $1.22 | $20.75 | 89% | 96% | 100% | 10.3% |
| `live_likely_yes` | 45 | $177.40 | $2.72 | $10.20 (42 bets) | 40% | 40% | - | 7.3% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |
| `fav95_nonweather` | 424 | $4,110.20 | $11.22 | $151.50 | 97% | 98% | - | 4.0% |
| `gas_longshot_yes` | 21 | $21.50 | $1.46 | $10.10 | 11% | - | - | 53.8% |

Maker orders: 1776 placed, 853 filled, 911 expired unfilled, 12 still resting (fill rate 48% of decided orders).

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
| `blend_edge` | D-1_evening | 5160 | 0.1228 | 0.0937 | market |
| `blend_edge` | D0_morning | 5364 | 0.1155 | 0.0663 | market |
| `blend_maker` | D-1_evening | 5076 | 0.1214 | 0.0939 | market |
| `blend_maker` | D0_morning | 5076 | 0.1070 | 0.0668 | market |
| `blend_obs_edge` | D-1_evening | 5160 | 0.1228 | 0.0937 | market |
| `blend_obs_edge` | D0_morning | 5364 | 0.1076 | 0.0663 | market |
| `blend_safe_no` | D-1_evening | 5160 | 0.1228 | 0.0937 | market |
| `blend_safe_no` | D0_morning | 5364 | 0.1076 | 0.0663 | market |
| `calib_edge` | D-1_evening | 4794 | 0.1027 | 0.0941 | market |
| `calib_edge` | D0_morning | 5076 | 0.0784 | 0.0666 | market |
| `fade_blend_edge` | D-1_evening | 4794 | 0.1212 | 0.0941 | market |
| `fade_blend_edge` | D0_morning | 5076 | 0.1149 | 0.0666 | market |
| `fade_nws_edge` | D-1_evening | 4794 | 0.1387 | 0.0941 | market |
| `fade_nws_edge` | D0_morning | 5076 | 0.1356 | 0.0666 | market |
| `nws_edge` | D-1_evening | 5160 | 0.1390 | 0.0937 | market |
| `nws_edge` | D0_morning | 5364 | 0.1348 | 0.0663 | market |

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
| kalshi | 20 | 2026-12-30 | 42302 |
| forecasts | 20 | 2026-12-30 | 4933 |
| obs | 20 | 2026-12-30 | 472 |

Kalshi temperature series seen: 134. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTTPA, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWPB, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTTPA, KXLOWTVABB, KXLOWTVHHH, KXLOWTWPB, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8707. Settled Kalshi markets stored: 8899.
