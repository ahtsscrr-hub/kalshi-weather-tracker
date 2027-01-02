# Live bracket tracker

_Updated 2027-01-02 07:14 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 58 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHLAX-27JAN01 | 6 | 1.04 | 0.98 | $-0.46 | - |
| KXLOWTLV-27JAN01 | 6 | 1.05 | 0.99 | $-0.59 | - |
| KXHIGHTMIN-27JAN02 | 6 | 1.04 | 0.95 | $-0.64 | - |
| KXHIGHNY-27JAN02 | 6 | 1.04 | 0.98 | $-0.79 | - |
| KXLOWTSAN-27JAN01 | 6 | 1.07 | 1.00 | $-0.80 | - |
| KXHIGHTSFO-27JAN02 | 6 | 1.05 | 0.99 | $-0.81 | - |
| KXHIGHTDAL-27JAN02 | 6 | 1.04 | 0.94 | $-0.84 | - |
| KXHIGHTOKC-27JAN02 | 6 | 1.04 | 0.93 | $-0.88 | - |
| KXHIGHCHI-27JAN02 | 6 | 1.05 | 0.95 | $-0.91 | - |
| KXHIGHPHIL-27JAN02 | 6 | 1.05 | 0.93 | $-0.93 | - |
| KXHIGHMIA-27JAN02 | 6 | 1.07 | 1.01 | $-1.01 | - |
| KXHIGHTPHX-27JAN02 | 6 | 1.07 | 0.95 | $-1.09 | - |
| KXHIGHAUS-27JAN02 | 6 | 1.07 | 0.97 | $-1.15 | - |
| KXLOWTPHX-27JAN02 | 6 | 1.12 | 0.93 | $-1.75 | $-1.19 |
| KXHIGHLAX-27JAN02 | 6 | 1.08 | 1.01 | $-1.21 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Sat Jan 02

Station KAUS: so far high 69.1°F, low 69.1°F, now 69.1°F at 00:53 local std (2 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 76° or below | 0.04 / 0.05 | 0.96 |  |  |  |
| 77° to 78° | 0.50 / 0.54 | 0.50 |  |  |  |
| 79° to 80° | 0.38 / 0.40 | 0.62 |  |  |  |
| 81° to 82° | 0.05 / 0.06 | 0.95 |  |  |  |
| 83° to 84° | 0.00 / 0.01 | 1.00 |  |  |  |
| 85° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Sat Jan 02

Station KMDW: so far high 37.9°F, low 37.9°F, now 37.9°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.08 / 0.09 | 0.92 |  |  |  |
| 40° to 41° | 0.58 / 0.63 | 0.42 |  |  |  |
| 42° to 43° | 0.29 / 0.30 | 0.71 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Fri Jan 01

Station KLAX: so far high 64.0°F, low 54.0°F, now 54.0°F at 22:53 local std (45 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 63° to 64° | 0.98 / 0.99 | 0.02 | LEANING | high 64.0° but within 1° of the next bracket up |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Sat Jan 02

Station KMIA: so far high 62.1°F, low 61.0°F, now 61.0°F at 01:53 local std (2 readings). NWS hourly says the rest of the day peaks near 72°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 69° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° to 73° | 0.10 / 0.11 | 0.90 |  |  |  |
| 74° to 75° | 0.78 / 0.79 | 0.22 |  |  |  |
| 76° to 77° | 0.12 / 0.13 | 0.88 |  |  |  |
| 78° or above | 0.01 / 0.02 | 0.99 |  |  |  |

### New York (Central Park): high on Sat Jan 02

Station KNYC: so far high 39.0°F, low 37.9°F, now 37.9°F at 01:51 local std (2 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.01 / 0.02 | 0.99 |  |  |  |
| 40° to 41° | 0.26 / 0.27 | 0.74 |  |  |  |
| 42° to 43° | 0.66 / 0.67 | 0.34 |  |  |  |
| 44° to 45° | 0.04 / 0.05 | 0.96 |  |  |  |
| 46° to 47° | 0.01 / 0.02 | 0.99 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Sat Jan 02

Station KPHL: so far high 37.0°F, low 37.0°F, now 37.0°F at 01:54 local std (2 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.01 / 0.02 | 0.99 |  |  |  |
| 41° to 42° | 0.28 / 0.34 | 0.72 |  |  |  |
| 43° to 44° | 0.57 / 0.59 | 0.43 |  |  |  |
| 45° to 46° | 0.07 / 0.08 | 0.93 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Sat Jan 02

Station KATL: so far high 51.1°F, low 50.0°F, now 50.0°F at 01:52 local std (2 readings). NWS hourly says the rest of the day peaks near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° to 58° | 0.03 / 0.04 | 0.97 |  |  |  |
| 59° to 60° | 0.14 / 0.17 | 0.86 |  |  |  |
| 61° to 62° | 0.23 / 0.27 | 0.77 |  |  |  |
| 63° to 64° | 0.34 / 0.37 | 0.66 |  |  |  |
| 65° or above | 0.18 / 0.21 | 0.82 |  |  |  |

### Boston: high on Sat Jan 02

Station KBOS: so far high 34.0°F, low 34.0°F, now 34.0°F at 01:54 local std (2 readings). NWS hourly says the rest of the day peaks near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.01 / 0.02 | 0.99 |  |  |  |
| 37° to 38° | 0.38 / 0.43 | 0.62 |  |  |  |
| 39° to 40° | 0.47 / 0.52 | 0.53 |  |  |  |
| 41° to 42° | 0.07 / 0.09 | 0.93 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Sat Jan 02

Station KDFW: so far high 60.1°F, low 60.1°F, now 60.1°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 73° or below | 0.05 / 0.07 | 0.95 |  |  |  |
| 74° to 75° | 0.53 / 0.56 | 0.47 |  |  |  |
| 76° to 77° | 0.33 / 0.35 | 0.67 |  |  |  |
| 78° to 79° | 0.03 / 0.04 | 0.97 |  |  |  |
| 80° to 81° | 0.00 / 0.01 | 1.00 |  |  |  |
| 82° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Sat Jan 02

Station KDCA: so far high 42.1°F, low 42.1°F, now 42.1°F at 01:52 local std (2 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.13 / 0.17 | 0.87 |  |  |  |
| 45° to 46° | 0.71 / 0.74 | 0.29 |  |  |  |
| 47° to 48° | 0.15 / 0.16 | 0.85 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Sat Jan 02

Station KEWR: so far high 35.1°F, low 35.1°F, now 35.1°F at 01:51 local std (2 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.05 / 0.07 | 0.95 |  |  |  |
| 42° to 43° | 0.52 / 0.56 | 0.48 |  |  |  |
| 44° to 45° | 0.38 / 0.44 | 0.62 |  |  |  |
| 46° to 47° | 0.01 / 0.02 | 0.99 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Sat Jan 02

Station KHOU: so far high 64.9°F, low 64.9°F, now 64.9°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 72° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° to 76° | 0.10 / 0.15 | 0.90 |  |  |  |
| 77° to 78° | 0.81 / 0.85 | 0.19 |  |  |  |
| 79° to 80° | 0.06 / 0.07 | 0.94 |  |  |  |
| 81° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Fri Jan 01

Station KLAS: so far high 62.1°F, low 48.0°F, now 48.0°F at 23:03 local std (26 readings). NWS hourly says the rest of the day peaks near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LEANING | high 62.1° but within 1° of the next bracket up |  |
| 63° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Sat Jan 02

Station KMSP: so far high 30.9°F, low 30.9°F, now 30.9°F at 00:53 local std (2 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.81 / 0.84 | 0.19 |  |  |  |
| 37° to 38° | 0.14 / 0.16 | 0.86 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: high on Sat Jan 02

Station KMSY: so far high 57.0°F, low 57.0°F, now 57.0°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 69° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.04 / 0.06 | 0.96 |  |  |  |
| 72° to 73° | 0.53 / 0.55 | 0.47 |  |  |  |
| 74° to 75° | 0.39 / 0.43 | 0.61 |  |  |  |
| 76° to 77° | 0.01 / 0.02 | 0.99 |  |  |  |
| 78° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Sat Jan 02

Station KOKC: so far high 42.1°F, low 42.1°F, now 42.1°F at 00:52 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 63° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 64° to 65° | 0.05 / 0.06 | 0.95 |  |  |  |
| 66° to 67° | 0.30 / 0.33 | 0.70 |  |  |  |
| 68° to 69° | 0.47 / 0.50 | 0.53 |  |  |  |
| 70° to 71° | 0.11 / 0.13 | 0.89 |  |  |  |
| 72° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Fri Jan 01

Station KSAN: so far high 69.1°F, low 55.9°F, now 60.1°F at 22:51 local std (56 readings). NWS hourly says the rest of the day peaks near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 69° to 70° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 69.1° |  |
| 71° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Sat Jan 02

Station KSAT: so far high 68.0°F, low 68.0°F, now 68.0°F at 00:51 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 73° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° to 75° | 0.04 / 0.05 | 0.96 |  |  |  |
| 76° to 77° | 0.39 / 0.43 | 0.61 |  |  |  |
| 78° to 79° | 0.46 / 0.51 | 0.54 |  |  |  |
| 80° to 81° | 0.08 / 0.09 | 0.92 |  |  |  |
| 82° or above | 0.00 / 0.02 | 1.00 |  |  |  |

### Louisville: high on Sat Jan 02

Station KSDF: so far high 48.0°F, low 46.9°F, now 46.9°F at 01:56 local std (3 readings). NWS hourly says the rest of the day peaks near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 49° or below | 0.30 / 0.35 | 0.70 |  |  |  |
| 50° to 51° | 0.62 / 0.64 | 0.38 |  |  |  |
| 52° to 53° | 0.05 / 0.08 | 0.95 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Fri Jan 01

Station KSEA: so far high 48.9°F, low 39.0°F, now 39.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.9° |  |
| 51° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Fri Jan 01

Station KSFO: so far high 55.0°F, low 50.0°F, now 52.0°F at 22:56 local std (23 readings). NWS hourly says the rest of the day peaks near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 55° to 56° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 55.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Sat Jan 02

Station KTTN: so far high 33.1°F, low 33.1°F, now 33.1°F at 01:53 local std (2 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.10 / 0.14 | 0.90 |  |  |  |
| 42° to 43° | 0.75 / 0.77 | 0.25 |  |  |  |
| 44° to 45° | 0.12 / 0.15 | 0.88 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Sat Jan 02

Station KATL: so far high 51.1°F, low 50.0°F, now 50.0°F at 01:52 local std (2 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.01 / 0.08 | 0.99 |  |  |  |
| 42° to 43° | 0.04 / 0.12 | 0.96 |  |  |  |
| 44° or above | 0.87 / 0.97 | 0.13 |  |  |  |

### Austin (Bergstrom): low on Sat Jan 02

Station KAUS: so far high 69.1°F, low 69.1°F, now 69.1°F at 00:53 local std (2 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 59° to 60° | 0.00 / 0.03 | 1.00 |  |  |  |
| 61° to 62° | 0.03 / 0.10 | 0.97 |  |  |  |
| 63° to 64° | 0.07 / 0.19 | 0.93 |  |  |  |
| 65° to 66° | 0.38 / 0.49 | 0.62 |  |  |  |
| 67° or above | 0.46 / 0.51 | 0.54 |  |  |  |

### Boston: low on Sat Jan 02

Station KBOS: so far high 34.0°F, low 34.0°F, now 34.0°F at 01:54 local std (2 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.03 / 0.04 | 0.97 |  |  |  |
| 28° to 29° | 0.33 / 0.36 | 0.67 |  |  |  |
| 30° to 31° | 0.43 / 0.51 | 0.57 |  |  |  |
| 32° to 33° | 0.04 / 0.16 | 0.96 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 34.0° |  |

### Chicago (Midway): low on Sat Jan 02

Station KMDW: so far high 37.9°F, low 37.9°F, now 37.9°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.02 | 1.00 |  |  |  |
| 30° to 31° | 0.05 / 0.10 | 0.95 |  |  |  |
| 32° to 33° | 0.50 / 0.53 | 0.50 |  |  |  |
| 34° to 35° | 0.33 / 0.42 | 0.67 |  |  |  |
| 36° or above | 0.03 / 0.05 | 0.97 |  |  |  |

### Dallas (DFW): low on Sat Jan 02

Station KDFW: so far high 60.1°F, low 60.1°F, now 60.1°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 55° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° to 57° | 0.32 / 0.43 | 0.68 |  |  |  |
| 58° to 59° | 0.51 / 0.66 | 0.49 |  |  |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 |  |  |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | low already 60.1° |  |
| 64° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 60.1° |  |

### Washington (DCA): low on Sat Jan 02

Station KDCA: so far high 42.1°F, low 42.1°F, now 42.1°F at 01:52 local std (2 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 31° to 32° | 0.03 / 0.05 | 0.97 |  |  |  |
| 33° to 34° | 0.15 / 0.23 | 0.85 |  |  |  |
| 35° to 36° | 0.53 / 0.60 | 0.47 |  |  |  |
| 37° to 38° | 0.16 / 0.25 | 0.84 |  |  |  |
| 39° or above | 0.01 / 0.03 | 0.99 |  |  |  |

### Newark: low on Sat Jan 02

Station KEWR: so far high 35.1°F, low 35.1°F, now 35.1°F at 01:51 local std (2 readings). NWS hourly says the rest of the day bottoms near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.03 | 1.00 |  |  |  |
| 27° to 28° | 0.01 / 0.03 | 0.99 |  |  |  |
| 29° to 30° | 0.12 / 0.21 | 0.88 |  |  |  |
| 31° to 32° | 0.54 / 0.62 | 0.46 |  |  |  |
| 33° to 34° | 0.20 / 0.24 | 0.80 |  |  |  |
| 35° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): low on Sat Jan 02

Station KHOU: so far high 64.9°F, low 64.9°F, now 64.9°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 57° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.08 / 0.14 | 0.92 |  |  |  |
| 60° to 61° | 0.36 / 0.46 | 0.64 |  |  |  |
| 62° to 63° | 0.37 / 0.46 | 0.63 |  |  |  |
| 64° to 65° | 0.03 / 0.14 | 0.97 |  |  |  |
| 66° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 64.9° |  |

### Los Angeles (LAX): low on Fri Jan 01

Station KLAX: so far high 64.0°F, low 54.0°F, now 54.0°F at 22:53 local std (45 readings). NWS hourly says the rest of the day bottoms near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 48° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.03 | 1.00 |  |  |  |
| 51° to 52° | 0.14 / 0.25 | 0.86 |  |  |  |
| 53° to 54° | 0.77 / 0.87 | 0.23 |  |  |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | low already 54.0° |  |
| 57° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 54.0° |  |

### Las Vegas: low on Fri Jan 01

Station KLAS: so far high 62.1°F, low 48.0°F, now 48.0°F at 23:03 local std (26 readings). NWS hourly says the rest of the day bottoms near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.02 / 0.03 | 0.98 |  |  |  |
| 47° to 48° | 0.97 / 0.98 | 0.03 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 51° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |

### Miami: low on Sat Jan 02

Station KMIA: so far high 62.1°F, low 61.0°F, now 61.0°F at 01:53 local std (2 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 49° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.05 / 0.11 | 0.95 |  |  |  |
| 56° to 57° | 0.47 / 0.57 | 0.53 |  |  |  |
| 58° or above | 0.36 / 0.42 | 0.64 |  |  |  |

### Minneapolis: low on Sat Jan 02

Station KMSP: so far high 30.9°F, low 30.9°F, now 30.9°F at 00:53 local std (2 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 22° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.02 | 1.00 |  |  |  |
| 27° to 28° | 0.03 / 0.07 | 0.97 |  |  |  |
| 29° to 30° | 0.44 / 0.62 | 0.56 |  |  |  |
| 31° or above | 0.29 / 0.54 | 0.71 |  |  |  |

### New Orleans: low on Sat Jan 02

Station KMSY: so far high 57.0°F, low 57.0°F, now 57.0°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.05 / 0.09 | 0.95 |  |  |  |
| 49° to 50° | 0.25 / 0.40 | 0.75 |  |  |  |
| 51° to 52° | 0.38 / 0.46 | 0.62 |  |  |  |
| 53° to 54° | 0.03 / 0.11 | 0.97 |  |  |  |
| 55° or above | 0.02 / 0.13 | 0.98 |  |  |  |

### New York (Central Park): low on Sat Jan 02

Station KNYC: so far high 39.0°F, low 37.9°F, now 37.9°F at 01:51 local std (2 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.04 / 0.08 | 0.96 |  |  |  |
| 30° to 31° | 0.32 / 0.35 | 0.68 |  |  |  |
| 32° to 33° | 0.51 / 0.56 | 0.49 |  |  |  |
| 34° to 35° | 0.09 / 0.11 | 0.91 |  |  |  |
| 36° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: low on Sat Jan 02

Station KOKC: so far high 42.1°F, low 42.1°F, now 42.1°F at 00:52 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.83 / 0.88 | 0.17 |  |  |  |
| 40° to 41° | 0.12 / 0.20 | 0.88 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | low already 42.1° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | low already 42.1° |  |
| 48° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 42.1° |  |

### Philadelphia: low on Sat Jan 02

Station KPHL: so far high 37.0°F, low 37.0°F, now 37.0°F at 01:54 local std (2 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.02 | 1.00 |  |  |  |
| 31° to 32° | 0.13 / 0.22 | 0.87 |  |  |  |
| 33° to 34° | 0.59 / 0.64 | 0.41 |  |  |  |
| 35° or above | 0.16 / 0.26 | 0.84 |  |  |  |

### San Diego: low on Fri Jan 01

Station KSAN: so far high 69.1°F, low 55.9°F, now 60.1°F at 22:51 local std (56 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.03 / 0.05 | 0.97 |  |  |  |
| 54° or above | 0.97 / 0.98 | 0.03 |  |  |  |

### San Antonio: low on Sat Jan 02

Station KSAT: so far high 68.0°F, low 68.0°F, now 68.0°F at 00:51 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° to 60° | 0.00 / 0.02 | 1.00 |  |  |  |
| 61° to 62° | 0.01 / 0.04 | 0.99 |  |  |  |
| 63° to 64° | 0.06 / 0.17 | 0.94 |  |  |  |
| 65° to 66° | 0.49 / 0.68 | 0.51 |  |  |  |
| 67° or above | 0.26 / 0.41 | 0.74 |  |  |  |

### Louisville: low on Sat Jan 02

Station KSDF: so far high 48.0°F, low 46.9°F, now 46.9°F at 01:56 local std (3 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.01 / 0.10 | 0.99 |  |  |  |
| 30° to 31° | 0.01 / 0.03 | 0.99 |  |  |  |
| 32° to 33° | 0.08 / 0.25 | 0.92 |  |  |  |
| 34° to 35° | 0.42 / 0.47 | 0.58 |  |  |  |
| 36° to 37° | 0.31 / 0.45 | 0.69 |  |  |  |
| 38° or above | 0.03 / 0.04 | 0.97 |  |  |  |

### Seattle: low on Fri Jan 01

Station KSEA: so far high 48.9°F, low 39.0°F, now 39.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.12 / 0.21 | 0.88 |  |  |  |
| 37° to 38° | 0.82 / 0.89 | 0.18 |  |  |  |
| 39° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): low on Fri Jan 01

Station KSFO: so far high 55.0°F, low 50.0°F, now 52.0°F at 22:56 local std (23 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.98 / 1.00 | 0.02 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: low on Sat Jan 02

Station KTTN: so far high 33.1°F, low 33.1°F, now 33.1°F at 01:53 local std (2 readings). NWS hourly says the rest of the day bottoms near 30°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 23° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.04 / 0.23 | 0.96 |  |  |  |
| 28° to 29° | 0.13 / 0.32 | 0.87 |  |  |  |
| 30° to 31° | 0.58 / 0.75 | 0.42 |  |  |  |
| 32° or above | 0.00 / 0.01 | 1.00 |  |  |  |
