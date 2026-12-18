# Kalshi price-accuracy backtest
_Updated 2026-12-18 10:26 UTC from 4386 settled markets (last 90 days, at least 100 contracts traded), using Kalshi's hourly bid/ask history._

How to read it: each row groups moments when a market's midpoint was in that price range. "Won" is how often those markets actually resolved YES. If the market were perfectly calibrated, Won would equal Price. The last columns are the profit per contract from buying at the ask (YES) or selling at the bid (buying NO), after Kalshi's taker fee. A bold flag means that edge is more than two standard errors above zero with at least 30 samples. Prices from the same market at different hours aren't independent, so treat the ± as optimistic.

## Summary by category (price 24 hours before close)

| Category | Markets | Samples at 24h | Brier score of price | Long shots (<10¢) |
| :--- | ---: | ---: | ---: | ---: |
| Climate and Weather | 4382 | 4382 | 0.1051 | 2.3% priced, 2.0% won (2244) |
| Elections | 4 | 4 | 0.0321 | 6.5% priced, 0.0% won (1) |

## Climate and Weather (4382 markets)

**1 hour before close** (4382 markets)

| Price | Samples | Avg price | Won | Won − price (pts) | Buy YES edge | Buy NO edge |  |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0-5¢ | 3445 | 0.6% | 0.1% | -0.5 ± 0.0 | -1.1¢ | -0.0¢ |  |
| 5-10¢ | 26 | 6.9% | 15.4% | +8.5 ± 7.1 | +4.8¢ | -11.8¢ |  |
| 10-20¢ | 28 | 15.2% | 3.6% | -11.6 ± 3.5 | -17.7¢ | +6.0¢ |  |
| 20-40¢ | 45 | 28.3% | 20.0% | -8.3 ± 6.0 | -16.6¢ | +0.4¢ |  |
| 40-60¢ | 38 | 51.5% | 60.5% | +9.1 ± 7.9 | +0.6¢ | -17.6¢ |  |
| 60-80¢ | 33 | 71.4% | 72.7% | +1.4 ± 7.8 | -7.9¢ | -11.1¢ |  |
| 80-90¢ | 25 | 85.6% | 96.0% | +10.4 ± 3.9 | +4.4¢ | -16.9¢ |  |
| 90-95¢ | 12 | 92.4% | 91.7% | -0.7 ± 8.0 | -5.2¢ | -4.3¢ |  |
| 95-100¢ | 730 | 99.4% | 99.9% | +0.5 ± 0.1 | -0.1¢ | -1.1¢ |  |

**6 hours before close** (4382 markets)

| Price | Samples | Avg price | Won | Won − price (pts) | Buy YES edge | Buy NO edge |  |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0-5¢ | 3225 | 0.6% | 0.2% | -0.4 ± 0.1 | -1.1¢ | -0.1¢ |  |
| 5-10¢ | 64 | 6.7% | 6.2% | -0.5 ± 3.0 | -3.2¢ | -2.0¢ |  |
| 10-20¢ | 96 | 14.6% | 11.5% | -3.1 ± 3.3 | -7.8¢ | -1.1¢ |  |
| 20-40¢ | 164 | 30.0% | 30.5% | +0.5 ± 3.6 | -5.6¢ | -6.3¢ |  |
| 40-60¢ | 125 | 47.7% | 48.8% | +1.1 ± 4.5 | -6.1¢ | -8.3¢ |  |
| 60-80¢ | 33 | 69.0% | 66.7% | -2.3 ± 8.2 | -8.3¢ | -4.0¢ |  |
| 80-90¢ | 20 | 85.4% | 95.0% | +9.6 ± 4.9 | +3.2¢ | -16.6¢ |  |
| 90-95¢ | 15 | 92.9% | 100.0% | +7.1 ± 0.3 | +4.5¢ | -10.1¢ |  |
| 95-100¢ | 640 | 99.2% | 99.8% | +0.6 ± 0.2 | +0.0¢ | -1.3¢ |  |

**24 hours before close** (4382 markets)

| Price | Samples | Avg price | Won | Won − price (pts) | Buy YES edge | Buy NO edge |  |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0-5¢ | 1894 | 1.5% | 1.3% | -0.2 ± 0.3 | -1.1¢ | -0.6¢ |  |
| 5-10¢ | 350 | 7.0% | 6.0% | -1.0 ± 1.3 | -3.6¢ | -1.4¢ |  |
| 10-20¢ | 470 | 14.9% | 13.4% | -1.4 ± 1.6 | -6.1¢ | -2.9¢ |  |
| 20-40¢ | 842 | 30.0% | 29.3% | -0.6 ± 1.6 | -8.9¢ | -7.2¢ |  |
| 40-60¢ | 595 | 48.2% | 50.3% | +2.0 ± 2.0 | -5.7¢ | -9.8¢ |  |
| 60-80¢ | 197 | 68.1% | 71.1% | +3.0 ± 3.2 | -2.8¢ | -9.0¢ |  |
| 80-90¢ | 20 | 84.7% | 95.0% | +10.3 ± 4.9 | +6.4¢ | -14.5¢ |  |
| 90-95¢ | 6 | 92.2% | 100.0% | +7.8 ± 0.4 | +5.4¢ | -10.3¢ |  |
| 95-100¢ | 8 | 96.6% | 100.0% | +3.4 ± 0.4 | +1.9¢ | -5.2¢ |  |


## Elections (4 markets)


## Weather: how accurate are prices at each local hour?

Every hourly price of every bracket, grouped by the city's local standard time and whether it's the day before or the day itself. Lower Brier = prices closer to what happened. The long-shot columns show whether brackets priced under 10¢ win less often than their price says.

| Day | Local hour | Bracket-hours | Brier score | Long shots: avg price | Long shots: won |
| :--- | ---: | ---: | ---: | ---: | ---: |
| day before | 08:00 | 900 | 0.1172 | 3.9% | 2.5% (395) |
| day before | 09:00 | 1237 | 0.1124 | 3.7% | 2.0% (560) |
| day before | 10:00 | 2726 | 0.1150 | 3.8% | 2.1% (1177) |
| day before | 11:00 | 4292 | 0.1157 | 3.6% | 2.2% (1849) |
| day before | 12:00 | 4239 | 0.1144 | 3.4% | 2.1% (1833) |
| day before | 13:00 | 4340 | 0.1115 | 3.0% | 2.1% (1992) |
| day before | 14:00 | 4214 | 0.1142 | 3.1% | 2.1% (1900) |
| day before | 15:00 | 4197 | 0.1138 | 3.0% | 2.2% (1904) |
| day before | 16:00 | 4172 | 0.1146 | 2.9% | 2.2% (1895) |
| day before | 17:00 | 4216 | 0.1133 | 2.9% | 2.3% (1985) |
| day before | 18:00 | 4131 | 0.1147 | 2.9% | 2.2% (1905) |
| day before | 19:00 | 4359 | 0.1090 | 2.6% | 2.1% (2146) |
| day before | 20:00 | 4158 | 0.1135 | 2.7% | 2.4% (1971) |
| day before | 21:00 | 4095 | 0.1139 | 2.8% | 2.1% (1917) |
| day before | 22:00 | 4084 | 0.1141 | 2.8% | 2.2% (1926) |
| day before | 23:00 | 4071 | 0.1139 | 2.7% | 2.2% (1914) |
| day of | 00:00 | 4197 | 0.1088 | 2.5% | 2.1% (2059) |
| day of | 01:00 | 4375 | 0.1032 | 2.3% | 1.9% (2267) |
| day of | 02:00 | 4126 | 0.1048 | 2.3% | 1.6% (2110) |
| day of | 03:00 | 4146 | 0.1028 | 2.2% | 1.7% (2150) |
| day of | 04:00 | 3873 | 0.1044 | 2.2% | 1.8% (1978) |
| day of | 05:00 | 3823 | 0.1006 | 2.1% | 1.6% (1960) |
| day of | 06:00 | 4069 | 0.0920 | 2.1% | 1.4% (2194) |
| day of | 07:00 | 4282 | 0.0794 | 1.8% | 1.2% (2504) |
| day of | 08:00 | 4130 | 0.0765 | 1.7% | 1.2% (2442) |
| day of | 09:00 | 4035 | 0.0753 | 1.6% | 1.3% (2410) |
| day of | 10:00 | 3927 | 0.0721 | 1.6% | 1.2% (2372) |
| day of | 11:00 | 3890 | 0.0681 | 1.5% | 1.0% (2411) |
| day of | 12:00 | 3733 | 0.0654 | 1.5% | 1.3% (2333) |
| day of | 13:00 | 4201 | 0.0496 | 1.2% | 0.8% (2862) |
| day of | 14:00 | 4008 | 0.0418 | 1.1% | 0.6% (2809) |
| day of | 15:00 | 4054 | 0.0350 | 1.0% | 0.6% (2951) |
| day of | 16:00 | 4024 | 0.0269 | 0.9% | 0.3% (2990) |
| day of | 17:00 | 4022 | 0.0235 | 0.8% | 0.3% (3019) |
| day of | 18:00 | 3714 | 0.0249 | 0.8% | 0.3% (2731) |
| day of | 19:00 | 3906 | 0.0232 | 0.8% | 0.4% (2930) |
| day of | 20:00 | 4050 | 0.0214 | 0.8% | 0.3% (3077) |
| day of | 21:00 | 3622 | 0.0220 | 0.8% | 0.3% (2770) |
| day of | 22:00 | 3816 | 0.0180 | 0.7% | 0.3% (2965) |
| day of | 23:00 | 4078 | 0.0124 | 0.7% | 0.2% (3202) |
