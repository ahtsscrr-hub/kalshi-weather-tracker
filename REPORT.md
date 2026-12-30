# Kalshi weather paper-trading report
_Updated 2026-12-30 12:46 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**Most convincing so far: `fav95_nonweather`**, $7.82 on $3,442.18 put in across 354 settled bets (+0.2% ± 1%), not yet distinguishable from breaking even. Outside weather: in Companies, Elections and Financials markets scheduled to close within 24 hours, buy whichever side is offered at 95-99c (backtest idea). By-category results are in the "Net by city" table.

_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1625 | 1012 | 62% | $10,296.22 | $10,120.00 | -$176.22 | -1.7% ± 2% | 175 ($1,061.11) |
| `market_safe_no` | 1328 | 1229 | 93% | $12,584.61 | $12,290.00 | -$294.61 | -2.3% ± 1% | 136 ($1,284.10) |
| `market_safe_no_97` | 1536 | 1505 | 98% | $15,128.52 | $15,050.00 | -$78.52 | -0.5% ± 0% | 156 ($1,538.49) |
| `longshot_no` | 1350 | 1311 | 97% | $13,169.74 | $13,110.00 | -$59.74 | -0.5% ± 0% | 221 ($2,155.12) |
| `nws_edge` | 1654 | 434 | 26% | $5,523.84 | $4,340.00 | -$1,183.84 | -21.4% ± 4% | 178 ($647.11) |
| `blend_edge` | 1605 | 399 | 25% | $5,124.85 | $3,990.00 | -$1,134.85 | -22.1% ± 7% | 171 ($581.45) |
| `blend_obs_edge` | 1575 | 398 | 25% | $5,084.26 | $3,980.00 | -$1,104.26 | -21.7% ± 7% | 168 ($598.94) |
| `blend_safe_no` | 61 | 48 | 79% | $539.65 | $480.00 | -$59.65 | -11.1% ± 8% | 9 ($77.12) |
| `blend_maker` | 769 | 207 | 27% | $2,447.71 | $2,070.00 | -$377.71 | -15.4% ± 5% | 74 ($278.01) |
| `calib_edge` | 1342 | 291 | 22% | $3,690.12 | $2,910.00 | -$780.12 | -21.1% ± 9% | 152 ($477.27) |
| `fade_nws_edge` | 1329 | 917 | 69% | $9,257.72 | $9,170.00 | -$87.72 | -0.9% ± 2% | 156 ($1,032.71) |
| `fade_blend_edge` | 1346 | 968 | 72% | $9,729.61 | $9,680.00 | -$49.61 | -0.5% ± 2% | 152 ($1,052.07) |
| `live_dead_no` | 20 | 19 | 95% | $177.29 | $190.00 | $12.71 | +7.2% ± 111% | 4 ($36.93) |
| `live_likely_yes` | 43 | 18 | 42% | $179.90 | $180.00 | $0.10 | +0.1% ± 54% | 2 ($0.22) |
| `ladder_arb` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `fav95_nonweather` | 354 | 345 | 97% | $3,442.18 | $3,450.00 | $7.82 | +0.2% ± 1% | 15 ($145.97) |
| `gas_longshot_yes` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 21 ($22.96) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 779 | 241 | 31% | $3,007.49 | $2,410.00 | -$597.49 | -19.9% ± 8% | 100 ($397.20) |
| `blend_edge / D0_morning` | 826 | 158 | 19% | $2,117.36 | $1,580.00 | -$537.36 | -25.4% ± 12% | 71 ($184.25) |
| `blend_maker / D-1_evening` | 273 | 103 | 38% | $1,150.48 | $1,030.00 | -$120.48 | -10.5% ± 7% | 33 ($145.06) |
| `blend_maker / D0_morning` | 496 | 104 | 21% | $1,297.23 | $1,040.00 | -$257.23 | -19.8% ± 7% | 41 ($132.95) |
| `blend_obs_edge / D-1_evening` | 779 | 241 | 31% | $3,007.49 | $2,410.00 | -$597.49 | -19.9% ± 8% | 100 ($397.20) |
| `blend_obs_edge / D0_morning` | 796 | 157 | 20% | $2,076.77 | $1,570.00 | -$506.77 | -24.4% ± 12% | 68 ($201.74) |
| `blend_safe_no / D-1_evening` | 35 | 28 | 80% | $321.49 | $280.00 | -$41.49 | -12.9% ± 7% | 4 ($33.12) |
| `blend_safe_no / D0_morning` | 26 | 20 | 77% | $218.16 | $200.00 | -$18.16 | -8.3% ± 17% | 5 ($44.00) |
| `calib_edge / D-1_evening` | 634 | 169 | 27% | $2,104.39 | $1,690.00 | -$414.39 | -19.7% ± 10% | 89 ($342.23) |
| `calib_edge / D0_morning` | 708 | 122 | 17% | $1,585.73 | $1,220.00 | -$365.73 | -23.1% ± 14% | 63 ($135.04) |
| `fade_blend_edge / D-1_evening` | 699 | 472 | 68% | $4,681.17 | $4,720.00 | $38.83 | +0.8% ± 3% | 98 ($647.19) |
| `fade_blend_edge / D0_morning` | 647 | 496 | 77% | $5,048.44 | $4,960.00 | -$88.44 | -1.8% ± 2% | 54 ($404.88) |
| `fade_nws_edge / D-1_evening` | 682 | 445 | 65% | $4,403.11 | $4,450.00 | $46.89 | +1.1% ± 3% | 97 ($604.95) |
| `fade_nws_edge / D0_morning` | 647 | 472 | 73% | $4,854.61 | $4,720.00 | -$134.61 | -2.8% ± 3% | 59 ($427.76) |
| `fav95_nonweather / nonweather` | 354 | 345 | 97% | $3,442.18 | $3,450.00 | $7.82 | +0.2% ± 1% | 15 ($145.97) |
| `gas_longshot_yes / nonweather` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 21 ($22.96) |
| `ladder_arb / ladder` | 54 | 13 | 24% | $129.56 | $130.00 | $0.44 | +0.3% ± 19% | 0 ($0.00) |
| `live_dead_no / D0_live` | 20 | 19 | 95% | $177.29 | $190.00 | $12.71 | +7.2% ± 111% | 4 ($36.93) |
| `live_likely_yes / D0_live` | 43 | 18 | 42% | $179.90 | $180.00 | $0.10 | +0.1% ± 54% | 2 ($0.22) |
| `longshot_no / D-1_evening` | 810 | 785 | 97% | $7,904.53 | $7,850.00 | -$54.53 | -0.7% ± 1% | 159 ($1,552.58) |
| `longshot_no / D0_morning` | 540 | 526 | 97% | $5,265.21 | $5,260.00 | -$5.21 | -0.1% ± 1% | 62 ($602.54) |
| `market_favorite / D-1_evening` | 822 | 460 | 56% | $4,593.89 | $4,600.00 | $6.11 | +0.1% ± 3% | 104 ($583.03) |
| `market_favorite / D0_morning` | 803 | 552 | 69% | $5,702.33 | $5,520.00 | -$182.33 | -3.2% ± 3% | 71 ($478.08) |
| `market_safe_no / D-1_evening` | 753 | 708 | 94% | $7,138.68 | $7,080.00 | -$58.68 | -0.8% ± 1% | 90 ($851.83) |
| `market_safe_no / D0_morning` | 575 | 521 | 91% | $5,445.93 | $5,210.00 | -$235.93 | -4.3% ± 1% | 46 ($432.27) |
| `market_safe_no_97 / D-1_evening` | 908 | 889 | 98% | $8,942.12 | $8,890.00 | -$52.12 | -0.6% ± 0% | 116 ($1,143.98) |
| `market_safe_no_97 / D0_morning` | 628 | 616 | 98% | $6,186.40 | $6,160.00 | -$26.40 | -0.4% ± 1% | 40 ($394.51) |
| `nws_edge / D-1_evening` | 811 | 254 | 31% | $3,143.00 | $2,540.00 | -$603.00 | -19.2% ± 8% | 104 ($427.50) |
| `nws_edge / D0_morning` | 843 | 180 | 21% | $2,380.84 | $1,800.00 | -$580.84 | -24.4% ± 4% | 74 ($219.61) |

## Net by city

| Strategy | ATL | AUS | BOS | CHI | DAL | DCA | DEN | EWR | Financials | HOU | KXHIGHDEN | KXHIGHTSATX | KXHIGHTTTN | KXLOWTATL | KXLOWTBOS | KXLOWTEWR | KXLOWTSAN | LAS | LAX | MIA | MSP | MSY | NYC | OKC | PHL | PHX | SAN | SAT | SDF | SEA | SFO | TTN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | $32.58 | $36.18 | -$30.87 | -$50.60 | -$40.02 | $75.39 | $2.90 | -$36.56 | - | -$9.75 | - | - | - | - | - | - | - | $31.67 | $34.05 | $4.21 | -$9.45 | -$52.77 | $64.73 | $0.76 | -$72.50 | -$53.43 | -$19.33 | -$109.83 | -$28.45 | $36.72 | -$7.58 | $25.73 |
| `market_safe_no` | $0.70 | -$86.33 | $6.24 | $8.68 | -$11.92 | $9.32 | $9.97 | -$40.14 | - | $9.26 | - | - | - | - | - | - | - | $1.80 | $17.80 | -$13.90 | $0.83 | -$3.36 | -$8.55 | -$53.40 | -$7.74 | -$18.41 | $11.96 | -$76.66 | -$63.45 | $9.10 | $25.98 | -$22.39 |
| `market_safe_no_97` | $8.73 | -$1.72 | -$9.02 | -$0.64 | -$10.46 | $10.08 | -$8.21 | $1.52 | - | $9.00 | - | - | - | - | - | - | - | -$1.90 | $8.28 | -$40.64 | $8.19 | -$19.65 | -$9.83 | -$39.20 | $7.11 | $9.54 | $10.17 | -$9.56 | -$8.84 | $9.09 | -$2.17 | $1.61 |
| `longshot_no` | $4.61 | -$14.33 | -$6.23 | $15.27 | -$23.69 | $16.69 | $4.70 | $10.14 | - | $2.90 | - | - | - | - | - | - | - | $1.62 | $13.71 | -$41.00 | $3.54 | $2.81 | $13.33 | -$43.52 | $10.53 | $2.59 | $7.62 | -$25.52 | -$17.02 | $4.64 | $3.74 | -$6.87 |
| `nws_edge` | -$76.80 | $4.86 | -$25.82 | -$7.12 | -$22.48 | -$81.35 | -$35.42 | -$42.15 | - | -$20.19 | - | - | - | - | - | - | - | -$104.61 | -$101.75 | $2.66 | -$44.42 | -$20.44 | -$103.59 | -$60.69 | $14.59 | -$29.63 | -$85.32 | $3.53 | -$90.64 | -$120.12 | -$6.54 | -$130.40 |
| `blend_edge` | -$56.91 | -$61.60 | -$51.33 | -$2.86 | $6.42 | -$47.03 | -$100.93 | -$23.12 | - | -$42.95 | - | - | - | - | - | - | - | -$102.48 | -$102.39 | -$14.81 | -$48.44 | $15.59 | -$99.74 | -$65.81 | -$2.16 | $7.31 | -$37.94 | $22.64 | -$104.34 | -$94.36 | -$17.13 | -$110.48 |
| `blend_obs_edge` | -$60.21 | -$61.16 | -$51.01 | -$4.45 | $14.33 | -$41.71 | -$103.74 | -$23.86 | - | -$40.11 | - | - | - | - | - | - | - | -$101.53 | -$104.50 | -$14.41 | -$38.77 | $17.14 | -$94.54 | -$66.58 | -$5.66 | $1.38 | -$33.85 | $32.82 | -$106.17 | -$99.15 | -$16.80 | -$101.72 |
| `blend_safe_no` | $1.03 | -$17.23 | $1.39 | - | -$7.95 | $0.73 | -$5.23 | -$4.39 | - | -$16.05 | - | - | - | - | - | - | - | - | $0.74 | -$6.27 | $1.20 | - | -$0.56 | $2.52 | $0.64 | - | - | $0.83 | -$12.98 | $1.39 | $0.27 | $0.27 |
| `blend_maker` | -$27.23 | -$43.10 | $16.66 | $36.00 | -$22.44 | -$13.96 | -$42.23 | -$13.31 | - | $9.37 | - | - | - | - | - | - | - | -$16.59 | -$30.90 | -$33.38 | -$44.35 | $17.88 | -$64.93 | -$49.47 | -$12.84 | $8.18 | -$5.46 | -$6.90 | $16.14 | -$49.51 | $2.74 | -$8.08 |
| `calib_edge` | -$51.99 | -$39.32 | -$39.54 | $13.57 | $16.65 | -$49.01 | -$76.92 | -$15.76 | - | -$2.97 | - | - | - | - | - | - | - | -$58.18 | -$92.59 | -$25.69 | -$39.61 | $10.86 | -$73.25 | -$57.75 | -$20.08 | $48.34 | -$28.59 | $42.62 | -$88.18 | -$74.93 | $7.06 | -$84.86 |
| `fade_nws_edge` | $15.24 | -$40.45 | -$13.19 | -$38.32 | -$24.78 | $32.55 | -$10.76 | -$13.03 | - | -$15.13 | - | - | - | - | - | - | - | $27.28 | $66.14 | -$40.55 | $5.55 | -$51.54 | $58.90 | $8.41 | -$69.65 | -$27.19 | $11.13 | -$56.07 | $23.05 | $70.67 | -$51.45 | $45.47 |
| `fade_blend_edge` | $4.78 | $19.00 | $9.13 | -$47.53 | -$44.11 | $3.06 | $37.40 | -$26.49 | - | -$2.88 | - | - | - | - | - | - | - | $31.07 | $64.16 | -$24.11 | $14.19 | -$69.13 | $55.57 | $23.42 | -$48.67 | -$60.13 | -$27.74 | -$56.65 | $39.05 | $49.21 | -$35.54 | $43.33 |
| `live_dead_no` | $0.65 | - | - | - | - | - | $0.37 | - | - | - | - | - | - | - | - | - | - | - | - | -$7.27 | - | - | $13.11 | $0.73 | $1.41 | - | $2.79 | - | - | - | $0.55 | $0.37 |
| `live_likely_yes` | $1.12 | -$12.45 | - | - | $0.82 | - | $0.07 | $2.84 | - | $1.00 | - | - | - | - | - | - | - | -$6.53 | - | -$1.49 | - | $0.82 | $12.75 | $3.42 | $1.49 | $0.92 | $1.31 | -$7.76 | - | - | $1.88 | -$0.11 |
| `ladder_arb` | - | - | - | - | - | - | - | - | - | - | $0.02 | $0.01 | $0.13 | $0.06 | $0.01 | $0.01 | $0.20 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `fav95_nonweather` | - | - | - | - | - | - | - | - | $7.82 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| `gas_longshot_yes` | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## What each bet really costs

Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back after fees. A strategy only makes money if its actual win rate beats its breakeven.

| Strategy | Bets | Contract cost | Fees | Spread paid | Breakeven win rate | Actual win rate | Model's win chance | Fees+spread as % of cost |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 1800 | $11,087.10 | $270.23 | $711.10 (1698 bets) | 63% | 62% | - | 8.9% |
| `market_safe_no` | 1464 | $13,805.80 | $62.91 | $439.45 (1381 bets) | 95% | 93% | - | 3.6% |
| `market_safe_no_97` | 1692 | $16,638.90 | $28.11 | $266.35 | 99% | 98% | - | 1.8% |
| `longshot_no` | 1571 | $15,288.90 | $35.96 | $238.85 | 98% | 97% | - | 1.8% |
| `nws_edge` | 1832 | $5,939.80 | $231.15 | $446.55 (1723 bets) | 34% | 26% | 69% | 11.4% |
| `blend_edge` | 1776 | $5,487.50 | $218.80 | $411.90 (1667 bets) | 32% | 25% | 60% | 11.5% |
| `blend_obs_edge` | 1743 | $5,465.10 | $218.10 | $412.45 (1634 bets) | 33% | 25% | 58% | 11.5% |
| `blend_safe_no` | 70 | $612.10 | $4.67 | $23.85 (57 bets) | 88% | 79% | 98% | 4.7% |
| `blend_maker` | 833 | $2,654.90 | $31.17 | -$282.20 | 32% | 27% | 65% | -9.5% |
| `calib_edge` | 1494 | $3,997.40 | $169.99 | $282.55 | 28% | 22% | 40% | 11.3% |
| `fade_nws_edge` | 1485 | $10,094.50 | $195.93 | $422.90 | 69% | 69% | 27% | 6.1% |
| `fade_blend_edge` | 1498 | $10,597.50 | $184.18 | $391.40 | 72% | 72% | 38% | 5.4% |
| `live_dead_no` | 24 | $213.00 | $1.22 | $20.75 | 89% | 95% | 100% | 10.3% |
| `live_likely_yes` | 45 | $177.40 | $2.72 | $10.20 (42 bets) | 40% | 42% | - | 7.3% |
| `ladder_arb` | 54 | $126.30 | $3.26 | $10.90 | 24% | 24% | - | 11.2% |
| `fav95_nonweather` | 369 | $3,578.50 | $9.65 | $127.55 | 97% | 97% | - | 3.8% |
| `gas_longshot_yes` | 21 | $21.50 | $1.46 | $10.10 | 11% | - | - | 53.8% |

Maker orders: 1748 placed, 833 filled, 905 expired unfilled, 10 still resting (fill rate 48% of decided orders).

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
| `blend_edge` | D-1_evening | 4932 | 0.1231 | 0.0935 | market |
| `blend_edge` | D0_morning | 5136 | 0.1158 | 0.0662 | market |
| `blend_maker` | D-1_evening | 4848 | 0.1216 | 0.0937 | market |
| `blend_maker` | D0_morning | 4848 | 0.1073 | 0.0667 | market |
| `blend_obs_edge` | D-1_evening | 4932 | 0.1231 | 0.0935 | market |
| `blend_obs_edge` | D0_morning | 5136 | 0.1078 | 0.0662 | market |
| `blend_safe_no` | D-1_evening | 4932 | 0.1231 | 0.0935 | market |
| `blend_safe_no` | D0_morning | 5136 | 0.1078 | 0.0662 | market |
| `calib_edge` | D-1_evening | 4566 | 0.1027 | 0.0938 | market |
| `calib_edge` | D0_morning | 4848 | 0.0783 | 0.0666 | market |
| `fade_blend_edge` | D-1_evening | 4566 | 0.1214 | 0.0938 | market |
| `fade_blend_edge` | D0_morning | 4848 | 0.1152 | 0.0666 | market |
| `fade_nws_edge` | D-1_evening | 4566 | 0.1391 | 0.0938 | market |
| `fade_nws_edge` | D0_morning | 4848 | 0.1354 | 0.0666 | market |
| `nws_edge` | D-1_evening | 4932 | 0.1393 | 0.0935 | market |
| `nws_edge` | D0_morning | 5136 | 0.1346 | 0.0662 | market |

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
| kalshi | 20 | 2026-12-30 | 34715 |
| forecasts | 20 | 2026-12-30 | 4104 |
| obs | 20 | 2026-12-30 | 376 |

Kalshi temperature series seen: 134. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMEM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTORL, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTTPA, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWPB, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMEM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTORL, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTTPA, KXLOWTVABB, KXLOWTVHHH, KXLOWTWPB, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

Voided paper decisions (made by a rule later found buggy, excluded from all scoring): 5. Reasons: LIKELY flag within 1 degree of bracket edge (rule tightened 2026-12-11). See data/voided.json.

CLI reports stored: 8704. Settled Kalshi markets stored: 8556.
