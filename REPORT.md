# Kalshi weather paper-trading report
_Updated 2026-12-31 13:38 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `fade_blend_edge`**, $7.70 on $10,682.30 put in across 1481 settled bets (+0.1% ± 2%), not yet distinguishable from breaking even. Take the opposite side of every blend_edge bet, at the ask.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1780 | 1112 | 62% | $11,265.44 | $11,120.00 | -$145.44 | -1.3% ± 2% | 125 ($758.74) |
| `market_safe_no` | 1442 | 1337 | 93% | $13,661.58 | $13,370.00 | -$291.58 | -2.1% ± 1% | 104 ($980.85) |
| `market_safe_no_97` | 1668 | 1634 | 98% | $16,430.43 | $16,340.00 | -$90.43 | -0.6% ± 0% | 101 ($994.79) |
| `longshot_no` | 1538 | 1494 | 97% | $15,003.00 | $14,940.00 | -$63.00 | -0.4% ± 0% | 145 ($1,411.32) |
| `nws_edge` | 1812 | 478 | 26% | $6,116.30 | $4,780.00 | -$1,336.30 | -21.8% ± 4% | 132 ($459.84) |
| `blend_edge` | 1755 | 433 | 25% | $5,619.64 | $4,330.00 | -$1,289.64 | -22.9% ± 7% | 128 ($440.80) |
| `blend_obs_edge` | 1722 | 433 | 25% | $5,587.90 | $4,330.00 | -$1,257.90 | -22.5% ± 7% | 127 ($442.38) |
| `blend_safe_no` | 61 | 48 | 79% | $539.65 | $480.00 | -$59.65 | -11.1% ± 8% | 11 ($95.82) |
| `blend_maker` | 836 | 223 | 27% | $2,674.53 | $2,230.00 | -$444.53 | -16.6% ± 5% | 75 ($256.19) |
| `calib_edge` | 1478 | 320 | 22% | $4,103.64 | $3,200.00 | -$903.64 | -22.0% ± 8% | 115 ($352.04) |
| `fade_nws_edge` | 1469 | 1013 | 69% | $10,174.35 | $10,130.00 | -$44.35 | -0.4% ± 2% | 113 ($762.26) |
| `fade_blend_edge` | 1481 | 1069 | 72% | $10,682.30 | $10,690.00 | $7.70 | +0.1% ± 2% | 110 ($741.29) |
| `live_dead_no` | 24 | 23 | 96% | $213.93 | $230.00 | $16.07 | +7.5% ± 93% | 4 ($38.26) |
| `live_likely_yes` | 46 | 18 | 39% | $186.98 | $180.00 | -$6.98 | -3.7% ± 50% | 2 ($9.18) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `fav95_nonweather` | 593 | 563 | 95% | $5,767.65 | $5,630.00 | -$137.65 | -2.4% ± 1% | 257 ($2,508.85) |
| `gas_longshot_yes` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 21 ($22.96) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 854 | 262 | 31% | $3,301.50 | $2,620.00 | -$681.50 | -20.6% ± 7% | 69 ($315.69) |
| `blend_edge / D0_morning` | 901 | 171 | 19% | $2,318.14 | $1,710.00 | -$608.14 | -26.2% ± 11% | 59 ($125.11) |
| `blend_maker / D-1_evening` | 298 | 110 | 37% | $1,261.37 | $1,100.00 | -$161.37 | -12.8% ± 7% | 30 ($141.36) |
| `blend_maker / D0_morning` | 538 | 113 | 21% | $1,413.16 | $1,130.00 | -$283.16 | -20.0% ± 7% | 45 ($114.83) |
| `blend_obs_edge / D-1_evening` | 854 | 262 | 31% | $3,301.50 | $2,620.00 | -$681.50 | -20.6% ± 7% | 69 ($315.69) |
| `blend_obs_edge / D0_morning` | 868 | 171 | 20% | $2,286.40 | $1,710.00 | -$576.40 | -25.2% ± 11% | 58 ($126.69) |
| `blend_safe_no / D-1_evening` | 35 | 28 | 80% | $321.49 | $280.00 | -$41.49 | -12.9% ± 7% | 6 ($51.82) |
| `blend_safe_no / D0_morning` | 26 | 20 | 77% | $218.16 | $200.00 | -$18.16 | -8.3% ± 17% | 5 ($44.00) |
| `calib_edge / D-1_evening` | 702 | 187 | 27% | $2,367.47 | $1,870.00 | -$497.47 | -21.0% ± 9% | 60 ($255.94) |
| `calib_edge / D0_morning` | 776 | 133 | 17% | $1,736.17 | $1,330.00 | -$406.17 | -23.4% ± 13% | 55 ($96.10) |
| `fade_blend_edge / D-1_evening` | 774 | 526 | 68% | $5,180.76 | $5,260.00 | $79.24 | +1.5% ± 3% | 67 ($401.04) |
| `fade_blend_edge / D0_morning` | 707 | 543 | 77% | $5,501.54 | $5,430.00 | -$71.54 | -1.3% ± 2% | 43 ($340.25) |
| `fade_nws_edge / D-1_evening` | 757 | 494 | 65% | $4,848.22 | $4,940.00 | $91.78 | +1.9% ± 3% | 65 ($415.29) |
| `fade_nws_edge / D0_morning` | 712 | 519 | 73% | $5,326.13 | $5,190.00 | -$136.13 | -2.6% ± 2% | 48 ($346.97) |
| `fav95_nonweather / nonweather` | 593 | 563 | 95% | $5,767.65 | $5,630.00 | -$137.65 | -2.4% ± 1% | 257 ($2,508.85) |
| `gas_longshot_yes / nonweather` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 21 ($22.96) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 24 | 23 | 96% | $213.93 | $230.00 | $16.07 | +7.5% ± 93% | 4 ($38.26) |
| `live_likely_yes / D0_live` | 46 | 18 | 39% | $186.98 | $180.00 | -$6.98 | -3.7% ± 50% | 2 ($9.18) |
| `longshot_no / D-1_evening` | 929 | 900 | 97% | $9,066.99 | $9,000.00 | -$66.99 | -0.7% ± 1% | 102 ($994.55) |
| `longshot_no / D0_morning` | 609 | 594 | 98% | $5,936.01 | $5,940.00 | $3.99 | +0.1% ± 1% | 43 ($416.77) |
| `market_favorite / D-1_evening` | 901 | 506 | 56% | $5,032.76 | $5,060.00 | $27.24 | +0.5% ± 3% | 73 ($393.92) |
| `market_favorite / D0_morning` | 879 | 606 | 69% | $6,232.68 | $6,060.00 | -$172.68 | -2.8% ± 2% | 52 ($364.82) |
| `market_safe_no / D-1_evening` | 820 | 771 | 94% | $7,772.14 | $7,710.00 | -$62.14 | -0.8% ± 1% | 70 ($660.76) |
| `market_safe_no / D0_morning` | 622 | 566 | 91% | $5,889.44 | $5,660.00 | -$229.44 | -3.9% ± 1% | 34 ($320.09) |
| `market_safe_no_97 / D-1_evening` | 995 | 973 | 98% | $9,800.33 | $9,730.00 | -$70.33 | -0.7% ± 0% | 73 ($719.11) |
| `market_safe_no_97 / D0_morning` | 673 | 661 | 98% | $6,630.10 | $6,610.00 | -$20.10 | -0.3% ± 1% | 28 ($275.68) |
| `nws_edge / D-1_evening` | 890 | 280 | 31% | $3,493.61 | $2,800.00 | -$693.61 | -19.9% ± 7% | 73 ($277.73) |
| `nws_edge / D0_morning` | 922 | 198 | 21% | $2,622.69 | $1,980.00 | -$642.69 | -24.5% ± 4% | 59 ($182.11) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | Financials | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $21.74 | $20.92 | -$52.87 | -$50.14 | -$31.60 | $87.71 | $11.18 | -$32.28 | - | $2.92 | - | - | - | - | - | - | - | $15.12 | $36.01 | $10.52 | -$4.41 | -$50.42 | $29.18 | $6.31 | -$45.87 | -$66.14 | -$6.42 | -$103.10 | -$25.10 | $35.01 | $6.62 | $39.67 |
| `market_safe_no` | $6.36 | -$84.57 | $8.37 | $11.25 | -$9.52 | $11.08 | $11.54 | -$37.93 | - | $2.31 | - | - | - | - | - | - | - | -$7.55 | $19.47 | -$9.35 | $3.87 | -$10.39 | -$23.66 | -$50.82 | -$5.71 | -$16.55 | $15.13 | -$74.35 | -$69.46 | $10.50 | $26.91 | -$18.51 |
| `market_safe_no_97` | $9.72 | -$1.36 | -$8.39 | $0.62 | -$9.47 | $10.62 | -$7.40 | $2.78 | - | $0.35 | - | - | - | - | - | - | - | -$11.63 | $8.73 | -$40.10 | $9.27 | -$19.11 | -$18.48 | -$38.30 | $7.65 | $9.90 | $10.62 | -$8.21 | -$8.66 | $9.54 | -$1.63 | $2.51 |
| `longshot_no` | $6.16 | -$12.21 | -$4.77 | $17.36 | -$20.57 | $17.60 | $6.07 | $11.77 | - | -$4.54 | - | - | - | - | - | - | - | -$17.46 | $14.99 | -$37.68 | $5.64 | $4.74 | $7.83 | -$41.32 | $12.27 | $3.88 | $9.47 | -$22.13 | -$25.27 | $6.49 | $4.28 | -$5.60 |
| `nws_edge` | -$71.94 | $8.99 | -$39.27 | -$12.39 | -$30.20 | -$95.59 | -$34.73 | -$54.73 | - | -$37.81 | - | - | - | - | - | - | - | -$90.73 | -$116.11 | -$0.27 | -$53.59 | -$31.02 | -$83.56 | -$72.49 | -$16.69 | -$18.57 | -$102.70 | $0.16 | -$94.70 | -$121.94 | -$23.60 | -$142.82 |
| `blend_edge` | -$54.11 | -$73.90 | -$41.61 | -$8.14 | -$5.92 | -$51.82 | -$100.68 | -$30.90 | - | -$60.57 | - | - | - | - | - | - | - | -$83.89 | -$114.20 | -$29.79 | -$55.59 | $27.00 | -$106.37 | -$70.46 | -$27.68 | $18.37 | -$55.32 | $8.38 | -$119.25 | -$96.13 | -$34.19 | -$122.87 |
| `blend_obs_edge` | -$57.41 | -$73.35 | -$35.95 | -$9.73 | $1.88 | -$51.77 | -$103.49 | -$33.43 | - | -$57.73 | - | - | - | - | - | - | - | -$82.94 | -$117.37 | -$29.39 | -$45.92 | $28.66 | -$92.08 | -$70.18 | -$31.18 | $12.44 | -$51.23 | $18.56 | -$121.30 | -$107.02 | -$33.86 | -$114.11 |
| `blend_safe_no` | $1.03 | -$17.23 | $1.39 | - | -$7.95 | $0.73 | -$5.23 | -$4.39 | - | -$16.05 | - | - | - | - | - | - | - | - | $0.74 | -$6.27 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.83 | -$12.98 | $1.39 | $0.27 | $0.27 |
| `blend_maker` | -$23.51 | -$53.62 | $16.66 | $29.18 | -$25.31 | -$9.64 | -$54.86 | -$18.07 | - | $1.67 | - | - | - | - | - | - | - | -$11.05 | -$35.06 | -$41.68 | -$48.92 | $24.23 | -$57.49 | -$54.14 | -$31.84 | $14.43 | -$7.39 | -$0.76 | $8.89 | -$50.11 | -$2.61 | -$13.53 |
| `calib_edge` | -$49.19 | -$39.63 | -$34.15 | $8.29 | -$1.22 | -$53.80 | -$76.67 | -$21.78 | - | -$20.59 | - | - | - | - | - | - | - | -$39.59 | -$105.46 | -$38.37 | -$46.76 | $17.89 | -$71.87 | -$60.08 | -$40.22 | $59.40 | -$45.97 | $34.90 | -$102.02 | -$81.95 | -$10.00 | -$84.80 |
| `fade_nws_edge` | $4.40 | -$52.39 | -$3.08 | -$37.86 | -$22.70 | $40.94 | -$13.12 | -$3.73 | - | -$2.46 | - | - | - | - | - | - | - | $10.73 | $78.20 | -$43.74 | $10.59 | -$49.19 | $34.61 | $13.96 | -$43.02 | -$39.90 | $24.04 | -$58.94 | $25.62 | $68.96 | -$37.25 | $50.98 |
| `fade_blend_edge` | -$3.21 | $24.89 | -$4.58 | -$46.43 | -$37.19 | $4.21 | $35.40 | -$22.74 | - | $9.79 | - | - | - | - | - | - | - | $9.75 | $74.56 | -$14.86 | $18.50 | -$84.35 | $58.91 | $22.22 | -$27.06 | -$72.84 | -$14.83 | -$49.14 | $51.87 | $48.38 | -$21.34 | $47.79 |
| `live_dead_no` | $0.65 | - | - | - | - | - | $0.37 | - | - | $1.69 | - | - | - | - | - | - | - | - | - | -$7.27 | - | $0.74 | $13.67 | $0.73 | $1.41 | - | $2.79 | - | - | - | $0.55 | $0.74 |
| `live_likely_yes` | $1.12 | -$12.56 | - | - | $0.82 | - | $0.07 | $2.84 | - | $1.00 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | -$6.04 | $12.75 | $3.31 | $1.49 | $0.92 | $1.31 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `fav95_nonweather` | - | - | - | - | - | - | - | - | -$137.65 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `gas_longshot_yes` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1905 | $11,738.70 | $285.48 | $739.95 (1803 bets) | 63% | 62% | - | 8.7% |
| `market_safe_no` | 1546 | $14,575.80 | $66.63 | $458.00 (1463 bets) | 95% | 93% | - | 3.6% |
| `market_safe_no_97` | 1769 | $17,395.80 | $29.42 | $275.50 | 99% | 98% | - | 1.8% |
| `longshot_no` | 1683 | $16,375.60 | $38.72 | $252.25 | 98% | 97% | - | 1.8% |
| `nws_edge` | 1944 | $6,330.00 | $246.14 | $473.00 (1835 bets) | 34% | 26% | 70% | 11.4% |
| `blend_edge` | 1883 | $5,828.70 | $231.74 | $432.60 (1774 bets) | 32% | 25% | 60% | 11.4% |
| `blend_obs_edge` | 1849 | $5,799.50 | $230.78 | $430.50 (1740 bets) | 33% | 25% | 58% | 11.4% |
| `blend_safe_no` | 72 | $630.70 | $4.77 | $24.25 (59 bets) | 88% | 79% | 98% | 4.6% |
| `blend_maker` | 902 | $2,878.50 | $33.70 | -$303.55 | 32% | 27% | 65% | -9.4% |
| `calib_edge` | 1593 | $4,274.70 | $180.98 | $297.15 | 28% | 22% | 40% | 11.2% |
| `fade_nws_edge` | 1582 | $10,727.20 | $209.41 | $447.30 | 69% | 69% | 27% | 6.1% |
| `fade_blend_edge` | 1591 | $11,227.70 | $195.89 | $410.35 | 72% | 72% | 38% | 5.4% |
| `live_dead_no` | 28 | $250.80 | $1.39 | $30.25 | 90% | 96% | 100% | 12.6% |
| `live_likely_yes` | 48 | $193.20 | $2.96 | $11.35 (45 bets) | 41% | 39% | - | 7.4% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |
| `fav95_nonweather` | 850 | $8,255.20 | $21.30 | $655.85 | 97% | 95% | - | 8.2% |
| `gas_longshot_yes` | 21 | $21.50 | $1.46 | $10.10 | 11% | - | - | 53.8% |

Maker orders: 1854 placed, 902 filled, 943 expired unfilled, 9 still resting (fill rate 49% of decided orders).

## Bias correction by station

Average correction added to the blend's forecasts for each settlement station, in °F (+ means the forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model forecasts against the NWS climate report and keeps learning from each settled day.

| Station | High, day before | High, morning of | Low, day before | Low, morning of |
| :--- | ---: | ---: | ---: | ---: |
| NYC | +1.2 | +1.5 | +1.9 | +1.3 |
| CHI | +1.1 | +0.9 | -0.0 | -0.6 |
| MIA | +1.3 | +0.5 | +0.9 | +0.5 |
| AUS | +1.6 | +1.5 | -3.3 | -4.3 |
| DEN | +1.3 | +1.7 | -1.9 | -3.1 |
| LAX | +0.7 | +0.9 | +2.7 | +2.7 |
| PHL | +1.8 | +1.1 | +1.0 | +0.2 |
| HOU | +1.3 | +0.9 | +0.0 | +0.5 |
| DAL | +2.4 | +2.0 | +0.0 | -0.4 |
| PHX | +1.4 | +1.0 | +4.0 | +3.6 |
| SAN | +0.3 | +0.1 | -0.0 | -0.7 |
| SEA | +1.7 | +1.7 | +0.2 | +0.5 |
| SFO | +0.8 | +0.3 | +0.6 | +0.3 |
| ATL | +1.7 | +1.7 | +0.3 | +0.1 |
| BOS | +1.5 | +1.2 | +1.0 | +0.8 |
| DCA | +1.5 | +1.3 | +1.0 | +0.4 |
| LAS | +0.4 | +0.2 | +2.1 | +1.5 |
| MSP | +1.9 | +1.3 | +0.6 | +0.4 |
| MSY | +1.4 | +1.6 | -0.8 | -1.0 |
| OKC | +1.0 | +0.9 | -2.1 | -2.7 |
| SAT | +1.5 | +1.5 | -0.9 | -1.7 |
| EWR | +1.7 | +1.4 | +0.5 | +0.3 |
| SDF | +1.5 | +1.1 | +0.0 | -0.7 |
| TTN | +1.6 | +1.1 | -0.6 | -0.3 |

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

| Source | Window | Days | Avg miss °F | Bias °F (+ = ran cold) | Within 1°F |
| :--- | ---: | ---: | ---: | ---: | ---: |
| market (price-implied) | D-1_evening | 922 | 1.16 | -0.08 | 55% |
| blend_edge (bias-corrected) | D-1_evening | 922 | 1.72 | -0.13 | 39% |
| nws_hourly | D-1_evening | 922 | 1.96 | -0.06 | 16% |
| om_nbm | D-1_evening | 922 | 2.13 | -0.07 | 29% |
| nws_grid | D-1_evening | 922 | 2.36 | -0.15 | 16% |
| nws_text | D-1_evening | 922 | 2.36 | -0.14 | 16% |
| om_icon | D-1_evening | 922 | 2.37 | +0.30 | 26% |
| nws_edge (bias-corrected) | D-1_evening | 922 | 2.41 | +0.16 | 31% |
| om_hrrr | D-1_evening | 922 | 2.74 | +0.93 | 23% |
| om_best | D-1_evening | 922 | 2.74 | +0.93 | 23% |
| om_gfs | D-1_evening | 922 | 2.74 | +0.93 | 23% |
| om_ecmwf | D-1_evening | 922 | 3.01 | +0.63 | 19% |
| om_gem | D-1_evening | 922 | 3.66 | +2.50 | 20% |
| market (price-implied) | D0_morning | 956 | 0.90 | +0.06 | 70% |
| blend_edge (bias-corrected) | D0_morning | 956 | 1.52 | +0.06 | 45% |
| om_nbm | D0_morning | 956 | 1.99 | -0.48 | 35% |
| om_icon | D0_morning | 956 | 2.13 | +0.25 | 28% |
| om_best | D0_morning | 956 | 2.17 | +0.69 | 29% |
| om_gfs | D0_morning | 956 | 2.17 | +0.69 | 29% |
| om_hrrr | D0_morning | 956 | 2.17 | +0.69 | 29% |
| nws_text | D0_morning | 956 | 2.35 | -0.08 | 19% |
| nws_grid | D0_morning | 956 | 2.35 | -0.08 | 19% |
| nws_edge (bias-corrected) | D0_morning | 956 | 2.38 | +0.18 | 33% |
| om_ecmwf | D0_morning | 956 | 2.87 | +0.33 | 21% |
| om_gem | D0_morning | 956 | 3.31 | +2.31 | 22% |

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

| Strategy | Window | Buckets | Model Brier | Market Brier | Better |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `blend_edge` | D-1_evening | 5406 | 0.1223 | 0.0934 | market |
| `blend_edge` | D0_morning | 5610 | 0.1149 | 0.0657 | market |
| `blend_maker` | D-1_evening | 5322 | 0.1209 | 0.0937 | market |
| `blend_maker` | D0_morning | 5322 | 0.1064 | 0.0662 | market |
| `blend_obs_edge` | D-1_evening | 5406 | 0.1223 | 0.0934 | market |
| `blend_obs_edge` | D0_morning | 5610 | 0.1070 | 0.0657 | market |
| `blend_safe_no` | D-1_evening | 5406 | 0.1223 | 0.0934 | market |
| `blend_safe_no` | D0_morning | 5610 | 0.1070 | 0.0657 | market |
| `calib_edge` | D-1_evening | 5040 | 0.1024 | 0.0938 | market |
| `calib_edge` | D0_morning | 5322 | 0.0779 | 0.0661 | market |
| `fade_blend_edge` | D-1_evening | 5040 | 0.1207 | 0.0938 | market |
| `fade_blend_edge` | D0_morning | 5322 | 0.1143 | 0.0661 | market |
| `fade_nws_edge` | D-1_evening | 5040 | 0.1383 | 0.0938 | market |
| `fade_nws_edge` | D0_morning | 5322 | 0.1362 | 0.0661 | market |
| `nws_edge` | D-1_evening | 5406 | 0.1386 | 0.0934 | market |
| `nws_edge` | D0_morning | 5610 | 0.1354 | 0.0657 | market |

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
| kalshi | 21 | 2026-12-31 | 35526 |
| forecasts | 21 | 2026-12-31 | 4434 |
| obs | 21 | 2026-12-31 | 360 |

Kalshi temperature series seen: 134. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTTPA, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWPB, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTTPA, KXLOWTVABB, KXLOWTVHHH, KXLOWTWPB, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8730. Settled Kalshi markets stored: 9485.
