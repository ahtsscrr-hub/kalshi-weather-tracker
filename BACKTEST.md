# Kalshi price-accuracy backtest
_Updated 2026-12-18 04:05 UTC from 1467 settled markets (last 90 days, at least 100 contracts traded), using Kalshi's hourly bid/ask history._

How to read it: each row groups moments when a market's midpoint was in that price range. "Won" is how often those markets actually resolved YES. If the market were perfectly calibrated, Won would equal Price. The last columns are the profit per contract from buying at the ask (YES) or selling at the bid (buying NO), after Kalshi's taker fee. A bold flag means that edge is more than two standard errors above zero with at least 30 samples. Prices from the same market at different hours aren't independent, so treat the ± as optimistic.

## Summary by category (price 24 hours before close)

| Category | Markets | Samples at 24h | Brier score of price | Long shots (<10¢) |
| :--- | ---: | ---: | ---: | ---: |
| Climate and Weather | 1467 | 1467 | 0.0933 | 2.1% priced, 1.1% won (836) |

## Climate and Weather (1467 markets)

**1 hour before close** (1467 markets)

| Price | Samples | Avg price | Won | Won − price (pts) | Buy YES edge | Buy NO edge |  |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0-5¢ | 1194 | 0.5% | 0.0% | -0.5 ± 0.0 | -1.1¢ | -0.0¢ |  |
| 5-10¢ | 2 | 7.0% | 0.0% | -7.0 ± 0.7 | -9.0¢ | +5.1¢ |  |
| 10-20¢ | 6 | 15.2% | 0.0% | -15.2 ± 0.4 | -19.7¢ | +10.9¢ |  |
| 20-40¢ | 3 | 33.5% | 0.0% | -33.5 ± 0.6 | -44.0¢ | +23.4¢ |  |
| 40-60¢ | 3 | 51.7% | 66.7% | +15.0 ± 27.2 | +6.3¢ | -23.7¢ |  |
| 60-80¢ | 3 | 71.2% | 100.0% | +28.8 ± 0.6 | +22.4¢ | -35.6¢ |  |
| 80-90¢ | 6 | 84.7% | 100.0% | +15.3 ± 0.4 | +10.5¢ | -20.6¢ |  |
| 90-95¢ | 1 | 90.5% | 100.0% | +9.5 ± 1.0 | +5.6¢ | -13.8¢ |  |
| 95-100¢ | 249 | 99.4% | 100.0% | +0.6 ± 0.1 | +0.0¢ | -1.2¢ |  |

**6 hours before close** (1467 markets)

| Price | Samples | Avg price | Won | Won − price (pts) | Buy YES edge | Buy NO edge |  |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0-5¢ | 1183 | 0.5% | 0.1% | -0.4 ± 0.1 | -1.0¢ | -0.1¢ |  |
| 5-10¢ | 5 | 5.4% | 0.0% | -5.4 ± 0.4 | -7.2¢ | +3.7¢ |  |
| 10-20¢ | 5 | 11.4% | 0.0% | -11.4 ± 0.4 | -15.1¢ | +8.0¢ |  |
| 20-40¢ | 7 | 29.1% | 14.3% | -14.9 ± 13.2 | -20.4¢ | +9.5¢ |  |
| 40-60¢ | 16 | 47.7% | 50.0% | +2.3 ± 12.5 | -6.8¢ | -11.4¢ |  |
| 60-80¢ | 1 | 71.0% | 100.0% | +29.0 ± 1.0 | +18.9¢ | -39.6¢ |  |
| 80-90¢ | 3 | 86.7% | 100.0% | +13.3 ± 0.6 | +7.5¢ | -19.7¢ |  |
| 90-95¢ | 3 | 92.8% | 100.0% | +7.2 ± 0.6 | +2.2¢ | -12.7¢ |  |
| 95-100¢ | 244 | 99.4% | 100.0% | +0.6 ± 0.1 | +0.1¢ | -1.3¢ |  |

**24 hours before close** (1467 markets)

| Price | Samples | Avg price | Won | Won − price (pts) | Buy YES edge | Buy NO edge |  |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0-5¢ | 711 | 1.2% | 0.7% | -0.5 ± 0.3 | -1.2¢ | -0.0¢ |  |
| 5-10¢ | 125 | 7.1% | 3.2% | -3.9 ± 1.6 | -5.4¢ | +2.5¢ |  |
| 10-20¢ | 144 | 14.7% | 17.4% | +2.6 ± 3.2 | -0.1¢ | -5.2¢ |  |
| 20-40¢ | 204 | 29.8% | 29.4% | -0.4 ± 3.2 | -3.9¢ | -3.0¢ |  |
| 40-60¢ | 175 | 48.7% | 48.6% | -0.1 ± 3.8 | -4.1¢ | -3.9¢ |  |
| 60-80¢ | 96 | 68.6% | 72.9% | +4.3 ± 4.5 | +1.2¢ | -7.5¢ |  |
| 80-90¢ | 8 | 85.2% | 100.0% | +14.7 ± 0.4 | +12.2¢ | -17.5¢ |  |
| 90-95¢ | 3 | 92.8% | 100.0% | +7.2 ± 0.6 | +5.6¢ | -8.9¢ |  |
| 95-100¢ | 1 | 99.5% | 100.0% | +0.5 ± 1.0 | +0.0¢ | -1.1¢ |  |


## Weather: how accurate are prices at each local hour?

Every hourly price of every bracket, grouped by the city's local standard time and whether it's the day before or the day itself. Lower Brier = prices closer to what happened. The long-shot columns show whether brackets priced under 10¢ win less often than their price says.

| Day | Local hour | Bracket-hours | Brier score | Long shots: avg price | Long shots: won |
| :--- | ---: | ---: | ---: | ---: | ---: |
| day before | 08:00 | 180 | 0.1005 | 3.1% | 3.2% (95) |
| day before | 09:00 | 261 | 0.1017 | 3.0% | 1.5% (137) |
| day before | 10:00 | 830 | 0.1038 | 3.1% | 1.9% (422) |
| day before | 11:00 | 1441 | 0.1039 | 3.0% | 1.9% (731) |
| day before | 12:00 | 1430 | 0.1031 | 2.8% | 1.8% (726) |
| day before | 13:00 | 1450 | 0.1013 | 2.5% | 1.5% (743) |
| day before | 14:00 | 1419 | 0.1022 | 2.5% | 1.6% (731) |
| day before | 15:00 | 1410 | 0.1013 | 2.5% | 1.6% (733) |
| day before | 16:00 | 1379 | 0.1044 | 2.5% | 1.9% (702) |
| day before | 17:00 | 1399 | 0.1036 | 2.4% | 1.8% (723) |
| day before | 18:00 | 1377 | 0.1043 | 2.4% | 1.7% (700) |
| day before | 19:00 | 1463 | 0.0977 | 2.2% | 1.6% (799) |
| day before | 20:00 | 1405 | 0.1013 | 2.3% | 1.6% (742) |
| day before | 21:00 | 1386 | 0.1019 | 2.4% | 1.2% (727) |
| day before | 22:00 | 1375 | 0.1018 | 2.4% | 1.4% (728) |
| day before | 23:00 | 1352 | 0.1030 | 2.4% | 1.4% (707) |
| day of | 00:00 | 1408 | 0.0971 | 2.2% | 1.3% (770) |
| day of | 01:00 | 1466 | 0.0914 | 2.0% | 1.1% (841) |
| day of | 02:00 | 1426 | 0.0924 | 2.0% | 1.1% (820) |
| day of | 03:00 | 1430 | 0.0924 | 2.0% | 1.1% (829) |
| day of | 04:00 | 1355 | 0.0935 | 2.0% | 0.9% (773) |
| day of | 05:00 | 1339 | 0.0952 | 2.0% | 1.2% (755) |
| day of | 06:00 | 1430 | 0.0941 | 1.9% | 1.2% (816) |
| day of | 07:00 | 1456 | 0.0926 | 1.8% | 1.0% (836) |
| day of | 08:00 | 1450 | 0.0909 | 1.8% | 1.2% (841) |
| day of | 09:00 | 1453 | 0.0888 | 1.7% | 1.3% (849) |
| day of | 10:00 | 1461 | 0.0822 | 1.7% | 0.8% (874) |
| day of | 11:00 | 1454 | 0.0776 | 1.5% | 0.9% (896) |
| day of | 12:00 | 1449 | 0.0669 | 1.4% | 1.1% (945) |
| day of | 13:00 | 1456 | 0.0511 | 1.2% | 1.0% (1005) |
| day of | 14:00 | 1436 | 0.0309 | 1.0% | 0.7% (1066) |
| day of | 15:00 | 1440 | 0.0194 | 0.8% | 0.4% (1120) |
| day of | 16:00 | 1438 | 0.0088 | 0.7% | 0.2% (1154) |
| day of | 17:00 | 1373 | 0.0047 | 0.6% | 0.1% (1102) |
| day of | 18:00 | 1219 | 0.0043 | 0.6% | 0.1% (965) |
| day of | 19:00 | 1317 | 0.0040 | 0.6% | 0.1% (1068) |
| day of | 20:00 | 1349 | 0.0042 | 0.6% | 0.1% (1099) |
| day of | 21:00 | 1164 | 0.0037 | 0.5% | 0.0% (954) |
| day of | 22:00 | 1256 | 0.0025 | 0.6% | 0.0% (1040) |
| day of | 23:00 | 1373 | 0.0009 | 0.5% | 0.0% (1125) |
