# Live bracket tracker

_Updated 2026-12-25 23:27 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 96 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXLOWTAUS-26DEC26 | 6 | 0.98 | 0.84 | $-0.35 | $-2.07 |
| KXHIGHTSAN-26DEC25 | 6 | 1.04 | 0.98 | $-0.46 | - |
| KXHIGHCHI-26DEC26 | 6 | 1.01 | 0.92 | $-0.62 | - |
| KXHIGHTOKC-26DEC26 | 6 | 1.02 | 0.86 | $-0.68 | - |
| KXLOWTATL-26DEC25 | 6 | 1.06 | 0.99 | $-0.68 | - |
| KXLOWTPHX-26DEC25 | 6 | 1.06 | 0.99 | $-0.68 | - |
| KXHIGHTSEA-26DEC25 | 6 | 1.06 | 0.97 | $-0.71 | - |
| KXHIGHMIA-26DEC26 | 6 | 1.03 | 0.97 | $-0.74 | - |
| KXHIGHTMIN-26DEC25 | 6 | 1.06 | 0.96 | $-0.77 | - |
| KXLOWTSFO-26DEC25 | 6 | 1.08 | 0.98 | $-0.89 | - |
| KXHIGHTTTN-26DEC26 | 6 | 1.05 | 0.88 | $-0.92 | - |
| KXHIGHLAX-26DEC26 | 6 | 1.05 | 0.99 | $-0.94 | - |
| KXLOWTMIA-26DEC26 | 6 | 1.05 | 0.81 | $-1.02 | - |
| KXHIGHPHIL-26DEC26 | 6 | 1.06 | 0.92 | $-1.05 | - |
| KXHIGHTATL-26DEC26 | 6 | 1.07 | 0.94 | $-1.10 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Fri Dec 25

Station KAUS: so far high 63.0°F, low 21.0°F, now 61.0°F at 16:53 local std (17 readings). NWS hourly says the rest of the day peaks near 62°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 63° to 64° | 0.99 / 1.00 | 0.01 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Fri Dec 25

Station KMDW: so far high 35.1°F, low 19.9°F, now 33.1°F at 16:53 local std (17 readings). NWS hourly says the rest of the day peaks near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 35.1° |  |
| 35° to 36° | 0.83 / 0.85 | 0.17 |  |  |  |
| 37° to 38° | 0.15 / 0.20 | 0.85 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Fri Dec 25

Station KDEN: so far high 53.1°F, low 33.1°F, now 50.0°F at 15:53 local std (15 readings). NWS hourly says the rest of the day peaks near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 49° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 53.1° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 | DEAD | high already 53.1° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 | LEANING | high 53.1° but within 1° of the next bracket up |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 |  |  |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Fri Dec 25

Station KLAX: so far high 64.0°F, low 44.1°F, now 64.0°F at 14:53 local std (15 readings). NWS hourly says the rest of the day peaks near 67°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 66° or below | 0.99 / 1.00 | 0.01 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Fri Dec 25

Station KMIA: so far high 62.1°F, low 57.0°F, now 57.0°F at 17:53 local std (18 readings). NWS hourly says the rest of the day peaks near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 66° or below | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 62.1° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Fri Dec 25

Station KNYC: so far high 54.0°F, low 36.0°F, now 37.0°F at 17:51 local std (33 readings). NWS hourly says the rest of the day peaks near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | LEANING | high 54.0° but within 1° of the next bracket up |  |
| 55° to 56° | 0.99 / 1.00 | 0.01 |  |  |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Fri Dec 25

Station KPHL: so far high 46.9°F, low 36.0°F, now 37.0°F at 17:54 local std (28 readings). NWS hourly says the rest of the day peaks near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.9° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Fri Dec 25

Station KATL: so far high 46.0°F, low 27.0°F, now 39.0°F at 17:52 local std (18 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Fri Dec 25

Station KBOS: so far high 61.0°F, low 37.0°F, now 37.0°F at 17:54 local std (32 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 61.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Fri Dec 25

Station KDFW: so far high 61.0°F, low 30.0°F, now 59.0°F at 16:53 local std (17 readings). NWS hourly says the rest of the day peaks near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 61.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Fri Dec 25

Station KDCA: so far high 43.0°F, low 34.0°F, now 39.0°F at 17:52 local std (28 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 43° to 44° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 43.0° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Fri Dec 25

Station KEWR: so far high 55.0°F, low 37.0°F, now 37.0°F at 17:51 local std (26 readings). NWS hourly says the rest of the day peaks near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 55° to 56° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 55.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Fri Dec 25

Station KHOU: so far high 60.1°F, low 33.1°F, now 57.0°F at 16:53 local std (17 readings). NWS hourly says the rest of the day peaks near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 59° to 60° | 0.99 / 1.00 | 0.01 | LEANING | high 60.1° but within 1° of the next bracket up |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Fri Dec 25

Station KLAS: so far high 50.0°F, low 30.9°F, now 50.0°F at 14:56 local std (16 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 49° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 50° to 51° | 0.90 / 0.93 | 0.10 |  |  |  |
| 52° to 53° | 0.08 / 0.09 | 0.92 |  |  |  |
| 54° to 55° | 0.00 / 0.08 | 1.00 |  |  |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Fri Dec 25

Station KMSP: so far high 34.0°F, low 7.0°F, now 32.0°F at 16:53 local std (18 readings). NWS hourly says the rest of the day peaks near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 34.0° |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 | DEAD | high already 34.0° |  |
| 33° to 34° | 0.90 / 0.92 | 0.10 | LEANING | high 34.0° but within 1° of the next bracket up |  |
| 35° to 36° | 0.06 / 0.10 | 0.94 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: high on Fri Dec 25

Station KMSY: so far high 53.1°F, low 30.9°F, now 48.0°F at 16:53 local std (17 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 53.1° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 53.1° |  |
| 53° to 54° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 53.1° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Fri Dec 25

Station KOKC: so far high 57.0°F, low 25.0°F, now 54.0°F at 16:52 local std (17 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Fri Dec 25

Station KPHX: so far high 63.0°F, low 36.0°F, now 63.0°F at 15:51 local std (16 readings). NWS hourly says the rest of the day peaks near 63°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 61° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 |  |  |  |
| 64° to 65° | 0.99 / 1.00 | 0.01 |  |  |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Fri Dec 25

Station KSAN: so far high 66.0°F, low 39.9°F, now 64.9°F at 14:51 local std (15 readings). NWS hourly says the rest of the day peaks near 65°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 63° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 66° to 67° | 0.98 / 0.99 | 0.02 |  |  |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Fri Dec 25

Station KSAT: so far high 63.0°F, low 27.0°F, now 62.1°F at 16:51 local std (17 readings). NWS hourly says the rest of the day peaks near 61°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 63° to 64° | 0.99 / 1.00 | 0.01 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Fri Dec 25

Station KSDF: so far high 41.0°F, low 27.0°F, now 37.9°F at 17:56 local std (18 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 41.0° |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | high already 41.0° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.98 / 1.00 | 0.02 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Fri Dec 25

Station KSEA: so far high 48.9°F, low 41.0°F, now 48.0°F at 14:53 local std (20 readings). NWS hourly says the rest of the day peaks near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.93 / 0.97 | 0.07 |  |  |  |
| 51° to 52° | 0.04 / 0.05 | 0.96 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Fri Dec 25

Station KSFO: so far high 55.9°F, low 48.9°F, now 55.0°F at 14:56 local std (16 readings). NWS hourly says the rest of the day peaks near 58°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.31 / 0.36 | 0.69 |  |  |  |
| 57° to 58° | 0.66 / 0.68 | 0.34 |  |  |  |
| 59° to 60° | 0.03 / 0.04 | 0.97 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Fri Dec 25

Station KTTN: so far high 45.0°F, low 35.1°F, now 36.0°F at 17:53 local std (20 readings). NWS hourly says the rest of the day peaks near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | LIKELY | past peak, high 45.0° | **YES at 0.01** |
| 47° to 48° | 0.99 / 1.00 | 0.01 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Fri Dec 25

Station KATL: so far high 46.0°F, low 27.0°F, now 39.0°F at 17:52 local std (18 readings). NWS hourly says the rest of the day bottoms near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.01 / 0.03 | 0.99 |  |  |  |
| 26° to 27° | 0.98 / 0.99 | 0.02 | LIKELY | past low, low 27.0° |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |
| 30° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |

### Austin (Bergstrom): low on Fri Dec 25

Station KAUS: so far high 63.0°F, low 21.0°F, now 61.0°F at 16:53 local std (17 readings). NWS hourly says the rest of the day bottoms near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 21.0° |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 30° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |

### Boston: low on Fri Dec 25

Station KBOS: so far high 61.0°F, low 37.0°F, now 37.0°F at 17:54 local std (32 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.07 | 1.00 |  |  |  |
| 33° to 34° | 0.08 / 0.15 | 0.92 |  |  |  |
| 35° to 36° | 0.84 / 0.91 | 0.16 |  |  |  |
| 37° to 38° | 0.00 / 0.06 | 1.00 |  |  |  |
| 39° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.0° |  |

### Chicago (Midway): low on Fri Dec 25

Station KMDW: so far high 35.1°F, low 19.9°F, now 33.1°F at 16:53 local std (17 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 15° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 16° to 17° | 0.00 / 0.01 | 1.00 |  |  |  |
| 18° to 19° | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.99 / 1.00 | 0.01 | LEANING | low 19.9° but within 1° of the next bracket down |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.9° |  |
| 24° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 19.9° |  |

### Dallas (DFW): low on Fri Dec 25

Station KDFW: so far high 61.0°F, low 30.0°F, now 59.0°F at 16:53 local std (17 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.99 / 1.00 | 0.01 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 | LEANING | low 30.0° but within 1° of the next bracket down |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 | DEAD | low already 30.0° |  |
| 34° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.0° |  |

### Washington (DCA): low on Fri Dec 25

Station KDCA: so far high 43.0°F, low 34.0°F, now 39.0°F at 17:52 local std (28 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.05 / 0.07 | 0.95 |  |  |  |
| 32° to 33° | 0.35 / 0.41 | 0.65 |  |  |  |
| 34° or above | 0.55 / 0.58 | 0.45 |  |  |  |

### Denver: low on Fri Dec 25

Station KDEN: so far high 53.1°F, low 33.1°F, now 50.0°F at 15:53 local std (15 readings). NWS hourly says the rest of the day bottoms near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 20° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.01 / 0.03 | 0.99 |  |  |  |
| 27° to 28° | 0.09 / 0.11 | 0.91 |  |  |  |
| 29° or above | 0.90 / 0.93 | 0.10 |  |  |  |

### Newark: low on Fri Dec 25

Station KEWR: so far high 55.0°F, low 37.0°F, now 37.0°F at 17:51 local std (26 readings). NWS hourly says the rest of the day bottoms near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.02 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.08 | 1.00 |  |  |  |
| 33° to 34° | 0.21 / 0.37 | 0.79 |  |  |  |
| 35° to 36° | 0.60 / 0.70 | 0.40 |  |  |  |
| 37° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): low on Fri Dec 25

Station KHOU: so far high 60.1°F, low 33.1°F, now 57.0°F at 16:53 local std (17 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.99 / 1.00 | 0.01 | LEANING | low 33.1° but within 1° of the next bracket down |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 33.1° |  |

### Los Angeles (LAX): low on Fri Dec 25

Station KLAX: so far high 64.0°F, low 44.1°F, now 64.0°F at 14:53 local std (15 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.01 / 0.02 | 0.99 |  |  |  |
| 44° to 45° | 0.98 / 1.00 | 0.02 | LEANING | low 44.1° but within 1° of the next bracket down |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |
| 50° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |

### Las Vegas: low on Fri Dec 25

Station KLAS: so far high 50.0°F, low 30.9°F, now 50.0°F at 14:56 local std (16 readings). NWS hourly says the rest of the day bottoms near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.01 / 0.02 | 0.99 |  |  |  |
| 31° to 32° | 0.98 / 1.00 | 0.02 | LEANING | low 30.9° but within 1° of the next bracket down |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |

### Miami: low on Fri Dec 25

Station KMIA: so far high 62.1°F, low 57.0°F, now 57.0°F at 17:53 local std (18 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 48° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 49° to 50° | 0.01 / 0.02 | 0.99 |  |  |  |
| 51° to 52° | 0.08 / 0.11 | 0.92 |  |  |  |
| 53° to 54° | 0.71 / 0.75 | 0.29 |  |  |  |
| 55° to 56° | 0.18 / 0.22 | 0.82 |  |  |  |
| 57° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: low on Fri Dec 25

Station KMSP: so far high 34.0°F, low 7.0°F, now 32.0°F at 16:53 local std (18 readings). NWS hourly says the rest of the day bottoms near 31°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 2° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 3° to 4° | 0.00 / 0.01 | 1.00 |  |  |  |
| 5° to 6° | 0.00 / 0.01 | 1.00 |  |  |  |
| 7° to 8° | 0.99 / 1.00 | 0.01 | LEANING | low 7.0° but within 1° of the next bracket down |  |
| 9° to 10° | 0.00 / 0.01 | 1.00 | DEAD | low already 7.0° |  |
| 11° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 7.0° |  |

### New Orleans: low on Fri Dec 25

Station KMSY: so far high 53.1°F, low 30.9°F, now 48.0°F at 16:53 local std (17 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.96 / 1.00 | 0.04 | LEANING | low 30.9° but within 1° of the next bracket down |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |

### New York (Central Park): low on Fri Dec 25

Station KNYC: so far high 54.0°F, low 36.0°F, now 37.0°F at 17:51 local std (33 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.02 / 0.06 | 0.98 |  |  |  |
| 33° to 34° | 0.25 / 0.26 | 0.75 |  |  |  |
| 35° to 36° | 0.73 / 0.74 | 0.27 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 39° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Oklahoma City: low on Fri Dec 25

Station KOKC: so far high 57.0°F, low 25.0°F, now 54.0°F at 16:52 local std (17 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 20° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.99 / 1.00 | 0.01 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 | LEANING | low 25.0° but within 1° of the next bracket down |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 29° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |

### Philadelphia: low on Fri Dec 25

Station KPHL: so far high 46.9°F, low 36.0°F, now 37.0°F at 17:54 local std (28 readings). NWS hourly says the rest of the day bottoms near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.04 | 1.00 |  |  |  |
| 33° to 34° | 0.57 / 0.68 | 0.43 |  |  |  |
| 35° or above | 0.32 / 0.39 | 0.68 |  |  |  |

### Phoenix: low on Fri Dec 25

Station KPHX: so far high 63.0°F, low 36.0°F, now 63.0°F at 15:51 local std (16 readings). NWS hourly says the rest of the day bottoms near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.02 | 1.00 |  |  |  |
| 33° to 34° | 0.01 / 0.02 | 0.99 |  |  |  |
| 35° to 36° | 0.98 / 0.99 | 0.02 | LIKELY | past low, low 36.0° |  |
| 37° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### San Diego: low on Fri Dec 25

Station KSAN: so far high 66.0°F, low 39.9°F, now 64.9°F at 14:51 local std (15 readings). NWS hourly says the rest of the day bottoms near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.01 / 0.02 | 0.99 |  |  |  |
| 39° to 40° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 39.9° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 45° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### San Antonio: low on Fri Dec 25

Station KSAT: so far high 63.0°F, low 27.0°F, now 62.1°F at 16:51 local std (17 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 23° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 27.0° |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |
| 32° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |

### Louisville: low on Fri Dec 25

Station KSDF: so far high 41.0°F, low 27.0°F, now 37.9°F at 17:56 local std (18 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 19° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 27.0° |  |
| 28° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |

### Seattle: low on Fri Dec 25

Station KSEA: so far high 48.9°F, low 41.0°F, now 48.0°F at 14:53 local std (20 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.05 / 0.08 | 0.95 |  |  |  |
| 38° to 39° | 0.47 / 0.51 | 0.53 |  |  |  |
| 40° to 41° | 0.41 / 0.47 | 0.59 |  |  |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 41.0° |  |

### San Francisco (SFO): low on Fri Dec 25

Station KSFO: so far high 55.9°F, low 48.9°F, now 55.0°F at 14:56 local std (16 readings). NWS hourly says the rest of the day bottoms near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.02 | 1.00 |  |  |  |
| 47° to 48° | 0.01 / 0.04 | 0.99 |  |  |  |
| 49° to 50° | 0.97 / 0.99 | 0.03 | LEANING | low 48.9° but within 1° of the next bracket down |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.9° |  |
| 53° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.9° |  |

### Trenton: low on Fri Dec 25

Station KTTN: so far high 45.0°F, low 35.1°F, now 36.0°F at 17:53 local std (20 readings). NWS hourly says the rest of the day bottoms near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 24° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.04 | 1.00 |  |  |  |
| 29° to 30° | 0.04 / 0.09 | 0.96 |  |  |  |
| 31° to 32° | 0.24 / 0.47 | 0.76 |  |  |  |
| 33° or above | 0.53 / 0.74 | 0.47 |  |  |  |
