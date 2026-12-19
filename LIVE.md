# Live bracket tracker

_Updated 2026-12-19 03:44 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 96 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXLOWTPHIL-26DEC18 | 6 | 0.99 | 0.58 | $-0.11 | - |
| KXHIGHTATL-26DEC19 | 6 | 0.98 | 0.92 | $-0.22 | - |
| KXHIGHDEN-26DEC19 | 6 | 0.99 | 0.91 | $-0.35 | - |
| KXHIGHCHI-26DEC19 | 6 | 1.01 | 0.94 | $-0.54 | - |
| KXHIGHTSFO-26DEC18 | 6 | 1.05 | 0.96 | $-0.57 | - |
| KXHIGHTOKC-26DEC19 | 6 | 1.02 | 0.94 | $-0.60 | - |
| KXHIGHMIA-26DEC19 | 6 | 1.02 | 0.96 | $-0.65 | - |
| KXHIGHTLV-26DEC19 | 6 | 1.03 | 0.97 | $-0.66 | - |
| KXHIGHTSEA-26DEC19 | 6 | 1.03 | 0.94 | $-0.67 | - |
| KXHIGHTSFO-26DEC19 | 6 | 1.02 | 0.93 | $-0.70 | - |
| KXLOWTCHI-26DEC19 | 6 | 1.02 | 0.78 | $-0.71 | - |
| KXLOWTNYC-26DEC18 | 6 | 1.06 | 0.98 | $-0.71 | - |
| KXHIGHTSDF-26DEC19 | 6 | 1.03 | 0.88 | $-0.73 | - |
| KXLOWTOKC-26DEC18 | 6 | 1.03 | 0.86 | $-0.73 | - |
| KXHIGHLAX-26DEC19 | 6 | 1.03 | 0.96 | $-0.76 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Fri Dec 18

Station KAUS: so far high 70.0°F, low 28.9°F, now 50.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 61° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 70° or above | 0.99 / 1.00 | 0.01 | LOCKED | high already 70.0° |  |

### Chicago (Midway): high on Fri Dec 18

Station KMDW: so far high 34.0°F, low 26.1°F, now 26.1°F at 20:53 local std (22 readings). NWS hourly says the rest of the day peaks near 29°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 34.0° |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 | DEAD | high already 34.0° |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 | DEAD | high already 34.0° |  |
| 34° to 35° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 34.0° |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Fri Dec 18

Station KDEN: so far high 51.1°F, low 15.1°F, now 48.9°F at 19:53 local std (20 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 50° to 51° | 0.99 / 1.00 | 0.01 | LEANING | high 51.1° but within 1° of the next bracket up |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Fri Dec 18

Station KLAX: so far high 75.9°F, low 52.0°F, now 66.0°F at 18:53 local std (20 readings). NWS hourly says the rest of the day peaks near 65°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 74° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 75° to 76° | 0.99 / 1.00 | 0.01 | LEANING | high 75.9° but within 1° of the next bracket up |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 |  |  |  |
| 79° to 80° | 0.00 / 0.01 | 1.00 |  |  |  |
| 81° to 82° | 0.00 / 0.01 | 1.00 |  |  |  |
| 83° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Fri Dec 18

Station KMIA: so far high 73.9°F, low 71.1°F, now 71.1°F at 22:06 local std (29 readings). NWS hourly says the rest of the day peaks near 72°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 74° or below | 0.99 / 1.00 | 0.01 | LEANING | high 73.9° but within 1° of the next bracket up |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 |  |  |  |
| 79° to 80° | 0.00 / 0.01 | 1.00 |  |  |  |
| 81° to 82° | 0.00 / 0.01 | 1.00 |  |  |  |
| 83° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Fri Dec 18

Station KNYC: so far high 46.9°F, low 36.0°F, now 41.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LEANING | high 46.9° but within 1° of the next bracket up |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Fri Dec 18

Station KPHL: so far high 48.0°F, low 30.9°F, now 42.1°F at 21:54 local std (23 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 47° to 48° | 0.99 / 1.00 | 0.01 | LEANING | high 48.0° but within 1° of the next bracket up |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Fri Dec 18

Station KATL: so far high 55.0°F, low 33.1°F, now 44.1°F at 21:52 local std (22 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 48° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 55° to 56° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 55.0° |  |
| 57° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Fri Dec 18

Station KBOS: so far high 44.1°F, low 30.9°F, now 39.9°F at 21:54 local std (21 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 44.1° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Fri Dec 18

Station KDFW: so far high 61.0°F, low 35.1°F, now 48.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 55° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 60° to 61° | 0.99 / 1.00 | 0.01 | LEANING | high 61.0° but within 1° of the next bracket up |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 |  |  |  |
| 64° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Fri Dec 18

Station KDCA: so far high 52.0°F, low 34.0°F, now 43.0°F at 21:52 local std (23 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 52.0° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | high already 52.0° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | high already 52.0° |  |
| 51° to 52° | 0.99 / 1.00 | 0.01 | LEANING | high 52.0° but within 1° of the next bracket up |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Fri Dec 18

Station KEWR: so far high 48.0°F, low 28.9°F, now 42.1°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 48° to 49° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Fri Dec 18

Station KHOU: so far high 63.0°F, low 42.1°F, now 53.1°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 63° to 64° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 63.0° |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Fri Dec 18

Station KLAS: so far high 62.1°F, low 39.9°F, now 55.0°F at 18:56 local std (19 readings). NWS hourly says the rest of the day peaks near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LEANING | high 62.1° but within 1° of the next bracket up |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Fri Dec 18

Station KMSP: so far high 28.0°F, low 14.0°F, now 21.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 19°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 22° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 28.0° |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 | DEAD | high already 28.0° |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 | DEAD | high already 28.0° |  |
| 27° to 28° | 0.99 / 1.00 | 0.01 | LEANING | high 28.0° but within 1° of the next bracket up |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: high on Fri Dec 18

Station KMSY: so far high 63.0°F, low 43.0°F, now 48.9°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 55° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 62° to 63° | 0.99 / 1.00 | 0.01 | LEANING | high 63.0° but within 1° of the next bracket up |  |
| 64° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Fri Dec 18

Station KOKC: so far high 50.0°F, low 30.0°F, now 34.0°F at 20:52 local std (21 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 50° to 51° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 50.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Fri Dec 18

Station KPHX: so far high 71.1°F, low 45.0°F, now 60.1°F at 19:51 local std (20 readings). NWS hourly says the rest of the day peaks near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 68° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 71° to 72° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 71.1° |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Fri Dec 18

Station KSAN: so far high 75.0°F, low 45.0°F, now 62.1°F at 18:51 local std (19 readings). NWS hourly says the rest of the day peaks near 63°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 74° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 75° to 76° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 75.0° |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 |  |  |  |
| 79° to 80° | 0.00 / 0.01 | 1.00 |  |  |  |
| 81° to 82° | 0.00 / 0.01 | 1.00 |  |  |  |
| 83° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Fri Dec 18

Station KSAT: so far high 70.0°F, low 37.9°F, now 55.0°F at 20:51 local std (21 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 61° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 70° or above | 0.99 / 1.00 | 0.01 | LOCKED | high already 70.0° |  |

### Louisville: high on Fri Dec 18

Station KSDF: so far high 39.9°F, low 30.9°F, now 37.0°F at 21:56 local std (25 readings). NWS hourly says the rest of the day peaks near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 39.9° |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 | DEAD | high already 39.9° |  |
| 39° to 40° | 0.99 / 1.00 | 0.01 | LEANING | high 39.9° but within 1° of the next bracket up |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Fri Dec 18

Station KSEA: so far high 50.0°F, low 44.1°F, now 44.1°F at 18:53 local std (31 readings). NWS hourly says the rest of the day peaks near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 50° to 51° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 50.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Fri Dec 18

Station KSFO: so far high 57.0°F, low 45.0°F, now 54.0°F at 18:56 local std (19 readings). NWS hourly says the rest of the day peaks near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.96 / 0.99 | 0.04 | LIKELY | past peak, high 57.0° |  |
| 59° to 60° | 0.00 / 0.02 | 1.00 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Fri Dec 18

Station KTTN: so far high 46.9°F, low 26.1°F, now 39.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.9° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Fri Dec 18

Station KATL: so far high 55.0°F, low 33.1°F, now 44.1°F at 21:52 local std (22 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.99 / 1.00 | 0.01 | LEANING | low 33.1° but within 1° of the next bracket down |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 | DEAD | low already 33.1° |  |
| 37° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 33.1° |  |

### Austin (Bergstrom): low on Fri Dec 18

Station KAUS: so far high 70.0°F, low 28.9°F, now 50.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.99 / 1.00 | 0.01 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 | LEANING | low 28.9° but within 1° of the next bracket down |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |
| 37° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |

### Boston: low on Fri Dec 18

Station KBOS: so far high 44.1°F, low 30.9°F, now 39.9°F at 21:54 local std (21 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 30.9° |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |
| 34° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |

### Chicago (Midway): low on Fri Dec 18

Station KMDW: so far high 34.0°F, low 26.1°F, now 26.1°F at 20:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 25°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 15° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 16° to 17° | 0.00 / 0.01 | 1.00 |  |  |  |
| 18° to 19° | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.00 / 0.05 | 1.00 |  |  |  |
| 22° to 23° | 0.33 / 0.38 | 0.67 |  |  |  |
| 24° or above | 0.55 / 0.64 | 0.45 |  |  |  |

### Dallas (DFW): low on Fri Dec 18

Station KDFW: so far high 61.0°F, low 35.1°F, now 48.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.02 | 1.00 |  |  |  |
| 35° to 36° | 0.98 / 1.00 | 0.02 | LEANING | low 35.1° but within 1° of the next bracket down |  |
| 37° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |

### Washington (DCA): low on Fri Dec 18

Station KDCA: so far high 52.0°F, low 34.0°F, now 43.0°F at 21:52 local std (23 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.02 | 1.00 |  |  |  |
| 34° or above | 0.98 / 1.00 | 0.02 | LEANING | low 34.0° but within 1° of the next bracket down |  |

### Denver: low on Fri Dec 18

Station KDEN: so far high 51.1°F, low 15.1°F, now 48.9°F at 19:53 local std (20 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 16° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 15.1° |  |
| 17° to 18° | 0.00 / 0.01 | 1.00 | DEAD | low already 15.1° |  |
| 19° to 20° | 0.00 / 0.01 | 1.00 | DEAD | low already 15.1° |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 | DEAD | low already 15.1° |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 | DEAD | low already 15.1° |  |
| 25° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 15.1° |  |

### Newark: low on Fri Dec 18

Station KEWR: so far high 48.0°F, low 28.9°F, now 42.1°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 28.9° |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |
| 34° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |

### Houston (Hobby): low on Fri Dec 18

Station KHOU: so far high 63.0°F, low 42.1°F, now 53.1°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.99 / 1.00 | 0.01 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | LIKELY | past low, low 42.1° | **YES at 0.01** |
| 43° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): low on Fri Dec 18

Station KLAX: so far high 75.9°F, low 52.0°F, now 66.0°F at 18:53 local std (20 readings). NWS hourly says the rest of the day bottoms near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 52.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | low already 52.0° |  |
| 55° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 52.0° |  |

### Las Vegas: low on Fri Dec 18

Station KLAS: so far high 62.1°F, low 39.9°F, now 55.0°F at 18:56 local std (19 readings). NWS hourly says the rest of the day bottoms near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 39.9° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 43° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### Miami: low on Fri Dec 18

Station KMIA: so far high 73.9°F, low 71.1°F, now 71.1°F at 22:06 local std (29 readings). NWS hourly says the rest of the day bottoms near 72°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 61° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 |  |  |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 |  |  |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° to 69° | 0.01 / 0.06 | 0.99 |  |  |  |
| 70° or above | 0.93 / 0.98 | 0.07 |  |  |  |

### Minneapolis: low on Fri Dec 18

Station KMSP: so far high 28.0°F, low 14.0°F, now 21.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 19°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 6° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 7° to 8° | 0.00 / 0.01 | 1.00 |  |  |  |
| 9° to 10° | 0.00 / 0.01 | 1.00 |  |  |  |
| 11° to 12° | 0.00 / 0.01 | 1.00 |  |  |  |
| 13° to 14° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 14.0° |  |
| 15° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 14.0° |  |

### New Orleans: low on Fri Dec 18

Station KMSY: so far high 63.0°F, low 43.0°F, now 48.9°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 43.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |
| 48° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |

### New York (Central Park): low on Fri Dec 18

Station KNYC: so far high 46.9°F, low 36.0°F, now 41.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.02 | 1.00 |  |  |  |
| 34° to 35° | 0.02 / 0.04 | 0.98 |  |  |  |
| 36° to 37° | 0.96 / 0.97 | 0.04 | LEANING | low 36.0° but within 1° of the next bracket down |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 40° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Oklahoma City: low on Fri Dec 18

Station KOKC: so far high 50.0°F, low 30.0°F, now 34.0°F at 20:52 local std (21 readings). NWS hourly says the rest of the day bottoms near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.06 | 1.00 |  |  |  |
| 28° to 29° | 0.38 / 0.42 | 0.62 |  |  |  |
| 30° to 31° | 0.48 / 0.52 | 0.52 | LEANING | low 30.0° but within 1° of the next bracket down |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 | DEAD | low already 30.0° |  |
| 34° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.0° |  |

### Philadelphia: low on Fri Dec 18

Station KPHL: so far high 48.0°F, low 30.9°F, now 42.1°F at 21:54 local std (23 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 23° or below | 0.00 / 0.11 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.58 / 0.84 | 0.42 | LIKELY | past low, low 30.9° | **YES at 0.84** |
| 32° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |

### Phoenix: low on Fri Dec 18

Station KPHX: so far high 71.1°F, low 45.0°F, now 60.1°F at 19:51 local std (20 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° or above | 0.99 / 1.00 | 0.01 | LEANING | low 45.0° but within 1° of the next bracket down |  |

### San Diego: low on Fri Dec 18

Station KSAN: so far high 75.0°F, low 45.0°F, now 62.1°F at 18:51 local std (19 readings). NWS hourly says the rest of the day bottoms near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 45.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |
| 52° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |

### San Antonio: low on Fri Dec 18

Station KSAT: so far high 70.0°F, low 37.9°F, now 55.0°F at 20:51 local std (21 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 32° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 37.9° |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |
| 41° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |

### Louisville: low on Fri Dec 18

Station KSDF: so far high 39.9°F, low 30.9°F, now 37.0°F at 21:56 local std (25 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 24° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.02 | 1.00 |  |  |  |
| 31° to 32° | 0.98 / 1.00 | 0.02 | LEANING | low 30.9° but within 1° of the next bracket down |  |
| 33° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |

### Seattle: low on Fri Dec 18

Station KSEA: so far high 50.0°F, low 44.1°F, now 44.1°F at 18:53 local std (31 readings). NWS hourly says the rest of the day bottoms near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.09 / 0.17 | 0.91 |  |  |  |
| 43° to 44° | 0.85 / 0.90 | 0.15 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |

### San Francisco (SFO): low on Fri Dec 18

Station KSFO: so far high 57.0°F, low 45.0°F, now 54.0°F at 18:56 local std (19 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.99 / 1.00 | 0.01 | LEANING | low 45.0° but within 1° of the next bracket down |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |
| 51° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |

### Trenton: low on Fri Dec 18

Station KTTN: so far high 46.9°F, low 26.1°F, now 39.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 20° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 26.1° |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 26.1° |  |
