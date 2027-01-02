# Live bracket tracker

_Updated 2027-01-02 06:32 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 60 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHTDAL-27JAN02 | 6 | 0.98 | 0.90 | $-0.23 | - |
| KXLOWTLV-27JAN01 | 6 | 1.04 | 0.98 | $-0.50 | - |
| KXHIGHTMIN-27JAN02 | 6 | 1.03 | 0.97 | $-0.52 | - |
| KXLOWTSAN-27JAN01 | 6 | 1.05 | 0.99 | $-0.61 | - |
| KXHIGHNY-27JAN02 | 6 | 1.04 | 0.98 | $-0.81 | - |
| KXHIGHTSFO-27JAN02 | 6 | 1.05 | 0.99 | $-0.81 | - |
| KXHIGHDEN-27JAN02 | 6 | 1.03 | 0.93 | $-0.83 | - |
| KXHIGHPHIL-27JAN02 | 6 | 1.04 | 0.95 | $-0.83 | - |
| KXHIGHTHOU-27JAN02 | 6 | 1.06 | 0.99 | $-0.88 | - |
| KXHIGHTOKC-27JAN02 | 6 | 1.04 | 0.94 | $-0.89 | - |
| KXHIGHMIA-27JAN02 | 6 | 1.07 | 1.00 | $-0.99 | - |
| KXLOWTSFO-27JAN01 | 6 | 1.09 | 0.95 | $-1.01 | - |
| KXHIGHLAX-27JAN02 | 6 | 1.07 | 1.00 | $-1.11 | - |
| KXHIGHCHI-27JAN02 | 6 | 1.07 | 0.96 | $-1.12 | - |
| KXHIGHTTTN-27JAN02 | 6 | 1.08 | 0.96 | $-1.13 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Sat Jan 02

Station KAUS: so far high 69.1°F, low 69.1°F, now 69.1°F at 00:15 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 76° or below | 0.04 / 0.05 | 0.96 |  |  |  |
| 77° to 78° | 0.56 / 0.58 | 0.44 |  |  |  |
| 79° to 80° | 0.35 / 0.39 | 0.65 |  |  |  |
| 81° to 82° | 0.05 / 0.06 | 0.95 |  |  |  |
| 83° to 84° | 0.00 / 0.01 | 1.00 |  |  |  |
| 85° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Fri Jan 01

Station KDEN: so far high 63.0°F, low 25.0°F, now 39.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 63° to 64° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 63.0° |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Fri Jan 01

Station KLAX: so far high 64.0°F, low 54.0°F, now 54.0°F at 22:21 local std (44 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 63° to 64° | 0.99 / 1.00 | 0.01 | LEANING | high 64.0° but within 1° of the next bracket up |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Sat Jan 02

Station KMIA: so far high 62.1°F, low 62.1°F, now 62.1°F at 00:53 local std (1 readings). NWS hourly says the rest of the day peaks near 72°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 69° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° to 73° | 0.09 / 0.10 | 0.91 |  |  |  |
| 74° to 75° | 0.79 / 0.81 | 0.21 |  |  |  |
| 76° to 77° | 0.12 / 0.13 | 0.88 |  |  |  |
| 78° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Sat Jan 02

Station KNYC: so far high 39.0°F, low 39.0°F, now 39.0°F at 00:51 local std (1 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.01 / 0.02 | 0.99 |  |  |  |
| 40° to 41° | 0.29 / 0.30 | 0.71 |  |  |  |
| 42° to 43° | 0.62 / 0.63 | 0.38 |  |  |  |
| 44° to 45° | 0.05 / 0.06 | 0.95 |  |  |  |
| 46° to 47° | 0.01 / 0.02 | 0.99 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Sat Jan 02

Station KPHL: so far high 37.0°F, low 37.0°F, now 37.0°F at 00:54 local std (1 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.01 / 0.02 | 0.99 |  |  |  |
| 41° to 42° | 0.31 / 0.33 | 0.69 |  |  |  |
| 43° to 44° | 0.56 / 0.59 | 0.44 |  |  |  |
| 45° to 46° | 0.07 / 0.08 | 0.93 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Sat Jan 02

Station KATL: so far high 51.1°F, low 51.1°F, now 51.1°F at 00:52 local std (1 readings). NWS hourly says the rest of the day peaks near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° to 58° | 0.03 / 0.04 | 0.97 |  |  |  |
| 59° to 60° | 0.16 / 0.17 | 0.84 |  |  |  |
| 61° to 62° | 0.24 / 0.30 | 0.76 |  |  |  |
| 63° to 64° | 0.36 / 0.39 | 0.64 |  |  |  |
| 65° or above | 0.13 / 0.16 | 0.87 |  |  |  |

### Boston: high on Sat Jan 02

Station KBOS: so far high 34.0°F, low 34.0°F, now 34.0°F at 00:54 local std (1 readings). NWS hourly says the rest of the day peaks near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.01 / 0.02 | 0.99 |  |  |  |
| 37° to 38° | 0.36 / 0.39 | 0.64 |  |  |  |
| 39° to 40° | 0.51 / 0.56 | 0.49 |  |  |  |
| 41° to 42° | 0.07 / 0.08 | 0.93 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Sat Jan 02

Station KDCA: so far high 42.1°F, low 42.1°F, now 42.1°F at 00:52 local std (1 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.16 / 0.21 | 0.84 |  |  |  |
| 45° to 46° | 0.72 / 0.75 | 0.28 |  |  |  |
| 47° to 48° | 0.13 / 0.14 | 0.87 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Sat Jan 02

Station KEWR: so far high 35.1°F, low 35.1°F, now 35.1°F at 00:51 local std (1 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.06 / 0.11 | 0.94 |  |  |  |
| 42° to 43° | 0.47 / 0.54 | 0.53 |  |  |  |
| 44° to 45° | 0.38 / 0.45 | 0.62 |  |  |  |
| 46° to 47° | 0.01 / 0.02 | 0.99 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Fri Jan 01

Station KLAS: so far high 62.1°F, low 48.0°F, now 48.0°F at 21:56 local std (24 readings). NWS hourly says the rest of the day peaks near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LEANING | high 62.1° but within 1° of the next bracket up |  |
| 63° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Sat Jan 02

Station KMSP: so far high 30.9°F, low 30.9°F, now 30.9°F at 00:15 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.84 / 0.85 | 0.16 |  |  |  |
| 37° to 38° | 0.13 / 0.14 | 0.87 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Fri Jan 01

Station KPHX: so far high 77.0°F, low 50.0°F, now 66.9°F at 22:51 local std (23 readings). NWS hourly says the rest of the day peaks near 64°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 73° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 77.0° |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 | DEAD | high already 77.0° |  |
| 76° to 77° | 0.99 / 1.00 | 0.01 | LEANING | high 77.0° but within 1° of the next bracket up |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 |  |  |  |
| 80° to 81° | 0.00 / 0.01 | 1.00 |  |  |  |
| 82° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Fri Jan 01

Station KSAN: so far high 69.1°F, low 55.9°F, now 59.0°F at 21:51 local std (55 readings). NWS hourly says the rest of the day peaks near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 69° to 70° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 69.1° |  |
| 71° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Sat Jan 02

Station KSDF: so far high 48.0°F, low 48.0°F, now 48.0°F at 01:12 local std (2 readings). NWS hourly says the rest of the day peaks near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 49° or below | 0.29 / 0.33 | 0.71 |  |  |  |
| 50° to 51° | 0.62 / 0.64 | 0.38 |  |  |  |
| 52° to 53° | 0.06 / 0.09 | 0.94 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Fri Jan 01

Station KSEA: so far high 48.9°F, low 39.0°F, now 41.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.9° |  |
| 51° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Fri Jan 01

Station KSFO: so far high 55.0°F, low 50.0°F, now 52.0°F at 21:56 local std (22 readings). NWS hourly says the rest of the day peaks near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 55° to 56° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 55.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Sat Jan 02

Station KTTN: so far high 33.1°F, low 33.1°F, now 33.1°F at 00:53 local std (1 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.08 / 0.13 | 0.92 |  |  |  |
| 42° to 43° | 0.76 / 0.77 | 0.24 |  |  |  |
| 44° to 45° | 0.12 / 0.15 | 0.88 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Sat Jan 02

Station KATL: so far high 51.1°F, low 51.1°F, now 51.1°F at 00:52 local std (1 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.06 | 1.00 |  |  |  |
| 42° to 43° | 0.03 / 0.11 | 0.97 |  |  |  |
| 44° or above | 0.89 / 0.99 | 0.11 |  |  |  |

### Boston: low on Sat Jan 02

Station KBOS: so far high 34.0°F, low 34.0°F, now 34.0°F at 00:54 local std (1 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.04 / 0.05 | 0.96 |  |  |  |
| 28° to 29° | 0.31 / 0.38 | 0.69 |  |  |  |
| 30° to 31° | 0.51 / 0.55 | 0.49 |  |  |  |
| 32° to 33° | 0.07 / 0.16 | 0.93 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 34.0° |  |

### Washington (DCA): low on Sat Jan 02

Station KDCA: so far high 42.1°F, low 42.1°F, now 42.1°F at 00:52 local std (1 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 31° to 32° | 0.03 / 0.05 | 0.97 |  |  |  |
| 33° to 34° | 0.13 / 0.25 | 0.87 |  |  |  |
| 35° to 36° | 0.52 / 0.58 | 0.48 |  |  |  |
| 37° to 38° | 0.19 / 0.25 | 0.81 |  |  |  |
| 39° or above | 0.01 / 0.03 | 0.99 |  |  |  |

### Denver: low on Fri Jan 01

Station KDEN: so far high 63.0°F, low 25.0°F, now 39.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 25.0° |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |

### Newark: low on Sat Jan 02

Station KEWR: so far high 35.1°F, low 35.1°F, now 35.1°F at 00:51 local std (1 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.03 | 1.00 |  |  |  |
| 27° to 28° | 0.01 / 0.03 | 0.99 |  |  |  |
| 29° to 30° | 0.14 / 0.25 | 0.86 |  |  |  |
| 31° to 32° | 0.51 / 0.62 | 0.49 |  |  |  |
| 33° to 34° | 0.19 / 0.28 | 0.81 |  |  |  |
| 35° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): low on Fri Jan 01

Station KLAX: so far high 64.0°F, low 54.0°F, now 54.0°F at 22:21 local std (44 readings). NWS hourly says the rest of the day bottoms near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 48° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.01 / 0.03 | 0.99 |  |  |  |
| 51° to 52° | 0.22 / 0.30 | 0.78 |  |  |  |
| 53° to 54° | 0.70 / 0.79 | 0.30 |  |  |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | low already 54.0° |  |
| 57° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 54.0° |  |

### Las Vegas: low on Fri Jan 01

Station KLAS: so far high 62.1°F, low 48.0°F, now 48.0°F at 21:56 local std (24 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.02 / 0.03 | 0.98 |  |  |  |
| 47° to 48° | 0.96 / 0.97 | 0.04 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 51° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |

### Miami: low on Sat Jan 02

Station KMIA: so far high 62.1°F, low 62.1°F, now 62.1°F at 00:53 local std (1 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 49° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.05 / 0.11 | 0.95 |  |  |  |
| 56° to 57° | 0.48 / 0.54 | 0.52 |  |  |  |
| 58° or above | 0.35 / 0.47 | 0.65 |  |  |  |

### New York (Central Park): low on Sat Jan 02

Station KNYC: so far high 39.0°F, low 39.0°F, now 39.0°F at 00:51 local std (1 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.04 / 0.08 | 0.96 |  |  |  |
| 30° to 31° | 0.27 / 0.29 | 0.73 |  |  |  |
| 32° to 33° | 0.48 / 0.55 | 0.52 |  |  |  |
| 34° to 35° | 0.13 / 0.15 | 0.87 |  |  |  |
| 36° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: low on Sat Jan 02

Station KPHL: so far high 37.0°F, low 37.0°F, now 37.0°F at 00:54 local std (1 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.02 | 1.00 |  |  |  |
| 31° to 32° | 0.12 / 0.24 | 0.88 |  |  |  |
| 33° to 34° | 0.55 / 0.63 | 0.45 |  |  |  |
| 35° or above | 0.16 / 0.29 | 0.84 |  |  |  |

### Phoenix: low on Fri Jan 01

Station KPHX: so far high 77.0°F, low 50.0°F, now 66.9°F at 22:51 local std (23 readings). NWS hourly says the rest of the day bottoms near 64°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 50.0° |  |
| 51° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 50.0° |  |

### San Diego: low on Fri Jan 01

Station KSAN: so far high 69.1°F, low 55.9°F, now 59.0°F at 21:51 local std (55 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.04 / 0.05 | 0.96 |  |  |  |
| 54° or above | 0.95 / 0.96 | 0.05 |  |  |  |

### Louisville: low on Sat Jan 02

Station KSDF: so far high 48.0°F, low 48.0°F, now 48.0°F at 01:12 local std (2 readings). NWS hourly says the rest of the day bottoms near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.01 / 0.10 | 0.99 |  |  |  |
| 30° to 31° | 0.01 / 0.03 | 0.99 |  |  |  |
| 32° to 33° | 0.10 / 0.21 | 0.90 |  |  |  |
| 34° to 35° | 0.41 / 0.48 | 0.59 |  |  |  |
| 36° to 37° | 0.30 / 0.43 | 0.70 |  |  |  |
| 38° or above | 0.01 / 0.03 | 0.99 |  |  |  |

### Seattle: low on Fri Jan 01

Station KSEA: so far high 48.9°F, low 39.0°F, now 41.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.04 / 0.10 | 0.96 |  |  |  |
| 37° to 38° | 0.47 / 0.53 | 0.53 |  |  |  |
| 39° or above | 0.36 / 0.52 | 0.64 |  |  |  |

### San Francisco (SFO): low on Fri Jan 01

Station KSFO: so far high 55.0°F, low 50.0°F, now 52.0°F at 21:56 local std (22 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.02 | 1.00 |  |  |  |
| 46° to 47° | 0.03 / 0.06 | 0.97 |  |  |  |
| 48° to 49° | 0.92 / 0.98 | 0.08 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: low on Sat Jan 02

Station KTTN: so far high 33.1°F, low 33.1°F, now 33.1°F at 00:53 local std (1 readings). NWS hourly says the rest of the day bottoms near 30°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 23° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.04 / 0.21 | 0.96 |  |  |  |
| 28° to 29° | 0.13 / 0.32 | 0.87 |  |  |  |
| 30° to 31° | 0.57 / 0.73 | 0.43 |  |  |  |
| 32° or above | 0.00 / 0.01 | 1.00 |  |  |  |
