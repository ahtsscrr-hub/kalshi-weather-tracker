# Kalshi price-accuracy backtest
_Updated 2026-12-18 07:49 UTC from 2942 settled markets (last 90 days, at least 100 contracts traded), using Kalshi's hourly bid/ask history._

How to read it: each row groups moments when a market's midpoint was in that price range. "Won" is how often those markets actually resolved YES. If the market were perfectly calibrated, Won would equal Price. The last columns are the profit per contract from buying at the ask (YES) or selling at the bid (buying NO), after Kalshi's taker fee. A bold flag means that edge is more than two standard errors above zero with at least 30 samples. Prices from the same market at different hours aren't independent, so treat the ± as optimistic.

## Summary by category (price 24 hours before close)

| Category | Markets | Samples at 24h | Brier score of price | Long shots (<10¢) |
| :--- | ---: | ---: | ---: | ---: |
| Climate and Weather | 2942 | 2942 | 0.1025 | 2.2% priced, 2.0% won (1567) |

## Climate and Weather (2942 markets)

**1 hour before close** (2942 markets)

| Price | Samples | Avg price | Won | Won − price (pts) | Buy YES edge | Buy NO edge |  |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0-5¢ | 2344 | 0.5% | 0.0% | -0.5 ± 0.0 | -1.1¢ | -0.0¢ |  |
| 5-10¢ | 17 | 7.1% | 5.9% | -1.2 ± 5.7 | -5.1¢ | -2.3¢ |  |
| 10-20¢ | 15 | 15.9% | 0.0% | -15.9 ± 0.3 | -22.7¢ | +9.6¢ |  |
| 20-40¢ | 19 | 30.9% | 26.3% | -4.6 ± 10.1 | -13.0¢ | -3.5¢ |  |
| 40-60¢ | 19 | 51.5% | 57.9% | +6.4 ± 11.3 | -0.8¢ | -13.6¢ |  |
| 60-80¢ | 11 | 71.0% | 72.7% | +1.7 ± 13.4 | -8.8¢ | -12.8¢ |  |
| 80-90¢ | 16 | 85.1% | 100.0% | +14.9 ± 0.2 | +8.4¢ | -22.0¢ |  |
| 90-95¢ | 7 | 93.3% | 100.0% | +6.7 ± 0.4 | +3.9¢ | -9.9¢ |  |
| 95-100¢ | 494 | 99.4% | 100.0% | +0.6 ± 0.0 | +0.0¢ | -1.2¢ |  |

**6 hours before close** (2942 markets)

| Price | Samples | Avg price | Won | Won − price (pts) | Buy YES edge | Buy NO edge |  |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0-5¢ | 2248 | 0.6% | 0.2% | -0.4 ± 0.1 | -1.0¢ | -0.2¢ |  |
| 5-10¢ | 24 | 6.5% | 8.3% | +1.9 ± 5.6 | -0.3¢ | -3.8¢ |  |
| 10-20¢ | 57 | 14.3% | 12.3% | -2.1 ± 4.3 | -6.5¢ | -2.0¢ |  |
| 20-40¢ | 64 | 29.8% | 29.7% | -0.1 ± 5.7 | -5.9¢ | -5.4¢ |  |
| 40-60¢ | 62 | 47.5% | 46.8% | -0.7 ± 6.3 | -8.1¢ | -6.6¢ |  |
| 60-80¢ | 10 | 69.7% | 60.0% | -9.7 ± 15.5 | -15.3¢ | +3.9¢ |  |
| 80-90¢ | 10 | 85.4% | 90.0% | +4.6 ± 9.5 | -2.5¢ | -12.5¢ |  |
| 90-95¢ | 7 | 92.8% | 100.0% | +7.2 ± 0.4 | +4.5¢ | -10.2¢ |  |
| 95-100¢ | 460 | 99.3% | 99.8% | +0.5 ± 0.2 | -0.1¢ | -1.2¢ |  |

**24 hours before close** (2942 markets)

| Price | Samples | Avg price | Won | Won − price (pts) | Buy YES edge | Buy NO edge |  |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0-5¢ | 1327 | 1.3% | 1.3% | -0.1 ± 0.3 | -0.8¢ | -0.6¢ |  |
| 5-10¢ | 240 | 7.0% | 5.8% | -1.1 ± 1.5 | -3.2¢ | -0.8¢ |  |
| 10-20¢ | 318 | 14.9% | 15.1% | +0.2 ± 2.0 | -3.6¢ | -3.8¢ |  |
| 20-40¢ | 504 | 29.8% | 28.6% | -1.2 ± 2.0 | -7.6¢ | -4.9¢ |  |
| 40-60¢ | 374 | 48.8% | 49.5% | +0.7 ± 2.6 | -5.0¢ | -6.4¢ |  |
| 60-80¢ | 162 | 68.3% | 73.5% | +5.1 ± 3.5 | +0.8¢ | -9.6¢ |  |
| 80-90¢ | 11 | 84.2% | 90.9% | +6.7 ± 8.7 | +4.4¢ | -9.2¢ |  |
| 90-95¢ | 3 | 92.8% | 100.0% | +7.2 ± 0.6 | +5.6¢ | -8.9¢ |  |
| 95-100¢ | 3 | 96.8% | 100.0% | +3.2 ± 0.6 | +1.5¢ | -5.0¢ |  |


## Weather: how accurate are prices at each local hour?

Every hourly price of every bracket, grouped by the city's local standard time and whether it's the day before or the day itself. Lower Brier = prices closer to what happened. The long-shot columns show whether brackets priced under 10¢ win less often than their price says.

| Day | Local hour | Bracket-hours | Brier score | Long shots: avg price | Long shots: won |
| :--- | ---: | ---: | ---: | ---: | ---: |
| day before | 08:00 | 450 | 0.1112 | 3.2% | 2.7% (222) |
| day before | 09:00 | 703 | 0.1100 | 3.3% | 2.1% (339) |
| day before | 10:00 | 1752 | 0.1111 | 3.4% | 2.2% (809) |
| day before | 11:00 | 2881 | 0.1136 | 3.4% | 2.4% (1322) |
| day before | 12:00 | 2858 | 0.1124 | 3.2% | 2.4% (1315) |
| day before | 13:00 | 2906 | 0.1095 | 2.9% | 2.4% (1393) |
| day before | 14:00 | 2819 | 0.1120 | 2.9% | 2.3% (1333) |
| day before | 15:00 | 2816 | 0.1111 | 2.8% | 2.3% (1340) |
| day before | 16:00 | 2788 | 0.1124 | 2.8% | 2.3% (1325) |
| day before | 17:00 | 2822 | 0.1114 | 2.7% | 2.5% (1377) |
| day before | 18:00 | 2772 | 0.1121 | 2.7% | 2.2% (1331) |
| day before | 19:00 | 2928 | 0.1065 | 2.5% | 2.1% (1499) |
| day before | 20:00 | 2799 | 0.1106 | 2.6% | 2.4% (1387) |
| day before | 21:00 | 2749 | 0.1116 | 2.6% | 2.0% (1340) |
| day before | 22:00 | 2720 | 0.1128 | 2.7% | 2.2% (1330) |
| day before | 23:00 | 2716 | 0.1125 | 2.6% | 2.2% (1330) |
| day of | 00:00 | 2811 | 0.1067 | 2.4% | 2.1% (1436) |
| day of | 01:00 | 2939 | 0.1003 | 2.1% | 1.9% (1584) |
| day of | 02:00 | 2808 | 0.1016 | 2.2% | 1.8% (1506) |
| day of | 03:00 | 2802 | 0.1015 | 2.1% | 1.9% (1519) |
| day of | 04:00 | 2642 | 0.1039 | 2.1% | 2.0% (1410) |
| day of | 05:00 | 2614 | 0.1013 | 2.1% | 1.9% (1383) |
| day of | 06:00 | 2775 | 0.0965 | 2.1% | 1.7% (1516) |
| day of | 07:00 | 2886 | 0.0884 | 1.9% | 1.4% (1663) |
| day of | 08:00 | 2853 | 0.0851 | 1.8% | 1.5% (1669) |
| day of | 09:00 | 2841 | 0.0835 | 1.7% | 1.6% (1672) |
| day of | 10:00 | 2770 | 0.0818 | 1.7% | 1.5% (1645) |
| day of | 11:00 | 2783 | 0.0759 | 1.5% | 1.2% (1700) |
| day of | 12:00 | 2712 | 0.0712 | 1.5% | 1.6% (1708) |
| day of | 13:00 | 2869 | 0.0556 | 1.2% | 1.1% (1932) |
| day of | 14:00 | 2813 | 0.0420 | 1.1% | 0.7% (1991) |
| day of | 15:00 | 2805 | 0.0331 | 0.9% | 0.7% (2077) |
| day of | 16:00 | 2815 | 0.0211 | 0.8% | 0.4% (2156) |
| day of | 17:00 | 2745 | 0.0173 | 0.7% | 0.3% (2105) |
| day of | 18:00 | 2483 | 0.0181 | 0.7% | 0.4% (1887) |
| day of | 19:00 | 2614 | 0.0161 | 0.7% | 0.3% (2025) |
| day of | 20:00 | 2707 | 0.0148 | 0.7% | 0.3% (2117) |
| day of | 21:00 | 2352 | 0.0154 | 0.6% | 0.2% (1856) |
| day of | 22:00 | 2528 | 0.0120 | 0.7% | 0.2% (2040) |
| day of | 23:00 | 2718 | 0.0070 | 0.6% | 0.0% (2184) |
