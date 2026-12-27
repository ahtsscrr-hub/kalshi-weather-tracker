# Live bracket tracker

_Updated 2026-12-27 23:39 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 94 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHDEN-26DEC28 | 6 | 0.98 | 0.91 | $-0.25 | - |
| KXHIGHTOKC-26DEC28 | 6 | 1.00 | 0.91 | $-0.33 | - |
| KXHIGHAUS-26DEC28 | 6 | 1.00 | 0.94 | $-0.40 | - |
| KXLOWTEWR-26DEC28 | 6 | 1.18 | 0.99 | $-2.36 | $-0.54 |
| KXHIGHTATL-26DEC27 | 6 | 1.05 | 0.99 | $-0.57 | - |
| KXLOWTSEA-26DEC27 | 6 | 1.05 | 0.99 | $-0.57 | - |
| KXHIGHCHI-26DEC28 | 6 | 1.02 | 0.91 | $-0.61 | - |
| KXLOWTPHX-26DEC28 | 6 | 1.01 | 0.86 | $-0.61 | - |
| KXLOWTSEA-26DEC28 | 6 | 1.01 | 0.84 | $-0.62 | - |
| KXHIGHPHIL-26DEC28 | 6 | 1.02 | 0.89 | $-0.68 | - |
| KXLOWTOKC-26DEC27 | 6 | 1.06 | 1.00 | $-0.68 | - |
| KXHIGHTSEA-26DEC27 | 6 | 1.06 | 0.99 | $-0.69 | - |
| KXLOWTMIA-26DEC27 | 6 | 1.06 | 0.98 | $-0.69 | - |
| KXLOWTDAL-26DEC27 | 6 | 1.06 | 0.99 | $-0.71 | - |
| KXLOWTSDF-26DEC27 | 6 | 1.04 | 0.76 | $-0.72 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Sun Dec 27

Station KAUS: so far high 62.1°F, low 46.0°F, now 61.0°F at 16:53 local std (17 readings). NWS hourly says the rest of the day peaks near 62°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.99 / 1.00 | 0.01 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Sun Dec 27

Station KMDW: so far high 45.0°F, low 37.9°F, now 39.9°F at 16:53 local std (20 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Sun Dec 27

Station KDEN: so far high 54.0°F, low 19.9°F, now 46.0°F at 15:53 local std (16 readings). NWS hourly says the rest of the day peaks near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 53° to 54° | 0.99 / 1.00 | 0.01 | LEANING | high 54.0° but within 1° of the next bracket up |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Sun Dec 27

Station KLAX: so far high 71.1°F, low 48.0°F, now 71.1°F at 14:53 local std (15 readings). NWS hourly says the rest of the day peaks near 75°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 70° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 71° to 72° | 0.99 / 1.00 | 0.01 |  |  |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 |  |  |  |
| 79° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Sun Dec 27

Station KMIA: so far high 78.1°F, low 64.9°F, now 70.0°F at 17:53 local std (18 readings). NWS hourly says the rest of the day peaks near 75°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 75° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 78.1° |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 | DEAD | high already 78.1° |  |
| 78° to 79° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 78.1° |  |
| 80° to 81° | 0.00 / 0.01 | 1.00 |  |  |  |
| 82° to 83° | 0.00 / 0.01 | 1.00 |  |  |  |
| 84° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Sun Dec 27

Station KNYC: so far high 46.9°F, low 35.1°F, now 45.0°F at 17:51 local std (18 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 46° to 47° | 0.91 / 0.92 | 0.09 |  |  |  |
| 48° to 49° | 0.08 / 0.10 | 0.92 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Sun Dec 27

Station KPHL: so far high 46.9°F, low 32.0°F, now 46.0°F at 17:54 local std (18 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.99 / 1.00 | 0.01 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Sun Dec 27

Station KATL: so far high 43.0°F, low 37.9°F, now 42.1°F at 18:04 local std (29 readings). NWS hourly says the rest of the day peaks near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.98 / 0.99 | 0.02 |  |  |  |
| 47° to 48° | 0.01 / 0.02 | 0.99 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Sun Dec 27

Station KBOS: so far high 48.9°F, low 35.1°F, now 44.1°F at 17:54 local std (17 readings). NWS hourly says the rest of the day peaks near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.9° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Sun Dec 27

Station KDFW: so far high 57.0°F, low 39.0°F, now 55.0°F at 16:53 local std (17 readings). NWS hourly says the rest of the day peaks near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Sun Dec 27

Station KDCA: so far high 46.0°F, low 34.0°F, now 43.0°F at 17:52 local std (18 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Sun Dec 27

Station KEWR: so far high 46.0°F, low 33.1°F, now 44.1°F at 17:51 local std (18 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 45° to 46° | 0.87 / 0.96 | 0.13 |  |  |  |
| 47° to 48° | 0.04 / 0.09 | 0.96 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Sun Dec 27

Station KHOU: so far high 64.0°F, low 48.9°F, now 62.1°F at 16:53 local std (17 readings). NWS hourly says the rest of the day peaks near 61°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.99 / 1.00 | 0.01 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Sun Dec 27

Station KLAS: so far high 59.0°F, low 37.0°F, now 59.0°F at 14:56 local std (15 readings). NWS hourly says the rest of the day peaks near 58°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 59° to 60° | 0.94 / 0.98 | 0.06 |  |  |  |
| 61° to 62° | 0.01 / 0.06 | 0.99 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Sun Dec 27

Station KMSP: so far high 39.0°F, low 18.0°F, now 35.1°F at 16:53 local std (17 readings). NWS hourly says the rest of the day peaks near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 39.0° |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 | DEAD | high already 39.0° |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 | DEAD | high already 39.0° |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 | DEAD | high already 39.0° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | high already 39.0° |  |
| 35° or above | 0.99 / 1.00 | 0.01 | LOCKED | high already 39.0° |  |

### New Orleans: high on Sun Dec 27

Station KMSY: so far high 60.1°F, low 53.1°F, now 57.0°F at 16:53 local std (21 readings). NWS hourly says the rest of the day peaks near 58°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | LEANING | high 60.1° but within 1° of the next bracket up |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Sun Dec 27

Station KOKC: so far high 54.0°F, low 32.0°F, now 51.1°F at 16:52 local std (17 readings). NWS hourly says the rest of the day peaks near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 51° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 |  |  |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Sun Dec 27

Station KPHX: so far high 70.0°F, low 41.0°F, now 69.1°F at 15:51 local std (16 readings). NWS hourly says the rest of the day peaks near 68°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 66° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° to 72° | 0.99 / 1.00 | 0.01 |  |  |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Sun Dec 27

Station KSAN: so far high 70.0°F, low 44.1°F, now 70.0°F at 14:51 local std (16 readings). NWS hourly says the rest of the day peaks near 70°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 69° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 70° to 71° | 0.99 / 1.00 | 0.01 |  |  |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 |  |  |  |
| 78° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Sun Dec 27

Station KSAT: so far high 64.9°F, low 36.0°F, now 63.0°F at 16:51 local std (17 readings). NWS hourly says the rest of the day peaks near 63°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 61° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 64° to 65° | 0.99 / 1.00 | 0.01 |  |  |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Sun Dec 27

Station KSDF: so far high 46.0°F, low 39.0°F, now 41.0°F at 17:56 local std (18 readings). NWS hourly says the rest of the day peaks near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 45° to 46° | 0.99 / 1.00 | 0.01 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Sun Dec 27

Station KSEA: so far high 51.1°F, low 41.0°F, now 50.0°F at 14:53 local std (17 readings). NWS hourly says the rest of the day peaks near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 51° to 52° | 0.96 / 0.98 | 0.04 |  |  |  |
| 53° to 54° | 0.03 / 0.04 | 0.97 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Sun Dec 27

Station KSFO: so far high 54.0°F, low 46.9°F, now 54.0°F at 14:56 local std (28 readings). NWS hourly says the rest of the day peaks near 58°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 55° or below | 0.74 / 0.85 | 0.26 |  |  |  |
| 56° to 57° | 0.16 / 0.22 | 0.84 |  |  |  |
| 58° to 59° | 0.01 / 0.02 | 0.99 |  |  |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 |  |  |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 |  |  |  |
| 64° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Sun Dec 27

Station KTTN: so far high 46.0°F, low 28.0°F, now 43.0°F at 17:53 local std (18 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Austin (Bergstrom): low on Sun Dec 27

Station KAUS: so far high 62.1°F, low 46.0°F, now 61.0°F at 16:53 local std (17 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.51 / 0.55 | 0.49 |  |  |  |
| 36° to 37° | 0.11 / 0.14 | 0.89 |  |  |  |
| 38° to 39° | 0.11 / 0.17 | 0.89 |  |  |  |
| 40° to 41° | 0.10 / 0.13 | 0.90 |  |  |  |
| 42° to 43° | 0.06 / 0.07 | 0.94 |  |  |  |
| 44° or above | 0.00 / 0.02 | 1.00 |  |  |  |

### Boston: low on Sun Dec 27

Station KBOS: so far high 48.9°F, low 35.1°F, now 44.1°F at 17:54 local std (17 readings). NWS hourly says the rest of the day bottoms near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.99 / 1.00 | 0.01 | LEANING | low 35.1° but within 1° of the next bracket down |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |
| 39° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |

### Chicago (Midway): low on Sun Dec 27

Station KMDW: so far high 45.0°F, low 37.9°F, now 39.9°F at 16:53 local std (20 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.01 / 0.02 | 0.99 |  |  |  |
| 29° to 30° | 0.20 / 0.23 | 0.80 |  |  |  |
| 31° to 32° | 0.44 / 0.51 | 0.56 |  |  |  |
| 33° to 34° | 0.24 / 0.28 | 0.76 |  |  |  |
| 35° or above | 0.05 / 0.06 | 0.95 |  |  |  |

### Dallas (DFW): low on Sun Dec 27

Station KDFW: so far high 57.0°F, low 39.0°F, now 55.0°F at 16:53 local std (17 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.04 / 0.06 | 0.96 |  |  |  |
| 38° to 39° | 0.95 / 0.96 | 0.05 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.0° |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.0° |  |

### Washington (DCA): low on Sun Dec 27

Station KDCA: so far high 46.0°F, low 34.0°F, now 43.0°F at 17:52 local std (18 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 19° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 34.0° |  |

### Denver: low on Sun Dec 27

Station KDEN: so far high 54.0°F, low 19.9°F, now 46.0°F at 15:53 local std (16 readings). NWS hourly says the rest of the day bottoms near 29°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 18° or below | 0.02 / 0.06 | 0.98 |  |  |  |
| 19° to 20° | 0.95 / 0.99 | 0.05 | LIKELY | past low, low 19.9° |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.9° |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.9° |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.9° |  |
| 27° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 19.9° |  |

### Newark: low on Sun Dec 27

Station KEWR: so far high 46.0°F, low 33.1°F, now 44.1°F at 17:51 local std (18 readings). NWS hourly says the rest of the day bottoms near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.99 / 1.00 | 0.01 | LEANING | low 33.1° but within 1° of the next bracket down |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 33.1° |  |

### Houston (Hobby): low on Sun Dec 27

Station KHOU: so far high 64.0°F, low 48.9°F, now 62.1°F at 16:53 local std (17 readings). NWS hourly says the rest of the day bottoms near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.06 / 0.08 | 0.94 |  |  |  |
| 44° to 45° | 0.26 / 0.30 | 0.74 |  |  |  |
| 46° to 47° | 0.50 / 0.51 | 0.50 |  |  |  |
| 48° to 49° | 0.08 / 0.12 | 0.92 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.9° |  |

### Los Angeles (LAX): low on Sun Dec 27

Station KLAX: so far high 71.1°F, low 48.0°F, now 71.1°F at 14:53 local std (15 readings). NWS hourly says the rest of the day bottoms near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.99 / 1.00 | 0.01 | LEANING | low 48.0° but within 1° of the next bracket down |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 54° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |

### Las Vegas: low on Sun Dec 27

Station KLAS: so far high 59.0°F, low 37.0°F, now 59.0°F at 14:56 local std (15 readings). NWS hourly says the rest of the day bottoms near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.03 | 1.00 |  |  |  |
| 37° to 38° | 0.99 / 1.00 | 0.01 | LEANING | low 37.0° but within 1° of the next bracket down |  |
| 39° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.0° |  |

### Miami: low on Sun Dec 27

Station KMIA: so far high 78.1°F, low 64.9°F, now 70.0°F at 17:53 local std (18 readings). NWS hourly says the rest of the day bottoms near 70°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.02 / 0.04 | 0.98 |  |  |  |
| 65° to 66° | 0.96 / 0.98 | 0.04 | LEANING | low 64.9° but within 1° of the next bracket down |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 | DEAD | low already 64.9° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | low already 64.9° |  |
| 71° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 64.9° |  |

### Minneapolis: low on Sun Dec 27

Station KMSP: so far high 39.0°F, low 18.0°F, now 35.1°F at 16:53 local std (17 readings). NWS hourly says the rest of the day bottoms near 28°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 8° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 9° to 10° | 0.00 / 0.01 | 1.00 |  |  |  |
| 11° to 12° | 0.00 / 0.01 | 1.00 |  |  |  |
| 13° to 14° | 0.00 / 0.01 | 1.00 |  |  |  |
| 15° to 16° | 0.00 / 0.01 | 1.00 |  |  |  |
| 17° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 18.0° |  |

### New Orleans: low on Sun Dec 27

Station KMSY: so far high 60.1°F, low 53.1°F, now 57.0°F at 16:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.02 | 1.00 |  |  |  |
| 45° to 46° | 0.04 / 0.10 | 0.96 |  |  |  |
| 47° to 48° | 0.25 / 0.29 | 0.75 |  |  |  |
| 49° to 50° | 0.46 / 0.53 | 0.54 |  |  |  |
| 51° or above | 0.07 / 0.08 | 0.93 |  |  |  |

### New York (Central Park): low on Sun Dec 27

Station KNYC: so far high 46.9°F, low 35.1°F, now 45.0°F at 17:51 local std (18 readings). NWS hourly says the rest of the day bottoms near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.01 / 0.02 | 0.99 |  |  |  |
| 34° to 35° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 35.1° |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |
| 40° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |

### Oklahoma City: low on Sun Dec 27

Station KOKC: so far high 54.0°F, low 32.0°F, now 51.1°F at 16:52 local std (17 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.01 / 0.02 | 0.99 |  |  |  |
| 30° to 31° | 0.01 / 0.02 | 0.99 |  |  |  |
| 32° to 33° | 0.98 / 0.99 | 0.02 | LEANING | low 32.0° but within 1° of the next bracket down |  |
| 34° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Philadelphia: low on Sun Dec 27

Station KPHL: so far high 46.9°F, low 32.0°F, now 46.0°F at 17:54 local std (18 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.99 / 1.00 | 0.01 | LEANING | low 32.0° but within 1° of the next bracket down |  |
| 34° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Phoenix: low on Sun Dec 27

Station KPHX: so far high 70.0°F, low 41.0°F, now 69.1°F at 15:51 local std (16 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.99 / 1.00 | 0.01 | LEANING | low 41.0° but within 1° of the next bracket down |  |
| 43° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 41.0° |  |

### San Diego: low on Sun Dec 27

Station KSAN: so far high 70.0°F, low 44.1°F, now 70.0°F at 14:51 local std (16 readings). NWS hourly says the rest of the day bottoms near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.02 | 1.00 |  |  |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LEANING | low 44.1° but within 1° of the next bracket down |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |
| 50° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |

### San Antonio: low on Sun Dec 27

Station KSAT: so far high 64.9°F, low 36.0°F, now 63.0°F at 16:51 local std (17 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 36.0° |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 46° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Louisville: low on Sun Dec 27

Station KSDF: so far high 46.0°F, low 39.0°F, now 41.0°F at 17:56 local std (18 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.13 / 0.25 | 0.87 |  |  |  |
| 39° or above | 0.63 / 0.75 | 0.37 |  |  |  |

### Seattle: low on Sun Dec 27

Station KSEA: so far high 51.1°F, low 41.0°F, now 50.0°F at 14:53 local std (17 readings). NWS hourly says the rest of the day bottoms near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.01 / 0.02 | 0.99 |  |  |  |
| 41° to 42° | 0.98 / 0.99 | 0.02 | LEANING | low 41.0° but within 1° of the next bracket down |  |
| 43° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 41.0° |  |

### San Francisco (SFO): low on Sun Dec 27

Station KSFO: so far high 54.0°F, low 46.9°F, now 54.0°F at 14:56 local std (28 readings). NWS hourly says the rest of the day bottoms near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.02 | 1.00 |  |  |  |
| 44° to 45° | 0.01 / 0.02 | 0.99 |  |  |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 46.9° |  |
| 48° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 46.9° |  |

### Trenton: low on Sun Dec 27

Station KTTN: so far high 46.0°F, low 28.0°F, now 43.0°F at 17:53 local std (18 readings). NWS hourly says the rest of the day bottoms near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 22° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 28.0° |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 31° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
