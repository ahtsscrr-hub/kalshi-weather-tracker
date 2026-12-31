# Kalshi weather paper-trading report
_Updated 2026-12-31 13:17 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `ladder_arb`**, $0.44 on $129.56 put in across 54 settled bets (+0.3% ± 19%), not yet distinguishable from breaking even. Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1720 | 1070 | 62% | $10,886.82 | $10,700.00 | -$186.82 | -1.7% ± 2% | 185 ($1,137.36) |
| `market_safe_no` | 1408 | 1305 | 93% | $13,337.91 | $13,050.00 | -$287.91 | -2.2% ± 1% | 138 ($1,304.52) |
| `market_safe_no_97` | 1611 | 1578 | 98% | $15,868.44 | $15,780.00 | -$88.44 | -0.6% ± 0% | 158 ($1,556.78) |
| `longshot_no` | 1466 | 1423 | 97% | $14,297.77 | $14,230.00 | -$67.77 | -0.5% ± 0% | 217 ($2,116.55) |
| `nws_edge` | 1750 | 464 | 27% | $5,887.49 | $4,640.00 | -$1,247.49 | -21.2% ± 4% | 194 ($688.65) |
| `blend_edge` | 1698 | 422 | 25% | $5,430.32 | $4,220.00 | -$1,210.32 | -22.3% ± 7% | 185 ($630.12) |
| `blend_obs_edge` | 1666 | 421 | 25% | $5,400.12 | $4,210.00 | -$1,190.12 | -22.0% ± 7% | 183 ($630.16) |
| `blend_safe_no` | 61 | 48 | 79% | $539.65 | $480.00 | -$59.65 | -11.1% ± 8% | 11 ($95.82) |
| `blend_maker` | 809 | 217 | 27% | $2,584.76 | $2,170.00 | -$414.76 | -16.0% ± 5% | 103 ($346.07) |
| `calib_edge` | 1426 | 312 | 22% | $3,958.16 | $3,120.00 | -$838.16 | -21.2% ± 8% | 167 ($497.52) |
| `fade_nws_edge` | 1415 | 973 | 69% | $9,821.91 | $9,730.00 | -$91.91 | -0.9% ± 2% | 167 ($1,114.70) |
| `fade_blend_edge` | 1431 | 1030 | 72% | $10,336.29 | $10,300.00 | -$36.29 | -0.4% ± 2% | 160 ($1,087.30) |
| `live_dead_no` | 23 | 22 | 96% | $204.49 | $220.00 | $15.51 | +7.6% ± 97% | 5 ($47.70) |
| `live_likely_yes` | 45 | 18 | 40% | $180.12 | $180.00 | -$0.12 | -0.1% ± 51% | 3 ($16.04) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `fav95_nonweather` | 593 | 563 | 95% | $5,767.65 | $5,630.00 | -$137.65 | -2.4% ± 1% | 250 ($2,440.86) |
| `gas_longshot_yes` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 21 ($22.96) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 825 | 255 | 31% | $3,181.91 | $2,550.00 | -$631.91 | -19.9% ± 7% | 98 ($435.28) |
| `blend_edge / D0_morning` | 873 | 167 | 19% | $2,248.41 | $1,670.00 | -$578.41 | -25.7% ± 11% | 87 ($194.84) |
| `blend_maker / D-1_evening` | 288 | 107 | 37% | $1,214.58 | $1,070.00 | -$144.58 | -11.9% ± 7% | 40 ($188.15) |
| `blend_maker / D0_morning` | 521 | 110 | 21% | $1,370.18 | $1,100.00 | -$270.18 | -19.7% ± 7% | 63 ($157.92) |
| `blend_obs_edge / D-1_evening` | 825 | 255 | 31% | $3,181.91 | $2,550.00 | -$631.91 | -19.9% ± 7% | 98 ($435.28) |
| `blend_obs_edge / D0_morning` | 841 | 166 | 20% | $2,218.21 | $1,660.00 | -$558.21 | -25.2% ± 12% | 85 ($194.88) |
| `blend_safe_no / D-1_evening` | 35 | 28 | 80% | $321.49 | $280.00 | -$41.49 | -12.9% ± 7% | 6 ($51.82) |
| `blend_safe_no / D0_morning` | 26 | 20 | 77% | $218.16 | $200.00 | -$18.16 | -8.3% ± 17% | 5 ($44.00) |
| `calib_edge / D-1_evening` | 677 | 183 | 27% | $2,280.65 | $1,830.00 | -$450.65 | -19.8% ± 9% | 85 ($342.76) |
| `calib_edge / D0_morning` | 749 | 129 | 17% | $1,677.51 | $1,290.00 | -$387.51 | -23.1% ± 13% | 82 ($154.76) |
| `fade_blend_edge / D-1_evening` | 745 | 504 | 68% | $4,993.59 | $5,040.00 | $46.41 | +0.9% ± 3% | 96 ($588.21) |
| `fade_blend_edge / D0_morning` | 686 | 526 | 77% | $5,342.70 | $5,260.00 | -$82.70 | -1.5% ± 2% | 64 ($499.09) |
| `fade_nws_edge / D-1_evening` | 727 | 472 | 65% | $4,669.33 | $4,720.00 | $50.67 | +1.1% ± 3% | 95 ($594.18) |
| `fade_nws_edge / D0_morning` | 688 | 501 | 73% | $5,152.58 | $5,010.00 | -$142.58 | -2.8% ± 2% | 72 ($520.52) |
| `fav95_nonweather / nonweather` | 593 | 563 | 95% | $5,767.65 | $5,630.00 | -$137.65 | -2.4% ± 1% | 250 ($2,440.86) |
| `gas_longshot_yes / nonweather` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 21 ($22.96) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 23 | 22 | 96% | $204.49 | $220.00 | $15.51 | +7.6% ± 97% | 5 ($47.70) |
| `live_likely_yes / D0_live` | 45 | 18 | 40% | $180.12 | $180.00 | -$0.12 | -0.1% ± 51% | 3 ($16.04) |
| `longshot_no / D-1_evening` | 883 | 855 | 97% | $8,617.03 | $8,550.00 | -$67.03 | -0.8% ± 1% | 148 ($1,444.51) |
| `longshot_no / D0_morning` | 583 | 568 | 97% | $5,680.74 | $5,680.00 | -$0.74 | -0.0% ± 1% | 69 ($672.04) |
| `market_favorite / D-1_evening` | 870 | 486 | 56% | $4,858.19 | $4,860.00 | $1.81 | +0.0% ± 3% | 104 ($568.49) |
| `market_favorite / D0_morning` | 850 | 584 | 69% | $6,028.63 | $5,840.00 | -$188.63 | -3.1% ± 2% | 81 ($568.87) |
| `market_safe_no / D-1_evening` | 800 | 753 | 94% | $7,581.27 | $7,530.00 | -$51.27 | -0.7% ± 1% | 90 ($851.63) |
| `market_safe_no / D0_morning` | 608 | 552 | 91% | $5,756.64 | $5,520.00 | -$236.64 | -4.1% ± 1% | 48 ($452.89) |
| `market_safe_no_97 / D-1_evening` | 960 | 939 | 98% | $9,455.37 | $9,390.00 | -$65.37 | -0.7% ± 0% | 108 ($1,064.07) |
| `market_safe_no_97 / D0_morning` | 651 | 639 | 98% | $6,413.07 | $6,390.00 | -$23.07 | -0.4% ± 1% | 50 ($492.71) |
| `nws_edge / D-1_evening` | 859 | 272 | 32% | $3,355.08 | $2,720.00 | -$635.08 | -18.9% ± 7% | 104 ($416.26) |
| `nws_edge / D0_morning` | 891 | 192 | 22% | $2,532.41 | $1,920.00 | -$612.41 | -24.2% ± 4% | 90 ($272.39) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | Financials | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $26.89 | $15.70 | -$48.59 | -$44.88 | -$24.98 | $71.01 | $11.18 | -$38.67 | - | $1.43 | - | - | - | - | - | - | - | $15.12 | $36.01 | $3.01 | -$4.63 | -$47.53 | $43.61 | -$7.28 | -$55.81 | -$66.14 | -$6.42 | -$106.57 | -$25.44 | $35.01 | $6.62 | $24.53 |
| `market_safe_no` | $4.87 | -$84.94 | $6.70 | $10.44 | -$10.35 | $10.06 | $11.54 | -$37.93 | - | $11.77 | - | - | - | - | - | - | - | -$7.55 | $19.47 | -$11.02 | $2.39 | -$1.69 | -$25.50 | -$52.29 | -$5.71 | -$16.55 | $15.13 | -$74.72 | -$69.92 | $10.50 | $26.91 | -$19.52 |
| `market_safe_no_97` | $9.27 | -$1.45 | -$8.84 | -$0.55 | -$9.83 | $10.35 | -$7.40 | $2.42 | - | $9.36 | - | - | - | - | - | - | - | -$11.63 | $8.73 | -$40.28 | $8.91 | -$19.47 | -$19.38 | -$39.02 | $7.56 | $9.90 | $10.62 | -$8.93 | -$8.75 | $9.54 | -$1.63 | $2.06 |
| `longshot_no` | $5.15 | -$12.67 | -$5.59 | $16.19 | -$21.76 | $16.96 | $6.07 | $11.41 | - | $4.47 | - | - | - | - | - | - | - | -$17.46 | $14.99 | -$38.69 | $5.28 | $4.01 | $5.63 | -$42.97 | $12.18 | $3.88 | $9.47 | -$23.22 | -$25.82 | $6.49 | $4.28 | -$6.05 |
| `nws_edge` | -$73.84 | $22.04 | -$28.47 | -$15.30 | -$35.95 | -$80.75 | -$34.73 | -$54.19 | - | -$34.18 | - | - | - | - | - | - | - | -$90.73 | -$116.11 | $9.17 | -$51.68 | -$29.64 | -$90.44 | -$55.79 | -$5.33 | -$18.57 | -$102.70 | -$3.69 | -$87.93 | -$121.94 | -$23.60 | -$123.14 |
| `blend_edge` | -$50.24 | -$64.16 | -$36.27 | -$5.83 | -$11.67 | -$41.16 | -$100.68 | -$25.21 | - | -$56.94 | - | - | - | - | - | - | - | -$83.89 | -$114.20 | -$23.50 | -$53.68 | $15.45 | -$102.31 | -$60.91 | -$22.08 | $18.37 | -$55.32 | $10.80 | -$107.21 | -$96.13 | -$34.19 | -$109.36 |
| `blend_obs_edge` | -$53.54 | -$63.61 | -$35.95 | -$7.42 | -$3.76 | -$41.11 | -$103.49 | -$27.85 | - | -$54.10 | - | - | - | - | - | - | - | -$82.94 | -$117.37 | -$23.10 | -$44.01 | $17.11 | -$93.17 | -$61.68 | -$25.58 | $12.44 | -$51.23 | $20.98 | -$109.26 | -$107.02 | -$33.86 | -$100.60 |
| `blend_safe_no` | $1.03 | -$17.23 | $1.39 | - | -$7.95 | $0.73 | -$5.23 | -$4.39 | - | -$16.05 | - | - | - | - | - | - | - | - | $0.74 | -$6.27 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.83 | -$12.98 | $1.39 | $0.27 | $0.27 |
| `blend_maker` | -$27.23 | -$48.35 | $16.66 | $35.06 | -$29.63 | -$5.19 | -$54.86 | -$18.07 | - | $5.42 | - | - | - | - | - | - | - | -$11.05 | -$35.06 | -$37.63 | -$44.35 | $17.88 | -$60.91 | -$49.88 | -$26.69 | $14.43 | -$7.39 | -$7.41 | $20.29 | -$50.11 | -$2.61 | -$8.08 |
| `calib_edge` | -$45.32 | -$32.20 | -$28.81 | $10.60 | -$1.44 | -$43.14 | -$76.67 | -$21.78 | - | -$16.96 | - | - | - | - | - | - | - | -$39.59 | -$105.46 | -$32.08 | -$44.85 | $6.34 | -$66.99 | -$51.58 | -$34.62 | $59.40 | -$45.97 | $32.06 | -$89.98 | -$81.95 | -$10.00 | -$77.17 |
| `fade_nws_edge` | $9.55 | -$60.93 | -$12.12 | -$32.60 | -$14.58 | $28.17 | -$13.12 | -$3.82 | - | -$3.95 | - | - | - | - | - | - | - | $10.73 | $78.20 | -$51.25 | $10.37 | -$46.30 | $44.06 | $0.37 | -$52.96 | -$39.90 | $24.04 | -$52.81 | $19.39 | $68.96 | -$37.25 | $35.84 |
| `fade_blend_edge` | -$4.20 | $19.67 | -$8.59 | -$46.77 | -$29.07 | -$4.66 | $35.40 | -$26.86 | - | $8.30 | - | - | - | - | - | - | - | $9.75 | $74.56 | -$19.62 | $18.28 | -$71.41 | $57.42 | $15.38 | -$31.98 | -$72.84 | -$14.83 | -$48.85 | $40.92 | $48.38 | -$21.34 | $36.67 |
| `live_dead_no` | $0.65 | - | - | - | - | - | $0.37 | - | - | $1.69 | - | - | - | - | - | - | - | - | - | -$7.27 | - | $0.74 | $13.11 | $0.73 | $1.41 | - | $2.79 | - | - | - | $0.55 | $0.74 |
| `live_likely_yes` | $1.12 | -$12.56 | - | - | $0.82 | - | $0.07 | $2.84 | - | $1.00 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | $3.31 | $1.49 | $0.92 | $1.31 | -$7.76 | - | - | $1.88 | -$0.11 |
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
| `nws_edge` | 1944 | $6,330.00 | $246.14 | $473.00 (1835 bets) | 34% | 27% | 70% | 11.4% |
| `blend_edge` | 1883 | $5,828.70 | $231.74 | $432.60 (1774 bets) | 32% | 25% | 60% | 11.4% |
| `blend_obs_edge` | 1849 | $5,799.50 | $230.78 | $430.50 (1740 bets) | 33% | 25% | 58% | 11.4% |
| `blend_safe_no` | 72 | $630.70 | $4.77 | $24.25 (59 bets) | 88% | 79% | 98% | 4.6% |
| `blend_maker` | 900 | $2,874.20 | $33.64 | -$302.90 | 32% | 27% | 66% | -9.4% |
| `calib_edge` | 1593 | $4,274.70 | $180.98 | $297.15 | 28% | 22% | 40% | 11.2% |
| `fade_nws_edge` | 1582 | $10,727.20 | $209.41 | $447.30 | 69% | 69% | 27% | 6.1% |
| `fade_blend_edge` | 1591 | $11,227.70 | $195.89 | $410.35 | 72% | 72% | 38% | 5.4% |
| `live_dead_no` | 28 | $250.80 | $1.39 | $30.25 | 90% | 96% | 100% | 12.6% |
| `live_likely_yes` | 48 | $193.20 | $2.96 | $11.35 (45 bets) | 41% | 40% | - | 7.4% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |
| `fav95_nonweather` | 843 | $8,187.40 | $21.11 | $646.85 | 97% | 95% | - | 8.2% |
| `gas_longshot_yes` | 21 | $21.50 | $1.46 | $10.10 | 11% | - | - | 53.8% |

Maker orders: 1854 placed, 900 filled, 942 expired unfilled, 12 still resting (fill rate 49% of decided orders).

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
| `blend_edge` | D-1_evening | 5220 | 0.1227 | 0.0937 | market |
| `blend_edge` | D0_morning | 5424 | 0.1155 | 0.0662 | market |
| `blend_maker` | D-1_evening | 5136 | 0.1212 | 0.0939 | market |
| `blend_maker` | D0_morning | 5136 | 0.1070 | 0.0667 | market |
| `blend_obs_edge` | D-1_evening | 5220 | 0.1227 | 0.0937 | market |
| `blend_obs_edge` | D0_morning | 5424 | 0.1076 | 0.0662 | market |
| `blend_safe_no` | D-1_evening | 5220 | 0.1227 | 0.0937 | market |
| `blend_safe_no` | D0_morning | 5424 | 0.1076 | 0.0662 | market |
| `calib_edge` | D-1_evening | 4854 | 0.1027 | 0.0940 | market |
| `calib_edge` | D0_morning | 5136 | 0.0783 | 0.0665 | market |
| `fade_blend_edge` | D-1_evening | 4854 | 0.1211 | 0.0940 | market |
| `fade_blend_edge` | D0_morning | 5136 | 0.1149 | 0.0665 | market |
| `fade_nws_edge` | D-1_evening | 4854 | 0.1386 | 0.0940 | market |
| `fade_nws_edge` | D0_morning | 5136 | 0.1357 | 0.0665 | market |
| `nws_edge` | D-1_evening | 5220 | 0.1389 | 0.0937 | market |
| `nws_edge` | D0_morning | 5424 | 0.1349 | 0.0662 | market |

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
| kalshi | 21 | 2026-12-31 | 34706 |
| forecasts | 21 | 2026-12-31 | 4162 |
| obs | 21 | 2026-12-31 | 356 |

Kalshi temperature series seen: 134. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTTPA, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWPB, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTTPA, KXLOWTVABB, KXLOWTVHHH, KXLOWTWPB, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8728. Settled Kalshi markets stored: 9215.
