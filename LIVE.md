# Live bracket tracker

_Updated 2026-12-12 06:39 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 62 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHTHOU-26DEC12 | 6 | 0.97 | 0.90 | $-0.19 | - |
| KXHIGHTDAL-26DEC12 | 6 | 1.00 | 0.93 | $-0.41 | - |
| KXHIGHTSATX-26DEC12 | 6 | 1.00 | 0.94 | $-0.44 | - |
| KXHIGHTLV-26DEC12 | 6 | 1.01 | 0.95 | $-0.46 | - |
| KXLOWTAUS-26DEC12 | 6 | 1.00 | 0.68 | $-0.48 | - |
| KXHIGHTPHX-26DEC12 | 6 | 1.02 | 0.96 | $-0.55 | - |
| KXHIGHDEN-26DEC12 | 6 | 1.02 | 0.94 | $-0.64 | - |
| KXHIGHTBOS-26DEC12 | 6 | 1.04 | 0.96 | $-0.67 | - |
| KXHIGHMIA-26DEC12 | 6 | 1.03 | 0.97 | $-0.73 | - |
| KXHIGHTSFO-26DEC12 | 6 | 1.04 | 0.96 | $-0.73 | - |
| KXHIGHTSDF-26DEC12 | 6 | 1.03 | 0.91 | $-0.76 | - |
| KXHIGHCHI-26DEC12 | 6 | 1.04 | 0.98 | $-0.84 | - |
| KXHIGHPHIL-26DEC12 | 6 | 1.05 | 0.98 | $-0.90 | - |
| KXLOWTLV-26DEC12 | 6 | 1.05 | 0.85 | $-0.96 | - |
| KXHIGHLAX-26DEC12 | 6 | 1.06 | 0.99 | $-1.03 | - |

## Today's brackets vs observations

### Denver: high on Fri Dec 11

Station KDEN: so far high 61.0°F, low 30.0°F, now 30.0°F at 22:53 local std (21 readings). NWS hourly says the rest of the day peaks near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 61.0° |  |
| 63° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Fri Dec 11

Station KLAX: so far high 70.0°F, low 51.1°F, now 59.0°F at 21:53 local std (20 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 68° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 69° to 70° | 0.99 / 1.00 | 0.01 | LEANING | high 70.0° but within 1° of the next bracket up |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Sat Dec 12

Station KMIA: so far high 60.1°F, low 60.1°F, now 60.1°F at 00:53 local std (1 readings). NWS hourly says the rest of the day peaks near 78°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 74° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° to 76° | 0.03 / 0.04 | 0.97 |  |  |  |
| 77° to 78° | 0.52 / 0.53 | 0.48 |  |  |  |
| 79° to 80° | 0.41 / 0.42 | 0.59 |  |  |  |
| 81° to 82° | 0.01 / 0.02 | 0.99 |  |  |  |
| 83° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Sat Dec 12

Station KNYC: so far high 43.0°F, low 43.0°F, now 43.0°F at 00:51 local std (1 readings). NWS hourly says the rest of the day peaks near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.01 / 0.02 | 0.99 |  |  |  |
| 46° to 47° | 0.42 / 0.45 | 0.58 |  |  |  |
| 48° to 49° | 0.55 / 0.56 | 0.45 |  |  |  |
| 50° to 51° | 0.02 / 0.03 | 0.98 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Sat Dec 12

Station KPHL: so far high 42.1°F, low 42.1°F, now 42.1°F at 00:54 local std (1 readings). NWS hourly says the rest of the day peaks near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.02 / 0.03 | 0.98 |  |  |  |
| 48° to 49° | 0.59 / 0.61 | 0.41 |  |  |  |
| 50° to 51° | 0.37 / 0.38 | 0.63 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Sat Dec 12

Station KATL: so far high 39.9°F, low 39.9°F, now 39.9°F at 00:52 local std (1 readings). NWS hourly says the rest of the day peaks near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.14 / 0.16 | 0.86 |  |  |  |
| 55° to 56° | 0.62 / 0.63 | 0.38 |  |  |  |
| 57° to 58° | 0.23 / 0.24 | 0.77 |  |  |  |
| 59° to 60° | 0.01 / 0.02 | 0.99 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Sat Dec 12

Station KBOS: so far high 39.0°F, low 39.0°F, now 39.0°F at 00:54 local std (1 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.15 / 0.17 | 0.85 |  |  |  |
| 48° to 49° | 0.79 / 0.81 | 0.21 |  |  |  |
| 50° to 51° | 0.02 / 0.03 | 0.98 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Sat Dec 12

Station KDCA: so far high 39.9°F, low 39.9°F, now 39.9°F at 00:52 local std (1 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 48° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.01 / 0.02 | 0.99 |  |  |  |
| 51° to 52° | 0.77 / 0.82 | 0.23 |  |  |  |
| 53° to 54° | 0.20 / 0.22 | 0.80 |  |  |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Sat Dec 12

Station KEWR: so far high 43.0°F, low 43.0°F, now 43.0°F at 00:51 local std (1 readings). NWS hourly says the rest of the day peaks near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.03 / 0.06 | 0.97 |  |  |  |
| 49° to 50° | 0.79 / 0.82 | 0.21 |  |  |  |
| 51° to 52° | 0.17 / 0.21 | 0.83 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Fri Dec 11

Station KLAS: so far high 59.0°F, low 39.9°F, now 46.0°F at 21:56 local std (20 readings). NWS hourly says the rest of the day peaks near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 57° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 58° to 59° | 0.99 / 1.00 | 0.01 | LEANING | high 59.0° but within 1° of the next bracket up |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 |  |  |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 |  |  |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 |  |  |  |
| 66° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Fri Dec 11

Station KPHX: so far high 71.1°F, low 50.0°F, now 54.0°F at 22:51 local std (21 readings). NWS hourly says the rest of the day peaks near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 68° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 71° to 72° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 71.1° |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Fri Dec 11

Station KSAN: so far high 71.1°F, low 48.0°F, now 64.9°F at 21:51 local std (24 readings). NWS hourly says the rest of the day peaks near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 68° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 71° to 72° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 71.1° |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Sat Dec 12

Station KSDF: so far high 37.9°F, low 37.9°F, now 37.9°F at 00:56 local std (1 readings). NWS hourly says the rest of the day peaks near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 53° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.02 / 0.03 | 0.98 |  |  |  |
| 56° to 57° | 0.12 / 0.17 | 0.88 |  |  |  |
| 58° to 59° | 0.56 / 0.58 | 0.44 |  |  |  |
| 60° to 61° | 0.21 / 0.23 | 0.79 |  |  |  |
| 62° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Fri Dec 11

Station KSEA: so far high 44.1°F, low 37.9°F, now 39.0°F at 21:53 local std (25 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 44.1° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Fri Dec 11

Station KSFO: so far high 55.9°F, low 46.9°F, now 52.0°F at 21:56 local std (21 readings). NWS hourly says the rest of the day peaks near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.9° |  |
| 55° to 56° | 0.99 / 1.00 | 0.01 | LEANING | high 55.9° but within 1° of the next bracket up |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Sat Dec 12

Station KTTN: so far high 39.9°F, low 39.9°F, now 39.9°F at 00:53 local std (1 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.21 / 0.25 | 0.79 |  |  |  |
| 48° to 49° | 0.76 / 0.78 | 0.24 |  |  |  |
| 50° to 51° | 0.02 / 0.03 | 0.98 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Sat Dec 12

Station KATL: so far high 39.9°F, low 39.9°F, now 39.9°F at 00:52 local std (1 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.02 | 1.00 |  |  |  |
| 33° to 34° | 0.44 / 0.45 | 0.56 |  |  |  |
| 35° to 36° | 0.52 / 0.53 | 0.48 |  |  |  |
| 37° or above | 0.04 / 0.08 | 0.96 |  |  |  |

### Boston: low on Sat Dec 12

Station KBOS: so far high 39.0°F, low 39.0°F, now 39.0°F at 00:54 local std (1 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.01 / 0.04 | 0.99 |  |  |  |
| 32° to 33° | 0.09 / 0.26 | 0.91 |  |  |  |
| 34° to 35° | 0.43 / 0.58 | 0.57 |  |  |  |
| 36° to 37° | 0.18 / 0.36 | 0.82 |  |  |  |
| 38° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): low on Sat Dec 12

Station KDCA: so far high 39.9°F, low 39.9°F, now 39.9°F at 00:52 local std (1 readings). NWS hourly says the rest of the day bottoms near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.02 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.02 | 1.00 |  |  |  |
| 32° to 33° | 0.27 / 0.35 | 0.73 |  |  |  |
| 34° to 35° | 0.42 / 0.48 | 0.58 |  |  |  |
| 36° or above | 0.28 / 0.34 | 0.72 |  |  |  |

### Denver: low on Fri Dec 11

Station KDEN: so far high 61.0°F, low 30.0°F, now 30.0°F at 22:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 24° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.09 / 0.27 | 0.91 |  |  |  |
| 29° to 30° | 0.75 / 0.82 | 0.25 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 | DEAD | low already 30.0° |  |
| 33° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.0° |  |

### Newark: low on Sat Dec 12

Station KEWR: so far high 43.0°F, low 43.0°F, now 43.0°F at 00:51 local std (1 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.02 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.02 | 1.00 |  |  |  |
| 34° to 35° | 0.19 / 0.39 | 0.81 |  |  |  |
| 36° to 37° | 0.42 / 0.62 | 0.58 |  |  |  |
| 38° or above | 0.08 / 0.27 | 0.92 |  |  |  |

### Los Angeles (LAX): low on Fri Dec 11

Station KLAX: so far high 70.0°F, low 51.1°F, now 59.0°F at 21:53 local std (20 readings). NWS hourly says the rest of the day bottoms near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.99 / 1.00 | 0.01 | LEANING | low 51.1° but within 1° of the next bracket down |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |
| 55° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |

### Las Vegas: low on Fri Dec 11

Station KLAS: so far high 59.0°F, low 39.9°F, now 46.0°F at 21:56 local std (20 readings). NWS hourly says the rest of the day bottoms near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 39.9° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 45° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### Miami: low on Sat Dec 12

Station KMIA: so far high 60.1°F, low 60.1°F, now 60.1°F at 00:53 local std (1 readings). NWS hourly says the rest of the day bottoms near 58°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.04 / 0.11 | 0.96 |  |  |  |
| 57° to 58° | 0.48 / 0.73 | 0.52 |  |  |  |
| 59° to 60° | 0.20 / 0.42 | 0.80 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): low on Sat Dec 12

Station KNYC: so far high 43.0°F, low 43.0°F, now 43.0°F at 00:51 local std (1 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 34° to 35° | 0.01 / 0.02 | 0.99 |  |  |  |
| 36° to 37° | 0.07 / 0.11 | 0.93 |  |  |  |
| 38° to 39° | 0.44 / 0.54 | 0.56 |  |  |  |
| 40° to 41° | 0.38 / 0.42 | 0.62 |  |  |  |
| 42° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: low on Sat Dec 12

Station KPHL: so far high 42.1°F, low 42.1°F, now 42.1°F at 00:54 local std (1 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.02 | 1.00 |  |  |  |
| 33° to 34° | 0.01 / 0.04 | 0.99 |  |  |  |
| 35° to 36° | 0.36 / 0.45 | 0.64 |  |  |  |
| 37° to 38° | 0.46 / 0.54 | 0.54 |  |  |  |
| 39° or above | 0.00 / 0.02 | 1.00 |  |  |  |

### Phoenix: low on Fri Dec 11

Station KPHX: so far high 71.1°F, low 50.0°F, now 54.0°F at 22:51 local std (21 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 50.0° |  |

### San Diego: low on Fri Dec 11

Station KSAN: so far high 71.1°F, low 48.0°F, now 64.9°F at 21:51 local std (24 readings). NWS hourly says the rest of the day bottoms near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 48.0° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 55° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |

### Louisville: low on Sat Dec 12

Station KSDF: so far high 37.9°F, low 37.9°F, now 37.9°F at 00:56 local std (1 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.02 | 1.00 |  |  |  |
| 34° to 35° | 0.06 / 0.49 | 0.94 |  |  |  |
| 36° to 37° | 0.25 / 0.70 | 0.75 |  |  |  |
| 38° or above | 0.03 / 0.20 | 0.97 |  |  |  |

### Seattle: low on Fri Dec 11

Station KSEA: so far high 44.1°F, low 37.9°F, now 39.0°F at 21:53 local std (25 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.10 / 0.20 | 0.90 |  |  |  |
| 37° to 38° | 0.80 / 0.90 | 0.20 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |
| 43° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |

### San Francisco (SFO): low on Fri Dec 11

Station KSFO: so far high 55.9°F, low 46.9°F, now 52.0°F at 21:56 local std (21 readings). NWS hourly says the rest of the day bottoms near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.01 / 0.02 | 0.99 |  |  |  |
| 47° to 48° | 0.99 / 1.00 | 0.01 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.9° |  |
| 51° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 46.9° |  |

### Trenton: low on Sat Dec 12

Station KTTN: so far high 39.9°F, low 39.9°F, now 39.9°F at 00:53 local std (1 readings). NWS hourly says the rest of the day bottoms near 31°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 28° to 29° | 0.01 / 0.06 | 0.99 |  |  |  |
| 30° to 31° | 0.10 / 0.29 | 0.90 |  |  |  |
| 32° to 33° | 0.39 / 0.59 | 0.61 |  |  |  |
| 34° to 35° | 0.22 / 0.27 | 0.78 |  |  |  |
| 36° or above | 0.01 / 0.03 | 0.99 |  |  |  |
