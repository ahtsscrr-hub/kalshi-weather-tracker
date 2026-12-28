# Kalshi weather paper-trading report
_Updated 2026-12-28 21:03 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `fav95_nonweather`**, $4.53 on $935.47 put in across 96 settled bets (+0.5% ± 2%), not yet distinguishable from breaking even. Outside weather: in Companies, Elections and Financials markets scheduled to close within 24 hours, buy whichever side is offered at 95-99c (backtest idea). By-category results are in the "Net by city" table.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1538 | 957 | 62% | $9,773.83 | $9,570.00 | -$203.83 | -2.1% ± 2% | 120 ($691.76) |
| `market_safe_no` | 1245 | 1155 | 93% | $11,797.14 | $11,550.00 | -$247.14 | -2.1% ± 1% | 119 ($1,126.37) |
| `market_safe_no_97` | 1459 | 1429 | 98% | $14,369.68 | $14,290.00 | -$79.68 | -0.6% ± 0% | 108 ($1,064.16) |
| `longshot_no` | 1223 | 1189 | 97% | $11,935.26 | $11,890.00 | -$45.26 | -0.4% ± 0% | 169 ($1,644.16) |
| `nws_edge` | 1562 | 409 | 26% | $5,192.13 | $4,090.00 | -$1,102.13 | -21.2% ± 5% | 126 ($441.77) |
| `blend_edge` | 1516 | 376 | 25% | $4,834.12 | $3,760.00 | -$1,074.12 | -22.2% ± 8% | 122 ($397.31) |
| `blend_obs_edge` | 1490 | 375 | 25% | $4,797.67 | $3,750.00 | -$1,047.67 | -21.8% ± 8% | 118 ($400.87) |
| `blend_safe_no` | 55 | 43 | 78% | $490.06 | $430.00 | -$60.06 | -12.3% ± 9% | 15 ($126.71) |
| `blend_maker` | 729 | 193 | 26% | $2,302.51 | $1,930.00 | -$372.51 | -16.2% ± 5% | 60 ($227.76) |
| `calib_edge` | 1263 | 273 | 22% | $3,459.61 | $2,730.00 | -$729.61 | -21.1% ± 9% | 108 ($319.37) |
| `fade_nws_edge` | 1251 | 864 | 69% | $8,749.69 | $8,640.00 | -$109.69 | -1.3% ± 2% | 105 ($690.57) |
| `fade_blend_edge` | 1267 | 912 | 72% | $9,178.24 | $9,120.00 | -$58.24 | -0.6% ± 2% | 106 ($738.55) |
| `live_dead_no` | 20 | 19 | 95% | $177.29 | $190.00 | $12.71 | +7.2% ± 111% | 1 ($9.73) |
| `live_likely_yes` | 42 | 18 | 43% | $179.79 | $180.00 | $0.21 | +0.1% ± 55% | 1 ($0.11) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `fav95_nonweather` | 96 | 94 | 98% | $935.47 | $940.00 | $4.53 | +0.5% ± 2% | 70 ($680.27) |
| `gas_longshot_yes` | 0 | - | - | $0.00 | $0.00 | $0.00 | - | 0 |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 733 | 225 | 31% | $2,821.24 | $2,250.00 | -$571.24 | -20.2% ± 8% | 71 ($280.17) |
| `blend_edge / D0_morning` | 783 | 151 | 19% | $2,012.88 | $1,510.00 | -$502.88 | -25.0% ± 13% | 51 ($117.14) |
| `blend_maker / D-1_evening` | 255 | 95 | 37% | $1,066.23 | $950.00 | -$116.23 | -10.9% ± 8% | 36 ($160.12) |
| `blend_maker / D0_morning` | 474 | 98 | 21% | $1,236.28 | $980.00 | -$256.28 | -20.7% ± 7% | 24 ($67.64) |
| `blend_obs_edge / D-1_evening` | 733 | 225 | 31% | $2,821.24 | $2,250.00 | -$571.24 | -20.2% ± 8% | 71 ($280.17) |
| `blend_obs_edge / D0_morning` | 757 | 150 | 20% | $1,976.43 | $1,500.00 | -$476.43 | -24.1% ± 13% | 47 ($120.70) |
| `blend_safe_no / D-1_evening` | 33 | 26 | 79% | $302.51 | $260.00 | -$42.51 | -14.1% ± 8% | 6 ($52.10) |
| `blend_safe_no / D0_morning` | 22 | 17 | 77% | $187.55 | $170.00 | -$17.55 | -9.4% ± 20% | 9 ($74.61) |
| `calib_edge / D-1_evening` | 591 | 154 | 26% | $1,941.86 | $1,540.00 | -$401.86 | -20.7% ± 10% | 65 ($243.41) |
| `calib_edge / D0_morning` | 672 | 119 | 18% | $1,517.75 | $1,190.00 | -$327.75 | -21.6% ± 15% | 43 ($75.96) |
| `fade_blend_edge / D-1_evening` | 654 | 443 | 68% | $4,391.74 | $4,430.00 | $38.26 | +0.9% ± 3% | 68 ($445.07) |
| `fade_blend_edge / D0_morning` | 613 | 469 | 77% | $4,786.50 | $4,690.00 | -$96.50 | -2.0% ± 2% | 38 ($293.48) |
| `fade_nws_edge / D-1_evening` | 640 | 418 | 65% | $4,150.33 | $4,180.00 | $29.67 | +0.7% ± 3% | 64 ($397.74) |
| `fade_nws_edge / D0_morning` | 611 | 446 | 73% | $4,599.36 | $4,460.00 | -$139.36 | -3.0% ± 3% | 41 ($292.83) |
| `fav95_nonweather / nonweather` | 96 | 94 | 98% | $935.47 | $940.00 | $4.53 | +0.5% ± 2% | 70 ($680.27) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 20 | 19 | 95% | $177.29 | $190.00 | $12.71 | +7.2% ± 111% | 1 ($9.73) |
| `live_likely_yes / D0_live` | 42 | 18 | 43% | $179.79 | $180.00 | $0.21 | +0.1% ± 55% | 1 ($0.11) |
| `longshot_no / D-1_evening` | 722 | 700 | 97% | $7,049.40 | $7,000.00 | -$49.40 | -0.7% ± 1% | 125 ($1,215.53) |
| `longshot_no / D0_morning` | 501 | 489 | 98% | $4,885.86 | $4,890.00 | $4.14 | +0.1% ± 1% | 44 ($428.63) |
| `market_favorite / D-1_evening` | 776 | 432 | 56% | $4,340.80 | $4,320.00 | -$20.80 | -0.5% ± 3% | 72 ($384.89) |
| `market_favorite / D0_morning` | 762 | 525 | 69% | $5,433.03 | $5,250.00 | -$183.03 | -3.4% ± 3% | 48 ($306.87) |
| `market_safe_no / D-1_evening` | 696 | 657 | 94% | $6,598.09 | $6,570.00 | -$28.09 | -0.4% ± 1% | 88 ($833.21) |
| `market_safe_no / D0_morning` | 549 | 498 | 91% | $5,199.05 | $4,980.00 | -$219.05 | -4.2% ± 1% | 31 ($293.16) |
| `market_safe_no_97 / D-1_evening` | 855 | 836 | 98% | $8,419.95 | $8,360.00 | -$59.95 | -0.7% ± 1% | 79 ($778.21) |
| `market_safe_no_97 / D0_morning` | 604 | 593 | 98% | $5,949.73 | $5,930.00 | -$19.73 | -0.3% ± 1% | 29 ($285.95) |
| `nws_edge / D-1_evening` | 765 | 239 | 31% | $2,949.94 | $2,390.00 | -$559.94 | -19.0% ± 8% | 72 ($285.12) |
| `nws_edge / D0_morning` | 797 | 170 | 21% | $2,242.19 | $1,700.00 | -$542.19 | -24.2% ± 4% | 54 ($156.65) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | Financials | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $44.20 | $26.55 | -$26.14 | -$56.13 | -$35.26 | $79.70 | -$0.48 | -$45.85 | - | -$13.35 | - | - | - | - | - | - | - | $18.83 | $29.22 | $13.32 | -$9.65 | -$60.79 | $69.31 | -$14.80 | -$70.68 | -$57.80 | -$19.33 | -$100.81 | -$15.77 | $19.69 | -$6.95 | $29.14 |
| `market_safe_no` | $8.39 | -$87.44 | $5.59 | $7.95 | -$12.83 | $7.19 | $7.84 | -$42.08 | - | $7.70 | - | - | - | - | - | - | - | -$0.71 | $15.96 | -$7.50 | -$0.64 | -$4.00 | $8.68 | -$55.35 | -$9.40 | -$18.97 | $11.96 | -$59.45 | -$44.93 | $6.78 | $23.94 | -$15.82 |
| `market_safe_no_97` | $8.64 | -$2.35 | -$9.29 | -$1.27 | -$11.36 | $9.63 | -$8.66 | $0.98 | - | $8.01 | - | - | - | - | - | - | - | -$1.99 | $7.74 | -$41.27 | $7.47 | -$20.10 | -$9.92 | -$39.29 | $6.75 | $9.00 | $10.17 | -$9.92 | $0.71 | $8.55 | -$2.44 | $0.53 |
| `longshot_no` | $12.21 | -$16.07 | -$6.50 | $14.18 | -$24.96 | $14.94 | $2.12 | $7.66 | - | $1.54 | - | - | - | - | - | - | - | $1.53 | $11.60 | -$32.92 | $1.62 | $1.99 | $11.95 | -$45.56 | $9.71 | $1.49 | $7.62 | -$17.74 | $2.16 | $2.98 | $1.70 | -$8.51 |
| `nws_edge` | -$85.78 | $8.64 | -$28.68 | $0.31 | -$23.37 | -$78.27 | -$39.37 | -$29.06 | - | -$6.48 | - | - | - | - | - | - | - | -$92.11 | -$95.17 | -$3.35 | -$41.43 | -$12.28 | -$105.40 | -$48.90 | $15.71 | -$23.40 | -$85.32 | -$1.34 | -$104.30 | -$105.89 | $2.80 | -$119.69 |
| `blend_edge` | -$69.79 | -$49.50 | -$43.01 | $0.50 | $5.53 | -$52.90 | -$96.00 | -$13.69 | - | -$26.51 | - | - | - | - | - | - | - | -$85.32 | -$101.46 | -$18.78 | -$45.34 | $21.43 | -$101.55 | -$53.05 | -$1.04 | $7.21 | -$37.94 | $8.75 | -$113.69 | -$86.08 | -$16.86 | -$105.03 |
| `blend_obs_edge` | -$73.09 | -$49.17 | -$42.69 | -$1.09 | $13.44 | -$52.27 | -$98.92 | -$14.54 | - | -$26.40 | - | - | - | - | - | - | - | -$84.37 | -$103.57 | -$18.38 | -$35.67 | $22.98 | -$88.58 | -$53.93 | -$2.70 | $1.28 | -$33.85 | $17.57 | -$119.94 | -$90.87 | -$16.53 | -$96.38 |
| `blend_safe_no` | $1.03 | -$17.23 | $0.74 | - | -$7.95 | $0.73 | -$5.23 | -$4.39 | - | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | -$6.73 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.46 | -$12.98 | $1.39 | $0.27 | $0.27 |
| `blend_maker` | -$37.03 | -$32.87 | $16.66 | $41.57 | -$19.90 | -$13.96 | -$47.08 | -$5.19 | - | $17.88 | - | - | - | - | - | - | - | -$11.23 | -$30.90 | -$44.48 | -$39.10 | $17.88 | -$65.83 | -$43.99 | -$11.62 | $2.73 | -$5.46 | -$6.18 | $4.43 | -$47.12 | $1.51 | -$13.23 |
| `calib_edge` | -$64.87 | -$27.33 | -$36.38 | $16.93 | $20.60 | -$54.88 | -$72.10 | -$6.44 | - | $10.74 | - | - | - | - | - | - | - | -$48.85 | -$91.66 | -$36.23 | -$36.51 | $16.70 | -$67.29 | -$45.10 | -$21.65 | $43.45 | -$28.59 | $27.37 | -$92.11 | -$66.65 | $10.76 | -$79.52 |
| `fade_nws_edge` | $26.86 | -$42.48 | -$8.46 | -$43.75 | -$20.02 | $31.88 | -$4.34 | -$22.32 | - | -$26.94 | - | - | - | - | - | - | - | $18.28 | $61.31 | -$31.44 | $4.26 | -$58.31 | $63.48 | -$0.92 | -$67.83 | -$31.56 | $11.13 | -$47.05 | $41.05 | $58.79 | -$58.55 | $37.24 |
| `fade_blend_edge` | $19.15 | $9.37 | $2.74 | -$48.71 | -$39.35 | $11.92 | $33.98 | -$34.09 | - | -$16.48 | - | - | - | - | - | - | - | $18.23 | $64.66 | -$18.27 | $12.80 | -$73.15 | $60.15 | $12.08 | -$46.85 | -$58.65 | -$27.74 | -$39.25 | $49.51 | $42.66 | -$33.52 | $40.57 |
| `live_dead_no` | $0.65 | - | - | - | - | - | $0.37 | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.73 | $1.41 | - | $2.79 | - | - | - | $0.55 | $0.37 |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | $0.82 | - | $0.07 | $2.84 | - | $1.00 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | $3.42 | $1.49 | $1.03 | $1.31 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `fav95_nonweather` | - | - | - | - | - | - | - | - | $4.53 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `gas_longshot_yes` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1658 | $10,217.30 | $248.29 | $671.75 (1556 bets) | 63% | 62% | - | 9.0% |
| `market_safe_no` | 1364 | $12,865.00 | $58.51 | $418.80 (1281 bets) | 95% | 93% | - | 3.7% |
| `market_safe_no_97` | 1567 | $15,407.60 | $26.24 | $251.65 | 98% | 98% | - | 1.8% |
| `longshot_no` | 1392 | $13,547.50 | $31.92 | $217.00 | 98% | 97% | - | 1.8% |
| `nws_edge` | 1688 | $5,422.90 | $211.00 | $417.40 (1579 bets) | 33% | 26% | 69% | 11.6% |
| `blend_edge` | 1638 | $5,031.10 | $200.33 | $384.80 (1529 bets) | 32% | 25% | 60% | 11.6% |
| `blend_obs_edge` | 1608 | $4,999.30 | $199.24 | $383.40 (1499 bets) | 32% | 25% | 58% | 11.7% |
| `blend_safe_no` | 70 | $612.10 | $4.67 | $23.85 (57 bets) | 88% | 78% | 98% | 4.7% |
| `blend_maker` | 773 | $2,435.20 | $28.70 | -$267.80 | 32% | 26% | 66% | -9.8% |
| `calib_edge` | 1371 | $3,624.80 | $154.18 | $262.05 | 28% | 22% | 40% | 11.5% |
| `fade_nws_edge` | 1356 | $9,263.10 | $177.16 | $394.65 | 70% | 69% | 27% | 6.2% |
| `fade_blend_edge` | 1373 | $9,749.70 | $167.09 | $365.15 | 72% | 72% | 38% | 5.5% |
| `live_dead_no` | 21 | $186.00 | $1.02 | $19.30 | 89% | 95% | 100% | 10.9% |
| `live_likely_yes` | 43 | $177.20 | $2.70 | $10.10 (40 bets) | 42% | 43% | - | 7.2% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |
| `fav95_nonweather` | 166 | $1,611.50 | $4.24 | $51.15 | 97% | 98% | - | 3.4% |

Maker orders: 1607 placed, 773 filled, 818 expired unfilled, 16 still resting (fill rate 49% of decided orders).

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
| `blend_edge` | D-1_evening | 4656 | 0.1231 | 0.0936 | market |
| `blend_edge` | D0_morning | 4860 | 0.1160 | 0.0663 | market |
| `blend_maker` | D-1_evening | 4572 | 0.1215 | 0.0938 | market |
| `blend_maker` | D0_morning | 4572 | 0.1074 | 0.0669 | market |
| `blend_obs_edge` | D-1_evening | 4656 | 0.1231 | 0.0936 | market |
| `blend_obs_edge` | D0_morning | 4860 | 0.1080 | 0.0663 | market |
| `blend_safe_no` | D-1_evening | 4656 | 0.1231 | 0.0936 | market |
| `blend_safe_no` | D0_morning | 4860 | 0.1080 | 0.0663 | market |
| `calib_edge` | D-1_evening | 4290 | 0.1027 | 0.0940 | market |
| `calib_edge` | D0_morning | 4572 | 0.0784 | 0.0667 | market |
| `fade_blend_edge` | D-1_evening | 4290 | 0.1214 | 0.0940 | market |
| `fade_blend_edge` | D0_morning | 4572 | 0.1154 | 0.0667 | market |
| `fade_nws_edge` | D-1_evening | 4290 | 0.1393 | 0.0940 | market |
| `fade_nws_edge` | D0_morning | 4572 | 0.1354 | 0.0667 | market |
| `nws_edge` | D-1_evening | 4656 | 0.1395 | 0.0936 | market |
| `nws_edge` | D0_morning | 4860 | 0.1346 | 0.0663 | market |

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
| kalshi | 18 | 2026-12-28 | 68419 |
| forecasts | 18 | 2026-12-28 | 6869 |
| obs | 18 | 2026-12-28 | 706 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8659. Settled Kalshi markets stored: 7854.
