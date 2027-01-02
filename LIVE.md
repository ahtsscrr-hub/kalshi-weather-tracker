# Live bracket tracker

_Updated 2027-01-02 05:25 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 78 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHTMIN-27JAN02 | 6 | 1.03 | 0.97 | $-0.52 | - |
| KXHIGHMIA-27JAN02 | 6 | 1.04 | 0.98 | $-0.69 | - |
| KXHIGHTHOU-27JAN02 | 6 | 1.04 | 0.95 | $-0.69 | - |
| KXHIGHNY-27JAN02 | 6 | 1.04 | 0.96 | $-0.80 | - |
| KXHIGHPHIL-27JAN02 | 6 | 1.04 | 0.97 | $-0.83 | - |
| KXLOWTLV-27JAN01 | 6 | 1.07 | 0.93 | $-0.88 | - |
| KXLOWTOKC-27JAN02 | 6 | 1.06 | 0.89 | $-0.90 | - |
| KXHIGHLAX-27JAN02 | 6 | 1.05 | 0.99 | $-0.91 | - |
| KXHIGHTSFO-27JAN02 | 6 | 1.06 | 1.00 | $-0.92 | - |
| KXLOWTSFO-27JAN01 | 6 | 1.09 | 0.97 | $-1.00 | - |
| KXHIGHTATL-27JAN02 | 6 | 1.05 | 0.92 | $-1.04 | - |
| KXLOWTNYC-27JAN02 | 6 | 1.06 | 0.92 | $-1.04 | - |
| KXHIGHTPHX-27JAN02 | 6 | 1.06 | 0.96 | $-1.13 | - |
| KXHIGHCHI-27JAN02 | 6 | 1.07 | 0.96 | $-1.15 | - |
| KXHIGHTBOS-27JAN02 | 6 | 1.07 | 0.99 | $-1.15 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Fri Jan 01

Station KAUS: so far high 80.1°F, low 64.0°F, now 69.1°F at 22:53 local std (28 readings). NWS hourly says the rest of the day peaks near 68°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 75° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 80.1° |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 | DEAD | high already 80.1° |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 | DEAD | high already 80.1° |  |
| 80° to 81° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 80.1° |  |
| 82° to 83° | 0.00 / 0.01 | 1.00 |  |  |  |
| 84° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Fri Jan 01

Station KMDW: so far high 44.1°F, low 35.1°F, now 37.9°F at 22:53 local std (27 readings). NWS hourly says the rest of the day peaks near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 43° to 44° | 0.99 / 1.00 | 0.01 | LEANING | high 44.1° but within 1° of the next bracket up |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Fri Jan 01

Station KDEN: so far high 63.0°F, low 25.0°F, now 37.9°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 63° to 64° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 63.0° |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Fri Jan 01

Station KLAX: so far high 64.0°F, low 55.0°F, now 55.0°F at 20:53 local std (42 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 63° to 64° | 0.99 / 1.00 | 0.01 | LEANING | high 64.0° but within 1° of the next bracket up |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Fri Jan 01

Station KDFW: so far high 77.0°F, low 55.0°F, now 60.1°F at 22:53 local std (28 readings). NWS hourly says the rest of the day peaks near 63°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 72° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 77.0° |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 | DEAD | high already 77.0° |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 | DEAD | high already 77.0° |  |
| 77° to 78° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 77.0° |  |
| 79° to 80° | 0.00 / 0.01 | 1.00 |  |  |  |
| 81° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Fri Jan 01

Station KHOU: so far high 78.1°F, low 59.0°F, now 66.0°F at 22:53 local std (36 readings). NWS hourly says the rest of the day peaks near 68°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 73° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 78.1° |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 | DEAD | high already 78.1° |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 | DEAD | high already 78.1° |  |
| 78° to 79° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 78.1° |  |
| 80° to 81° | 0.00 / 0.01 | 1.00 |  |  |  |
| 82° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Fri Jan 01

Station KLAS: so far high 62.1°F, low 48.0°F, now 48.0°F at 21:14 local std (23 readings). NWS hourly says the rest of the day peaks near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LEANING | high 62.1° but within 1° of the next bracket up |  |
| 63° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Fri Jan 01

Station KMSP: so far high 33.1°F, low 30.0°F, now 30.9°F at 23:00 local std (31 readings). NWS hourly says the rest of the day peaks near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 33.1° |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: high on Fri Jan 01

Station KMSY: so far high 71.1°F, low 46.9°F, now 57.0°F at 22:53 local std (24 readings). NWS hourly says the rest of the day peaks near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 65° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 70° to 71° | 0.99 / 1.00 | 0.01 | LEANING | high 71.1° but within 1° of the next bracket up |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Fri Jan 01

Station KOKC: so far high 66.0°F, low 39.9°F, now 44.1°F at 22:52 local std (29 readings). NWS hourly says the rest of the day peaks near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 64° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 65° to 66° | 0.99 / 1.00 | 0.01 | LEANING | high 66.0° but within 1° of the next bracket up |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Fri Jan 01

Station KPHX: so far high 77.0°F, low 50.0°F, now 68.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 65°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 73° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 77.0° |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 | DEAD | high already 77.0° |  |
| 76° to 77° | 0.99 / 1.00 | 0.01 | LEANING | high 77.0° but within 1° of the next bracket up |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 |  |  |  |
| 80° to 81° | 0.00 / 0.01 | 1.00 |  |  |  |
| 82° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Fri Jan 01

Station KSAN: so far high 69.1°F, low 55.9°F, now 59.0°F at 20:51 local std (54 readings). NWS hourly says the rest of the day peaks near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 69° to 70° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 69.1° |  |
| 71° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Fri Jan 01

Station KSAT: so far high 82.0°F, low 63.0°F, now 68.0°F at 22:51 local std (33 readings). NWS hourly says the rest of the day peaks near 66°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 74° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 82.0° |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 | DEAD | high already 82.0° |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 | DEAD | high already 82.0° |  |
| 79° to 80° | 0.00 / 0.01 | 1.00 | DEAD | high already 82.0° |  |
| 81° to 82° | 0.99 / 1.00 | 0.01 | LEANING | high 82.0° but within 1° of the next bracket up |  |
| 83° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Fri Jan 01

Station KSEA: so far high 48.9°F, low 39.0°F, now 42.1°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.9° |  |
| 51° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Fri Jan 01

Station KSFO: so far high 55.0°F, low 50.0°F, now 53.1°F at 20:56 local std (21 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 55° to 56° | 0.99 / 1.00 | 0.01 |  |  |  |
| 57° to 58° | 0.00 / 0.02 | 1.00 |  |  |  |
| 59° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Austin (Bergstrom): low on Fri Jan 01

Station KAUS: so far high 80.1°F, low 64.0°F, now 69.1°F at 22:53 local std (28 readings). NWS hourly says the rest of the day bottoms near 68°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 | LIKELY | past low, low 64.0° | **YES at 0.01** |

### Chicago (Midway): low on Fri Jan 01

Station KMDW: so far high 44.1°F, low 35.1°F, now 37.9°F at 22:53 local std (27 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.99 / 1.00 | 0.01 |  |  |  |
| 36° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): low on Fri Jan 01

Station KDFW: so far high 77.0°F, low 55.0°F, now 60.1°F at 22:53 local std (28 readings). NWS hourly says the rest of the day bottoms near 63°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 49° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 55.0° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 | DEAD | low already 55.0° |  |
| 58° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 55.0° |  |

### Denver: low on Fri Jan 01

Station KDEN: so far high 63.0°F, low 25.0°F, now 37.9°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 25.0° |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |

### Houston (Hobby): low on Fri Jan 01

Station KHOU: so far high 78.1°F, low 59.0°F, now 66.0°F at 22:53 local std (36 readings). NWS hourly says the rest of the day bottoms near 68°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 53° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° to 57° | 0.99 / 1.00 | 0.01 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 | LIKELY | past low, low 59.0° | **YES at 0.01** |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | low already 59.0° |  |
| 62° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 59.0° |  |

### Los Angeles (LAX): low on Fri Jan 01

Station KLAX: so far high 64.0°F, low 55.0°F, now 55.0°F at 20:53 local std (42 readings). NWS hourly says the rest of the day bottoms near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 48° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 49° to 50° | 0.02 / 0.05 | 0.98 |  |  |  |
| 51° to 52° | 0.53 / 0.66 | 0.47 |  |  |  |
| 53° to 54° | 0.28 / 0.35 | 0.72 |  |  |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 55.0° |  |

### Las Vegas: low on Fri Jan 01

Station KLAS: so far high 62.1°F, low 48.0°F, now 48.0°F at 21:14 local std (23 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.02 | 1.00 |  |  |  |
| 45° to 46° | 0.06 / 0.11 | 0.94 |  |  |  |
| 47° to 48° | 0.87 / 0.91 | 0.13 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 51° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |

### Minneapolis: low on Fri Jan 01

Station KMSP: so far high 33.1°F, low 30.0°F, now 30.9°F at 23:00 local std (31 readings). NWS hourly says the rest of the day bottoms near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.02 | 1.00 |  |  |  |
| 28° to 29° | 0.02 / 0.11 | 0.98 |  |  |  |
| 30° or above | 0.91 / 0.99 | 0.09 |  |  |  |

### New Orleans: low on Fri Jan 01

Station KMSY: so far high 71.1°F, low 46.9°F, now 57.0°F at 22:53 local std (24 readings). NWS hourly says the rest of the day bottoms near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.99 / 1.00 | 0.01 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | LEANING | low 46.9° but within 1° of the next bracket down |  |
| 49° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 46.9° |  |

### Oklahoma City: low on Fri Jan 01

Station KOKC: so far high 66.0°F, low 39.9°F, now 44.1°F at 22:52 local std (29 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 38° to 39° | 0.97 / 1.00 | 0.03 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | LEANING | low 39.9° but within 1° of the next bracket down |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 46° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### Phoenix: low on Fri Jan 01

Station KPHX: so far high 77.0°F, low 50.0°F, now 68.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 64°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 50.0° |  |
| 51° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 50.0° |  |

### San Diego: low on Fri Jan 01

Station KSAN: so far high 69.1°F, low 55.9°F, now 59.0°F at 20:51 local std (54 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.04 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.04 | 1.00 |  |  |  |
| 52° to 53° | 0.08 / 0.15 | 0.92 |  |  |  |
| 54° or above | 0.85 / 0.91 | 0.15 |  |  |  |

### San Antonio: low on Fri Jan 01

Station KSAT: so far high 82.0°F, low 63.0°F, now 68.0°F at 22:51 local std (33 readings). NWS hourly says the rest of the day bottoms near 66°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 63.0° |  |

### Seattle: low on Fri Jan 01

Station KSEA: so far high 48.9°F, low 39.0°F, now 42.1°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.02 | 1.00 |  |  |  |
| 35° to 36° | 0.06 / 0.13 | 0.94 |  |  |  |
| 37° to 38° | 0.55 / 0.60 | 0.45 |  |  |  |
| 39° or above | 0.28 / 0.42 | 0.72 |  |  |  |

### San Francisco (SFO): low on Fri Jan 01

Station KSFO: so far high 55.0°F, low 50.0°F, now 53.1°F at 20:56 local std (21 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.02 | 1.00 |  |  |  |
| 46° to 47° | 0.02 / 0.05 | 0.98 |  |  |  |
| 48° to 49° | 0.95 / 0.99 | 0.05 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |
