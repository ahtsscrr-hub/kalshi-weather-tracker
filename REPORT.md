# Kalshi weather paper-trading report
_Updated 2026-12-28 14:10 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1508 | 931 | 62% | $9,585.89 | $9,310.00 | -$275.89 | -2.9% ± 2% | 123 ($727.29) |
| `market_safe_no` | 1228 | 1138 | 93% | $11,636.67 | $11,380.00 | -$256.67 | -2.2% ± 1% | 110 ($1,041.55) |
| `market_safe_no_97` | 1438 | 1408 | 98% | $14,162.74 | $14,080.00 | -$82.74 | -0.6% ± 0% | 112 ($1,103.53) |
| `longshot_no` | 1194 | 1160 | 97% | $11,652.02 | $11,600.00 | -$52.02 | -0.4% ± 0% | 170 ($1,655.29) |
| `nws_edge` | 1533 | 407 | 27% | $5,080.50 | $4,070.00 | -$1,010.50 | -19.9% ± 5% | 127 ($446.02) |
| `blend_edge` | 1486 | 374 | 25% | $4,720.09 | $3,740.00 | -$980.09 | -20.8% ± 8% | 126 ($417.89) |
| `blend_obs_edge` | 1460 | 373 | 26% | $4,676.67 | $3,730.00 | -$946.67 | -20.2% ± 8% | 122 ($428.42) |
| `blend_safe_no` | 54 | 42 | 78% | $481.66 | $420.00 | -$61.66 | -12.8% ± 9% | 16 ($135.11) |
| `blend_maker` | 714 | 193 | 27% | $2,252.33 | $1,930.00 | -$322.33 | -14.3% ± 6% | 58 ($207.12) |
| `calib_edge` | 1234 | 271 | 22% | $3,373.39 | $2,710.00 | -$663.39 | -19.7% ± 9% | 114 ($331.01) |
| `fade_nws_edge` | 1224 | 839 | 69% | $8,571.09 | $8,390.00 | -$181.09 | -2.1% ± 2% | 108 ($718.99) |
| `fade_blend_edge` | 1239 | 886 | 72% | $8,993.17 | $8,860.00 | -$133.17 | -1.5% ± 2% | 110 ($760.47) |
| `live_dead_no` | 19 | 18 | 95% | $168.98 | $180.00 | $11.02 | +6.5% ± 117% | 2 ($18.04) |
| `live_likely_yes` | 41 | 17 | 41% | $171.48 | $170.00 | -$1.48 | -0.9% ± 56% | 1 ($8.31) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `fav95_nonweather` | 5 | 5 | 100% | $49.00 | $50.00 | $1.00 | +2.0% ± 1% | 45 ($438.40) |
| `gas_longshot_yes` | 0 | - | - | $0.00 | $0.00 | $0.00 | - | 0 |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 718 | 223 | 31% | $2,749.33 | $2,230.00 | -$519.33 | -18.9% ± 8% | 69 ($285.06) |
| `blend_edge / D0_morning` | 768 | 151 | 20% | $1,970.76 | $1,510.00 | -$460.76 | -23.4% ± 13% | 57 ($132.83) |
| `blend_maker / D-1_evening` | 251 | 95 | 38% | $1,048.25 | $950.00 | -$98.25 | -9.4% ± 8% | 22 ($102.23) |
| `blend_maker / D0_morning` | 463 | 98 | 21% | $1,204.08 | $980.00 | -$224.08 | -18.6% ± 8% | 36 ($104.89) |
| `blend_obs_edge / D-1_evening` | 718 | 223 | 31% | $2,749.33 | $2,230.00 | -$519.33 | -18.9% ± 8% | 69 ($285.06) |
| `blend_obs_edge / D0_morning` | 742 | 150 | 20% | $1,927.34 | $1,500.00 | -$427.34 | -22.2% ± 13% | 53 ($143.36) |
| `blend_safe_no / D-1_evening` | 32 | 25 | 78% | $294.11 | $250.00 | -$44.11 | -15.0% ± 8% | 7 ($60.50) |
| `blend_safe_no / D0_morning` | 22 | 17 | 77% | $187.55 | $170.00 | -$17.55 | -9.4% ± 20% | 9 ($74.61) |
| `calib_edge / D-1_evening` | 577 | 152 | 26% | $1,894.54 | $1,520.00 | -$374.54 | -19.8% ± 11% | 64 ($230.74) |
| `calib_edge / D0_morning` | 657 | 119 | 18% | $1,478.85 | $1,190.00 | -$288.85 | -19.5% ± 15% | 50 ($100.27) |
| `fade_blend_edge / D-1_evening` | 639 | 430 | 67% | $4,302.15 | $4,300.00 | -$2.15 | -0.0% ± 3% | 66 ($421.19) |
| `fade_blend_edge / D0_morning` | 600 | 456 | 76% | $4,691.02 | $4,560.00 | -$131.02 | -2.8% ± 2% | 44 ($339.28) |
| `fade_nws_edge / D-1_evening` | 626 | 405 | 65% | $4,065.89 | $4,050.00 | -$15.89 | -0.4% ± 3% | 62 ($392.62) |
| `fade_nws_edge / D0_morning` | 598 | 434 | 73% | $4,505.20 | $4,340.00 | -$165.20 | -3.7% ± 3% | 46 ($326.37) |
| `fav95_nonweather / nonweather` | 5 | 5 | 100% | $49.00 | $50.00 | $1.00 | +2.0% ± 1% | 45 ($438.40) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 19 | 18 | 95% | $168.98 | $180.00 | $11.02 | +6.5% ± 117% | 2 ($18.04) |
| `live_likely_yes / D0_live` | 41 | 17 | 41% | $171.48 | $170.00 | -$1.48 | -0.9% ± 56% | 1 ($8.31) |
| `longshot_no / D-1_evening` | 703 | 681 | 97% | $6,863.14 | $6,810.00 | -$53.14 | -0.8% ± 1% | 121 ($1,177.74) |
| `longshot_no / D0_morning` | 491 | 479 | 98% | $4,788.88 | $4,790.00 | $1.12 | +0.0% ± 1% | 49 ($477.55) |
| `market_favorite / D-1_evening` | 761 | 420 | 55% | $4,258.77 | $4,200.00 | -$58.77 | -1.4% ± 3% | 69 ($374.15) |
| `market_favorite / D0_morning` | 747 | 511 | 68% | $5,327.12 | $5,110.00 | -$217.12 | -4.1% ± 3% | 54 ($353.14) |
| `market_safe_no / D-1_evening` | 687 | 648 | 94% | $6,513.38 | $6,480.00 | -$33.38 | -0.5% ± 1% | 76 ($720.04) |
| `market_safe_no / D0_morning` | 541 | 490 | 91% | $5,123.29 | $4,900.00 | -$223.29 | -4.4% ± 1% | 34 ($321.51) |
| `market_safe_no_97 / D-1_evening` | 840 | 821 | 98% | $8,272.02 | $8,210.00 | -$62.02 | -0.7% ± 1% | 79 ($778.21) |
| `market_safe_no_97 / D0_morning` | 598 | 587 | 98% | $5,890.72 | $5,870.00 | -$20.72 | -0.4% ± 1% | 33 ($325.32) |
| `nws_edge / D-1_evening` | 751 | 238 | 32% | $2,884.17 | $2,380.00 | -$504.17 | -17.5% ± 8% | 68 ($269.68) |
| `nws_edge / D0_morning` | 782 | 169 | 22% | $2,196.33 | $1,690.00 | -$506.33 | -23.1% ± 4% | 59 ($176.34) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | Financials | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $41.58 | $26.55 | -$26.14 | -$56.13 | -$35.26 | $79.70 | -$9.38 | -$45.85 | - | -$13.35 | - | - | - | - | - | - | - | $16.80 | $12.90 | $13.32 | -$9.65 | -$60.79 | $69.31 | -$14.80 | -$70.68 | -$65.29 | -$33.40 | -$100.81 | -$15.77 | $5.30 | -$13.19 | $29.14 |
| `market_safe_no` | $8.39 | -$87.44 | $5.59 | $7.95 | -$12.83 | $7.19 | $4.87 | -$42.08 | - | $7.70 | - | - | - | - | - | - | - | -$2.09 | $14.49 | -$7.50 | -$0.64 | -$4.00 | $8.68 | -$55.35 | -$9.40 | -$19.61 | $11.12 | -$59.45 | -$44.93 | $5.01 | $23.48 | -$15.82 |
| `market_safe_no_97` | $8.64 | -$2.35 | -$9.29 | -$1.27 | -$11.36 | $9.63 | -$8.66 | $0.98 | - | $8.01 | - | - | - | - | - | - | - | -$2.44 | $7.11 | -$41.27 | $7.47 | -$20.10 | -$9.92 | -$39.29 | $6.75 | $8.28 | $9.81 | -$9.92 | $0.71 | $8.10 | -$2.89 | $0.53 |
| `longshot_no` | $12.21 | -$16.07 | -$6.50 | $14.18 | -$24.96 | $14.94 | $0.82 | $7.66 | - | $1.54 | - | - | - | - | - | - | - | $0.71 | $9.77 | -$32.92 | $1.62 | $1.99 | $11.95 | -$45.56 | $9.71 | $0.40 | $7.26 | -$17.74 | $2.16 | $2.53 | $0.79 | -$8.51 |
| `nws_edge` | -$82.28 | $8.64 | -$28.68 | $0.31 | -$23.37 | -$78.27 | -$25.59 | -$29.06 | - | -$6.48 | - | - | - | - | - | - | - | -$76.70 | -$76.37 | -$3.35 | -$41.43 | -$12.28 | -$105.40 | -$48.90 | $15.71 | -$12.52 | -$65.82 | -$1.34 | -$104.30 | -$88.35 | -$4.98 | -$119.69 |
| `blend_edge` | -$66.29 | -$49.50 | -$43.01 | $0.50 | $5.53 | -$52.90 | -$83.82 | -$13.69 | - | -$26.51 | - | - | - | - | - | - | - | -$75.22 | -$85.94 | -$18.78 | -$45.34 | $21.43 | -$101.55 | -$53.05 | -$1.04 | $18.31 | -$22.50 | $8.75 | -$113.69 | -$68.54 | -$8.21 | -$105.03 |
| `blend_obs_edge` | -$69.59 | -$49.17 | -$42.69 | -$1.09 | $13.44 | -$52.27 | -$86.74 | -$14.54 | - | -$26.40 | - | - | - | - | - | - | - | -$74.27 | -$88.05 | -$18.38 | -$35.67 | $22.98 | -$88.58 | -$53.93 | -$2.70 | $17.45 | -$16.51 | $17.57 | -$119.94 | -$73.33 | -$7.88 | -$96.38 |
| `blend_safe_no` | $1.03 | -$17.23 | $0.74 | - | -$7.95 | $0.73 | -$6.83 | -$4.39 | - | -$14.98 | - | - | - | - | - | - | - | - | $0.74 | -$6.73 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.46 | -$12.98 | $1.39 | $0.27 | $0.27 |
| `blend_maker` | -$35.40 | -$32.87 | $16.66 | $41.57 | -$19.90 | -$13.96 | -$41.73 | -$5.19 | - | $17.88 | - | - | - | - | - | - | - | -$10.01 | -$26.63 | -$44.48 | -$39.10 | $17.88 | -$65.83 | -$43.99 | -$11.62 | $6.38 | $5.17 | -$6.18 | $4.43 | -$36.20 | $14.02 | -$13.23 |
| `calib_edge` | -$61.37 | -$27.33 | -$36.38 | $16.93 | $20.60 | -$54.88 | -$70.29 | -$6.44 | - | $10.74 | - | - | - | - | - | - | - | -$38.75 | -$76.14 | -$36.23 | -$36.51 | $16.70 | -$67.29 | -$45.10 | -$21.65 | $50.99 | -$16.83 | $27.37 | -$92.11 | -$59.31 | $19.41 | -$79.52 |
| `fade_nws_edge` | $24.24 | -$42.48 | -$8.46 | -$43.75 | -$20.02 | $31.88 | -$16.08 | -$22.32 | - | -$26.94 | - | - | - | - | - | - | - | $5.65 | $44.99 | -$31.44 | $4.26 | -$58.31 | $63.48 | -$0.92 | -$67.83 | -$40.80 | -$2.94 | -$47.05 | $41.05 | $44.40 | -$48.94 | $37.24 |
| `fade_blend_edge` | $16.53 | $9.37 | $2.74 | -$48.71 | -$39.35 | $11.92 | $24.77 | -$34.09 | - | -$16.48 | - | - | - | - | - | - | - | $10.95 | $51.46 | -$18.27 | $12.80 | -$73.15 | $60.15 | $12.08 | -$46.85 | -$68.07 | -$40.31 | -$39.25 | $49.51 | $28.27 | -$39.76 | $40.57 |
| `live_dead_no` | $0.65 | - | - | - | - | - | $0.37 | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.73 | $1.41 | - | $1.10 | - | - | - | $0.55 | $0.37 |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | $0.82 | - | -$1.62 | $2.84 | - | $1.00 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | $3.42 | $1.49 | $1.03 | $1.31 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `fav95_nonweather` | - | - | - | - | - | - | - | - | $1.00 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `gas_longshot_yes` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1631 | $10,069.30 | $243.88 | $665.30 (1529 bets) | 63% | 62% | - | 9.0% |
| `market_safe_no` | 1338 | $12,620.90 | $57.32 | $412.85 (1255 bets) | 95% | 93% | - | 3.7% |
| `market_safe_no_97` | 1550 | $15,240.30 | $25.97 | $249.70 | 98% | 98% | - | 1.8% |
| `longshot_no` | 1364 | $13,276.10 | $31.21 | $213.30 | 98% | 97% | - | 1.8% |
| `nws_edge` | 1660 | $5,319.20 | $207.32 | $412.20 (1551 bets) | 33% | 27% | 69% | 11.6% |
| `blend_edge` | 1612 | $4,941.10 | $196.88 | $379.85 (1503 bets) | 32% | 25% | 60% | 11.7% |
| `blend_obs_edge` | 1582 | $4,909.30 | $195.79 | $378.45 (1473 bets) | 32% | 26% | 58% | 11.7% |
| `blend_safe_no` | 70 | $612.10 | $4.67 | $23.85 (57 bets) | 88% | 78% | 98% | 4.7% |
| `blend_maker` | 765 | $2,408.60 | $28.42 | -$265.95 | 32% | 27% | 66% | -9.9% |
| `calib_edge` | 1348 | $3,553.10 | $151.30 | $258.05 | 27% | 22% | 39% | 11.5% |
| `fade_nws_edge` | 1332 | $9,116.40 | $173.68 | $389.65 | 70% | 69% | 27% | 6.2% |
| `fade_blend_edge` | 1349 | $9,589.80 | $163.84 | $360.30 | 72% | 72% | 38% | 5.5% |
| `live_dead_no` | 21 | $186.00 | $1.02 | $19.30 | 89% | 95% | 100% | 10.9% |
| `live_likely_yes` | 42 | $177.10 | $2.69 | $10.05 (39 bets) | 43% | 41% | - | 7.2% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |
| `fav95_nonweather` | 50 | $486.20 | $1.20 | $18.55 | 97% | 100% | - | 4.1% |

Maker orders: 1580 placed, 765 filled, 808 expired unfilled, 7 still resting (fill rate 49% of decided orders).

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
| `blend_edge` | D-1_evening | 4566 | 0.1234 | 0.0940 | market |
| `blend_edge` | D0_morning | 4770 | 0.1162 | 0.0668 | market |
| `blend_maker` | D-1_evening | 4482 | 0.1218 | 0.0943 | market |
| `blend_maker` | D0_morning | 4482 | 0.1074 | 0.0674 | market |
| `blend_obs_edge` | D-1_evening | 4566 | 0.1234 | 0.0940 | market |
| `blend_obs_edge` | D0_morning | 4770 | 0.1080 | 0.0668 | market |
| `blend_safe_no` | D-1_evening | 4566 | 0.1234 | 0.0940 | market |
| `blend_safe_no` | D0_morning | 4770 | 0.1080 | 0.0668 | market |
| `calib_edge` | D-1_evening | 4200 | 0.1031 | 0.0944 | market |
| `calib_edge` | D0_morning | 4482 | 0.0787 | 0.0673 | market |
| `fade_blend_edge` | D-1_evening | 4200 | 0.1216 | 0.0944 | market |
| `fade_blend_edge` | D0_morning | 4482 | 0.1156 | 0.0673 | market |
| `fade_nws_edge` | D-1_evening | 4200 | 0.1395 | 0.0944 | market |
| `fade_nws_edge` | D0_morning | 4482 | 0.1355 | 0.0673 | market |
| `nws_edge` | D-1_evening | 4566 | 0.1397 | 0.0940 | market |
| `nws_edge` | D0_morning | 4770 | 0.1346 | 0.0668 | market |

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
| kalshi | 18 | 2026-12-28 | 37609 |
| forecasts | 18 | 2026-12-28 | 4783 |
| obs | 18 | 2026-12-28 | 448 |

Kalshi temperature series seen: 130. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8659. Settled Kalshi markets stored: 7673.
