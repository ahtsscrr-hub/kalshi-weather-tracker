# Live bracket tracker

_Updated 2027-01-01 19:14 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 96 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHTSAN-27JAN01 | 6 | 1.00 | 0.91 | $-0.09 | - |
| KXHIGHTEWR-27JAN01 | 6 | 1.02 | 0.96 | $-0.31 | - |
| KXHIGHTDAL-27JAN01 | 6 | 1.03 | 0.91 | $-0.53 | - |
| KXHIGHPHIL-27JAN02 | 6 | 1.01 | 0.88 | $-0.56 | - |
| KXHIGHLAX-27JAN01 | 6 | 1.05 | 0.99 | $-0.57 | - |
| KXHIGHTMIN-27JAN01 | 6 | 1.05 | 0.97 | $-0.57 | - |
| KXHIGHTSDF-27JAN01 | 6 | 1.02 | 0.80 | $-0.57 | - |
| KXHIGHMIA-27JAN02 | 6 | 1.03 | 0.93 | $-0.59 | - |
| KXHIGHCHI-27JAN01 | 6 | 1.05 | 0.99 | $-0.60 | - |
| KXHIGHTBOS-27JAN01 | 6 | 1.06 | 0.98 | $-0.68 | - |
| KXHIGHNY-27JAN02 | 6 | 1.03 | 0.96 | $-0.70 | - |
| KXHIGHNY-27JAN01 | 6 | 1.06 | 1.00 | $-0.71 | - |
| KXHIGHTDAL-27JAN02 | 6 | 1.02 | 0.86 | $-0.72 | - |
| KXHIGHTMIN-27JAN02 | 6 | 1.05 | 0.98 | $-0.75 | - |
| KXHIGHMIA-27JAN01 | 6 | 1.06 | 1.00 | $-0.79 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Fri Jan 01

Station KAUS: so far high 73.9°F, low 64.0°F, now 73.9°F at 12:53 local std (17 readings). NWS hourly says the rest of the day peaks near 79°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 75° or below | 0.01 / 0.02 | 0.99 |  |  |  |
| 76° to 77° | 0.07 / 0.13 | 0.93 |  |  |  |
| 78° to 79° | 0.67 / 0.72 | 0.33 |  |  |  |
| 80° to 81° | 0.17 / 0.21 | 0.83 |  |  |  |
| 82° to 83° | 0.00 / 0.02 | 1.00 |  |  |  |
| 84° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Fri Jan 01

Station KMDW: so far high 43.0°F, low 35.1°F, now 43.0°F at 12:53 local std (13 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 43° to 44° | 0.96 / 0.97 | 0.04 |  |  |  |
| 45° to 46° | 0.03 / 0.04 | 0.97 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Fri Jan 01

Station KDEN: so far high 59.0°F, low 25.0°F, now 59.0°F at 11:53 local std (12 readings). NWS hourly says the rest of the day peaks near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 59° to 60° | 0.14 / 0.19 | 0.86 |  |  |  |
| 61° to 62° | 0.63 / 0.65 | 0.37 |  |  |  |
| 63° to 64° | 0.16 / 0.20 | 0.84 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Fri Jan 01

Station KLAX: so far high 64.0°F, low 57.9°F, now 63.0°F at 10:53 local std (29 readings). NWS hourly says the rest of the day peaks near 65°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 63° to 64° | 0.98 / 0.99 | 0.02 |  |  |  |
| 65° to 66° | 0.01 / 0.02 | 0.99 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Fri Jan 01

Station KMIA: so far high 75.0°F, low 57.0°F, now 75.0°F at 13:53 local std (14 readings). NWS hourly says the rest of the day peaks near 72°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 69° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 74° to 75° | 0.88 / 0.89 | 0.12 |  |  |  |
| 76° to 77° | 0.12 / 0.13 | 0.88 |  |  |  |
| 78° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Fri Jan 01

Station KNYC: so far high 44.1°F, low 32.0°F, now 44.1°F at 13:51 local std (14 readings). NWS hourly says the rest of the day peaks near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 44° to 45° | 0.95 / 0.96 | 0.05 |  |  |  |
| 46° to 47° | 0.05 / 0.06 | 0.95 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Fri Jan 01

Station KPHL: so far high 45.0°F, low 28.0°F, now 45.0°F at 13:54 local std (13 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 45° to 46° | 0.60 / 0.61 | 0.40 |  |  |  |
| 47° to 48° | 0.38 / 0.43 | 0.62 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Fri Jan 01

Station KATL: so far high 54.0°F, low 30.9°F, now 54.0°F at 13:52 local std (14 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 53° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 54° to 55° | 0.00 / 0.02 | 1.00 |  |  |  |
| 56° to 57° | 0.48 / 0.53 | 0.52 |  |  |  |
| 58° to 59° | 0.48 / 0.52 | 0.52 |  |  |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 |  |  |  |
| 62° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Fri Jan 01

Station KBOS: so far high 41.0°F, low 28.9°F, now 39.9°F at 13:54 local std (14 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 41.0° |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 | DEAD | high already 41.0° |  |
| 41° to 42° | 0.96 / 0.99 | 0.04 |  |  |  |
| 43° to 44° | 0.02 / 0.03 | 0.98 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Fri Jan 01

Station KDFW: so far high 75.0°F, low 55.0°F, now 75.0°F at 12:53 local std (18 readings). NWS hourly says the rest of the day peaks near 75°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 72° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° to 78° | 0.80 / 0.84 | 0.20 |  |  |  |
| 79° to 80° | 0.11 / 0.15 | 0.89 |  |  |  |
| 81° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Fri Jan 01

Station KDCA: so far high 48.0°F, low 30.0°F, now 48.0°F at 13:52 local std (15 readings). NWS hourly says the rest of the day peaks near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 47° to 48° | 0.08 / 0.09 | 0.92 |  |  |  |
| 49° to 50° | 0.90 / 0.93 | 0.10 |  |  |  |
| 51° to 52° | 0.01 / 0.02 | 0.99 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Fri Jan 01

Station KEWR: so far high 45.0°F, low 28.0°F, now 45.0°F at 13:51 local std (14 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 45° to 46° | 0.93 / 0.94 | 0.07 |  |  |  |
| 47° to 48° | 0.03 / 0.04 | 0.97 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Fri Jan 01

Station KHOU: so far high 78.1°F, low 59.0°F, now 78.1°F at 12:53 local std (24 readings). NWS hourly says the rest of the day peaks near 76°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 73° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 78.1° |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 | DEAD | high already 78.1° |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 | DEAD | high already 78.1° |  |
| 78° to 79° | 0.91 / 0.94 | 0.09 |  |  |  |
| 80° to 81° | 0.07 / 0.10 | 0.93 |  |  |  |
| 82° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Fri Jan 01

Station KLAS: so far high 59.0°F, low 52.0°F, now 59.0°F at 10:56 local std (12 readings). NWS hourly says the rest of the day peaks near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 59° to 60° | 0.27 / 0.28 | 0.73 |  |  |  |
| 61° to 62° | 0.49 / 0.53 | 0.51 |  |  |  |
| 63° or above | 0.20 / 0.25 | 0.80 |  |  |  |

### Minneapolis: high on Fri Jan 01

Station KMSP: so far high 32.0°F, low 30.0°F, now 32.0°F at 12:53 local std (17 readings). NWS hourly says the rest of the day peaks near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.96 / 0.99 | 0.04 |  |  |  |
| 36° to 37° | 0.01 / 0.02 | 0.99 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: high on Fri Jan 01

Station KMSY: so far high 70.0°F, low 46.9°F, now 70.0°F at 12:53 local std (14 readings). NWS hourly says the rest of the day peaks near 69°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 65° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 70° to 71° | 0.48 / 0.61 | 0.52 |  |  |  |
| 72° to 73° | 0.37 / 0.46 | 0.63 |  |  |  |
| 74° or above | 0.02 / 0.03 | 0.98 |  |  |  |

### Oklahoma City: high on Fri Jan 01

Station KOKC: so far high 60.1°F, low 39.9°F, now 60.1°F at 12:52 local std (19 readings). NWS hourly says the rest of the day peaks near 64°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 64° or below | 0.32 / 0.38 | 0.68 |  |  |  |
| 65° to 66° | 0.56 / 0.59 | 0.44 |  |  |  |
| 67° to 68° | 0.03 / 0.06 | 0.97 |  |  |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Fri Jan 01

Station KPHX: so far high 68.0°F, low 50.0°F, now 68.0°F at 11:51 local std (12 readings). NWS hourly says the rest of the day peaks near 76°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 73° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° to 75° | 0.18 / 0.20 | 0.82 |  |  |  |
| 76° to 77° | 0.72 / 0.75 | 0.28 |  |  |  |
| 78° to 79° | 0.07 / 0.10 | 0.93 |  |  |  |
| 80° to 81° | 0.00 / 0.01 | 1.00 |  |  |  |
| 82° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Fri Jan 01

Station KSAN: so far high 68.0°F, low 62.1°F, now 68.0°F at 10:51 local std (18 readings). NWS hourly says the rest of the day peaks near 66°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 68.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 | DEAD | high already 68.0° |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 | DEAD | high already 68.0° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° to 70° | 0.91 / 0.95 | 0.09 |  |  |  |
| 71° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Fri Jan 01

Station KSAT: so far high 77.0°F, low 63.0°F, now 77.0°F at 12:51 local std (21 readings). NWS hourly says the rest of the day peaks near 77°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 74° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 77.0° |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 | DEAD | high already 77.0° |  |
| 77° to 78° | 0.01 / 0.02 | 0.99 |  |  |  |
| 79° to 80° | 0.67 / 0.71 | 0.33 |  |  |  |
| 81° to 82° | 0.25 / 0.31 | 0.75 |  |  |  |
| 83° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Fri Jan 01

Station KSDF: so far high 50.0°F, low 28.9°F, now 50.0°F at 13:56 local std (14 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 50° to 51° | 0.09 / 0.14 | 0.91 |  |  |  |
| 52° to 53° | 0.62 / 0.70 | 0.38 |  |  |  |
| 54° to 55° | 0.08 / 0.14 | 0.92 |  |  |  |
| 56° or above | 0.01 / 0.02 | 0.99 |  |  |  |

### Seattle: high on Fri Jan 01

Station KSEA: so far high 46.9°F, low 39.0°F, now 46.9°F at 10:53 local std (11 readings). NWS hourly says the rest of the day peaks near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.10 / 0.16 | 0.90 |  |  |  |
| 49° to 50° | 0.80 / 0.83 | 0.20 |  |  |  |
| 51° or above | 0.03 / 0.06 | 0.97 |  |  |  |

### San Francisco (SFO): high on Fri Jan 01

Station KSFO: so far high 52.0°F, low 50.0°F, now 50.0°F at 10:56 local std (11 readings). NWS hourly says the rest of the day peaks near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 52.0° |  |
| 51° to 52° | 0.09 / 0.13 | 0.91 |  |  |  |
| 53° to 54° | 0.62 / 0.64 | 0.38 |  |  |  |
| 55° to 56° | 0.26 / 0.28 | 0.74 |  |  |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Fri Jan 01

Station KTTN: so far high 44.1°F, low 24.1°F, now 44.1°F at 13:53 local std (14 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 43° to 44° | 0.08 / 0.19 | 0.92 |  |  |  |
| 45° to 46° | 0.82 / 0.89 | 0.18 |  |  |  |
| 47° to 48° | 0.01 / 0.02 | 0.99 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Fri Jan 01

Station KATL: so far high 54.0°F, low 30.9°F, now 54.0°F at 13:52 local std (14 readings). NWS hourly says the rest of the day bottoms near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 24° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.99 / 1.00 | 0.01 | LEANING | low 30.9° but within 1° of the next bracket down |  |
| 33° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |

### Austin (Bergstrom): low on Fri Jan 01

Station KAUS: so far high 73.9°F, low 64.0°F, now 73.9°F at 12:53 local std (17 readings). NWS hourly says the rest of the day bottoms near 67°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 | LIKELY | past low, low 64.0° | **YES at 0.01** |

### Boston: low on Fri Jan 01

Station KBOS: so far high 41.0°F, low 28.9°F, now 39.9°F at 13:54 local std (14 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.01 / 0.03 | 0.99 |  |  |  |
| 28° to 29° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 28.9° |  |
| 30° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |

### Chicago (Midway): low on Fri Jan 01

Station KMDW: so far high 43.0°F, low 35.1°F, now 43.0°F at 12:53 local std (13 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.03 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.03 | 1.00 |  |  |  |
| 32° to 33° | 0.03 / 0.06 | 0.97 |  |  |  |
| 34° to 35° | 0.95 / 0.97 | 0.05 | LIKELY | past low, low 35.1° |  |
| 36° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): low on Fri Jan 01

Station KDFW: so far high 75.0°F, low 55.0°F, now 75.0°F at 12:53 local std (18 readings). NWS hourly says the rest of the day bottoms near 63°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 49° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 55.0° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 | DEAD | low already 55.0° |  |
| 58° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 55.0° |  |

### Washington (DCA): low on Fri Jan 01

Station KDCA: so far high 48.0°F, low 30.0°F, now 48.0°F at 13:52 local std (15 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 23° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.99 / 1.00 | 0.01 | LEANING | low 30.0° but within 1° of the next bracket down |  |
| 32° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.0° |  |

### Denver: low on Fri Jan 01

Station KDEN: so far high 59.0°F, low 25.0°F, now 59.0°F at 11:53 local std (12 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 25.0° |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |

### Newark: low on Fri Jan 01

Station KEWR: so far high 45.0°F, low 28.0°F, now 45.0°F at 13:51 local std (14 readings). NWS hourly says the rest of the day bottoms near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.99 / 1.00 | 0.01 | LEANING | low 28.0° but within 1° of the next bracket down |  |
| 30° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |

### Houston (Hobby): low on Fri Jan 01

Station KHOU: so far high 78.1°F, low 59.0°F, now 78.1°F at 12:53 local std (24 readings). NWS hourly says the rest of the day bottoms near 68°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 53° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° to 57° | 0.99 / 1.00 | 0.01 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 | LIKELY | past low, low 59.0° | **YES at 0.01** |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | low already 59.0° |  |
| 62° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 59.0° |  |

### Los Angeles (LAX): low on Fri Jan 01

Station KLAX: so far high 64.0°F, low 57.9°F, now 63.0°F at 10:53 local std (29 readings). NWS hourly says the rest of the day bottoms near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 48° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.14 / 0.17 | 0.86 |  |  |  |
| 51° to 52° | 0.38 / 0.50 | 0.62 |  |  |  |
| 53° to 54° | 0.25 / 0.29 | 0.75 |  |  |  |
| 55° to 56° | 0.04 / 0.11 | 0.96 |  |  |  |
| 57° or above | 0.02 / 0.03 | 0.98 |  |  |  |

### Las Vegas: low on Fri Jan 01

Station KLAS: so far high 59.0°F, low 52.0°F, now 59.0°F at 10:56 local std (12 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.14 / 0.23 | 0.86 |  |  |  |
| 47° to 48° | 0.41 / 0.50 | 0.59 |  |  |  |
| 49° to 50° | 0.23 / 0.35 | 0.77 |  |  |  |
| 51° or above | 0.08 / 0.11 | 0.92 |  |  |  |

### Miami: low on Fri Jan 01

Station KMIA: so far high 75.0°F, low 57.0°F, now 75.0°F at 13:53 local std (14 readings). NWS hourly says the rest of the day bottoms near 61°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 51° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° to 57° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 57.0° |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 | DEAD | low already 57.0° |  |
| 60° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 57.0° |  |

### Minneapolis: low on Fri Jan 01

Station KMSP: so far high 32.0°F, low 30.0°F, now 32.0°F at 12:53 local std (17 readings). NWS hourly says the rest of the day bottoms near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.02 | 1.00 |  |  |  |
| 28° to 29° | 0.01 / 0.04 | 0.99 |  |  |  |
| 30° or above | 0.96 / 0.99 | 0.04 |  |  |  |

### New Orleans: low on Fri Jan 01

Station KMSY: so far high 70.0°F, low 46.9°F, now 70.0°F at 12:53 local std (14 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.99 / 1.00 | 0.01 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | LEANING | low 46.9° but within 1° of the next bracket down |  |
| 49° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 46.9° |  |

### New York (Central Park): low on Fri Jan 01

Station KNYC: so far high 44.1°F, low 32.0°F, now 44.1°F at 13:51 local std (14 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.03 / 0.05 | 0.97 |  |  |  |
| 32° to 33° | 0.94 / 0.99 | 0.06 | LEANING | low 32.0° but within 1° of the next bracket down |  |
| 34° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Oklahoma City: low on Fri Jan 01

Station KOKC: so far high 60.1°F, low 39.9°F, now 60.1°F at 12:52 local std (19 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.03 / 0.06 | 0.97 |  |  |  |
| 38° to 39° | 0.94 / 0.97 | 0.06 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | LEANING | low 39.9° but within 1° of the next bracket down |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 46° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### Philadelphia: low on Fri Jan 01

Station KPHL: so far high 45.0°F, low 28.0°F, now 45.0°F at 13:54 local std (13 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 19° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.99 / 1.00 | 0.01 |  |  |  |
| 28° or above | 0.00 / 0.01 | 1.00 | LEANING | low 28.0° but within 1° of the next bracket down |  |

### Phoenix: low on Fri Jan 01

Station KPHX: so far high 68.0°F, low 50.0°F, now 68.0°F at 11:51 local std (12 readings). NWS hourly says the rest of the day bottoms near 64°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.02 | 1.00 |  |  |  |
| 49° to 50° | 0.97 / 1.00 | 0.03 | LIKELY | past low, low 50.0° |  |
| 51° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 50.0° |  |

### San Diego: low on Fri Jan 01

Station KSAN: so far high 68.0°F, low 62.1°F, now 68.0°F at 10:51 local std (18 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.03 | 1.00 |  |  |  |
| 50° to 51° | 0.06 / 0.13 | 0.94 |  |  |  |
| 52° to 53° | 0.24 / 0.28 | 0.76 |  |  |  |
| 54° or above | 0.55 / 0.70 | 0.45 |  |  |  |

### San Antonio: low on Fri Jan 01

Station KSAT: so far high 77.0°F, low 63.0°F, now 77.0°F at 12:51 local std (21 readings). NWS hourly says the rest of the day bottoms near 66°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° to 60° | 0.01 / 0.07 | 0.99 |  |  |  |
| 61° or above | 0.93 / 0.99 | 0.07 | LIKELY | past low, low 63.0° |  |

### Louisville: low on Fri Jan 01

Station KSDF: so far high 50.0°F, low 28.9°F, now 50.0°F at 13:56 local std (14 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 28.9° |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |
| 34° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |

### Seattle: low on Fri Jan 01

Station KSEA: so far high 46.9°F, low 39.0°F, now 46.9°F at 10:53 local std (11 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.01 / 0.03 | 0.99 |  |  |  |
| 35° to 36° | 0.16 / 0.23 | 0.84 |  |  |  |
| 37° to 38° | 0.38 / 0.40 | 0.62 |  |  |  |
| 39° or above | 0.34 / 0.38 | 0.66 |  |  |  |

### San Francisco (SFO): low on Fri Jan 01

Station KSFO: so far high 52.0°F, low 50.0°F, now 50.0°F at 10:56 local std (11 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.11 / 0.20 | 0.89 |  |  |  |
| 48° to 49° | 0.82 / 0.83 | 0.18 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: low on Fri Jan 01

Station KTTN: so far high 44.1°F, low 24.1°F, now 44.1°F at 13:53 local std (14 readings). NWS hourly says the rest of the day bottoms near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 17° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 18° to 19° | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.99 / 1.00 | 0.01 | LEANING | low 24.1° but within 1° of the next bracket down |  |
| 26° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 24.1° |  |
