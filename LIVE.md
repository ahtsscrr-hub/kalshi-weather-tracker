# Live bracket tracker

_Updated 2026-12-24 04:58 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 96 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHAUS-26DEC24 | 6 | 1.00 | 0.94 | $-0.47 | - |
| KXLOWTAUS-26DEC23 | 6 | 1.01 | 0.82 | $-0.51 | - |
| KXHIGHTSDF-26DEC24 | 6 | 1.05 | 0.99 | $-0.57 | - |
| KXHIGHCHI-26DEC24 | 6 | 1.05 | 0.96 | $-0.59 | - |
| KXHIGHNY-26DEC23 | 6 | 1.05 | 0.97 | $-0.59 | - |
| KXHIGHTATL-26DEC24 | 6 | 1.05 | 0.95 | $-0.60 | - |
| KXHIGHMIA-26DEC24 | 6 | 1.03 | 0.95 | $-0.63 | - |
| KXHIGHPHIL-26DEC24 | 6 | 1.02 | 0.93 | $-0.64 | - |
| KXLOWTPHIL-26DEC24 | 6 | 1.01 | 0.87 | $-0.65 | $-1.78 |
| KXLOWTPHX-26DEC23 | 6 | 1.06 | 0.98 | $-0.68 | - |
| KXHIGHTHOU-26DEC24 | 6 | 1.04 | 0.96 | $-0.76 | - |
| KXHIGHTBOS-26DEC23 | 6 | 1.07 | 0.96 | $-0.80 | - |
| KXHIGHNY-26DEC24 | 6 | 1.04 | 0.97 | $-0.87 | - |
| KXLOWTDC-26DEC24 | 6 | 1.03 | 0.81 | $-0.88 | - |
| KXLOWTEWR-26DEC24 | 6 | 1.03 | 0.57 | $-0.89 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Wed Dec 23

Station KAUS: so far high 64.9°F, low 42.1°F, now 42.1°F at 22:53 local std (27 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 64.9° |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Wed Dec 23

Station KMDW: so far high 57.9°F, low 28.0°F, now 28.0°F at 22:53 local std (42 readings). NWS hourly says the rest of the day peaks near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 55° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 57.9° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 57.9° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 |  |  |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 |  |  |  |
| 64° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Wed Dec 23

Station KDEN: so far high 24.1°F, low 10.9°F, now 12.0°F at 21:53 local std (26 readings). NWS hourly says the rest of the day peaks near 17°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 24.1° |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 | DEAD | high already 24.1° |  |
| 24° to 25° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 24.1° |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Wed Dec 23

Station KLAX: so far high 62.1°F, low 42.1°F, now 52.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 61° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 62° to 63° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 62.1° |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 |  |  |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Wed Dec 23

Station KMIA: so far high 82.9°F, low 75.9°F, now 77.0°F at 23:53 local std (26 readings). NWS hourly says the rest of the day peaks near 78°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 78° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 82.9° |  |
| 79° to 80° | 0.00 / 0.01 | 1.00 | DEAD | high already 82.9° |  |
| 81° to 82° | 0.00 / 0.01 | 1.00 |  |  |  |
| 83° to 84° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 82.9° |  |
| 85° to 86° | 0.00 / 0.01 | 1.00 |  |  |  |
| 87° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Wed Dec 23

Station KNYC: so far high 62.1°F, low 44.1°F, now 62.1°F at 23:51 local std (24 readings). NWS hourly says the rest of the day peaks near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 57° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 62° to 63° | 0.96 / 0.98 | 0.04 |  |  |  |
| 64° to 65° | 0.01 / 0.03 | 0.99 |  |  |  |
| 66° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Wed Dec 23

Station KPHL: so far high 66.0°F, low 41.0°F, now 62.1°F at 23:54 local std (29 readings). NWS hourly says the rest of the day peaks near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 65° to 66° | 0.99 / 1.00 | 0.01 | LEANING | high 66.0° but within 1° of the next bracket up |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Wed Dec 23

Station KATL: so far high 66.0°F, low 54.0°F, now 64.0°F at 23:52 local std (38 readings). NWS hourly says the rest of the day peaks near 65°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 64° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 65° to 66° | 0.99 / 1.00 | 0.01 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Wed Dec 23

Station KBOS: so far high 54.0°F, low 35.1°F, now 54.0°F at 23:54 local std (30 readings). NWS hourly says the rest of the day peaks near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 53° to 54° | 0.94 / 0.98 | 0.06 |  |  |  |
| 55° to 56° | 0.02 / 0.05 | 0.98 |  |  |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Wed Dec 23

Station KDFW: so far high 61.0°F, low 36.0°F, now 36.0°F at 22:53 local std (25 readings). NWS hourly says the rest of the day peaks near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 57° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | LEANING | high 61.0° but within 1° of the next bracket up |  |
| 62° to 63° | 0.99 / 1.00 | 0.01 |  |  |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 |  |  |  |
| 66° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Wed Dec 23

Station KDCA: so far high 66.0°F, low 39.9°F, now 63.0°F at 23:52 local std (30 readings). NWS hourly says the rest of the day peaks near 62°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 65° to 66° | 0.99 / 1.00 | 0.01 | LEANING | high 66.0° but within 1° of the next bracket up |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Wed Dec 23

Station KEWR: so far high 63.0°F, low 35.1°F, now 61.0°F at 23:51 local std (24 readings). NWS hourly says the rest of the day peaks near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 59° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 62° to 63° | 0.99 / 1.00 | 0.01 | LEANING | high 63.0° but within 1° of the next bracket up |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 |  |  |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Wed Dec 23

Station KHOU: so far high 72.0°F, low 44.1°F, now 44.1°F at 22:53 local std (26 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 67° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 72° to 73° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 72.0° |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Wed Dec 23

Station KLAS: so far high 46.0°F, low 37.0°F, now 39.0°F at 19:56 local std (25 readings). NWS hourly says the rest of the day peaks near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Wed Dec 23

Station KMSP: so far high 32.0°F, low 16.0°F, now 16.0°F at 22:53 local std (57 readings). NWS hourly says the rest of the day peaks near 15°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 32.0° |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 | LEANING | high 32.0° but within 1° of the next bracket up |  |
| 33° to 34° | 0.99 / 1.00 | 0.01 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: high on Wed Dec 23

Station KMSY: so far high 75.9°F, low 52.0°F, now 52.0°F at 22:53 local std (37 readings). NWS hourly says the rest of the day peaks near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 68° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 75° to 76° | 0.99 / 1.00 | 0.01 | LEANING | high 75.9° but within 1° of the next bracket up |  |
| 77° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Wed Dec 23

Station KOKC: so far high 41.0°F, low 24.1°F, now 24.1°F at 22:52 local std (25 readings). NWS hourly says the rest of the day peaks near 26°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 41.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Wed Dec 23

Station KPHX: so far high 54.0°F, low 39.0°F, now 46.9°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 53° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 54.0° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 |  |  |  |
| 62° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Wed Dec 23

Station KSAN: so far high 62.1°F, low 39.9°F, now 51.1°F at 20:51 local std (21 readings). NWS hourly says the rest of the day peaks near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LEANING | high 62.1° but within 1° of the next bracket up |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Wed Dec 23

Station KSAT: so far high 62.1°F, low 43.0°F, now 43.0°F at 22:51 local std (26 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 59° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | LIKELY | past peak, high 62.1° | **YES at 0.01** |
| 64° to 65° | 0.99 / 1.00 | 0.01 |  |  |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Wed Dec 23

Station KSDF: so far high 64.0°F, low 48.0°F, now 48.0°F at 23:24 local std (46 readings). NWS hourly says the rest of the day peaks near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 63° to 64° | 0.99 / 1.00 | 0.01 | LEANING | high 64.0° but within 1° of the next bracket up |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Wed Dec 23

Station KSEA: so far high 46.0°F, low 36.0°F, now 39.9°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 46° to 47° | 0.98 / 1.00 | 0.02 | LIKELY | past peak, high 46.0° |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Wed Dec 23

Station KSFO: so far high 54.0°F, low 39.9°F, now 50.0°F at 19:56 local std (20 readings). NWS hourly says the rest of the day peaks near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 51° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 54.0° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Wed Dec 23

Station KTTN: so far high 64.9°F, low 37.0°F, now 62.1°F at 23:53 local std (26 readings). NWS hourly says the rest of the day peaks near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 61° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 64° to 65° | 0.99 / 1.00 | 0.01 | LEANING | high 64.9° but within 1° of the next bracket up |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Wed Dec 23

Station KATL: so far high 66.0°F, low 54.0°F, now 64.0°F at 23:52 local std (38 readings). NWS hourly says the rest of the day bottoms near 65°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 49° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 | LEANING | low 54.0° but within 1° of the next bracket down |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 | DEAD | low already 54.0° |  |
| 58° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 54.0° |  |

### Austin (Bergstrom): low on Wed Dec 23

Station KAUS: so far high 64.9°F, low 42.1°F, now 42.1°F at 22:53 local std (27 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.02 / 0.03 | 0.98 |  |  |  |
| 36° to 37° | 0.01 / 0.04 | 0.99 |  |  |  |
| 38° to 39° | 0.29 / 0.32 | 0.71 |  |  |  |
| 40° to 41° | 0.50 / 0.60 | 0.50 |  |  |  |
| 42° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: low on Wed Dec 23

Station KBOS: so far high 54.0°F, low 35.1°F, now 54.0°F at 23:54 local std (30 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.99 / 1.00 | 0.01 | LEANING | low 35.1° but within 1° of the next bracket down |  |
| 37° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |

### Chicago (Midway): low on Wed Dec 23

Station KMDW: so far high 57.9°F, low 28.0°F, now 28.0°F at 22:53 local std (42 readings). NWS hourly says the rest of the day bottoms near 31°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 28.0° |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 38° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |

### Dallas (DFW): low on Wed Dec 23

Station KDFW: so far high 61.0°F, low 36.0°F, now 36.0°F at 22:53 local std (25 readings). NWS hourly says the rest of the day bottoms near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.03 / 0.05 | 0.97 |  |  |  |
| 33° to 34° | 0.52 / 0.67 | 0.48 |  |  |  |
| 35° to 36° | 0.24 / 0.34 | 0.76 |  |  |  |
| 37° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Washington (DCA): low on Wed Dec 23

Station KDCA: so far high 66.0°F, low 39.9°F, now 63.0°F at 23:52 local std (30 readings). NWS hourly says the rest of the day bottoms near 62°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 39.9° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 45° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### Denver: low on Wed Dec 23

Station KDEN: so far high 24.1°F, low 10.9°F, now 12.0°F at 21:53 local std (26 readings). NWS hourly says the rest of the day bottoms near 16°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 7° or below | 0.04 / 0.07 | 0.96 |  |  |  |
| 8° to 9° | 0.21 / 0.30 | 0.79 |  |  |  |
| 10° to 11° | 0.49 / 0.74 | 0.51 |  |  |  |
| 12° to 13° | 0.00 / 0.01 | 1.00 | DEAD | low already 10.9° |  |
| 14° to 15° | 0.00 / 0.01 | 1.00 | DEAD | low already 10.9° |  |
| 16° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 10.9° |  |

### Newark: low on Wed Dec 23

Station KEWR: so far high 63.0°F, low 35.1°F, now 61.0°F at 23:51 local std (24 readings). NWS hourly says the rest of the day bottoms near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 35.1° |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |

### Houston (Hobby): low on Wed Dec 23

Station KHOU: so far high 72.0°F, low 44.1°F, now 44.1°F at 22:53 local std (26 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.01 / 0.02 | 0.99 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.02 / 0.07 | 0.98 |  |  |  |
| 41° to 42° | 0.35 / 0.54 | 0.65 |  |  |  |
| 43° to 44° | 0.27 / 0.62 | 0.73 |  |  |  |
| 45° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): low on Wed Dec 23

Station KLAX: so far high 62.1°F, low 42.1°F, now 52.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.99 / 1.00 | 0.01 | LEANING | low 42.1° but within 1° of the next bracket down |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | low already 42.1° |  |
| 46° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 42.1° |  |

### Las Vegas: low on Wed Dec 23

Station KLAS: so far high 46.0°F, low 37.0°F, now 39.0°F at 19:56 local std (25 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.09 / 0.19 | 0.91 |  |  |  |
| 34° to 35° | 0.58 / 0.76 | 0.42 |  |  |  |
| 36° or above | 0.11 / 0.13 | 0.89 |  |  |  |

### Miami: low on Wed Dec 23

Station KMIA: so far high 82.9°F, low 75.9°F, now 77.0°F at 23:53 local std (26 readings). NWS hourly says the rest of the day bottoms near 78°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 67° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° to 73° | 0.00 / 0.02 | 1.00 |  |  |  |
| 74° to 75° | 0.00 / 0.02 | 1.00 |  |  |  |
| 76° or above | 0.98 / 1.00 | 0.02 |  |  |  |

### Minneapolis: low on Wed Dec 23

Station KMSP: so far high 32.0°F, low 16.0°F, now 16.0°F at 22:53 local std (57 readings). NWS hourly says the rest of the day bottoms near 15°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 9° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 10° to 11° | 0.00 / 0.01 | 1.00 |  |  |  |
| 12° to 13° | 0.03 / 0.04 | 0.97 |  |  |  |
| 14° to 15° | 0.72 / 0.81 | 0.28 |  |  |  |
| 16° to 17° | 0.07 / 0.19 | 0.93 |  |  |  |
| 18° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 16.0° |  |

### New Orleans: low on Wed Dec 23

Station KMSY: so far high 75.9°F, low 52.0°F, now 52.0°F at 22:53 local std (37 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.02 | 1.00 |  |  |  |
| 47° to 48° | 0.02 / 0.10 | 0.98 |  |  |  |
| 49° to 50° | 0.45 / 0.65 | 0.55 |  |  |  |
| 51° or above | 0.26 / 0.33 | 0.74 |  |  |  |

### New York (Central Park): low on Wed Dec 23

Station KNYC: so far high 62.1°F, low 44.1°F, now 62.1°F at 23:51 local std (24 readings). NWS hourly says the rest of the day bottoms near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 44.1° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |

### Oklahoma City: low on Wed Dec 23

Station KOKC: so far high 41.0°F, low 24.1°F, now 24.1°F at 22:52 local std (25 readings). NWS hourly says the rest of the day bottoms near 26°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 22° or below | 0.14 / 0.19 | 0.86 |  |  |  |
| 23° to 24° | 0.83 / 0.88 | 0.17 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 | DEAD | low already 24.1° |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 | DEAD | low already 24.1° |  |
| 31° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 24.1° |  |

### Philadelphia: low on Wed Dec 23

Station KPHL: so far high 66.0°F, low 41.0°F, now 62.1°F at 23:54 local std (29 readings). NWS hourly says the rest of the day bottoms near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.99 / 1.00 | 0.01 |  |  |  |
| 40° or above | 0.00 / 0.01 | 1.00 | LIKELY | past low, low 41.0° | **YES at 0.01** |

### Phoenix: low on Wed Dec 23

Station KPHX: so far high 54.0°F, low 39.0°F, now 46.9°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.02 | 1.00 |  |  |  |
| 38° to 39° | 0.98 / 0.99 | 0.02 |  |  |  |
| 40° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.0° |  |

### San Diego: low on Wed Dec 23

Station KSAN: so far high 62.1°F, low 39.9°F, now 51.1°F at 20:51 local std (21 readings). NWS hourly says the rest of the day bottoms near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.02 | 1.00 |  |  |  |
| 39° to 40° | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 39.9° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 43° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### San Antonio: low on Wed Dec 23

Station KSAT: so far high 62.1°F, low 43.0°F, now 43.0°F at 22:51 local std (26 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.17 / 0.28 | 0.83 |  |  |  |
| 40° to 41° | 0.48 / 0.65 | 0.52 |  |  |  |
| 42° to 43° | 0.03 / 0.11 | 0.97 |  |  |  |
| 44° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |

### Louisville: low on Wed Dec 23

Station KSDF: so far high 64.0°F, low 48.0°F, now 48.0°F at 23:24 local std (46 readings). NWS hourly says the rest of the day bottoms near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.35 / 0.94 | 0.65 |  |  |  |
| 45° to 46° | 0.07 / 0.54 | 0.93 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 53° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |

### Seattle: low on Wed Dec 23

Station KSEA: so far high 46.0°F, low 36.0°F, now 39.9°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.02 | 1.00 |  |  |  |
| 36° or above | 0.98 / 1.00 | 0.02 | LEANING | low 36.0° but within 1° of the next bracket down |  |

### San Francisco (SFO): low on Wed Dec 23

Station KSFO: so far high 54.0°F, low 39.9°F, now 50.0°F at 19:56 local std (20 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 39.9° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 47° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### Trenton: low on Wed Dec 23

Station KTTN: so far high 64.9°F, low 37.0°F, now 62.1°F at 23:53 local std (26 readings). NWS hourly says the rest of the day bottoms near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.99 / 1.00 | 0.01 |  |  |  |
| 37° or above | 0.00 / 0.01 | 1.00 | LEANING | low 37.0° but within 1° of the next bracket down |  |
