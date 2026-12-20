# Live bracket tracker

_Updated 2026-12-20 04:49 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 96 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHTHOU-26DEC20 | 6 | 0.98 | 0.89 | $-0.28 | - |
| KXHIGHTLV-26DEC20 | 6 | 0.99 | 0.89 | $-0.34 | - |
| KXHIGHTDAL-26DEC20 | 6 | 1.01 | 0.94 | $-0.54 | - |
| KXHIGHTNOLA-26DEC20 | 6 | 1.01 | 0.87 | $-0.58 | - |
| KXHIGHNY-26DEC20 | 6 | 1.03 | 0.97 | $-0.65 | - |
| KXHIGHDEN-26DEC20 | 6 | 1.03 | 0.95 | $-0.66 | - |
| KXLOWTNOLA-26DEC19 | 6 | 1.03 | 0.73 | $-0.66 | - |
| KXHIGHMIA-26DEC20 | 6 | 1.02 | 0.96 | $-0.67 | - |
| KXHIGHTMIN-26DEC20 | 6 | 1.02 | 0.89 | $-0.69 | - |
| KXHIGHTSDF-26DEC20 | 6 | 1.03 | 0.92 | $-0.71 | - |
| KXHIGHLAX-26DEC20 | 6 | 1.03 | 0.97 | $-0.73 | - |
| KXHIGHTSATX-26DEC20 | 6 | 1.02 | 0.90 | $-0.75 | $-1.50 |
| KXHIGHPHIL-26DEC20 | 6 | 1.04 | 0.94 | $-0.82 | - |
| KXHIGHAUS-26DEC20 | 6 | 1.03 | 0.96 | $-0.85 | $-0.93 |
| KXHIGHCHI-26DEC20 | 6 | 1.04 | 0.97 | $-0.87 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Sat Dec 19

Station KAUS: so far high 66.0°F, low 28.0°F, now 54.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 59° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 66° to 67° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 66.0° |  |
| 68° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Sat Dec 19

Station KMDW: so far high 41.0°F, low 21.9°F, now 41.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 41.0° |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | high already 41.0° |  |
| 40° to 41° | 0.84 / 0.97 | 0.16 |  |  |  |
| 42° to 43° | 0.03 / 0.12 | 0.97 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Sat Dec 19

Station KDEN: so far high 62.1°F, low 39.0°F, now 48.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LEANING | high 62.1° but within 1° of the next bracket up |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Sat Dec 19

Station KLAX: so far high 75.9°F, low 51.1°F, now 64.0°F at 19:53 local std (20 readings). NWS hourly says the rest of the day peaks near 65°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 73° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° to 77° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 75.9° |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 |  |  |  |
| 80° to 81° | 0.00 / 0.01 | 1.00 |  |  |  |
| 82° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Sat Dec 19

Station KMIA: so far high 71.1°F, low 60.1°F, now 60.1°F at 22:53 local std (27 readings). NWS hourly says the rest of the day peaks near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 68° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 71° to 72° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 71.1° |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Sat Dec 19

Station KNYC: so far high 41.0°F, low 34.0°F, now 34.0°F at 22:51 local std (23 readings). NWS hourly says the rest of the day peaks near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 41.0° |  |
| 40° to 41° | 0.99 / 1.00 | 0.01 | LEANING | high 41.0° but within 1° of the next bracket up |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Sat Dec 19

Station KPHL: so far high 41.0°F, low 32.0°F, now 32.0°F at 22:54 local std (23 readings). NWS hourly says the rest of the day peaks near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 41.0° |  |
| 40° to 41° | 0.99 / 1.00 | 0.01 | LEANING | high 41.0° but within 1° of the next bracket up |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Sat Dec 19

Station KATL: so far high 50.0°F, low 30.9°F, now 35.1°F at 22:52 local std (23 readings). NWS hourly says the rest of the day peaks near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 49° to 50° | 0.99 / 1.00 | 0.01 | LEANING | high 50.0° but within 1° of the next bracket up |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Sat Dec 19

Station KBOS: so far high 43.0°F, low 33.1°F, now 33.1°F at 22:54 local std (23 readings). NWS hourly says the rest of the day peaks near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 42° to 43° | 0.99 / 1.00 | 0.01 | LEANING | high 43.0° but within 1° of the next bracket up |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Sat Dec 19

Station KDFW: so far high 62.1°F, low 32.0°F, now 48.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LEANING | high 62.1° but within 1° of the next bracket up |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Sat Dec 19

Station KDCA: so far high 44.1°F, low 34.0°F, now 34.0°F at 22:52 local std (23 readings). NWS hourly says the rest of the day peaks near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 43° to 44° | 0.99 / 1.00 | 0.01 | LEANING | high 44.1° but within 1° of the next bracket up |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Sat Dec 19

Station KEWR: so far high 42.1°F, low 34.0°F, now 34.0°F at 22:51 local std (23 readings). NWS hourly says the rest of the day peaks near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 42.1° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | high already 42.1° |  |
| 42° to 43° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 42.1° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Sat Dec 19

Station KHOU: so far high 63.0°F, low 45.0°F, now 53.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 59° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 62° to 63° | 0.99 / 1.00 | 0.01 | LEANING | high 63.0° but within 1° of the next bracket up |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 |  |  |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Sat Dec 19

Station KLAS: so far high 64.0°F, low 43.0°F, now 53.1°F at 19:56 local std (20 readings). NWS hourly says the rest of the day peaks near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 61° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 64° to 65° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 64.0° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Sat Dec 19

Station KMSP: so far high 43.0°F, low 23.0°F, now 36.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 42° to 43° | 0.99 / 1.00 | 0.01 | LEANING | high 43.0° but within 1° of the next bracket up |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: high on Sat Dec 19

Station KMSY: so far high 55.0°F, low 44.1°F, now 44.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 55° to 56° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 55.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Sat Dec 19

Station KOKC: so far high 59.0°F, low 25.0°F, now 42.1°F at 21:52 local std (22 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 59° to 60° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 59.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Sat Dec 19

Station KPHX: so far high 73.9°F, low 46.0°F, now 59.0°F at 20:51 local std (21 readings). NWS hourly says the rest of the day peaks near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 69° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.9° |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.9° |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° to 75° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 73.9° |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 |  |  |  |
| 78° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Sat Dec 19

Station KSAN: so far high 73.0°F, low 46.0°F, now 64.0°F at 19:51 local std (20 readings). NWS hourly says the rest of the day peaks near 61°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 71° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 72° to 73° | 0.99 / 1.00 | 0.01 | LEANING | high 73.0° but within 1° of the next bracket up |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 |  |  |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 |  |  |  |
| 80° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Sat Dec 19

Station KSAT: so far high 66.0°F, low 36.0°F, now 57.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 65° to 66° | 0.99 / 1.00 | 0.01 | LEANING | high 66.0° but within 1° of the next bracket up |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Sat Dec 19

Station KSDF: so far high 45.0°F, low 28.9°F, now 39.9°F at 22:56 local std (23 readings). NWS hourly says the rest of the day peaks near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LEANING | high 45.0° but within 1° of the next bracket up |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Sat Dec 19

Station KSEA: so far high 45.0°F, low 37.9°F, now 39.9°F at 20:07 local std (34 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LEANING | high 45.0° but within 1° of the next bracket up |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Sat Dec 19

Station KSFO: so far high 59.0°F, low 46.0°F, now 55.0°F at 19:56 local std (20 readings). NWS hourly says the rest of the day peaks near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 59° or below | 0.00 / 0.01 | 1.00 | LEANING | high 59.0° but within 1° of the next bracket up |  |
| 60° to 61° | 0.99 / 1.00 | 0.01 |  |  |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 |  |  |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 |  |  |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Sat Dec 19

Station KTTN: so far high 39.9°F, low 28.9°F, now 30.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 30°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 39.9° |  |
| 39° to 40° | 0.99 / 1.00 | 0.01 | LEANING | high 39.9° but within 1° of the next bracket up |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Sat Dec 19

Station KATL: so far high 50.0°F, low 30.9°F, now 35.1°F at 22:52 local std (23 readings). NWS hourly says the rest of the day bottoms near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.02 | 1.00 |  |  |  |
| 31° to 32° | 0.99 / 1.00 | 0.01 | LEANING | low 30.9° but within 1° of the next bracket down |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |
| 37° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |

### Austin (Bergstrom): low on Sat Dec 19

Station KAUS: so far high 66.0°F, low 28.0°F, now 54.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 28.0° |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 37° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |

### Boston: low on Sat Dec 19

Station KBOS: so far high 43.0°F, low 33.1°F, now 33.1°F at 22:54 local std (23 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 24° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.02 | 1.00 |  |  |  |
| 31° to 32° | 0.19 / 0.42 | 0.81 |  |  |  |
| 33° or above | 0.48 / 0.73 | 0.52 |  |  |  |

### Chicago (Midway): low on Sat Dec 19

Station KMDW: so far high 41.0°F, low 21.9°F, now 41.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 16° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 17° to 18° | 0.00 / 0.01 | 1.00 |  |  |  |
| 19° to 20° | 0.00 / 0.01 | 1.00 |  |  |  |
| 21° to 22° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 21.9° |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.9° |  |
| 25° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 21.9° |  |

### Dallas (DFW): low on Sat Dec 19

Station KDFW: so far high 62.1°F, low 32.0°F, now 48.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 32.0° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Washington (DCA): low on Sat Dec 19

Station KDCA: so far high 44.1°F, low 34.0°F, now 34.0°F at 22:52 local std (23 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 24° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.06 | 1.00 |  |  |  |
| 31° to 32° | 0.16 / 0.30 | 0.84 |  |  |  |
| 33° or above | 0.66 / 0.79 | 0.34 |  |  |  |

### Denver: low on Sat Dec 19

Station KDEN: so far high 62.1°F, low 39.0°F, now 48.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.02 | 1.00 |  |  |  |
| 37° or above | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 39.0° |  |

### Newark: low on Sat Dec 19

Station KEWR: so far high 42.1°F, low 34.0°F, now 34.0°F at 22:51 local std (23 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 24° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.02 | 1.00 |  |  |  |
| 31° to 32° | 0.25 / 0.65 | 0.75 |  |  |  |
| 33° or above | 0.36 / 0.78 | 0.64 |  |  |  |

### Houston (Hobby): low on Sat Dec 19

Station KHOU: so far high 63.0°F, low 45.0°F, now 53.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° or above | 0.99 / 1.00 | 0.01 | LEANING | low 45.0° but within 1° of the next bracket down |  |

### Los Angeles (LAX): low on Sat Dec 19

Station KLAX: so far high 75.9°F, low 51.1°F, now 64.0°F at 19:53 local std (20 readings). NWS hourly says the rest of the day bottoms near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 51.1° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |
| 56° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |

### Las Vegas: low on Sat Dec 19

Station KLAS: so far high 64.0°F, low 43.0°F, now 53.1°F at 19:56 local std (20 readings). NWS hourly says the rest of the day bottoms near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 43.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |
| 46° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |

### Miami: low on Sat Dec 19

Station KMIA: so far high 71.1°F, low 60.1°F, now 60.1°F at 22:53 local std (27 readings). NWS hourly says the rest of the day bottoms near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.00 / 0.10 | 1.00 |  |  |  |
| 57° to 58° | 0.27 / 0.34 | 0.73 |  |  |  |
| 59° to 60° | 0.59 / 0.73 | 0.41 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: low on Sat Dec 19

Station KMSP: so far high 43.0°F, low 23.0°F, now 36.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 15° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 16° to 17° | 0.00 / 0.01 | 1.00 |  |  |  |
| 18° to 19° | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 23.0° |  |
| 24° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 23.0° |  |

### New Orleans: low on Sat Dec 19

Station KMSY: so far high 55.0°F, low 44.1°F, now 44.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.02 | 1.00 |  |  |  |
| 39° to 40° | 0.03 / 0.08 | 0.97 |  |  |  |
| 41° to 42° | 0.61 / 0.72 | 0.39 |  |  |  |
| 43° to 44° | 0.09 / 0.19 | 0.91 |  |  |  |
| 45° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): low on Sat Dec 19

Station KNYC: so far high 41.0°F, low 34.0°F, now 34.0°F at 22:51 local std (23 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.13 / 0.32 | 0.87 |  |  |  |
| 33° to 34° | 0.72 / 0.83 | 0.28 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 | DEAD | low already 34.0° |  |
| 37° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 34.0° |  |

### Oklahoma City: low on Sat Dec 19

Station KOKC: so far high 59.0°F, low 25.0°F, now 42.1°F at 21:52 local std (22 readings). NWS hourly says the rest of the day bottoms near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 25.0° |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 30° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |

### Philadelphia: low on Sat Dec 19

Station KPHL: so far high 41.0°F, low 32.0°F, now 32.0°F at 22:54 local std (23 readings). NWS hourly says the rest of the day bottoms near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 23° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.02 / 0.05 | 0.98 |  |  |  |
| 30° to 31° | 0.96 / 0.99 | 0.04 |  |  |  |
| 32° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: low on Sat Dec 19

Station KPHX: so far high 73.9°F, low 46.0°F, now 59.0°F at 20:51 local std (21 readings). NWS hourly says the rest of the day bottoms near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 46.0° |  |
| 47° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |

### San Diego: low on Sat Dec 19

Station KSAN: so far high 73.0°F, low 46.0°F, now 64.0°F at 19:51 local std (20 readings). NWS hourly says the rest of the day bottoms near 58°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LEANING | low 46.0° but within 1° of the next bracket down |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |
| 52° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |

### San Antonio: low on Sat Dec 19

Station KSAT: so far high 66.0°F, low 36.0°F, now 57.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 36.0° |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 39° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Louisville: low on Sat Dec 19

Station KSDF: so far high 45.0°F, low 28.9°F, now 39.9°F at 22:56 local std (23 readings). NWS hourly says the rest of the day bottoms near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 28.9° |  |
| 30° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |

### Seattle: low on Sat Dec 19

Station KSEA: so far high 45.0°F, low 37.9°F, now 39.9°F at 20:07 local std (34 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.07 / 0.12 | 0.93 |  |  |  |
| 38° to 39° | 0.89 / 0.94 | 0.11 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |

### San Francisco (SFO): low on Sat Dec 19

Station KSFO: so far high 59.0°F, low 46.0°F, now 55.0°F at 19:56 local std (20 readings). NWS hourly says the rest of the day bottoms near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LEANING | low 46.0° but within 1° of the next bracket down |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |
| 50° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |

### Trenton: low on Sat Dec 19

Station KTTN: so far high 39.9°F, low 28.9°F, now 30.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 30°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 20° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.15 / 0.38 | 0.85 |  |  |  |
| 29° or above | 0.51 / 0.76 | 0.49 |  |  |  |
