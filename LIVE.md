# Live bracket tracker

_Updated 2027-01-01 06:04 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 60 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHAUS-27JAN01 | 6 | 1.01 | 0.92 | $-0.59 | - |
| KXLOWTDEN-26DEC31 | 6 | 1.05 | 0.99 | $-0.59 | - |
| KXHIGHMIA-27JAN01 | 6 | 1.03 | 0.97 | $-0.69 | - |
| KXHIGHTDAL-27JAN01 | 6 | 1.02 | 0.91 | $-0.69 | - |
| KXHIGHNY-27JAN01 | 6 | 1.04 | 0.98 | $-0.74 | - |
| KXHIGHPHIL-27JAN01 | 6 | 1.04 | 0.96 | $-0.76 | - |
| KXHIGHTMIN-27JAN01 | 6 | 1.06 | 1.00 | $-0.77 | - |
| KXLOWTLAX-26DEC31 | 6 | 1.07 | 0.91 | $-0.82 | - |
| KXHIGHDEN-27JAN01 | 6 | 1.11 | 0.97 | $-1.67 | $-0.83 |
| KXHIGHCHI-27JAN01 | 6 | 1.04 | 0.98 | $-0.85 | - |
| KXHIGHLAX-27JAN01 | 6 | 1.05 | 0.98 | $-0.85 | - |
| KXHIGHTATL-27JAN01 | 6 | 1.04 | 0.94 | $-0.85 | - |
| KXHIGHTEWR-27JAN01 | 6 | 1.05 | 0.90 | $-0.89 | - |
| KXLOWTSAN-27JAN01 | 6 | 1.06 | 0.92 | $-0.96 | - |
| KXHIGHTSEA-27JAN01 | 6 | 1.05 | 0.94 | $-0.99 | - |

## Today's brackets vs observations

### Denver: high on Thu Dec 31

Station KDEN: so far high 61.0°F, low 28.0°F, now 35.1°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 61.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Thu Dec 31

Station KLAX: so far high 64.9°F, low 60.1°F, now 60.1°F at 21:53 local std (51 readings). NWS hourly says the rest of the day peaks near 61°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 63° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 64° to 65° | 0.99 / 1.00 | 0.01 | LEANING | high 64.9° but within 1° of the next bracket up |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Fri Jan 01

Station KMIA: so far high 61.0°F, low 61.0°F, now 61.0°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 69° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° to 73° | 0.07 / 0.08 | 0.93 |  |  |  |
| 74° to 75° | 0.67 / 0.68 | 0.33 |  |  |  |
| 76° to 77° | 0.22 / 0.23 | 0.78 |  |  |  |
| 78° or above | 0.01 / 0.02 | 0.99 |  |  |  |

### New York (Central Park): high on Fri Jan 01

Station KNYC: so far high 37.0°F, low 37.0°F, now 37.0°F at 00:51 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.21 / 0.22 | 0.79 |  |  |  |
| 44° to 45° | 0.72 / 0.73 | 0.28 |  |  |  |
| 46° to 47° | 0.05 / 0.06 | 0.95 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Fri Jan 01

Station KPHL: so far high 32.0°F, low 32.0°F, now 32.0°F at 00:54 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.20 / 0.23 | 0.80 |  |  |  |
| 47° to 48° | 0.70 / 0.71 | 0.30 |  |  |  |
| 49° to 50° | 0.06 / 0.07 | 0.94 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Fri Jan 01

Station KATL: so far high 37.0°F, low 37.0°F, now 37.0°F at 00:52 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 53° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.04 / 0.05 | 0.96 |  |  |  |
| 56° to 57° | 0.46 / 0.50 | 0.54 |  |  |  |
| 58° to 59° | 0.41 / 0.43 | 0.59 |  |  |  |
| 60° to 61° | 0.03 / 0.04 | 0.97 |  |  |  |
| 62° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Fri Jan 01

Station KBOS: so far high 32.0°F, low 32.0°F, now 32.0°F at 00:54 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.17 / 0.21 | 0.83 |  |  |  |
| 41° to 42° | 0.61 / 0.63 | 0.39 |  |  |  |
| 43° to 44° | 0.19 / 0.20 | 0.81 |  |  |  |
| 45° to 46° | 0.02 / 0.03 | 0.98 |  |  |  |
| 47° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Fri Jan 01

Station KDCA: so far high 33.1°F, low 33.1°F, now 33.1°F at 00:52 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.15 / 0.21 | 0.85 |  |  |  |
| 49° to 50° | 0.76 / 0.78 | 0.24 |  |  |  |
| 51° to 52° | 0.05 / 0.06 | 0.95 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Fri Jan 01

Station KEWR: so far high 35.1°F, low 35.1°F, now 35.1°F at 00:51 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.19 / 0.24 | 0.81 |  |  |  |
| 45° to 46° | 0.64 / 0.68 | 0.36 |  |  |  |
| 47° to 48° | 0.07 / 0.10 | 0.93 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Thu Dec 31

Station KLAS: so far high 64.0°F, low 53.1°F, now 57.0°F at 21:56 local std (24 readings). NWS hourly says the rest of the day peaks near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 57° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 64° to 65° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 64.0° |  |
| 66° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Thu Dec 31

Station KPHX: so far high 71.1°F, low 50.0°F, now 55.0°F at 22:51 local std (23 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 68° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 71° to 72° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 71.1° |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Thu Dec 31

Station KSAN: so far high 66.0°F, low 59.0°F, now 63.0°F at 21:51 local std (30 readings). NWS hourly says the rest of the day peaks near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 63° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 66° to 67° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 66.0° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Fri Jan 01

Station KSDF: so far high 34.0°F, low 34.0°F, now 34.0°F at 00:56 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.03 / 0.07 | 0.97 |  |  |  |
| 48° to 49° | 0.04 / 0.06 | 0.96 |  |  |  |
| 50° to 51° | 0.16 / 0.17 | 0.84 |  |  |  |
| 52° to 53° | 0.23 / 0.29 | 0.77 |  |  |  |
| 54° to 55° | 0.29 / 0.37 | 0.71 |  |  |  |
| 56° or above | 0.11 / 0.13 | 0.89 |  |  |  |

### Seattle: high on Thu Dec 31

Station KSEA: so far high 48.0°F, low 37.0°F, now 42.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 48° to 49° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Thu Dec 31

Station KSFO: so far high 57.0°F, low 51.1°F, now 51.1°F at 21:56 local std (23 readings). NWS hourly says the rest of the day peaks near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 53° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 | LEANING | high 57.0° but within 1° of the next bracket up |  |
| 58° to 59° | 0.99 / 1.00 | 0.01 |  |  |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 |  |  |  |
| 62° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Fri Jan 01

Station KTTN: so far high 28.9°F, low 28.9°F, now 28.9°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.12 / 0.15 | 0.88 |  |  |  |
| 45° to 46° | 0.81 / 0.82 | 0.19 |  |  |  |
| 47° to 48° | 0.04 / 0.11 | 0.96 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Fri Jan 01

Station KATL: so far high 37.0°F, low 37.0°F, now 37.0°F at 00:52 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 24° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.04 / 0.13 | 0.96 |  |  |  |
| 29° to 30° | 0.28 / 0.48 | 0.72 |  |  |  |
| 31° to 32° | 0.35 / 0.62 | 0.65 |  |  |  |
| 33° or above | 0.05 / 0.14 | 0.95 |  |  |  |

### Boston: low on Fri Jan 01

Station KBOS: so far high 32.0°F, low 32.0°F, now 32.0°F at 00:54 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.02 | 1.00 |  |  |  |
| 26° to 27° | 0.06 / 0.17 | 0.94 |  |  |  |
| 28° to 29° | 0.51 / 0.59 | 0.49 |  |  |  |
| 30° or above | 0.21 / 0.32 | 0.79 |  |  |  |

### Denver: low on Thu Dec 31

Station KDEN: so far high 61.0°F, low 28.0°F, now 35.1°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.02 / 0.03 | 0.98 |  |  |  |
| 27° to 28° | 0.97 / 0.98 | 0.03 | LIKELY | past low, low 28.0° |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |

### Newark: low on Fri Jan 01

Station KEWR: so far high 35.1°F, low 35.1°F, now 35.1°F at 00:51 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.02 | 1.00 |  |  |  |
| 24° to 25° | 0.02 / 0.08 | 0.98 |  |  |  |
| 26° to 27° | 0.25 / 0.51 | 0.75 |  |  |  |
| 28° to 29° | 0.44 / 0.64 | 0.56 |  |  |  |
| 30° or above | 0.08 / 0.35 | 0.92 |  |  |  |

### Los Angeles (LAX): low on Thu Dec 31

Station KLAX: so far high 64.9°F, low 60.1°F, now 60.1°F at 21:53 local std (51 readings). NWS hourly says the rest of the day bottoms near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.00 / 0.02 | 1.00 |  |  |  |
| 57° to 58° | 0.00 / 0.05 | 1.00 |  |  |  |
| 59° or above | 0.91 / 0.97 | 0.09 |  |  |  |

### Las Vegas: low on Thu Dec 31

Station KLAS: so far high 64.0°F, low 53.1°F, now 57.0°F at 21:56 local std (24 readings). NWS hourly says the rest of the day bottoms near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° or above | 0.98 / 1.00 | 0.02 |  |  |  |

### Miami: low on Fri Jan 01

Station KMIA: so far high 61.0°F, low 61.0°F, now 61.0°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 51° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.03 / 0.05 | 0.97 |  |  |  |
| 56° to 57° | 0.19 / 0.28 | 0.81 |  |  |  |
| 58° to 59° | 0.50 / 0.59 | 0.50 |  |  |  |
| 60° or above | 0.08 / 0.15 | 0.92 |  |  |  |

### New York (Central Park): low on Fri Jan 01

Station KNYC: so far high 37.0°F, low 37.0°F, now 37.0°F at 00:51 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.03 | 1.00 |  |  |  |
| 30° to 31° | 0.07 / 0.14 | 0.93 |  |  |  |
| 32° to 33° | 0.39 / 0.48 | 0.61 |  |  |  |
| 34° or above | 0.41 / 0.50 | 0.59 |  |  |  |

### Philadelphia: low on Fri Jan 01

Station KPHL: so far high 32.0°F, low 32.0°F, now 32.0°F at 00:54 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 19° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.02 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.05 | 1.00 |  |  |  |
| 26° to 27° | 0.26 / 0.44 | 0.74 |  |  |  |
| 28° or above | 0.54 / 0.63 | 0.46 |  |  |  |

### Phoenix: low on Thu Dec 31

Station KPHX: so far high 71.1°F, low 50.0°F, now 55.0°F at 22:51 local std (23 readings). NWS hourly says the rest of the day bottoms near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° or above | 0.99 / 1.00 | 0.01 | LEANING | low 50.0° but within 1° of the next bracket down |  |

### San Diego: low on Thu Dec 31

Station KSAN: so far high 66.0°F, low 59.0°F, now 63.0°F at 21:51 local std (30 readings). NWS hourly says the rest of the day bottoms near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.02 | 1.00 |  |  |  |
| 55° to 56° | 0.00 / 0.03 | 1.00 |  |  |  |
| 57° to 58° | 0.01 / 0.02 | 0.99 |  |  |  |
| 59° to 60° | 0.98 / 1.00 | 0.02 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 59.0° |  |

### Louisville: low on Fri Jan 01

Station KSDF: so far high 34.0°F, low 34.0°F, now 34.0°F at 00:56 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 26° to 27° | 0.01 / 0.03 | 0.99 |  |  |  |
| 28° to 29° | 0.07 / 0.31 | 0.93 |  |  |  |
| 30° to 31° | 0.46 / 0.61 | 0.54 |  |  |  |
| 32° to 33° | 0.18 / 0.48 | 0.82 |  |  |  |
| 34° or above | 0.01 / 0.04 | 0.99 |  |  |  |

### Seattle: low on Thu Dec 31

Station KSEA: so far high 48.0°F, low 37.0°F, now 42.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 37.0° |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.0° |  |
| 40° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.0° |  |

### San Francisco (SFO): low on Thu Dec 31

Station KSFO: so far high 57.0°F, low 51.1°F, now 51.1°F at 21:56 local std (23 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.02 | 1.00 |  |  |  |
| 47° to 48° | 0.01 / 0.09 | 0.99 |  |  |  |
| 49° to 50° | 0.71 / 0.80 | 0.29 |  |  |  |
| 51° to 52° | 0.09 / 0.27 | 0.91 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |

### Trenton: low on Fri Jan 01

Station KTTN: so far high 28.9°F, low 28.9°F, now 28.9°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 17° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 18° to 19° | 0.00 / 0.02 | 1.00 |  |  |  |
| 20° to 21° | 0.10 / 0.15 | 0.90 |  |  |  |
| 22° to 23° | 0.53 / 0.54 | 0.47 |  |  |  |
| 24° to 25° | 0.34 / 0.37 | 0.66 |  |  |  |
| 26° or above | 0.03 / 0.10 | 0.97 |  |  |  |
