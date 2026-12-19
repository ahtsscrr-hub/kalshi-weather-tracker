# Live bracket tracker

_Updated 2026-12-19 07:56 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 58 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHTLV-26DEC19 | 6 | 1.00 | 0.94 | $-0.35 | - |
| KXHIGHTHOU-26DEC19 | 6 | 1.01 | 0.90 | $-0.47 | - |
| KXHIGHLAX-26DEC19 | 6 | 1.00 | 0.93 | $-0.48 | - |
| KXLOWTLAX-26DEC19 | 6 | 1.00 | 0.84 | $-0.51 | - |
| KXHIGHDEN-26DEC19 | 6 | 1.01 | 0.92 | $-0.59 | - |
| KXHIGHNY-26DEC19 | 6 | 1.04 | 0.97 | $-0.69 | - |
| KXHIGHTMIN-26DEC19 | 6 | 1.02 | 0.91 | $-0.69 | - |
| KXHIGHTSEA-26DEC19 | 6 | 1.05 | 0.96 | $-0.73 | - |
| KXHIGHCHI-26DEC19 | 6 | 1.03 | 0.96 | $-0.75 | - |
| KXHIGHTNOLA-26DEC19 | 6 | 1.04 | 0.92 | $-0.82 | - |
| KXHIGHTATL-26DEC19 | 6 | 1.04 | 0.93 | $-0.83 | - |
| KXHIGHTPHX-26DEC19 | 6 | 1.05 | 0.99 | $-0.93 | - |
| KXLOWTMIN-26DEC19 | 6 | 1.08 | 0.92 | $-0.93 | - |
| KXHIGHTOKC-26DEC19 | 6 | 1.06 | 0.97 | $-0.97 | - |
| KXHIGHTEWR-26DEC19 | 6 | 1.07 | 0.90 | $-1.03 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Sat Dec 19

Station KAUS: so far high 39.0°F, low 37.9°F, now 39.0°F at 01:53 local std (2 readings). NWS hourly says the rest of the day peaks near 65°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 59° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 |  |  |  |
| 62° to 63° | 0.04 / 0.05 | 0.96 |  |  |  |
| 64° to 65° | 0.38 / 0.39 | 0.62 |  |  |  |
| 66° to 67° | 0.44 / 0.49 | 0.56 |  |  |  |
| 68° or above | 0.08 / 0.14 | 0.92 |  |  |  |

### Chicago (Midway): high on Sat Dec 19

Station KMDW: so far high 24.1°F, low 21.9°F, now 21.9°F at 01:53 local std (2 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.01 / 0.02 | 0.99 |  |  |  |
| 38° to 39° | 0.26 / 0.27 | 0.74 |  |  |  |
| 40° to 41° | 0.56 / 0.58 | 0.44 |  |  |  |
| 42° to 43° | 0.13 / 0.14 | 0.87 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Sat Dec 19

Station KDEN: so far high 51.1°F, low 51.1°F, now 51.1°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° to 58° | 0.01 / 0.02 | 0.99 |  |  |  |
| 59° to 60° | 0.26 / 0.28 | 0.74 |  |  |  |
| 61° to 62° | 0.47 / 0.49 | 0.53 |  |  |  |
| 63° to 64° | 0.17 / 0.19 | 0.83 |  |  |  |
| 65° or above | 0.01 / 0.02 | 0.99 |  |  |  |

### Los Angeles (LAX): high on Fri Dec 18

Station KLAX: so far high 75.9°F, low 52.0°F, now 60.1°F at 23:53 local std (25 readings). NWS hourly says the rest of the day peaks near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 74° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 75° to 76° | 0.99 / 1.00 | 0.01 | LEANING | high 75.9° but within 1° of the next bracket up |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 |  |  |  |
| 79° to 80° | 0.00 / 0.01 | 1.00 |  |  |  |
| 81° to 82° | 0.00 / 0.01 | 1.00 |  |  |  |
| 83° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Sat Dec 19

Station KMIA: so far high 71.1°F, low 69.1°F, now 69.1°F at 02:53 local std (3 readings). NWS hourly says the rest of the day peaks near 70°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 68° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 71° to 72° | 0.50 / 0.51 | 0.50 |  |  |  |
| 73° to 74° | 0.48 / 0.49 | 0.52 |  |  |  |
| 75° to 76° | 0.04 / 0.05 | 0.96 |  |  |  |
| 77° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Sat Dec 19

Station KNYC: so far high 39.0°F, low 37.9°F, now 37.9°F at 02:51 local std (3 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.02 / 0.03 | 0.98 |  |  |  |
| 40° to 41° | 0.78 / 0.80 | 0.22 |  |  |  |
| 42° to 43° | 0.16 / 0.17 | 0.84 |  |  |  |
| 44° to 45° | 0.01 / 0.02 | 0.99 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Sat Dec 19

Station KPHL: so far high 39.0°F, low 37.9°F, now 37.9°F at 01:54 local std (2 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.01 / 0.02 | 0.99 |  |  |  |
| 40° to 41° | 0.28 / 0.34 | 0.72 |  |  |  |
| 42° to 43° | 0.63 / 0.67 | 0.37 |  |  |  |
| 44° to 45° | 0.03 / 0.04 | 0.97 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Sat Dec 19

Station KATL: so far high 37.9°F, low 37.0°F, now 37.0°F at 02:52 local std (3 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.01 / 0.02 | 0.99 |  |  |  |
| 47° to 48° | 0.44 / 0.47 | 0.56 |  |  |  |
| 49° to 50° | 0.45 / 0.49 | 0.55 |  |  |  |
| 51° to 52° | 0.03 / 0.04 | 0.97 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Sat Dec 19

Station KBOS: so far high 37.9°F, low 35.1°F, now 35.1°F at 01:54 local std (2 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.04 / 0.05 | 0.96 |  |  |  |
| 40° to 41° | 0.68 / 0.69 | 0.32 |  |  |  |
| 42° to 43° | 0.28 / 0.29 | 0.72 |  |  |  |
| 44° to 45° | 0.02 / 0.03 | 0.98 |  |  |  |
| 46° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Sat Dec 19

Station KDFW: so far high 39.9°F, low 39.9°F, now 39.9°F at 01:53 local std (2 readings). NWS hourly says the rest of the day peaks near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° to 58° | 0.01 / 0.02 | 0.99 |  |  |  |
| 59° to 60° | 0.04 / 0.05 | 0.96 |  |  |  |
| 61° to 62° | 0.48 / 0.55 | 0.52 |  |  |  |
| 63° to 64° | 0.42 / 0.44 | 0.58 |  |  |  |
| 65° or above | 0.01 / 0.02 | 0.99 |  |  |  |

### Washington (DCA): high on Sat Dec 19

Station KDCA: so far high 41.0°F, low 39.9°F, now 39.9°F at 02:52 local std (3 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 41.0° |  |
| 41° to 42° | 0.36 / 0.37 | 0.64 |  |  |  |
| 43° to 44° | 0.54 / 0.57 | 0.46 |  |  |  |
| 45° to 46° | 0.06 / 0.10 | 0.94 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Sat Dec 19

Station KEWR: so far high 37.9°F, low 36.0°F, now 36.0°F at 02:51 local std (3 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.01 / 0.02 | 0.99 |  |  |  |
| 40° to 41° | 0.14 / 0.25 | 0.86 |  |  |  |
| 42° to 43° | 0.74 / 0.76 | 0.26 |  |  |  |
| 44° to 45° | 0.01 / 0.02 | 0.99 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Sat Dec 19

Station KHOU: so far high 50.0°F, low 48.9°F, now 48.9°F at 01:53 local std (2 readings). NWS hourly says the rest of the day peaks near 63°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 59° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° to 61° | 0.03 / 0.04 | 0.97 |  |  |  |
| 62° to 63° | 0.21 / 0.24 | 0.79 |  |  |  |
| 64° to 65° | 0.63 / 0.67 | 0.37 |  |  |  |
| 66° to 67° | 0.03 / 0.04 | 0.97 |  |  |  |
| 68° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Fri Dec 18

Station KLAS: so far high 62.1°F, low 39.9°F, now 48.0°F at 22:56 local std (23 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LEANING | high 62.1° but within 1° of the next bracket up |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Sat Dec 19

Station KMSP: so far high 24.1°F, low 23.0°F, now 24.1°F at 01:53 local std (2 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.01 / 0.02 | 0.99 |  |  |  |
| 40° to 41° | 0.03 / 0.04 | 0.97 |  |  |  |
| 42° to 43° | 0.11 / 0.13 | 0.89 |  |  |  |
| 44° to 45° | 0.43 / 0.44 | 0.57 |  |  |  |
| 46° or above | 0.33 / 0.38 | 0.67 |  |  |  |

### New Orleans: high on Sat Dec 19

Station KMSY: so far high 50.0°F, low 48.9°F, now 48.9°F at 01:53 local std (2 readings). NWS hourly says the rest of the day peaks near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.07 / 0.09 | 0.93 |  |  |  |
| 55° to 56° | 0.56 / 0.59 | 0.44 |  |  |  |
| 57° to 58° | 0.29 / 0.33 | 0.71 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Sat Dec 19

Station KOKC: so far high 32.0°F, low 28.0°F, now 28.0°F at 01:52 local std (2 readings). NWS hourly says the rest of the day peaks near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.01 / 0.02 | 0.99 |  |  |  |
| 57° to 58° | 0.22 / 0.26 | 0.78 |  |  |  |
| 59° to 60° | 0.70 / 0.71 | 0.30 |  |  |  |
| 61° to 62° | 0.04 / 0.05 | 0.96 |  |  |  |
| 63° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Sat Dec 19

Station KPHX: so far high 53.1°F, low 53.1°F, now 53.1°F at 00:51 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 69° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.01 / 0.02 | 0.99 |  |  |  |
| 72° to 73° | 0.44 / 0.45 | 0.56 |  |  |  |
| 74° to 75° | 0.51 / 0.52 | 0.49 |  |  |  |
| 76° to 77° | 0.03 / 0.04 | 0.97 |  |  |  |
| 78° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Fri Dec 18

Station KSAN: so far high 75.0°F, low 45.0°F, now 53.1°F at 23:51 local std (24 readings). NWS hourly says the rest of the day peaks near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 74° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 75° to 76° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 75.0° |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 |  |  |  |
| 79° to 80° | 0.00 / 0.01 | 1.00 |  |  |  |
| 81° to 82° | 0.00 / 0.01 | 1.00 |  |  |  |
| 83° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Sat Dec 19

Station KSAT: so far high 51.1°F, low 48.9°F, now 48.9°F at 01:51 local std (2 readings). NWS hourly says the rest of the day peaks near 65°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° to 62° | 0.01 / 0.02 | 0.99 |  |  |  |
| 63° to 64° | 0.12 / 0.13 | 0.88 |  |  |  |
| 65° to 66° | 0.56 / 0.60 | 0.44 |  |  |  |
| 67° to 68° | 0.27 / 0.30 | 0.73 |  |  |  |
| 69° or above | 0.01 / 0.02 | 0.99 |  |  |  |

### Louisville: high on Sat Dec 19

Station KSDF: so far high 36.0°F, low 36.0°F, now 36.0°F at 01:56 local std (2 readings). NWS hourly says the rest of the day peaks near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.03 / 0.11 | 0.97 |  |  |  |
| 44° to 45° | 0.65 / 0.72 | 0.35 |  |  |  |
| 46° to 47° | 0.18 / 0.22 | 0.82 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Fri Dec 18

Station KSEA: so far high 50.0°F, low 44.1°F, now 45.0°F at 23:53 local std (41 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 50° to 51° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 50.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Fri Dec 18

Station KSFO: so far high 57.0°F, low 45.0°F, now 52.0°F at 22:56 local std (23 readings). NWS hourly says the rest of the day peaks near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 57.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Sat Dec 19

Station KTTN: so far high 35.1°F, low 33.1°F, now 33.1°F at 02:53 local std (3 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.69 / 0.77 | 0.31 |  |  |  |
| 41° to 42° | 0.14 / 0.28 | 0.86 |  |  |  |
| 43° to 44° | 0.03 / 0.04 | 0.97 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Sat Dec 19

Station KATL: so far high 37.9°F, low 37.0°F, now 37.0°F at 02:52 local std (3 readings). NWS hourly says the rest of the day bottoms near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.14 / 0.24 | 0.86 |  |  |  |
| 31° to 32° | 0.32 / 0.41 | 0.68 |  |  |  |
| 33° to 34° | 0.28 / 0.39 | 0.72 |  |  |  |
| 35° to 36° | 0.00 / 0.09 | 1.00 |  |  |  |
| 37° or above | 0.00 / 0.02 | 1.00 |  |  |  |

### Austin (Bergstrom): low on Sat Dec 19

Station KAUS: so far high 39.0°F, low 37.9°F, now 39.0°F at 01:53 local std (2 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.13 / 0.14 | 0.87 |  |  |  |
| 29° to 30° | 0.26 / 0.29 | 0.74 |  |  |  |
| 31° to 32° | 0.32 / 0.33 | 0.68 |  |  |  |
| 33° to 34° | 0.07 / 0.13 | 0.93 |  |  |  |
| 35° to 36° | 0.09 / 0.12 | 0.91 |  |  |  |
| 37° or above | 0.02 / 0.09 | 0.98 |  |  |  |

### Boston: low on Sat Dec 19

Station KBOS: so far high 37.9°F, low 35.1°F, now 35.1°F at 01:54 local std (2 readings). NWS hourly says the rest of the day bottoms near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 24° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.01 / 0.04 | 0.99 |  |  |  |
| 29° to 30° | 0.16 / 0.26 | 0.84 |  |  |  |
| 31° to 32° | 0.40 / 0.44 | 0.60 |  |  |  |
| 33° or above | 0.28 / 0.39 | 0.72 |  |  |  |

### Chicago (Midway): low on Sat Dec 19

Station KMDW: so far high 24.1°F, low 21.9°F, now 21.9°F at 01:53 local std (2 readings). NWS hourly says the rest of the day bottoms near 23°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 16° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 17° to 18° | 0.00 / 0.01 | 1.00 |  |  |  |
| 19° to 20° | 0.23 / 0.25 | 0.77 |  |  |  |
| 21° to 22° | 0.70 / 0.80 | 0.30 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.9° |  |
| 25° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 21.9° |  |

### Dallas (DFW): low on Sat Dec 19

Station KDFW: so far high 39.9°F, low 39.9°F, now 39.9°F at 01:53 local std (2 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.02 | 1.00 |  |  |  |
| 31° to 32° | 0.23 / 0.31 | 0.77 |  |  |  |
| 33° to 34° | 0.38 / 0.48 | 0.62 |  |  |  |
| 35° or above | 0.29 / 0.36 | 0.71 |  |  |  |

### Washington (DCA): low on Sat Dec 19

Station KDCA: so far high 41.0°F, low 39.9°F, now 39.9°F at 02:52 local std (3 readings). NWS hourly says the rest of the day bottoms near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 24° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.02 | 1.00 |  |  |  |
| 29° to 30° | 0.02 / 0.06 | 0.98 |  |  |  |
| 31° to 32° | 0.17 / 0.28 | 0.83 |  |  |  |
| 33° or above | 0.72 / 0.78 | 0.28 |  |  |  |

### Denver: low on Sat Dec 19

Station KDEN: so far high 51.1°F, low 51.1°F, now 51.1°F at 00:53 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.02 | 1.00 |  |  |  |
| 31° to 32° | 0.01 / 0.07 | 0.99 |  |  |  |
| 33° to 34° | 0.01 / 0.07 | 0.99 |  |  |  |
| 35° to 36° | 0.06 / 0.38 | 0.94 |  |  |  |
| 37° or above | 0.49 / 0.73 | 0.51 |  |  |  |

### Newark: low on Sat Dec 19

Station KEWR: so far high 37.9°F, low 36.0°F, now 36.0°F at 02:51 local std (3 readings). NWS hourly says the rest of the day bottoms near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 24° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.01 / 0.02 | 0.99 |  |  |  |
| 29° to 30° | 0.03 / 0.12 | 0.97 |  |  |  |
| 31° to 32° | 0.34 / 0.51 | 0.66 |  |  |  |
| 33° or above | 0.43 / 0.61 | 0.57 |  |  |  |

### Houston (Hobby): low on Sat Dec 19

Station KHOU: so far high 50.0°F, low 48.9°F, now 48.9°F at 01:53 local std (2 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.02 | 1.00 |  |  |  |
| 39° to 40° | 0.01 / 0.06 | 0.99 |  |  |  |
| 41° to 42° | 0.24 / 0.38 | 0.76 |  |  |  |
| 43° to 44° | 0.41 / 0.51 | 0.59 |  |  |  |
| 45° or above | 0.21 / 0.31 | 0.79 |  |  |  |

### Los Angeles (LAX): low on Fri Dec 18

Station KLAX: so far high 75.9°F, low 52.0°F, now 60.1°F at 23:53 local std (25 readings). NWS hourly says the rest of the day bottoms near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 52.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | low already 52.0° |  |
| 55° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 52.0° |  |

### Las Vegas: low on Fri Dec 18

Station KLAS: so far high 62.1°F, low 39.9°F, now 48.0°F at 22:56 local std (23 readings). NWS hourly says the rest of the day bottoms near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 39.9° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 43° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### Miami: low on Sat Dec 19

Station KMIA: so far high 71.1°F, low 69.1°F, now 69.1°F at 02:53 local std (3 readings). NWS hourly says the rest of the day bottoms near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.02 | 1.00 |  |  |  |
| 55° to 56° | 0.02 / 0.08 | 0.98 |  |  |  |
| 57° to 58° | 0.22 / 0.34 | 0.78 |  |  |  |
| 59° to 60° | 0.42 / 0.49 | 0.58 |  |  |  |
| 61° or above | 0.16 / 0.22 | 0.84 |  |  |  |

### Minneapolis: low on Sat Dec 19

Station KMSP: so far high 24.1°F, low 23.0°F, now 24.1°F at 01:53 local std (2 readings). NWS hourly says the rest of the day bottoms near 23°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 15° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 16° to 17° | 0.00 / 0.01 | 1.00 |  |  |  |
| 18° to 19° | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.02 / 0.08 | 0.98 |  |  |  |
| 22° to 23° | 0.90 / 0.96 | 0.10 |  |  |  |
| 24° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 23.0° |  |

### New Orleans: low on Sat Dec 19

Station KMSY: so far high 50.0°F, low 48.9°F, now 48.9°F at 01:53 local std (2 readings). NWS hourly says the rest of the day bottoms near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.02 | 1.00 |  |  |  |
| 39° to 40° | 0.33 / 0.34 | 0.67 |  |  |  |
| 41° to 42° | 0.32 / 0.48 | 0.68 |  |  |  |
| 43° to 44° | 0.30 / 0.34 | 0.70 |  |  |  |
| 45° or above | 0.04 / 0.09 | 0.96 |  |  |  |

### New York (Central Park): low on Sat Dec 19

Station KNYC: so far high 39.0°F, low 37.9°F, now 37.9°F at 02:51 local std (3 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.01 / 0.04 | 0.99 |  |  |  |
| 31° to 32° | 0.07 / 0.10 | 0.93 |  |  |  |
| 33° to 34° | 0.54 / 0.63 | 0.46 |  |  |  |
| 35° to 36° | 0.30 / 0.37 | 0.70 |  |  |  |
| 37° or above | 0.01 / 0.03 | 0.99 |  |  |  |

### Oklahoma City: low on Sat Dec 19

Station KOKC: so far high 32.0°F, low 28.0°F, now 28.0°F at 01:52 local std (2 readings). NWS hourly says the rest of the day bottoms near 30°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.02 / 0.10 | 0.98 |  |  |  |
| 24° to 25° | 0.22 / 0.51 | 0.78 |  |  |  |
| 26° to 27° | 0.33 / 0.72 | 0.67 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |

### Philadelphia: low on Sat Dec 19

Station KPHL: so far high 39.0°F, low 37.9°F, now 37.9°F at 01:54 local std (2 readings). NWS hourly says the rest of the day bottoms near 31°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 23° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.02 | 1.00 |  |  |  |
| 28° to 29° | 0.02 / 0.09 | 0.98 |  |  |  |
| 30° to 31° | 0.22 / 0.29 | 0.78 |  |  |  |
| 32° or above | 0.65 / 0.75 | 0.35 |  |  |  |

### Phoenix: low on Sat Dec 19

Station KPHX: so far high 53.1°F, low 53.1°F, now 53.1°F at 00:51 local std (1 readings).

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.01 / 0.03 | 0.99 |  |  |  |
| 45° to 46° | 0.26 / 0.31 | 0.74 |  |  |  |
| 47° or above | 0.61 / 0.70 | 0.39 |  |  |  |

### San Diego: low on Fri Dec 18

Station KSAN: so far high 75.0°F, low 45.0°F, now 53.1°F at 23:51 local std (24 readings). NWS hourly says the rest of the day bottoms near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 45.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |
| 52° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |

### San Antonio: low on Sat Dec 19

Station KSAT: so far high 51.1°F, low 48.9°F, now 48.9°F at 01:51 local std (2 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.02 | 1.00 |  |  |  |
| 33° to 34° | 0.01 / 0.05 | 0.99 |  |  |  |
| 35° to 36° | 0.19 / 0.23 | 0.81 |  |  |  |
| 37° to 38° | 0.33 / 0.43 | 0.67 |  |  |  |
| 39° or above | 0.31 / 0.34 | 0.69 |  |  |  |

### Louisville: low on Sat Dec 19

Station KSDF: so far high 36.0°F, low 36.0°F, now 36.0°F at 01:56 local std (2 readings). NWS hourly says the rest of the day bottoms near 29°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.02 / 0.09 | 0.98 |  |  |  |
| 28° to 29° | 0.22 / 0.37 | 0.78 |  |  |  |
| 30° or above | 0.55 / 0.74 | 0.45 |  |  |  |

### Seattle: low on Fri Dec 18

Station KSEA: so far high 50.0°F, low 44.1°F, now 45.0°F at 23:53 local std (41 readings). NWS hourly says the rest of the day bottoms near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.99 / 1.00 | 0.01 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |

### San Francisco (SFO): low on Fri Dec 18

Station KSFO: so far high 57.0°F, low 45.0°F, now 52.0°F at 22:56 local std (23 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.99 / 1.00 | 0.01 | LEANING | low 45.0° but within 1° of the next bracket down |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |
| 51° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |

### Trenton: low on Sat Dec 19

Station KTTN: so far high 35.1°F, low 33.1°F, now 33.1°F at 02:53 local std (3 readings). NWS hourly says the rest of the day bottoms near 26°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 20° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 21° to 22° | 0.00 / 0.02 | 1.00 |  |  |  |
| 23° to 24° | 0.01 / 0.08 | 0.99 |  |  |  |
| 25° to 26° | 0.18 / 0.29 | 0.82 |  |  |  |
| 27° to 28° | 0.25 / 0.39 | 0.75 |  |  |  |
| 29° or above | 0.29 / 0.48 | 0.71 |  |  |  |
