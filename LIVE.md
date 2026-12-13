# Live bracket tracker

_Updated 2026-12-13 02:56 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 96 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHTSEA-26DEC13 | 6 | 0.98 | 0.88 | $-0.22 | - |
| KXLOWTBOS-26DEC12 | 6 | 1.02 | 0.88 | $-0.34 | - |
| KXLOWTMIA-26DEC13 | 6 | 1.01 | 0.88 | $-0.57 | - |
| KXHIGHTBOS-26DEC13 | 6 | 1.02 | 0.92 | $-0.61 | - |
| KXHIGHTSATX-26DEC13 | 6 | 1.04 | 0.95 | $-0.62 | - |
| KXHIGHPHIL-26DEC13 | 6 | 1.03 | 0.95 | $-0.64 | - |
| KXLOWTDAL-26DEC13 | 6 | 1.02 | 0.88 | $-0.70 | - |
| KXHIGHTDAL-26DEC13 | 6 | 1.02 | 0.88 | $-0.72 | - |
| KXHIGHTMIN-26DEC13 | 6 | 1.03 | 0.96 | $-0.76 | - |
| KXHIGHNY-26DEC13 | 6 | 1.04 | 0.98 | $-0.81 | - |
| KXLOWTAUS-26DEC13 | 6 | 1.03 | 0.86 | $-0.85 | - |
| KXLOWTPHIL-26DEC13 | 6 | 1.04 | 0.92 | $-0.87 | - |
| KXHIGHCHI-26DEC13 | 6 | 1.04 | 0.97 | $-0.88 | - |
| KXHIGHMIA-26DEC13 | 6 | 1.05 | 0.96 | $-0.90 | - |
| KXLOWTNOLA-26DEC13 | 6 | 1.04 | 0.88 | $-0.93 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Sat Dec 12

Station KAUS: so far high 79.0°F, low 46.0°F, now 61.0°F at 20:53 local std (25 readings). NWS hourly says the rest of the day peaks near 65°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 75° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 79.0° |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 | DEAD | high already 79.0° |  |
| 78° to 79° | 0.99 / 1.00 | 0.01 | LEANING | high 79.0° but within 1° of the next bracket up |  |
| 80° to 81° | 0.00 / 0.01 | 1.00 |  |  |  |
| 82° to 83° | 0.00 / 0.01 | 1.00 |  |  |  |
| 84° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Sat Dec 12

Station KMDW: so far high 57.0°F, low 39.0°F, now 52.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 57.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Sat Dec 12

Station KDEN: so far high 36.0°F, low 24.1°F, now 26.1°F at 19:53 local std (24 readings). NWS hourly says the rest of the day peaks near 25°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 36.0° |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 | DEAD | high already 36.0° |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 | DEAD | high already 36.0° |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 | DEAD | high already 36.0° |  |
| 36° to 37° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 36.0° |  |
| 38° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Sat Dec 12

Station KLAX: so far high 68.0°F, low 51.1°F, now 62.1°F at 18:53 local std (19 readings). NWS hourly says the rest of the day peaks near 63°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 66° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 68.0° |  |
| 67° to 68° | 0.99 / 1.00 | 0.01 | LEANING | high 68.0° but within 1° of the next bracket up |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Sat Dec 12

Station KMIA: so far high 79.0°F, low 57.0°F, now 73.9°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 74°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 74° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 79.0° |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 | DEAD | high already 79.0° |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 | DEAD | high already 79.0° |  |
| 79° to 80° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 79.0° |  |
| 81° to 82° | 0.00 / 0.01 | 1.00 |  |  |  |
| 83° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Sat Dec 12

Station KNYC: so far high 48.0°F, low 39.9°F, now 45.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 48° to 49° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Sat Dec 12

Station KPHL: so far high 50.0°F, low 35.1°F, now 41.0°F at 20:54 local std (21 readings). NWS hourly says the rest of the day peaks near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 50° to 51° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 50.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Sat Dec 12

Station KATL: so far high 55.0°F, low 35.1°F, now 46.0°F at 21:52 local std (22 readings). NWS hourly says the rest of the day peaks near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 55° to 56° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 55.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Sat Dec 12

Station KBOS: so far high 48.9°F, low 37.0°F, now 39.0°F at 21:54 local std (22 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 48° to 49° | 0.99 / 1.00 | 0.01 | LEANING | high 48.9° but within 1° of the next bracket up |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Sat Dec 12

Station KDFW: so far high 75.9°F, low 55.9°F, now 55.9°F at 20:53 local std (24 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 71° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° to 77° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 75.9° |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 |  |  |  |
| 80° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Sat Dec 12

Station KDCA: so far high 52.0°F, low 36.0°F, now 43.0°F at 21:52 local std (22 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 48° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 52.0° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | high already 52.0° |  |
| 51° to 52° | 0.99 / 1.00 | 0.01 | LEANING | high 52.0° but within 1° of the next bracket up |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Sat Dec 12

Station KEWR: so far high 50.0°F, low 37.9°F, now 41.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 49° to 50° | 0.99 / 1.00 | 0.01 | LEANING | high 50.0° but within 1° of the next bracket up |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Sat Dec 12

Station KHOU: so far high 75.9°F, low 60.1°F, now 69.1°F at 19:53 local std (28 readings). NWS hourly says the rest of the day peaks near 66°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 72° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 75° to 76° | 0.99 / 1.00 | 0.01 | LEANING | high 75.9° but within 1° of the next bracket up |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 |  |  |  |
| 79° to 80° | 0.00 / 0.01 | 1.00 |  |  |  |
| 81° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Sat Dec 12

Station KLAS: so far high 53.1°F, low 43.0°F, now 50.0°F at 17:56 local std (18 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 53.1° |  |
| 53° to 54° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 53.1° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Sat Dec 12

Station KMSP: so far high 39.0°F, low 27.0°F, now 27.0°F at 20:53 local std (40 readings). NWS hourly says the rest of the day peaks near 29°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 39.0° |  |
| 39° to 40° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 39.0° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: high on Sat Dec 12

Station KMSY: so far high 69.1°F, low 48.0°F, now 63.0°F at 20:53 local std (25 readings). NWS hourly says the rest of the day peaks near 64°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 63° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 68° to 69° | 0.99 / 1.00 | 0.01 | LEANING | high 69.1° but within 1° of the next bracket up |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Sat Dec 12

Station KOKC: so far high 55.0°F, low 46.9°F, now 48.0°F at 20:52 local std (21 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 53° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 | LEANING | high 55.0° but within 1° of the next bracket up |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 |  |  |  |
| 62° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Sat Dec 12

Station KPHX: so far high 66.9°F, low 46.9°F, now 57.9°F at 19:51 local std (20 readings). NWS hourly says the rest of the day peaks near 61°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 65° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.9° |  |
| 66° to 67° | 0.99 / 1.00 | 0.01 | LEANING | high 66.9° but within 1° of the next bracket up |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Sat Dec 12

Station KSAN: so far high 69.1°F, low 59.0°F, now 62.1°F at 18:51 local std (19 readings). NWS hourly says the rest of the day peaks near 62°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 66° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 69° to 70° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 69.1° |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Sat Dec 12

Station KSAT: so far high 75.0°F, low 48.9°F, now 62.1°F at 20:51 local std (26 readings). NWS hourly says the rest of the day peaks near 61°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 73° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 74° to 75° | 0.99 / 1.00 | 0.01 | LEANING | high 75.0° but within 1° of the next bracket up |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 |  |  |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 |  |  |  |
| 80° to 81° | 0.00 / 0.01 | 1.00 |  |  |  |
| 82° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Sat Dec 12

Station KSDF: so far high 62.1°F, low 36.0°F, now 55.0°F at 20:56 local std (21 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 53° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 62° or above | 0.99 / 1.00 | 0.01 | LOCKED | high already 62.1° |  |

### Seattle: high on Sat Dec 12

Station KSEA: so far high 43.0°F, low 35.1°F, now 42.1°F at 18:53 local std (27 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 43° to 44° | 0.97 / 1.00 | 0.03 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Sat Dec 12

Station KSFO: so far high 57.0°F, low 42.1°F, now 54.0°F at 17:56 local std (18 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 57.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Sat Dec 12

Station KTTN: so far high 48.0°F, low 34.0°F, now 39.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 48° to 49° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Sat Dec 12

Station KATL: so far high 55.0°F, low 35.1°F, now 46.0°F at 21:52 local std (22 readings). NWS hourly says the rest of the day bottoms near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.99 / 1.00 | 0.01 | LEANING | low 35.1° but within 1° of the next bracket down |  |
| 37° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |

### Austin (Bergstrom): low on Sat Dec 12

Station KAUS: so far high 79.0°F, low 46.0°F, now 61.0°F at 20:53 local std (25 readings). NWS hourly says the rest of the day bottoms near 61°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 46.0° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |
| 55° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |

### Boston: low on Sat Dec 12

Station KBOS: so far high 48.9°F, low 37.0°F, now 39.0°F at 21:54 local std (22 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.02 / 0.06 | 0.98 |  |  |  |
| 36° to 37° | 0.86 / 0.92 | 0.14 |  |  |  |
| 38° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.0° |  |

### Chicago (Midway): low on Sat Dec 12

Station KMDW: so far high 57.0°F, low 39.0°F, now 52.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 39.0° |  |
| 40° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.0° |  |

### Dallas (DFW): low on Sat Dec 12

Station KDFW: so far high 75.9°F, low 55.9°F, now 55.9°F at 20:53 local std (24 readings). NWS hourly says the rest of the day bottoms near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.07 / 0.09 | 0.93 |  |  |  |
| 49° to 50° | 0.45 / 0.50 | 0.55 |  |  |  |
| 51° to 52° | 0.36 / 0.43 | 0.64 |  |  |  |
| 53° or above | 0.04 / 0.07 | 0.96 |  |  |  |

### Washington (DCA): low on Sat Dec 12

Station KDCA: so far high 52.0°F, low 36.0°F, now 43.0°F at 21:52 local std (22 readings). NWS hourly says the rest of the day bottoms near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° or above | 0.99 / 1.00 | 0.01 | LEANING | low 36.0° but within 1° of the next bracket down |  |

### Denver: low on Sat Dec 12

Station KDEN: so far high 36.0°F, low 24.1°F, now 26.1°F at 19:53 local std (24 readings). NWS hourly says the rest of the day bottoms near 21°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 15° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 16° to 17° | 0.03 / 0.09 | 0.97 |  |  |  |
| 18° to 19° | 0.16 / 0.26 | 0.84 |  |  |  |
| 20° to 21° | 0.51 / 0.56 | 0.49 |  |  |  |
| 22° to 23° | 0.08 / 0.18 | 0.92 |  |  |  |
| 24° or above | 0.00 / 0.03 | 1.00 |  |  |  |

### Newark: low on Sat Dec 12

Station KEWR: so far high 50.0°F, low 37.9°F, now 41.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.02 | 1.00 |  |  |  |
| 34° to 35° | 0.03 / 0.07 | 0.97 |  |  |  |
| 36° to 37° | 0.28 / 0.40 | 0.72 |  |  |  |
| 38° or above | 0.52 / 0.62 | 0.48 | LEANING | low 37.9° but within 1° of the next bracket down |  |

### Houston (Hobby): low on Sat Dec 12

Station KHOU: so far high 75.9°F, low 60.1°F, now 69.1°F at 19:53 local std (28 readings). NWS hourly says the rest of the day bottoms near 65°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 53° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.99 / 1.00 | 0.01 |  |  |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | LEANING | low 60.1° but within 1° of the next bracket down |  |
| 62° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 60.1° |  |

### Los Angeles (LAX): low on Sat Dec 12

Station KLAX: so far high 68.0°F, low 51.1°F, now 62.1°F at 18:53 local std (19 readings). NWS hourly says the rest of the day bottoms near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 48° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.99 / 1.00 | 0.01 | LEANING | low 51.1° but within 1° of the next bracket down |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |
| 57° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |

### Las Vegas: low on Sat Dec 12

Station KLAS: so far high 53.1°F, low 43.0°F, now 50.0°F at 17:56 local std (18 readings). NWS hourly says the rest of the day bottoms near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.01 / 0.04 | 0.99 |  |  |  |
| 40° to 41° | 0.13 / 0.22 | 0.87 |  |  |  |
| 42° to 43° | 0.78 / 0.86 | 0.22 | LIKELY | past low, low 43.0° | **YES at 0.86** |
| 44° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |

### Miami: low on Sat Dec 12

Station KMIA: so far high 79.0°F, low 57.0°F, now 73.9°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 73°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 | LEANING | low 57.0° but within 1° of the next bracket down |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | low already 57.0° |  |
| 61° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 57.0° |  |

### Minneapolis: low on Sat Dec 12

Station KMSP: so far high 39.0°F, low 27.0°F, now 27.0°F at 20:53 local std (40 readings). NWS hourly says the rest of the day bottoms near 29°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 22° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.02 / 0.08 | 0.98 |  |  |  |
| 25° to 26° | 0.59 / 0.66 | 0.41 |  |  |  |
| 27° to 28° | 0.16 / 0.41 | 0.84 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |
| 31° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |

### New Orleans: low on Sat Dec 12

Station KMSY: so far high 69.1°F, low 48.0°F, now 63.0°F at 20:53 local std (25 readings). NWS hourly says the rest of the day bottoms near 63°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | LEANING | low 48.0° but within 1° of the next bracket down |  |
| 50° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |

### New York (Central Park): low on Sat Dec 12

Station KNYC: so far high 48.0°F, low 39.9°F, now 45.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.02 | 1.00 |  |  |  |
| 38° to 39° | 0.13 / 0.20 | 0.87 |  |  |  |
| 40° to 41° | 0.81 / 0.87 | 0.19 | LEANING | low 39.9° but within 1° of the next bracket down |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### Oklahoma City: low on Sat Dec 12

Station KOKC: so far high 55.0°F, low 46.9°F, now 48.0°F at 20:52 local std (21 readings). NWS hourly says the rest of the day bottoms near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.02 / 0.05 | 0.98 |  |  |  |
| 40° to 41° | 0.19 / 0.28 | 0.81 |  |  |  |
| 42° to 43° | 0.36 / 0.45 | 0.64 |  |  |  |
| 44° or above | 0.26 / 0.37 | 0.74 |  |  |  |

### Philadelphia: low on Sat Dec 12

Station KPHL: so far high 50.0°F, low 35.1°F, now 41.0°F at 20:54 local std (21 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.99 / 1.00 | 0.01 | LEANING | low 35.1° but within 1° of the next bracket down |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |
| 39° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |

### Phoenix: low on Sat Dec 12

Station KPHX: so far high 66.9°F, low 46.9°F, now 57.9°F at 19:51 local std (20 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° or above | 0.99 / 1.00 | 0.01 | LEANING | low 46.9° but within 1° of the next bracket down |  |

### San Diego: low on Sat Dec 12

Station KSAN: so far high 69.1°F, low 59.0°F, now 62.1°F at 18:51 local std (19 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 49° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.01 / 0.02 | 0.99 |  |  |  |
| 52° to 53° | 0.07 / 0.14 | 0.93 |  |  |  |
| 54° to 55° | 0.50 / 0.51 | 0.50 |  |  |  |
| 56° to 57° | 0.23 / 0.32 | 0.77 |  |  |  |
| 58° or above | 0.03 / 0.07 | 0.97 |  |  |  |

### San Antonio: low on Sat Dec 12

Station KSAT: so far high 75.0°F, low 48.9°F, now 62.1°F at 20:51 local std (26 readings). NWS hourly says the rest of the day bottoms near 58°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.99 / 1.00 | 0.01 | LEANING | low 48.9° but within 1° of the next bracket down |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.9° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.9° |  |
| 55° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.9° |  |

### Louisville: low on Sat Dec 12

Station KSDF: so far high 62.1°F, low 36.0°F, now 55.0°F at 20:56 local std (21 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.99 / 1.00 | 0.01 | LEANING | low 36.0° but within 1° of the next bracket down |  |
| 38° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Seattle: low on Sat Dec 12

Station KSEA: so far high 43.0°F, low 35.1°F, now 42.1°F at 18:53 local std (27 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 35.1° |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |

### San Francisco (SFO): low on Sat Dec 12

Station KSFO: so far high 57.0°F, low 42.1°F, now 54.0°F at 17:56 local std (18 readings). NWS hourly says the rest of the day bottoms near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.99 / 1.00 | 0.01 | LEANING | low 42.1° but within 1° of the next bracket down |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | low already 42.1° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | low already 42.1° |  |
| 48° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 42.1° |  |

### Trenton: low on Sat Dec 12

Station KTTN: so far high 48.0°F, low 34.0°F, now 39.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.05 | 1.00 |  |  |  |
| 32° to 33° | 0.54 / 0.64 | 0.46 |  |  |  |
| 34° to 35° | 0.34 / 0.42 | 0.66 |  |  |  |
| 36° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 34.0° |  |
