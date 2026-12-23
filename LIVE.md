# Live bracket tracker

_Updated 2026-12-23 03:15 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 96 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHTSEA-26DEC23 | 6 | 0.98 | 0.88 | $-0.31 | - |
| KXLOWTSATX-26DEC23 | 6 | 0.98 | 0.81 | $-0.31 | - |
| KXLOWTAUS-26DEC23 | 6 | 0.99 | 0.77 | $-0.48 | - |
| KXHIGHTLV-26DEC23 | 6 | 1.02 | 0.94 | $-0.50 | - |
| KXLOWTSEA-26DEC22 | 6 | 1.05 | 0.99 | $-0.57 | - |
| KXLOWTSFO-26DEC22 | 6 | 1.05 | 0.99 | $-0.60 | - |
| KXHIGHTDAL-26DEC23 | 6 | 1.01 | 0.84 | $-0.63 | - |
| KXHIGHTNOLA-26DEC23 | 6 | 1.01 | 0.84 | $-0.65 | - |
| KXLOWTLAX-26DEC23 | 6 | 1.02 | 0.80 | $-0.70 | - |
| KXHIGHDEN-26DEC23 | 6 | 1.02 | 0.96 | $-0.71 | - |
| KXLOWTCHI-26DEC23 | 6 | 1.05 | 0.89 | $-0.74 | - |
| KXHIGHTHOU-26DEC23 | 6 | 1.03 | 0.90 | $-0.78 | - |
| KXHIGHCHI-26DEC23 | 6 | 1.03 | 0.95 | $-0.79 | - |
| KXHIGHMIA-26DEC23 | 6 | 1.04 | 0.93 | $-0.81 | - |
| KXLOWTBOS-26DEC22 | 6 | 1.06 | 0.89 | $-0.81 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Tue Dec 22

Station KAUS: so far high 73.9°F, low 53.1°F, now 53.1°F at 21:11 local std (27 readings). NWS hourly says the rest of the day peaks near 61°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 71° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.9° |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° to 75° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 73.9° |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 |  |  |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 |  |  |  |
| 80° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Tue Dec 22

Station KMDW: so far high 57.9°F, low 45.0°F, now 55.0°F at 20:53 local std (30 readings). NWS hourly says the rest of the day peaks near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 57.9° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.9° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.9° |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 | LEANING | high 57.9° but within 1° of the next bracket up |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Tue Dec 22

Station KDEN: so far high 28.9°F, low 24.1°F, now 24.1°F at 19:53 local std (23 readings). NWS hourly says the rest of the day peaks near 26°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 28.9° |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Tue Dec 22

Station KLAX: so far high 61.0°F, low 51.1°F, now 54.0°F at 18:53 local std (19 readings). NWS hourly says the rest of the day peaks near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 61.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Tue Dec 22

Station KMIA: so far high 81.0°F, low 72.0°F, now 75.0°F at 21:53 local std (23 readings). NWS hourly says the rest of the day peaks near 75°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 75° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 81.0° |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 | DEAD | high already 81.0° |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 | DEAD | high already 81.0° |  |
| 80° to 81° | 0.99 / 1.00 | 0.01 | LEANING | high 81.0° but within 1° of the next bracket up |  |
| 82° to 83° | 0.00 / 0.01 | 1.00 |  |  |  |
| 84° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Tue Dec 22

Station KNYC: so far high 46.9°F, low 37.0°F, now 43.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.9° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Tue Dec 22

Station KPHL: so far high 51.1°F, low 33.1°F, now 39.0°F at 21:54 local std (22 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 51° to 52° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 51.1° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Tue Dec 22

Station KATL: so far high 62.1°F, low 36.0°F, now 53.1°F at 21:52 local std (24 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LEANING | high 62.1° but within 1° of the next bracket up |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Tue Dec 22

Station KBOS: so far high 44.1°F, low 35.1°F, now 37.0°F at 21:54 local std (22 readings). NWS hourly says the rest of the day peaks near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 43° to 44° | 0.99 / 1.00 | 0.01 | LEANING | high 44.1° but within 1° of the next bracket up |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Tue Dec 22

Station KDFW: so far high 73.0°F, low 63.0°F, now 66.0°F at 20:53 local std (22 readings). NWS hourly says the rest of the day peaks near 64°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 67° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 72° to 73° | 0.99 / 1.00 | 0.01 | LEANING | high 73.0° but within 1° of the next bracket up |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Tue Dec 22

Station KDCA: so far high 55.0°F, low 35.1°F, now 45.0°F at 21:52 local std (22 readings). NWS hourly says the rest of the day peaks near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 51° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 | LEANING | high 55.0° but within 1° of the next bracket up |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Tue Dec 22

Station KEWR: so far high 48.0°F, low 35.1°F, now 42.1°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 48° to 49° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Tue Dec 22

Station KHOU: so far high 75.9°F, low 64.0°F, now 72.0°F at 20:53 local std (48 readings). NWS hourly says the rest of the day peaks near 70°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 70° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 75° to 76° | 0.99 / 1.00 | 0.01 | LEANING | high 75.9° but within 1° of the next bracket up |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 |  |  |  |
| 79° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Tue Dec 22

Station KLAS: so far high 50.0°F, low 43.0°F, now 45.0°F at 18:56 local std (19 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 50° to 51° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 50.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Tue Dec 22

Station KMSP: so far high 41.0°F, low 35.1°F, now 35.1°F at 20:53 local std (34 readings). NWS hourly says the rest of the day peaks near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 41.0° |  |
| 41° to 42° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 41.0° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: high on Tue Dec 22

Station KMSY: so far high 70.0°F, low 59.0°F, now 66.0°F at 21:00 local std (36 readings). NWS hourly says the rest of the day peaks near 67°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 69° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 70° to 71° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 70.0° |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 |  |  |  |
| 78° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Tue Dec 22

Station KOKC: so far high 64.0°F, low 51.1°F, now 51.1°F at 20:52 local std (24 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 63° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 64° to 65° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 64.0° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Tue Dec 22

Station KPHX: so far high 62.1°F, low 48.9°F, now 54.0°F at 19:51 local std (20 readings). NWS hourly says the rest of the day peaks near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 59° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 62° to 63° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 62.1° |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 |  |  |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Tue Dec 22

Station KSAN: so far high 61.0°F, low 46.0°F, now 55.0°F at 18:51 local std (19 readings). NWS hourly says the rest of the day peaks near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 61.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Tue Dec 22

Station KSAT: so far high 71.1°F, low 57.9°F, now 57.9°F at 20:51 local std (31 readings). NWS hourly says the rest of the day peaks near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 71° or below | 0.99 / 1.00 | 0.01 | LEANING | high 71.1° but within 1° of the next bracket up |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 |  |  |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 |  |  |  |
| 80° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Tue Dec 22

Station KSDF: so far high 64.9°F, low 41.0°F, now 55.9°F at 21:56 local std (22 readings). NWS hourly says the rest of the day peaks near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 59° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 64° to 65° | 0.99 / 1.00 | 0.01 | LEANING | high 64.9° but within 1° of the next bracket up |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Tue Dec 22

Station KSEA: so far high 37.9°F, low 30.0°F, now 37.0°F at 18:53 local std (32 readings). NWS hourly says the rest of the day peaks near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 32° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 37.9° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | high already 37.9° |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 | DEAD | high already 37.9° |  |
| 37° to 38° | 0.91 / 0.96 | 0.09 |  |  |  |
| 39° to 40° | 0.04 / 0.08 | 0.96 |  |  |  |
| 41° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Tue Dec 22

Station KSFO: so far high 54.0°F, low 44.1°F, now 48.0°F at 18:56 local std (19 readings). NWS hourly says the rest of the day peaks near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 53° to 54° | 0.99 / 1.00 | 0.01 | LEANING | high 54.0° but within 1° of the next bracket up |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Tue Dec 22

Station KTTN: so far high 48.0°F, low 27.0°F, now 36.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 47° to 48° | 0.99 / 1.00 | 0.01 | LEANING | high 48.0° but within 1° of the next bracket up |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Tue Dec 22

Station KATL: so far high 62.1°F, low 36.0°F, now 53.1°F at 21:52 local std (24 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 36.0° |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 39° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Austin (Bergstrom): low on Tue Dec 22

Station KAUS: so far high 73.9°F, low 53.1°F, now 53.1°F at 21:11 local std (27 readings). NWS hourly says the rest of the day bottoms near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 53° or below | 0.99 / 1.00 | 0.01 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 | DEAD | low already 53.1° |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 | DEAD | low already 53.1° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | low already 53.1° |  |
| 62° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 53.1° |  |

### Boston: low on Tue Dec 22

Station KBOS: so far high 44.1°F, low 35.1°F, now 37.0°F at 21:54 local std (22 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.02 | 1.00 |  |  |  |
| 33° to 34° | 0.04 / 0.13 | 0.96 |  |  |  |
| 35° or above | 0.85 / 0.88 | 0.15 |  |  |  |

### Chicago (Midway): low on Tue Dec 22

Station KMDW: so far high 57.9°F, low 45.0°F, now 55.0°F at 20:53 local std (30 readings). NWS hourly says the rest of the day bottoms near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 45.0° |  |

### Dallas (DFW): low on Tue Dec 22

Station KDFW: so far high 73.0°F, low 63.0°F, now 66.0°F at 20:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.02 | 1.00 |  |  |  |
| 55° to 56° | 0.03 / 0.07 | 0.97 |  |  |  |
| 57° to 58° | 0.12 / 0.17 | 0.88 |  |  |  |
| 59° to 60° | 0.33 / 0.43 | 0.67 |  |  |  |
| 61° or above | 0.48 / 0.54 | 0.52 |  |  |  |

### Washington (DCA): low on Tue Dec 22

Station KDCA: so far high 55.0°F, low 35.1°F, now 45.0°F at 21:52 local std (22 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 35.1° |  |
| 36° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: low on Tue Dec 22

Station KDEN: so far high 28.9°F, low 24.1°F, now 24.1°F at 19:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 22°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 18° or below | 0.73 / 0.84 | 0.27 |  |  |  |
| 19° to 20° | 0.06 / 0.12 | 0.94 |  |  |  |
| 21° to 22° | 0.04 / 0.17 | 0.96 |  |  |  |
| 23° to 24° | 0.00 / 0.03 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 24.1° |  |

### Newark: low on Tue Dec 22

Station KEWR: so far high 48.0°F, low 35.1°F, now 42.1°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 24° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 35.1° |  |

### Houston (Hobby): low on Tue Dec 22

Station KHOU: so far high 75.9°F, low 64.0°F, now 72.0°F at 20:53 local std (48 readings). NWS hourly says the rest of the day bottoms near 70°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 64.0° |  |
| 65° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 64.0° |  |

### Los Angeles (LAX): low on Tue Dec 22

Station KLAX: so far high 61.0°F, low 51.1°F, now 54.0°F at 18:53 local std (19 readings). NWS hourly says the rest of the day bottoms near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.02 | 1.00 |  |  |  |
| 46° to 47° | 0.01 / 0.02 | 0.99 |  |  |  |
| 48° to 49° | 0.11 / 0.15 | 0.89 |  |  |  |
| 50° or above | 0.85 / 0.87 | 0.15 |  |  |  |

### Las Vegas: low on Tue Dec 22

Station KLAS: so far high 50.0°F, low 43.0°F, now 45.0°F at 18:56 local std (19 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 32° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.02 | 1.00 |  |  |  |
| 35° to 36° | 0.02 / 0.04 | 0.98 |  |  |  |
| 37° to 38° | 0.28 / 0.35 | 0.72 |  |  |  |
| 39° to 40° | 0.44 / 0.53 | 0.56 |  |  |  |
| 41° or above | 0.10 / 0.15 | 0.90 |  |  |  |

### Miami: low on Tue Dec 22

Station KMIA: so far high 81.0°F, low 72.0°F, now 75.0°F at 21:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 75°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 64° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° to 70° | 0.00 / 0.02 | 1.00 |  |  |  |
| 71° to 72° | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 72.0° |  |
| 73° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 72.0° |  |

### Minneapolis: low on Tue Dec 22

Station KMSP: so far high 41.0°F, low 35.1°F, now 35.1°F at 20:53 local std (34 readings). NWS hourly says the rest of the day bottoms near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.01 / 0.02 | 0.99 |  |  |  |
| 30° to 31° | 0.08 / 0.19 | 0.92 |  |  |  |
| 32° to 33° | 0.54 / 0.67 | 0.46 |  |  |  |
| 34° to 35° | 0.16 / 0.24 | 0.84 |  |  |  |
| 36° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: low on Tue Dec 22

Station KMSY: so far high 70.0°F, low 59.0°F, now 66.0°F at 21:00 local std (36 readings). NWS hourly says the rest of the day bottoms near 67°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 51° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° to 57° | 0.00 / 0.02 | 1.00 |  |  |  |
| 58° to 59° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 59.0° |  |
| 60° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 59.0° |  |

### New York (Central Park): low on Tue Dec 22

Station KNYC: so far high 46.9°F, low 37.0°F, now 43.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.02 | 1.00 |  |  |  |
| 36° to 37° | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 37.0° |  |
| 38° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.0° |  |

### Oklahoma City: low on Tue Dec 22

Station KOKC: so far high 64.0°F, low 51.1°F, now 51.1°F at 20:52 local std (24 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.41 / 0.51 | 0.59 |  |  |  |
| 45° to 46° | 0.06 / 0.14 | 0.94 |  |  |  |
| 47° to 48° | 0.31 / 0.53 | 0.69 |  |  |  |
| 49° to 50° | 0.00 / 0.03 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |

### Philadelphia: low on Tue Dec 22

Station KPHL: so far high 51.1°F, low 33.1°F, now 39.0°F at 21:54 local std (22 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 24° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° or above | 0.99 / 1.00 | 0.01 | LEANING | low 33.1° but within 1° of the next bracket down |  |

### Phoenix: low on Tue Dec 22

Station KPHX: so far high 62.1°F, low 48.9°F, now 54.0°F at 19:51 local std (20 readings). NWS hourly says the rest of the day bottoms near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.02 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.02 | 1.00 |  |  |  |
| 45° to 46° | 0.06 / 0.14 | 0.94 |  |  |  |
| 47° or above | 0.88 / 0.93 | 0.12 |  |  |  |

### San Diego: low on Tue Dec 22

Station KSAN: so far high 61.0°F, low 46.0°F, now 55.0°F at 18:51 local std (19 readings). NWS hourly says the rest of the day bottoms near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.04 / 0.12 | 0.96 |  |  |  |
| 45° or above | 0.89 / 0.96 | 0.11 |  |  |  |

### San Antonio: low on Tue Dec 22

Station KSAT: so far high 71.1°F, low 57.9°F, now 57.9°F at 20:51 local std (31 readings). NWS hourly says the rest of the day bottoms near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 51° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.02 | 1.00 |  |  |  |
| 54° to 55° | 0.02 / 0.06 | 0.98 |  |  |  |
| 56° to 57° | 0.37 / 0.59 | 0.63 |  |  |  |
| 58° to 59° | 0.29 / 0.41 | 0.71 |  |  |  |
| 60° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 57.9° |  |

### Louisville: low on Tue Dec 22

Station KSDF: so far high 64.9°F, low 41.0°F, now 55.9°F at 21:56 local std (22 readings). NWS hourly says the rest of the day bottoms near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.99 / 1.00 | 0.01 | LEANING | low 41.0° but within 1° of the next bracket down |  |
| 43° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 41.0° |  |

### Seattle: low on Tue Dec 22

Station KSEA: so far high 37.9°F, low 30.0°F, now 37.0°F at 18:53 local std (32 readings). NWS hourly says the rest of the day bottoms near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.01 / 0.02 | 0.99 |  |  |  |
| 30° or above | 0.98 / 0.99 | 0.02 | LEANING | low 30.0° but within 1° of the next bracket down |  |

### San Francisco (SFO): low on Tue Dec 22

Station KSFO: so far high 54.0°F, low 44.1°F, now 48.0°F at 18:56 local std (19 readings). NWS hourly says the rest of the day bottoms near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.03 / 0.04 | 0.97 |  |  |  |
| 43° to 44° | 0.96 / 0.97 | 0.04 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |

### Trenton: low on Tue Dec 22

Station KTTN: so far high 48.0°F, low 27.0°F, now 36.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 19° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 27.0° |  |
| 28° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |
