# Live bracket tracker

_Updated 2026-12-27 05:59 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 64 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHTNOLA-26DEC27 | 6 | 0.98 | 0.84 | $-0.24 | - |
| KXHIGHTOKC-26DEC27 | 6 | 1.00 | 0.92 | $-0.35 | - |
| KXHIGHMIA-26DEC27 | 6 | 1.00 | 0.94 | $-0.48 | - |
| KXHIGHTDAL-26DEC27 | 6 | 1.02 | 0.93 | $-0.61 | - |
| KXLOWTMIN-26DEC27 | 6 | 1.02 | 0.78 | $-0.61 | - |
| KXHIGHTATL-26DEC27 | 6 | 1.05 | 0.96 | $-0.66 | - |
| KXLOWTLV-26DEC27 | 6 | 1.02 | 0.81 | $-0.69 | - |
| KXHIGHNY-26DEC27 | 6 | 1.03 | 0.97 | $-0.73 | - |
| KXHIGHTMIN-26DEC27 | 6 | 1.05 | 0.98 | $-0.73 | - |
| KXLOWTPHX-26DEC27 | 6 | 1.03 | 0.78 | $-0.79 | - |
| KXLOWTCHI-26DEC27 | 6 | 1.03 | 0.87 | $-0.82 | - |
| KXHIGHTBOS-26DEC27 | 6 | 1.05 | 0.93 | $-0.94 | - |
| KXHIGHTSATX-26DEC27 | 6 | 1.06 | 0.95 | $-0.95 | - |
| KXHIGHLAX-26DEC27 | 6 | 1.05 | 0.97 | $-0.97 | - |
| KXLOWTAUS-26DEC27 | 6 | 1.07 | 0.91 | $-0.98 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Sat Dec 26

Station KAUS: so far high 75.0°F, low 32.0°F, now 57.9°F at 23:53 local std (24 readings). NWS hourly says the rest of the day peaks near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 70° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 75° to 76° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 75.0° |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 |  |  |  |
| 79° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Sat Dec 26

Station KMDW: so far high 44.1°F, low 36.0°F, now 41.0°F at 23:53 local std (24 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 43° to 44° | 0.99 / 1.00 | 0.01 | LEANING | high 44.1° but within 1° of the next bracket up |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Sat Dec 26

Station KDEN: so far high 44.1°F, low 19.9°F, now 23.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 31°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 44.1° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Sat Dec 26

Station KLAX: so far high 72.0°F, low 48.0°F, now 59.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 66° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 71° to 72° | 0.99 / 1.00 | 0.01 | LEANING | high 72.0° but within 1° of the next bracket up |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Sun Dec 27

Station KMIA: so far high 72.0°F, low 72.0°F, now 72.0°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 75° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° to 77° | 0.06 / 0.07 | 0.94 |  |  |  |
| 78° to 79° | 0.35 / 0.36 | 0.65 |  |  |  |
| 80° to 81° | 0.46 / 0.47 | 0.54 |  |  |  |
| 82° to 83° | 0.06 / 0.07 | 0.94 |  |  |  |
| 84° or above | 0.01 / 0.02 | 0.99 |  |  |  |

### New York (Central Park): high on Sun Dec 27

Station KNYC: so far high 43.0°F, low 43.0°F, now 43.0°F at 00:51 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.04 / 0.05 | 0.96 |  |  |  |
| 46° to 47° | 0.58 / 0.59 | 0.42 |  |  |  |
| 48° to 49° | 0.31 / 0.32 | 0.69 |  |  |  |
| 50° to 51° | 0.04 / 0.05 | 0.96 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Sun Dec 27

Station KPHL: so far high 37.9°F, low 37.9°F, now 37.9°F at 00:54 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.24 / 0.25 | 0.76 |  |  |  |
| 46° to 47° | 0.38 / 0.42 | 0.62 |  |  |  |
| 48° to 49° | 0.30 / 0.32 | 0.70 |  |  |  |
| 50° to 51° | 0.03 / 0.04 | 0.97 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Sun Dec 27

Station KATL: so far high 42.1°F, low 42.1°F, now 42.1°F at 00:52 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.89 / 0.92 | 0.11 |  |  |  |
| 47° to 48° | 0.07 / 0.09 | 0.93 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Sun Dec 27

Station KBOS: so far high 39.9°F, low 39.9°F, now 39.9°F at 00:54 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.01 / 0.02 | 0.99 |  |  |  |
| 47° to 48° | 0.42 / 0.48 | 0.58 |  |  |  |
| 49° to 50° | 0.46 / 0.48 | 0.54 |  |  |  |
| 51° to 52° | 0.04 / 0.05 | 0.96 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Sun Dec 27

Station KDCA: so far high 39.9°F, low 39.9°F, now 39.9°F at 00:52 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.01 / 0.02 | 0.99 |  |  |  |
| 44° to 45° | 0.24 / 0.27 | 0.76 |  |  |  |
| 46° to 47° | 0.40 / 0.46 | 0.60 |  |  |  |
| 48° to 49° | 0.20 / 0.26 | 0.80 |  |  |  |
| 50° to 51° | 0.04 / 0.05 | 0.96 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Sun Dec 27

Station KEWR: so far high 39.9°F, low 39.9°F, now 39.9°F at 00:51 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.26 / 0.29 | 0.74 |  |  |  |
| 47° to 48° | 0.42 / 0.46 | 0.58 |  |  |  |
| 49° to 50° | 0.20 / 0.24 | 0.80 |  |  |  |
| 51° to 52° | 0.03 / 0.07 | 0.97 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Sat Dec 26

Station KLAS: so far high 54.0°F, low 32.0°F, now 43.0°F at 20:56 local std (21 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 51° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 54.0° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Sat Dec 26

Station KPHX: so far high 70.0°F, low 36.0°F, now 51.1°F at 22:51 local std (24 readings). NWS hourly says the rest of the day peaks near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 65° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 70° to 71° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 70.0° |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Sat Dec 26

Station KSAN: so far high 72.0°F, low 43.0°F, now 53.1°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 67° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 72° to 73° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 72.0° |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Sat Dec 26

Station KSEA: so far high 50.0°F, low 39.9°F, now 43.0°F at 21:53 local std (24 readings). NWS hourly says the rest of the day peaks near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 50° to 51° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 50.0° |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Sat Dec 26

Station KSFO: so far high 60.1°F, low 51.1°F, now 52.0°F at 20:56 local std (30 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 59° to 60° | 0.99 / 1.00 | 0.01 | LEANING | high 60.1° but within 1° of the next bracket up |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Sun Dec 27

Station KTTN: so far high 35.1°F, low 35.1°F, now 35.1°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.01 / 0.02 | 0.99 |  |  |  |
| 44° to 45° | 0.28 / 0.49 | 0.72 |  |  |  |
| 46° to 47° | 0.36 / 0.47 | 0.64 |  |  |  |
| 48° to 49° | 0.10 / 0.16 | 0.90 |  |  |  |
| 50° to 51° | 0.02 / 0.07 | 0.98 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Sun Dec 27

Station KATL: so far high 42.1°F, low 42.1°F, now 42.1°F at 00:52 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.01 / 0.03 | 0.99 |  |  |  |
| 35° to 36° | 0.10 / 0.14 | 0.90 |  |  |  |
| 37° or above | 0.86 / 0.91 | 0.14 |  |  |  |

### Boston: low on Sun Dec 27

Station KBOS: so far high 39.9°F, low 39.9°F, now 39.9°F at 00:54 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.02 | 1.00 |  |  |  |
| 33° to 34° | 0.06 / 0.14 | 0.94 |  |  |  |
| 35° to 36° | 0.36 / 0.43 | 0.64 |  |  |  |
| 37° to 38° | 0.36 / 0.44 | 0.64 |  |  |  |
| 39° or above | 0.01 / 0.05 | 0.99 |  |  |  |

### Washington (DCA): low on Sun Dec 27

Station KDCA: so far high 39.9°F, low 39.9°F, now 39.9°F at 00:52 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 19° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.02 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.02 | 1.00 |  |  |  |
| 26° to 27° | 0.04 / 0.08 | 0.96 |  |  |  |
| 28° or above | 0.93 / 0.99 | 0.07 |  |  |  |

### Denver: low on Sat Dec 26

Station KDEN: so far high 44.1°F, low 19.9°F, now 23.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 29°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 19.9° |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.9° |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.9° |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.9° |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.9° |  |
| 30° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 19.9° |  |

### Newark: low on Sun Dec 27

Station KEWR: so far high 39.9°F, low 39.9°F, now 39.9°F at 00:51 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.02 | 1.00 |  |  |  |
| 29° to 30° | 0.01 / 0.13 | 0.99 |  |  |  |
| 31° to 32° | 0.15 / 0.32 | 0.85 |  |  |  |
| 33° to 34° | 0.25 / 0.56 | 0.75 |  |  |  |
| 35° or above | 0.13 / 0.44 | 0.87 |  |  |  |

### Los Angeles (LAX): low on Sat Dec 26

Station KLAX: so far high 72.0°F, low 48.0°F, now 59.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.02 | 1.00 |  |  |  |
| 47° to 48° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 48.0° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 53° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |

### Las Vegas: low on Sat Dec 26

Station KLAS: so far high 54.0°F, low 32.0°F, now 43.0°F at 20:56 local std (21 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 32.0° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 37° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Miami: low on Sun Dec 27

Station KMIA: so far high 72.0°F, low 72.0°F, now 72.0°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.11 / 0.19 | 0.89 |  |  |  |
| 65° to 66° | 0.29 / 0.37 | 0.71 |  |  |  |
| 67° to 68° | 0.30 / 0.38 | 0.70 |  |  |  |
| 69° to 70° | 0.05 / 0.08 | 0.95 |  |  |  |
| 71° or above | 0.00 / 0.03 | 1.00 |  |  |  |

### New York (Central Park): low on Sun Dec 27

Station KNYC: so far high 43.0°F, low 43.0°F, now 43.0°F at 00:51 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.02 / 0.05 | 0.98 |  |  |  |
| 34° to 35° | 0.22 / 0.27 | 0.78 |  |  |  |
| 36° to 37° | 0.16 / 0.21 | 0.84 |  |  |  |
| 38° to 39° | 0.49 / 0.50 | 0.51 |  |  |  |
| 40° or above | 0.11 / 0.18 | 0.89 |  |  |  |

### Philadelphia: low on Sun Dec 27

Station KPHL: so far high 37.9°F, low 37.9°F, now 37.9°F at 00:54 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.02 | 1.00 |  |  |  |
| 30° to 31° | 0.15 / 0.24 | 0.85 |  |  |  |
| 32° to 33° | 0.40 / 0.53 | 0.60 |  |  |  |
| 34° or above | 0.19 / 0.32 | 0.81 |  |  |  |

### Phoenix: low on Sat Dec 26

Station KPHX: so far high 70.0°F, low 36.0°F, now 51.1°F at 22:51 local std (24 readings). NWS hourly says the rest of the day bottoms near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.99 / 1.00 | 0.01 | LEANING | low 36.0° but within 1° of the next bracket down |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 40° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### San Diego: low on Sat Dec 26

Station KSAN: so far high 72.0°F, low 43.0°F, now 53.1°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.02 | 1.00 |  |  |  |
| 43° to 44° | 0.98 / 1.00 | 0.02 | LEANING | low 43.0° but within 1° of the next bracket down |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |
| 47° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |

### Seattle: low on Sat Dec 26

Station KSEA: so far high 50.0°F, low 39.9°F, now 43.0°F at 21:53 local std (24 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.03 / 0.08 | 0.97 |  |  |  |
| 40° to 41° | 0.92 / 0.98 | 0.08 | LEANING | low 39.9° but within 1° of the next bracket down |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### San Francisco (SFO): low on Sat Dec 26

Station KSFO: so far high 60.1°F, low 51.1°F, now 52.0°F at 20:56 local std (30 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.02 | 1.00 |  |  |  |
| 47° to 48° | 0.15 / 0.29 | 0.85 |  |  |  |
| 49° to 50° | 0.71 / 0.81 | 0.29 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |

### Trenton: low on Sun Dec 27

Station KTTN: so far high 35.1°F, low 35.1°F, now 35.1°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 22° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.03 | 1.00 |  |  |  |
| 25° to 26° | 0.06 / 0.09 | 0.94 |  |  |  |
| 27° to 28° | 0.33 / 0.46 | 0.67 |  |  |  |
| 29° to 30° | 0.29 / 0.35 | 0.71 |  |  |  |
| 31° or above | 0.17 / 0.20 | 0.83 |  |  |  |
