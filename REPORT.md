# Kalshi weather paper-trading report
_Updated 2026-12-28 15:24 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `fav95_nonweather`**, $13.95 on $546.05 put in across 56 settled bets (+2.6% ± 0%), clearly ahead of breaking even. Outside weather: in Companies, Elections and Financials markets scheduled to close within 24 hours, buy whichever side is offered at 95-99c (backtest idea). By-category results are in the "Net by city" table.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1536 | 955 | 62% | $9,763.27 | $9,550.00 | -$213.27 | -2.2% ± 2% | 104 ($609.55) |
| `market_safe_no` | 1244 | 1154 | 93% | $11,788.07 | $11,540.00 | -$248.07 | -2.1% ± 1% | 99 ($937.56) |
| `market_safe_no_97` | 1456 | 1426 | 98% | $14,340.04 | $14,260.00 | -$80.04 | -0.6% ± 0% | 96 ($945.87) |
| `longshot_no` | 1220 | 1186 | 97% | $11,905.62 | $11,860.00 | -$45.62 | -0.4% ± 0% | 149 ($1,449.75) |
| `nws_edge` | 1560 | 409 | 26% | $5,181.27 | $4,090.00 | -$1,091.27 | -21.1% ± 5% | 110 ($371.42) |
| `blend_edge` | 1514 | 376 | 25% | $4,823.26 | $3,760.00 | -$1,063.26 | -22.0% ± 8% | 107 ($341.15) |
| `blend_obs_edge` | 1488 | 375 | 25% | $4,786.81 | $3,750.00 | -$1,036.81 | -21.7% ± 8% | 103 ($344.71) |
| `blend_safe_no` | 55 | 43 | 78% | $490.06 | $430.00 | -$60.06 | -12.3% ± 9% | 15 ($126.71) |
| `blend_maker` | 727 | 193 | 27% | $2,292.61 | $1,930.00 | -$362.61 | -15.8% ± 6% | 52 ($188.18) |
| `calib_edge` | 1261 | 273 | 22% | $3,458.95 | $2,730.00 | -$728.95 | -21.1% ± 9% | 95 ($260.04) |
| `fade_nws_edge` | 1249 | 862 | 69% | $8,739.13 | $8,620.00 | -$119.13 | -1.4% ± 2% | 91 ($611.57) |
| `fade_blend_edge` | 1265 | 910 | 72% | $9,167.68 | $9,100.00 | -$67.68 | -0.7% ± 2% | 91 ($635.64) |
| `live_dead_no` | 20 | 19 | 95% | $177.29 | $190.00 | $12.71 | +7.2% ± 111% | 1 ($9.73) |
| `live_likely_yes` | 42 | 18 | 43% | $179.79 | $180.00 | $0.21 | +0.1% ± 55% | 0 ($0.00) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `fav95_nonweather` | 56 | 56 | 100% | $546.05 | $560.00 | $13.95 | +2.6% ± 0% | 27 ($262.03) |
| `gas_longshot_yes` | 0 | - | - | $0.00 | $0.00 | $0.00 | - | 0 |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 732 | 225 | 31% | $2,815.66 | $2,250.00 | -$565.66 | -20.1% ± 8% | 55 ($218.73) |
| `blend_edge / D0_morning` | 782 | 151 | 19% | $2,007.60 | $1,510.00 | -$497.60 | -24.8% ± 13% | 52 ($122.42) |
| `blend_maker / D-1_evening` | 254 | 95 | 37% | $1,061.08 | $950.00 | -$111.08 | -10.5% ± 8% | 19 ($89.40) |
| `blend_maker / D0_morning` | 473 | 98 | 21% | $1,231.53 | $980.00 | -$251.53 | -20.4% ± 7% | 33 ($98.78) |
| `blend_obs_edge / D-1_evening` | 732 | 225 | 31% | $2,815.66 | $2,250.00 | -$565.66 | -20.1% ± 8% | 55 ($218.73) |
| `blend_obs_edge / D0_morning` | 756 | 150 | 20% | $1,971.15 | $1,500.00 | -$471.15 | -23.9% ± 13% | 48 ($125.98) |
| `blend_safe_no / D-1_evening` | 33 | 26 | 79% | $302.51 | $260.00 | -$42.51 | -14.1% ± 8% | 6 ($52.10) |
| `blend_safe_no / D0_morning` | 22 | 17 | 77% | $187.55 | $170.00 | -$17.55 | -9.4% ± 20% | 9 ($74.61) |
| `calib_edge / D-1_evening` | 590 | 154 | 26% | $1,941.53 | $1,540.00 | -$401.53 | -20.7% ± 10% | 51 ($183.75) |
| `calib_edge / D0_morning` | 671 | 119 | 18% | $1,517.42 | $1,190.00 | -$327.42 | -21.6% ± 15% | 44 ($76.29) |
| `fade_blend_edge / D-1_evening` | 653 | 442 | 68% | $4,386.66 | $4,420.00 | $33.34 | +0.8% ± 3% | 52 ($336.68) |
| `fade_blend_edge / D0_morning` | 612 | 468 | 76% | $4,781.02 | $4,680.00 | -$101.02 | -2.1% ± 2% | 39 ($298.96) |
| `fade_nws_edge / D-1_evening` | 639 | 417 | 65% | $4,145.25 | $4,170.00 | $24.75 | +0.6% ± 3% | 49 ($313.26) |
| `fade_nws_edge / D0_morning` | 610 | 445 | 73% | $4,593.88 | $4,450.00 | -$143.88 | -3.1% ± 3% | 42 ($298.31) |
| `fav95_nonweather / nonweather` | 56 | 56 | 100% | $546.05 | $560.00 | $13.95 | +2.6% ± 0% | 27 ($262.03) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 20 | 19 | 95% | $177.29 | $190.00 | $12.71 | +7.2% ± 111% | 1 ($9.73) |
| `live_likely_yes / D0_live` | 42 | 18 | 43% | $179.79 | $180.00 | $0.21 | +0.1% ± 55% | 0 ($0.00) |
| `longshot_no / D-1_evening` | 720 | 698 | 97% | $7,029.67 | $6,980.00 | -$49.67 | -0.7% ± 1% | 104 ($1,011.21) |
| `longshot_no / D0_morning` | 500 | 488 | 98% | $4,875.95 | $4,880.00 | $4.05 | +0.1% ± 1% | 45 ($438.54) |
| `market_favorite / D-1_evening` | 775 | 431 | 56% | $4,335.72 | $4,310.00 | -$25.72 | -0.6% ± 3% | 55 ($297.20) |
| `market_favorite / D0_morning` | 761 | 524 | 69% | $5,427.55 | $5,240.00 | -$187.55 | -3.5% ± 3% | 49 ($312.35) |
| `market_safe_no / D-1_evening` | 696 | 657 | 94% | $6,598.09 | $6,570.00 | -$28.09 | -0.4% ± 1% | 67 ($635.33) |
| `market_safe_no / D0_morning` | 548 | 497 | 91% | $5,189.98 | $4,970.00 | -$219.98 | -4.2% ± 1% | 32 ($302.23) |
| `market_safe_no_97 / D-1_evening` | 853 | 834 | 98% | $8,400.22 | $8,340.00 | -$60.22 | -0.7% ± 1% | 66 ($650.01) |
| `market_safe_no_97 / D0_morning` | 603 | 592 | 98% | $5,939.82 | $5,920.00 | -$19.82 | -0.3% ± 1% | 30 ($295.86) |
| `nws_edge / D-1_evening` | 764 | 239 | 31% | $2,944.36 | $2,390.00 | -$554.36 | -18.8% ± 8% | 55 ($209.49) |
| `nws_edge / D0_morning` | 796 | 170 | 21% | $2,236.91 | $1,700.00 | -$536.91 | -24.0% ± 4% | 55 ($161.93) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | Financials | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $44.20 | $26.55 | -$26.14 | -$56.13 | -$35.26 | $79.70 | -$0.48 | -$45.85 | - | -$13.35 | - | - | - | - | - | - | - | $18.83 | $29.22 | $13.32 | -$9.65 | -$60.79 | $69.31 | -$14.80 | -$70.68 | -$57.80 | -$19.33 | -$100.81 | -$15.77 | $10.25 | -$6.95 | $29.14 |
| `market_safe_no` | $8.39 | -$87.44 | $5.59 | $7.95 | -$12.83 | $7.19 | $7.84 | -$42.08 | - | $7.70 | - | - | - | - | - | - | - | -$0.71 | $15.96 | -$7.50 | -$0.64 | -$4.00 | $8.68 | -$55.35 | -$9.40 | -$18.97 | $11.96 | -$59.45 | -$44.93 | $5.85 | $23.94 | -$15.82 |
| `market_safe_no_97` | $8.64 | -$2.35 | -$9.29 | -$1.27 | -$11.36 | $9.63 | -$8.66 | $0.98 | - | $8.01 | - | - | - | - | - | - | - | -$1.99 | $7.74 | -$41.27 | $7.47 | -$20.10 | -$9.92 | -$39.29 | $6.75 | $9.00 | $10.17 | -$9.92 | $0.71 | $8.19 | -$2.44 | $0.53 |
| `longshot_no` | $12.21 | -$16.07 | -$6.50 | $14.18 | -$24.96 | $14.94 | $2.12 | $7.66 | - | $1.54 | - | - | - | - | - | - | - | $1.53 | $11.60 | -$32.92 | $1.62 | $1.99 | $11.95 | -$45.56 | $9.71 | $1.49 | $7.62 | -$17.74 | $2.16 | $2.62 | $1.70 | -$8.51 |
| `nws_edge` | -$85.78 | $8.64 | -$28.68 | $0.31 | -$23.37 | -$78.27 | -$39.37 | -$29.06 | - | -$6.48 | - | - | - | - | - | - | - | -$92.11 | -$95.17 | -$3.35 | -$41.43 | -$12.28 | -$105.40 | -$48.90 | $15.71 | -$23.40 | -$85.32 | -$1.34 | -$104.30 | -$95.03 | $2.80 | -$119.69 |
| `blend_edge` | -$69.79 | -$49.50 | -$43.01 | $0.50 | $5.53 | -$52.90 | -$96.00 | -$13.69 | - | -$26.51 | - | - | - | - | - | - | - | -$85.32 | -$101.46 | -$18.78 | -$45.34 | $21.43 | -$101.55 | -$53.05 | -$1.04 | $7.21 | -$37.94 | $8.75 | -$113.69 | -$75.22 | -$16.86 | -$105.03 |
| `blend_obs_edge` | -$73.09 | -$49.17 | -$42.69 | -$1.09 | $13.44 | -$52.27 | -$98.92 | -$14.54 | - | -$26.40 | - | - | - | - | - | - | - | -$84.37 | -$103.57 | -$18.38 | -$35.67 | $22.98 | -$88.58 | -$53.93 | -$2.70 | $1.28 | -$33.85 | $17.57 | -$119.94 | -$80.01 | -$16.53 | -$96.38 |
| `blend_safe_no` | $1.03 | -$17.23 | $0.74 | - | -$7.95 | $0.73 | -$5.23 | -$4.39 | - | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | -$6.73 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.46 | -$12.98 | $1.39 | $0.27 | $0.27 |
| `blend_maker` | -$37.03 | -$32.87 | $16.66 | $41.57 | -$19.90 | -$13.96 | -$47.08 | -$5.19 | - | $17.88 | - | - | - | - | - | - | - | -$11.23 | -$30.90 | -$44.48 | -$39.10 | $17.88 | -$65.83 | -$43.99 | -$11.62 | $2.73 | -$5.46 | -$6.18 | $4.43 | -$37.22 | $1.51 | -$13.23 |
| `calib_edge` | -$64.87 | -$27.33 | -$36.38 | $16.93 | $20.60 | -$54.88 | -$72.10 | -$6.44 | - | $10.74 | - | - | - | - | - | - | - | -$48.85 | -$91.66 | -$36.23 | -$36.51 | $16.70 | -$67.29 | -$45.10 | -$21.65 | $43.45 | -$28.59 | $27.37 | -$92.11 | -$65.99 | $10.76 | -$79.52 |
| `fade_nws_edge` | $26.86 | -$42.48 | -$8.46 | -$43.75 | -$20.02 | $31.88 | -$4.34 | -$22.32 | - | -$26.94 | - | - | - | - | - | - | - | $18.28 | $61.31 | -$31.44 | $4.26 | -$58.31 | $63.48 | -$0.92 | -$67.83 | -$31.56 | $11.13 | -$47.05 | $41.05 | $49.35 | -$58.55 | $37.24 |
| `fade_blend_edge` | $19.15 | $9.37 | $2.74 | -$48.71 | -$39.35 | $11.92 | $33.98 | -$34.09 | - | -$16.48 | - | - | - | - | - | - | - | $18.23 | $64.66 | -$18.27 | $12.80 | -$73.15 | $60.15 | $12.08 | -$46.85 | -$58.65 | -$27.74 | -$39.25 | $49.51 | $33.22 | -$33.52 | $40.57 |
| `live_dead_no` | $0.65 | - | - | - | - | - | $0.37 | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.73 | $1.41 | - | $2.79 | - | - | - | $0.55 | $0.37 |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | $0.82 | - | $0.07 | $2.84 | - | $1.00 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | $3.42 | $1.49 | $1.03 | $1.31 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `fav95_nonweather` | - | - | - | - | - | - | - | - | $13.95 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `gas_longshot_yes` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1640 | $10,127.70 | $245.12 | $668.20 (1538 bets) | 63% | 62% | - | 9.0% |
| `market_safe_no` | 1343 | $12,668.10 | $57.53 | $413.55 (1260 bets) | 95% | 93% | - | 3.7% |
| `market_safe_no_97` | 1552 | $15,259.90 | $26.01 | $249.80 | 98% | 98% | - | 1.8% |
| `longshot_no` | 1369 | $13,324.00 | $31.37 | $213.65 | 98% | 97% | - | 1.8% |
| `nws_edge` | 1670 | $5,344.30 | $208.39 | $414.60 (1561 bets) | 33% | 26% | 69% | 11.7% |
| `blend_edge` | 1621 | $4,966.50 | $197.91 | $381.95 (1512 bets) | 32% | 25% | 60% | 11.7% |
| `blend_obs_edge` | 1591 | $4,934.70 | $196.82 | $380.55 (1482 bets) | 32% | 25% | 58% | 11.7% |
| `blend_safe_no` | 70 | $612.10 | $4.67 | $23.85 (57 bets) | 88% | 78% | 98% | 4.7% |
| `blend_maker` | 768 | $2,417.00 | $28.52 | -$267.00 | 32% | 27% | 66% | -9.9% |
| `calib_edge` | 1356 | $3,567.00 | $151.99 | $259.75 | 27% | 22% | 39% | 11.5% |
| `fade_nws_edge` | 1340 | $9,176.10 | $174.60 | $391.95 | 70% | 69% | 27% | 6.2% |
| `fade_blend_edge` | 1356 | $9,638.60 | $164.72 | $362.30 | 72% | 72% | 38% | 5.5% |
| `live_dead_no` | 21 | $186.00 | $1.02 | $19.30 | 89% | 95% | 100% | 10.9% |
| `live_likely_yes` | 42 | $177.10 | $2.69 | $10.05 (39 bets) | 43% | 43% | - | 7.2% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |
| `fav95_nonweather` | 83 | $806.00 | $2.08 | $31.80 | 97% | 100% | - | 4.2% |

Maker orders: 1589 placed, 768 filled, 810 expired unfilled, 11 still resting (fill rate 49% of decided orders).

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
| `blend_edge` | D-1_evening | 4650 | 0.1231 | 0.0936 | market |
| `blend_edge` | D0_morning | 4854 | 0.1160 | 0.0663 | market |
| `blend_maker` | D-1_evening | 4566 | 0.1215 | 0.0938 | market |
| `blend_maker` | D0_morning | 4566 | 0.1074 | 0.0669 | market |
| `blend_obs_edge` | D-1_evening | 4650 | 0.1231 | 0.0936 | market |
| `blend_obs_edge` | D0_morning | 4854 | 0.1080 | 0.0663 | market |
| `blend_safe_no` | D-1_evening | 4650 | 0.1231 | 0.0936 | market |
| `blend_safe_no` | D0_morning | 4854 | 0.1080 | 0.0663 | market |
| `calib_edge` | D-1_evening | 4284 | 0.1028 | 0.0940 | market |
| `calib_edge` | D0_morning | 4566 | 0.0784 | 0.0667 | market |
| `fade_blend_edge` | D-1_evening | 4284 | 0.1214 | 0.0940 | market |
| `fade_blend_edge` | D0_morning | 4566 | 0.1154 | 0.0667 | market |
| `fade_nws_edge` | D-1_evening | 4284 | 0.1393 | 0.0940 | market |
| `fade_nws_edge` | D0_morning | 4566 | 0.1354 | 0.0667 | market |
| `nws_edge` | D-1_evening | 4650 | 0.1396 | 0.0936 | market |
| `nws_edge` | D0_morning | 4854 | 0.1346 | 0.0663 | market |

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
| kalshi | 18 | 2026-12-28 | 42970 |
| forecasts | 18 | 2026-12-28 | 5333 |
| obs | 18 | 2026-12-28 | 486 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8659. Settled Kalshi markets stored: 7808.
