# Live bracket tracker

_Updated 2026-12-16 06:55 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 62 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXLOWTNYC-26DEC16 | 6 | 0.98 | 0.88 | $-0.27 | - |
| KXLOWTPHIL-26DEC16 | 6 | 0.98 | 0.76 | $-0.30 | - |
| KXHIGHTMIN-26DEC16 | 6 | 1.01 | 0.90 | $-0.51 | - |
| KXHIGHTSEA-26DEC16 | 6 | 1.01 | 0.93 | $-0.56 | - |
| KXLOWTBOS-26DEC16 | 6 | 1.01 | 0.85 | $-0.56 | - |
| KXLOWTSEA-26DEC16 | 6 | 1.06 | 0.98 | $-0.70 | - |
| KXHIGHTSFO-26DEC16 | 6 | 1.02 | 0.92 | $-0.71 | - |
| KXHIGHAUS-26DEC16 | 6 | 1.04 | 0.98 | $-0.72 | - |
| KXHIGHNY-26DEC16 | 6 | 1.06 | 0.95 | $-0.79 | - |
| KXHIGHTHOU-26DEC16 | 6 | 1.04 | 0.98 | $-0.79 | - |
| KXHIGHTLV-26DEC16 | 6 | 1.05 | 0.96 | $-0.79 | - |
| KXLOWTDEN-26DEC16 | 6 | 1.04 | 0.85 | $-0.84 | - |
| KXHIGHLAX-26DEC16 | 6 | 1.05 | 0.94 | $-0.93 | - |
| KXHIGHCHI-26DEC16 | 6 | 1.06 | 1.00 | $-0.96 | - |
| KXHIGHPHIL-26DEC16 | 6 | 1.08 | 1.00 | $-1.00 | - |

## Today's brackets vs observations

### Denver: high on Tue Dec 15

Station KDEN: so far high 54.0°F, low 17.1°F, now 36.0°F at 23:46 local std (24 readings). NWS hourly says the rest of the day peaks near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 54.0° |  |
| 56° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Tue Dec 15

Station KLAX: so far high 75.0°F, low 52.0°F, now 60.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 61°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 71° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 74° to 75° | 0.99 / 1.00 | 0.01 | LEANING | high 75.0° but within 1° of the next bracket up |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 |  |  |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 |  |  |  |
| 80° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Wed Dec 16

Station KMIA: so far high 66.9°F, low 66.9°F, now 66.9°F at 00:53 local std (1 readings). NWS hourly says the rest of the day peaks near 70°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 66° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.05 / 0.06 | 0.95 |  |  |  |
| 69° to 70° | 0.50 / 0.54 | 0.50 |  |  |  |
| 71° to 72° | 0.32 / 0.34 | 0.68 |  |  |  |
| 73° to 74° | 0.11 / 0.12 | 0.89 |  |  |  |
| 75° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Wed Dec 16

Station KNYC: so far high 57.0°F, low 52.0°F, now 52.0°F at 01:51 local std (3 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.11 / 0.12 | 0.89 | DEAD | high already 57.0° | **NO at 0.89** |
| 57° to 58° | 0.84 / 0.90 | 0.16 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Wed Dec 16

Station KPHL: so far high 50.0°F, low 48.9°F, now 48.9°F at 01:03 local std (2 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 51° or below | 0.87 / 0.90 | 0.13 |  |  |  |
| 52° to 53° | 0.10 / 0.11 | 0.90 |  |  |  |
| 54° to 55° | 0.03 / 0.04 | 0.97 |  |  |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Wed Dec 16

Station KATL: so far high 33.1°F, low 32.0°F, now 33.1°F at 01:52 local std (2 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.10 / 0.13 | 0.90 |  |  |  |
| 48° to 49° | 0.65 / 0.68 | 0.35 |  |  |  |
| 50° to 51° | 0.20 / 0.22 | 0.80 |  |  |  |
| 52° or above | 0.01 / 0.02 | 0.99 |  |  |  |

### Boston: high on Wed Dec 16

Station KBOS: so far high 60.1°F, low 60.1°F, now 60.1°F at 00:54 local std (2 readings). NWS hourly says the rest of the day peaks near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 55° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 60° to 61° | 0.81 / 0.85 | 0.19 |  |  |  |
| 62° to 63° | 0.12 / 0.16 | 0.88 |  |  |  |
| 64° or above | 0.02 / 0.04 | 0.98 |  |  |  |

### Washington (DCA): high on Wed Dec 16

Station KDCA: so far high 44.1°F, low 44.1°F, now 44.1°F at 00:52 local std (1 readings). NWS hourly says the rest of the day peaks near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.74 / 0.83 | 0.26 |  |  |  |
| 48° to 49° | 0.16 / 0.21 | 0.84 |  |  |  |
| 50° to 51° | 0.01 / 0.02 | 0.99 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Wed Dec 16

Station KEWR: so far high 53.1°F, low 53.1°F, now 53.1°F at 01:51 local std (3 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.92 / 0.97 | 0.08 |  |  |  |
| 57° to 58° | 0.03 / 0.08 | 0.97 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Tue Dec 15

Station KLAS: so far high 60.1°F, low 39.9°F, now 46.0°F at 21:56 local std (22 readings). NWS hourly says the rest of the day peaks near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 59° to 60° | 0.99 / 1.00 | 0.01 | LEANING | high 60.1° but within 1° of the next bracket up |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Wed Dec 16

Station KOKC: so far high 32.0°F, low 32.0°F, now 32.0°F at 00:52 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 51° or below | 0.04 / 0.06 | 0.96 |  |  |  |
| 52° to 53° | 0.27 / 0.29 | 0.73 |  |  |  |
| 54° to 55° | 0.51 / 0.60 | 0.49 |  |  |  |
| 56° to 57° | 0.07 / 0.09 | 0.93 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Tue Dec 15

Station KPHX: so far high 66.9°F, low 44.1°F, now 51.1°F at 23:51 local std (24 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 64° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.9° |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 66.9° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Tue Dec 15

Station KSAN: so far high 72.0°F, low 46.0°F, now 55.0°F at 22:51 local std (23 readings). NWS hourly says the rest of the day peaks near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 71° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 72° to 73° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 72.0° |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 |  |  |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 |  |  |  |
| 80° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Wed Dec 16

Station KSAT: so far high 34.0°F, low 34.0°F, now 34.0°F at 00:51 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.01 / 0.02 | 0.99 |  |  |  |
| 63° to 64° | 0.04 / 0.05 | 0.96 |  |  |  |
| 65° to 66° | 0.50 / 0.51 | 0.50 |  |  |  |
| 67° to 68° | 0.42 / 0.47 | 0.58 |  |  |  |
| 69° to 70° | 0.00 / 0.02 | 1.00 |  |  |  |
| 71° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Wed Dec 16

Station KSDF: so far high 30.0°F, low 30.0°F, now 30.0°F at 00:56 local std (1 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.01 / 0.02 | 0.99 |  |  |  |
| 39° to 40° | 0.13 / 0.20 | 0.87 |  |  |  |
| 41° to 42° | 0.73 / 0.78 | 0.27 |  |  |  |
| 43° to 44° | 0.09 / 0.11 | 0.91 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Tue Dec 15

Station KSEA: so far high 48.9°F, low 41.0°F, now 42.1°F at 21:53 local std (23 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.9° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Tue Dec 15

Station KSFO: so far high 57.9°F, low 48.9°F, now 48.9°F at 21:56 local std (33 readings). NWS hourly says the rest of the day peaks near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 57.9° |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 | LEANING | high 57.9° but within 1° of the next bracket up |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Wed Dec 16

Station KTTN: so far high 51.1°F, low 50.0°F, now 50.0°F at 01:37 local std (5 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 51° or below | 0.53 / 0.64 | 0.47 |  |  |  |
| 52° to 53° | 0.25 / 0.49 | 0.75 |  |  |  |
| 54° to 55° | 0.01 / 0.03 | 0.99 |  |  |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Wed Dec 16

Station KATL: so far high 33.1°F, low 32.0°F, now 33.1°F at 01:52 local std (2 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.02 | 1.00 |  |  |  |
| 28° to 29° | 0.19 / 0.23 | 0.81 |  |  |  |
| 30° to 31° | 0.40 / 0.63 | 0.60 |  |  |  |
| 32° to 33° | 0.13 / 0.17 | 0.87 |  |  |  |
| 34° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Boston: low on Wed Dec 16

Station KBOS: so far high 60.1°F, low 60.1°F, now 60.1°F at 00:54 local std (2 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.08 / 0.13 | 0.92 |  |  |  |
| 34° to 35° | 0.52 / 0.54 | 0.48 |  |  |  |
| 36° to 37° | 0.23 / 0.27 | 0.77 |  |  |  |
| 38° to 39° | 0.02 / 0.05 | 0.98 |  |  |  |
| 40° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): low on Wed Dec 16

Station KDCA: so far high 44.1°F, low 44.1°F, now 44.1°F at 00:52 local std (1 readings). NWS hourly says the rest of the day bottoms near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.02 / 0.04 | 0.98 |  |  |  |
| 33° to 34° | 0.21 / 0.25 | 0.79 |  |  |  |
| 35° to 36° | 0.47 / 0.51 | 0.53 |  |  |  |
| 37° or above | 0.17 / 0.29 | 0.83 |  |  |  |

### Denver: low on Tue Dec 15

Station KDEN: so far high 54.0°F, low 17.1°F, now 36.0°F at 23:46 local std (24 readings). NWS hourly says the rest of the day bottoms near 30°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 17° or below | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 17.1° |  |
| 18° to 19° | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.00 / 0.01 | 1.00 | DEAD | low already 17.1° |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 | DEAD | low already 17.1° |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 | DEAD | low already 17.1° |  |
| 26° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 17.1° |  |

### Newark: low on Wed Dec 16

Station KEWR: so far high 53.1°F, low 53.1°F, now 53.1°F at 01:51 local std (3 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.05 | 1.00 |  |  |  |
| 35° to 36° | 0.20 / 0.29 | 0.80 |  |  |  |
| 37° to 38° | 0.44 / 0.54 | 0.56 |  |  |  |
| 39° to 40° | 0.13 / 0.23 | 0.87 |  |  |  |
| 41° to 42° | 0.01 / 0.05 | 0.99 |  |  |  |
| 43° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): low on Tue Dec 15

Station KLAX: so far high 75.0°F, low 52.0°F, now 60.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 58°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.99 / 1.00 | 0.01 | LEANING | low 52.0° but within 1° of the next bracket down |  |
| 54° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 52.0° |  |

### Las Vegas: low on Tue Dec 15

Station KLAS: so far high 60.1°F, low 39.9°F, now 46.0°F at 21:56 local std (22 readings). NWS hourly says the rest of the day bottoms near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 39.9° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 43° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### Miami: low on Wed Dec 16

Station KMIA: so far high 66.9°F, low 66.9°F, now 66.9°F at 00:53 local std (1 readings). NWS hourly says the rest of the day bottoms near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 51° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.04 | 1.00 |  |  |  |
| 56° to 57° | 0.13 / 0.17 | 0.87 |  |  |  |
| 58° to 59° | 0.37 / 0.47 | 0.63 |  |  |  |
| 60° or above | 0.38 / 0.43 | 0.62 |  |  |  |

### New York (Central Park): low on Wed Dec 16

Station KNYC: so far high 57.0°F, low 52.0°F, now 52.0°F at 01:51 local std (3 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 35° to 36° | 0.11 / 0.12 | 0.89 |  |  |  |
| 37° to 38° | 0.53 / 0.55 | 0.47 |  |  |  |
| 39° to 40° | 0.21 / 0.22 | 0.79 |  |  |  |
| 41° to 42° | 0.02 / 0.05 | 0.98 |  |  |  |
| 43° or above | 0.01 / 0.02 | 0.99 |  |  |  |

### Oklahoma City: low on Wed Dec 16

Station KOKC: so far high 32.0°F, low 32.0°F, now 32.0°F at 00:52 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.03 / 0.07 | 0.97 |  |  |  |
| 28° to 29° | 0.18 / 0.30 | 0.82 |  |  |  |
| 30° to 31° | 0.26 / 0.37 | 0.74 |  |  |  |
| 32° to 33° | 0.30 / 0.43 | 0.70 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 36° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Philadelphia: low on Wed Dec 16

Station KPHL: so far high 50.0°F, low 48.9°F, now 48.9°F at 01:03 local std (2 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.02 | 1.00 |  |  |  |
| 34° to 35° | 0.06 / 0.11 | 0.94 |  |  |  |
| 36° to 37° | 0.26 / 0.33 | 0.74 |  |  |  |
| 38° to 39° | 0.37 / 0.41 | 0.63 |  |  |  |
| 40° or above | 0.07 / 0.10 | 0.93 |  |  |  |

### Phoenix: low on Tue Dec 15

Station KPHX: so far high 66.9°F, low 44.1°F, now 51.1°F at 23:51 local std (24 readings). NWS hourly says the rest of the day bottoms near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° or above | 0.99 / 1.00 | 0.01 | LEANING | low 44.1° but within 1° of the next bracket down |  |

### San Diego: low on Tue Dec 15

Station KSAN: so far high 72.0°F, low 46.0°F, now 55.0°F at 22:51 local std (23 readings). NWS hourly says the rest of the day bottoms near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LEANING | low 46.0° but within 1° of the next bracket down |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |
| 54° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |

### San Antonio: low on Wed Dec 16

Station KSAT: so far high 34.0°F, low 34.0°F, now 34.0°F at 00:51 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.05 | 1.00 |  |  |  |
| 29° to 30° | 0.18 / 0.24 | 0.82 |  |  |  |
| 31° to 32° | 0.40 / 0.56 | 0.60 |  |  |  |
| 33° to 34° | 0.20 / 0.24 | 0.80 |  |  |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 34.0° |  |

### Louisville: low on Wed Dec 16

Station KSDF: so far high 30.0°F, low 30.0°F, now 30.0°F at 00:56 local std (1 readings). NWS hourly says the rest of the day bottoms near 25°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 18° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 19° to 20° | 0.00 / 0.01 | 1.00 |  |  |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.03 / 0.08 | 0.97 |  |  |  |
| 25° to 26° | 0.11 / 0.47 | 0.89 |  |  |  |
| 27° or above | 0.23 / 0.65 | 0.77 |  |  |  |

### Seattle: low on Tue Dec 15

Station KSEA: so far high 48.9°F, low 41.0°F, now 42.1°F at 21:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.02 | 1.00 |  |  |  |
| 39° to 40° | 0.15 / 0.16 | 0.85 |  |  |  |
| 41° to 42° | 0.86 / 0.88 | 0.14 |  |  |  |
| 43° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 41.0° |  |

### San Francisco (SFO): low on Tue Dec 15

Station KSFO: so far high 57.9°F, low 48.9°F, now 48.9°F at 21:56 local std (33 readings). NWS hourly says the rest of the day bottoms near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.11 / 0.24 | 0.89 |  |  |  |
| 47° to 48° | 0.66 / 0.79 | 0.34 |  |  |  |
| 49° to 50° | 0.12 / 0.14 | 0.88 |  |  |  |
| 51° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.9° |  |

### Trenton: low on Wed Dec 16

Station KTTN: so far high 51.1°F, low 50.0°F, now 50.0°F at 01:37 local std (5 readings). NWS hourly says the rest of the day bottoms near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.02 | 1.00 |  |  |  |
| 32° to 33° | 0.05 / 0.10 | 0.95 |  |  |  |
| 34° to 35° | 0.46 / 0.48 | 0.54 |  |  |  |
| 36° to 37° | 0.27 / 0.32 | 0.73 |  |  |  |
| 38° or above | 0.07 / 0.12 | 0.93 |  |  |  |
