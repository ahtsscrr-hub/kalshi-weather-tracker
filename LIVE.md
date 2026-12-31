# Live bracket tracker

_Updated 2026-12-31 06:38 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 62 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHTPHX-26DEC31 | 6 | 1.00 | 0.94 | $-0.42 | - |
| KXHIGHTATL-26DEC31 | 6 | 1.01 | 0.94 | $-0.49 | - |
| KXHIGHLAX-26DEC30 | 6 | 1.05 | 0.97 | $-0.57 | - |
| KXLOWTMIN-26DEC31 | 6 | 1.02 | 0.75 | $-0.69 | - |
| KXHIGHLAX-26DEC31 | 6 | 1.03 | 0.96 | $-0.71 | - |
| KXHIGHNY-26DEC31 | 6 | 1.03 | 0.97 | $-0.77 | - |
| KXHIGHTMIN-26DEC31 | 6 | 1.03 | 0.91 | $-0.78 | - |
| KXHIGHTHOU-26DEC31 | 6 | 1.03 | 0.96 | $-0.80 | - |
| KXHIGHTSAN-26DEC31 | 6 | 1.04 | 0.89 | $-0.80 | - |
| KXHIGHTLV-26DEC31 | 6 | 1.03 | 0.96 | $-0.86 | - |
| KXLOWTDEN-26DEC31 | 6 | 1.07 | 0.97 | $-1.31 | $-0.88 |
| KXLOWTNYC-26DEC31 | 6 | 1.05 | 0.94 | $-0.88 | - |
| KXHIGHTBOS-26DEC31 | 6 | 1.04 | 0.93 | $-0.89 | - |
| KXLOWTLV-26DEC31 | 6 | 1.05 | 0.93 | $-0.93 | - |
| KXHIGHTDAL-26DEC31 | 6 | 1.06 | 0.94 | $-0.96 | - |

## Today's brackets vs observations

### Denver: high on Wed Dec 30

Station KDEN: so far high 55.0°F, low 21.9°F, now 36.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 55° to 56° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 55.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Wed Dec 30

Station KLAX: so far high 64.0°F, low 54.0°F, now 63.0°F at 21:53 local std (42 readings). NWS hourly says the rest of the day peaks near 62°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 63° to 64° | 0.97 / 0.99 | 0.03 |  |  |  |
| 65° to 66° | 0.00 / 0.02 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Thu Dec 31

Station KMIA: so far high 60.1°F, low 60.1°F, now 60.1°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 69° or below | 0.01 / 0.02 | 0.99 |  |  |  |
| 70° to 71° | 0.11 / 0.12 | 0.89 |  |  |  |
| 72° to 73° | 0.34 / 0.37 | 0.66 |  |  |  |
| 74° to 75° | 0.48 / 0.51 | 0.52 |  |  |  |
| 76° to 77° | 0.01 / 0.02 | 0.99 |  |  |  |
| 78° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Thu Dec 31

Station KNYC: so far high 34.0°F, low 34.0°F, now 34.0°F at 00:51 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.11 / 0.12 | 0.89 |  |  |  |
| 44° to 45° | 0.34 / 0.35 | 0.66 |  |  |  |
| 46° to 47° | 0.49 / 0.50 | 0.51 |  |  |  |
| 48° to 49° | 0.03 / 0.04 | 0.97 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Thu Dec 31

Station KPHL: so far high 34.0°F, low 34.0°F, now 34.0°F at 00:54 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.01 / 0.02 | 0.99 |  |  |  |
| 46° to 47° | 0.32 / 0.38 | 0.68 |  |  |  |
| 48° to 49° | 0.61 / 0.67 | 0.39 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Thu Dec 31

Station KATL: so far high 33.1°F, low 33.1°F, now 33.1°F at 00:52 local std (1 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.08 / 0.09 | 0.92 |  |  |  |
| 53° to 54° | 0.64 / 0.65 | 0.36 |  |  |  |
| 55° to 56° | 0.21 / 0.23 | 0.79 |  |  |  |
| 57° to 58° | 0.01 / 0.02 | 0.99 |  |  |  |
| 59° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Thu Dec 31

Station KBOS: so far high 30.0°F, low 30.0°F, now 30.0°F at 00:54 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.02 / 0.03 | 0.98 |  |  |  |
| 38° to 39° | 0.37 / 0.40 | 0.63 |  |  |  |
| 40° to 41° | 0.42 / 0.45 | 0.58 |  |  |  |
| 42° to 43° | 0.12 / 0.14 | 0.88 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Thu Dec 31

Station KDCA: so far high 34.0°F, low 34.0°F, now 34.0°F at 00:52 local std (1 readings). NWS hourly says the rest of the day peaks near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.01 / 0.02 | 0.99 |  |  |  |
| 48° to 49° | 0.66 / 0.67 | 0.34 |  |  |  |
| 50° to 51° | 0.28 / 0.33 | 0.72 |  |  |  |
| 52° to 53° | 0.01 / 0.02 | 0.99 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Thu Dec 31

Station KEWR: so far high 34.0°F, low 34.0°F, now 34.0°F at 00:51 local std (1 readings). NWS hourly says the rest of the day peaks near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.08 / 0.15 | 0.92 |  |  |  |
| 47° to 48° | 0.41 / 0.47 | 0.59 |  |  |  |
| 49° to 50° | 0.41 / 0.48 | 0.59 |  |  |  |
| 51° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Wed Dec 30

Station KLAS: so far high 62.1°F, low 50.0°F, now 54.0°F at 21:56 local std (22 readings). NWS hourly says the rest of the day peaks near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 59° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 62° to 63° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 62.1° |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 |  |  |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Wed Dec 30

Station KPHX: so far high 70.0°F, low 46.9°F, now 55.0°F at 22:51 local std (23 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 66° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 69° to 70° | 0.99 / 1.00 | 0.01 | LEANING | high 70.0° but within 1° of the next bracket up |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Wed Dec 30

Station KSAN: so far high 64.9°F, low 55.9°F, now 62.1°F at 21:51 local std (27 readings). NWS hourly says the rest of the day peaks near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 64.9° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Thu Dec 31

Station KSAT: so far high 54.0°F, low 53.1°F, now 54.0°F at 00:23 local std (2 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 70° or below | 0.44 / 0.50 | 0.56 |  |  |  |
| 71° to 72° | 0.32 / 0.38 | 0.68 |  |  |  |
| 73° to 74° | 0.17 / 0.18 | 0.83 |  |  |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 |  |  |  |
| 79° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Thu Dec 31

Station KSDF: so far high 27.0°F, low 27.0°F, now 27.0°F at 00:56 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.20 / 0.26 | 0.80 |  |  |  |
| 46° to 47° | 0.47 / 0.52 | 0.53 |  |  |  |
| 48° to 49° | 0.23 / 0.29 | 0.77 |  |  |  |
| 50° to 51° | 0.01 / 0.02 | 0.99 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Wed Dec 30

Station KSEA: so far high 48.9°F, low 39.0°F, now 43.0°F at 21:53 local std (24 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.9° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Wed Dec 30

Station KSFO: so far high 60.1°F, low 53.1°F, now 53.1°F at 21:56 local std (25 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 55° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 60° to 61° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 60.1° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 |  |  |  |
| 64° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Thu Dec 31

Station KTTN: so far high 30.0°F, low 30.0°F, now 30.0°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.01 / 0.02 | 0.99 |  |  |  |
| 45° to 46° | 0.28 / 0.35 | 0.72 |  |  |  |
| 47° to 48° | 0.66 / 0.69 | 0.34 |  |  |  |
| 49° to 50° | 0.01 / 0.02 | 0.99 |  |  |  |
| 51° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Thu Dec 31

Station KATL: so far high 33.1°F, low 33.1°F, now 33.1°F at 00:52 local std (1 readings). NWS hourly says the rest of the day bottoms near 30°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 23° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.02 | 1.00 |  |  |  |
| 26° to 27° | 0.24 / 0.31 | 0.76 |  |  |  |
| 28° to 29° | 0.52 / 0.61 | 0.48 |  |  |  |
| 30° to 31° | 0.04 / 0.15 | 0.96 |  |  |  |
| 32° or above | 0.00 / 0.03 | 1.00 |  |  |  |

### Boston: low on Thu Dec 31

Station KBOS: so far high 30.0°F, low 30.0°F, now 30.0°F at 00:54 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 23° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.01 / 0.04 | 0.99 |  |  |  |
| 26° to 27° | 0.43 / 0.49 | 0.57 |  |  |  |
| 28° to 29° | 0.42 / 0.53 | 0.58 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.0° |  |

### Washington (DCA): low on Thu Dec 31

Station KDCA: so far high 34.0°F, low 34.0°F, now 34.0°F at 00:52 local std (1 readings). NWS hourly says the rest of the day bottoms near 31°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 23° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.02 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.02 | 1.00 |  |  |  |
| 28° to 29° | 0.05 / 0.13 | 0.95 |  |  |  |
| 30° to 31° | 0.62 / 0.67 | 0.38 |  |  |  |
| 32° or above | 0.17 / 0.24 | 0.83 |  |  |  |

### Denver: low on Wed Dec 30

Station KDEN: so far high 55.0°F, low 21.9°F, now 36.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.99 / 1.00 | 0.01 | LEANING | low 21.9° but within 1° of the next bracket down |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.9° |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.9° |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.9° |  |
| 30° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 21.9° |  |

### Newark: low on Thu Dec 31

Station KEWR: so far high 34.0°F, low 34.0°F, now 34.0°F at 00:51 local std (1 readings). NWS hourly says the rest of the day bottoms near 28°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 23° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.02 | 1.00 |  |  |  |
| 26° to 27° | 0.03 / 0.13 | 0.97 |  |  |  |
| 28° to 29° | 0.15 / 0.47 | 0.85 |  |  |  |
| 30° to 31° | 0.15 / 0.76 | 0.85 |  |  |  |
| 32° or above | 0.03 / 0.61 | 0.97 |  |  |  |

### Los Angeles (LAX): low on Wed Dec 30

Station KLAX: so far high 64.0°F, low 54.0°F, now 63.0°F at 21:53 local std (42 readings). NWS hourly says the rest of the day bottoms near 61°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.02 | 1.00 |  |  |  |
| 54° to 55° | 0.98 / 1.00 | 0.02 | LEANING | low 54.0° but within 1° of the next bracket down |  |
| 56° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 54.0° |  |

### Las Vegas: low on Wed Dec 30

Station KLAS: so far high 62.1°F, low 50.0°F, now 54.0°F at 21:56 local std (22 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° or above | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 50.0° |  |

### Miami: low on Thu Dec 31

Station KMIA: so far high 60.1°F, low 60.1°F, now 60.1°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.01 / 0.03 | 0.99 |  |  |  |
| 57° to 58° | 0.38 / 0.43 | 0.62 |  |  |  |
| 59° to 60° | 0.48 / 0.60 | 0.52 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 60.1° |  |

### New York (Central Park): low on Thu Dec 31

Station KNYC: so far high 34.0°F, low 34.0°F, now 34.0°F at 00:51 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.01 / 0.03 | 0.99 |  |  |  |
| 30° to 31° | 0.27 / 0.30 | 0.73 |  |  |  |
| 32° to 33° | 0.65 / 0.68 | 0.35 |  |  |  |
| 34° to 35° | 0.01 / 0.02 | 0.99 |  |  |  |
| 36° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 34.0° |  |

### Philadelphia: low on Thu Dec 31

Station KPHL: so far high 34.0°F, low 34.0°F, now 34.0°F at 00:54 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 20° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.02 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.02 / 0.06 | 0.98 |  |  |  |
| 29° or above | 0.96 / 0.99 | 0.04 |  |  |  |

### Phoenix: low on Wed Dec 30

Station KPHX: so far high 70.0°F, low 46.9°F, now 55.0°F at 22:51 local std (23 readings). NWS hourly says the rest of the day bottoms near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 46.9° |  |
| 48° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 46.9° |  |

### San Diego: low on Wed Dec 30

Station KSAN: so far high 64.9°F, low 55.9°F, now 62.1°F at 21:51 local std (27 readings). NWS hourly says the rest of the day bottoms near 58°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 48° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.02 | 1.00 |  |  |  |
| 55° to 56° | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 55.9° |  |
| 57° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 55.9° |  |

### San Antonio: low on Thu Dec 31

Station KSAT: so far high 54.0°F, low 53.1°F, now 54.0°F at 00:23 local std (2 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 41° to 42° | 0.01 / 0.03 | 0.99 |  |  |  |
| 43° to 44° | 0.05 / 0.07 | 0.95 |  |  |  |
| 45° to 46° | 0.06 / 0.12 | 0.94 |  |  |  |
| 47° to 48° | 0.15 / 0.25 | 0.85 |  |  |  |
| 49° or above | 0.59 / 0.64 | 0.41 |  |  |  |

### Louisville: low on Thu Dec 31

Station KSDF: so far high 27.0°F, low 27.0°F, now 27.0°F at 00:56 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 18° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 19° to 20° | 0.00 / 0.02 | 1.00 |  |  |  |
| 21° to 22° | 0.05 / 0.23 | 0.95 |  |  |  |
| 23° to 24° | 0.59 / 0.70 | 0.41 |  |  |  |
| 25° to 26° | 0.06 / 0.39 | 0.94 |  |  |  |
| 27° or above | 0.01 / 0.04 | 0.99 |  |  |  |

### Seattle: low on Wed Dec 30

Station KSEA: so far high 48.9°F, low 39.0°F, now 43.0°F at 21:53 local std (24 readings). NWS hourly says the rest of the day bottoms near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 39.0° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.0° |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.0° |  |

### San Francisco (SFO): low on Wed Dec 30

Station KSFO: so far high 60.1°F, low 53.1°F, now 53.1°F at 21:56 local std (25 readings). NWS hourly says the rest of the day bottoms near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.02 | 1.00 |  |  |  |
| 50° to 51° | 0.14 / 0.25 | 0.86 |  |  |  |
| 52° to 53° | 0.76 / 0.88 | 0.24 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 53.1° |  |

### Trenton: low on Thu Dec 31

Station KTTN: so far high 30.0°F, low 30.0°F, now 30.0°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 16° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 17° to 18° | 0.00 / 0.02 | 1.00 |  |  |  |
| 19° to 20° | 0.00 / 0.02 | 1.00 |  |  |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.04 / 0.13 | 0.96 |  |  |  |
| 25° or above | 0.88 / 0.96 | 0.12 |  |  |  |
