# Live bracket tracker

_Updated 2026-12-26 02:30 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 96 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXLOWTATL-26DEC25 | 6 | 1.04 | 0.98 | $-0.46 | - |
| KXHIGHTSFO-26DEC26 | 6 | 1.01 | 0.92 | $-0.50 | - |
| KXHIGHTSFO-26DEC25 | 6 | 1.05 | 0.98 | $-0.57 | - |
| KXLOWTPHX-26DEC25 | 6 | 1.05 | 0.99 | $-0.57 | - |
| KXLOWTSFO-26DEC25 | 6 | 1.05 | 0.98 | $-0.57 | - |
| KXLOWTNYC-26DEC26 | 6 | 1.03 | 0.85 | $-0.69 | - |
| KXHIGHTOKC-26DEC26 | 6 | 1.03 | 0.87 | $-0.80 | - |
| KXHIGHCHI-26DEC26 | 6 | 1.03 | 0.96 | $-0.83 | - |
| KXHIGHNY-26DEC26 | 6 | 1.04 | 0.98 | $-0.83 | - |
| KXHIGHPHIL-26DEC26 | 6 | 1.04 | 0.94 | $-0.83 | - |
| KXLOWTDEN-26DEC25 | 6 | 1.07 | 1.01 | $-0.86 | - |
| KXHIGHTDC-26DEC26 | 6 | 1.05 | 0.91 | $-0.92 | - |
| KXLOWTLAX-26DEC26 | 6 | 1.04 | 0.85 | $-0.93 | - |
| KXHIGHMIA-26DEC26 | 6 | 1.05 | 0.99 | $-0.95 | - |
| KXLOWTPHIL-26DEC26 | 6 | 1.08 | 0.99 | $-1.03 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Fri Dec 25

Station KAUS: so far high 64.0°F, low 21.0°F, now 50.0°F at 19:53 local std (20 readings). NWS hourly says the rest of the day peaks near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 63° to 64° | 0.99 / 1.00 | 0.01 | LEANING | high 64.0° but within 1° of the next bracket up |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Fri Dec 25

Station KMDW: so far high 36.0°F, low 19.9°F, now 36.0°F at 19:53 local std (20 readings). NWS hourly says the rest of the day peaks near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 36.0° |  |
| 35° to 36° | 0.27 / 0.32 | 0.73 |  |  |  |
| 37° to 38° | 0.60 / 0.67 | 0.40 |  |  |  |
| 39° to 40° | 0.05 / 0.06 | 0.95 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Fri Dec 25

Station KDEN: so far high 54.0°F, low 33.1°F, now 39.9°F at 18:53 local std (18 readings). NWS hourly says the rest of the day peaks near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 49° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 54.0° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Fri Dec 25

Station KLAX: so far high 64.9°F, low 44.1°F, now 63.0°F at 17:53 local std (18 readings). NWS hourly says the rest of the day peaks near 62°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 66° or below | 0.99 / 1.00 | 0.01 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Fri Dec 25

Station KMIA: so far high 63.0°F, low 54.0°F, now 54.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 66° or below | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 63.0° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Fri Dec 25

Station KNYC: so far high 54.0°F, low 36.0°F, now 36.0°F at 20:51 local std (36 readings). NWS hourly says the rest of the day peaks near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | LEANING | high 54.0° but within 1° of the next bracket up |  |
| 55° to 56° | 0.99 / 1.00 | 0.01 |  |  |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Fri Dec 25

Station KPHL: so far high 46.9°F, low 36.0°F, now 36.0°F at 20:54 local std (31 readings). NWS hourly says the rest of the day peaks near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.9° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Fri Dec 25

Station KATL: so far high 46.0°F, low 27.0°F, now 36.0°F at 20:52 local std (21 readings). NWS hourly says the rest of the day peaks near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Fri Dec 25

Station KBOS: so far high 61.0°F, low 36.0°F, now 36.0°F at 20:54 local std (35 readings). NWS hourly says the rest of the day peaks near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 61.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Fri Dec 25

Station KDFW: so far high 61.0°F, low 30.0°F, now 53.1°F at 19:53 local std (20 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 61.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Fri Dec 25

Station KDCA: so far high 43.0°F, low 34.0°F, now 36.0°F at 20:52 local std (31 readings). NWS hourly says the rest of the day peaks near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 43° to 44° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 43.0° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Fri Dec 25

Station KEWR: so far high 55.0°F, low 36.0°F, now 36.0°F at 20:51 local std (29 readings). NWS hourly says the rest of the day peaks near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 55° to 56° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 55.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Fri Dec 25

Station KHOU: so far high 60.1°F, low 33.1°F, now 48.9°F at 19:53 local std (20 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 59° to 60° | 0.99 / 1.00 | 0.01 | LEANING | high 60.1° but within 1° of the next bracket up |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Fri Dec 25

Station KLAS: so far high 50.0°F, low 30.9°F, now 46.0°F at 17:56 local std (19 readings). NWS hourly says the rest of the day peaks near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 49° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 50° to 51° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 50.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Fri Dec 25

Station KMSP: so far high 34.0°F, low 7.0°F, now 32.0°F at 19:53 local std (21 readings). NWS hourly says the rest of the day peaks near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 34.0° |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 | DEAD | high already 34.0° |  |
| 33° to 34° | 0.69 / 0.84 | 0.31 | LEANING | high 34.0° but within 1° of the next bracket up |  |
| 35° to 36° | 0.15 / 0.30 | 0.85 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: high on Fri Dec 25

Station KMSY: so far high 53.1°F, low 30.9°F, now 44.1°F at 19:53 local std (20 readings). NWS hourly says the rest of the day peaks near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 53.1° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 53.1° |  |
| 53° to 54° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 53.1° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Fri Dec 25

Station KOKC: so far high 57.0°F, low 25.0°F, now 46.0°F at 19:52 local std (20 readings). NWS hourly says the rest of the day peaks near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 57.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Fri Dec 25

Station KPHX: so far high 64.9°F, low 36.0°F, now 55.9°F at 18:51 local std (19 readings). NWS hourly says the rest of the day peaks near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 61° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 64° to 65° | 0.99 / 1.00 | 0.01 | LEANING | high 64.9° but within 1° of the next bracket up |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Fri Dec 25

Station KSAN: so far high 66.0°F, low 39.9°F, now 60.1°F at 17:51 local std (18 readings). NWS hourly says the rest of the day peaks near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 63° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 66° to 67° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 66.0° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Fri Dec 25

Station KSAT: so far high 64.0°F, low 27.0°F, now 51.1°F at 19:51 local std (20 readings). NWS hourly says the rest of the day peaks near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 63° to 64° | 0.99 / 1.00 | 0.01 | LEANING | high 64.0° but within 1° of the next bracket up |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Fri Dec 25

Station KSDF: so far high 42.1°F, low 27.0°F, now 37.0°F at 20:56 local std (21 readings). NWS hourly says the rest of the day peaks near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 42.1° |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | high already 42.1° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | high already 42.1° |  |
| 42° to 43° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 42.1° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Fri Dec 25

Station KSEA: so far high 50.0°F, low 41.0°F, now 44.1°F at 17:53 local std (23 readings). NWS hourly says the rest of the day peaks near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 49° to 50° | 0.99 / 1.00 | 0.01 | LEANING | high 50.0° but within 1° of the next bracket up |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Fri Dec 25

Station KSFO: so far high 55.9°F, low 48.9°F, now 53.1°F at 17:56 local std (19 readings). NWS hourly says the rest of the day peaks near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.97 / 0.99 | 0.03 | LEANING | high 55.9° but within 1° of the next bracket up |  |
| 57° to 58° | 0.01 / 0.02 | 0.99 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Fri Dec 25

Station KTTN: so far high 45.0°F, low 34.0°F, now 34.0°F at 20:53 local std (23 readings). NWS hourly says the rest of the day peaks near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | LIKELY | past peak, high 45.0° | **YES at 0.01** |
| 47° to 48° | 0.99 / 1.00 | 0.01 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Fri Dec 25

Station KATL: so far high 46.0°F, low 27.0°F, now 36.0°F at 20:52 local std (21 readings). NWS hourly says the rest of the day bottoms near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.98 / 0.99 | 0.02 | LIKELY | past low, low 27.0° |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |
| 30° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |

### Austin (Bergstrom): low on Fri Dec 25

Station KAUS: so far high 64.0°F, low 21.0°F, now 50.0°F at 19:53 local std (20 readings). NWS hourly says the rest of the day bottoms near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 21.0° |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 30° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |

### Boston: low on Fri Dec 25

Station KBOS: so far high 61.0°F, low 36.0°F, now 36.0°F at 20:54 local std (35 readings). NWS hourly says the rest of the day bottoms near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.14 / 0.25 | 0.86 |  |  |  |
| 35° to 36° | 0.78 / 0.82 | 0.22 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 39° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Chicago (Midway): low on Fri Dec 25

Station KMDW: so far high 36.0°F, low 19.9°F, now 36.0°F at 19:53 local std (20 readings). NWS hourly says the rest of the day bottoms near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 15° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 16° to 17° | 0.00 / 0.01 | 1.00 |  |  |  |
| 18° to 19° | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.99 / 1.00 | 0.01 | LEANING | low 19.9° but within 1° of the next bracket down |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.9° |  |
| 24° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 19.9° |  |

### Dallas (DFW): low on Fri Dec 25

Station KDFW: so far high 61.0°F, low 30.0°F, now 53.1°F at 19:53 local std (20 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.99 / 1.00 | 0.01 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 | LEANING | low 30.0° but within 1° of the next bracket down |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 | DEAD | low already 30.0° |  |
| 34° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.0° |  |

### Washington (DCA): low on Fri Dec 25

Station KDCA: so far high 43.0°F, low 34.0°F, now 36.0°F at 20:52 local std (31 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.04 / 0.08 | 0.96 |  |  |  |
| 32° to 33° | 0.46 / 0.54 | 0.54 |  |  |  |
| 34° or above | 0.40 / 0.48 | 0.60 |  |  |  |

### Denver: low on Fri Dec 25

Station KDEN: so far high 54.0°F, low 33.1°F, now 39.9°F at 18:53 local std (18 readings). NWS hourly says the rest of the day bottoms near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 20° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.01 / 0.02 | 0.99 |  |  |  |
| 27° to 28° | 0.08 / 0.09 | 0.92 |  |  |  |
| 29° or above | 0.92 / 0.93 | 0.08 |  |  |  |

### Newark: low on Fri Dec 25

Station KEWR: so far high 55.0°F, low 36.0°F, now 36.0°F at 20:51 local std (29 readings). NWS hourly says the rest of the day bottoms near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.02 | 1.00 |  |  |  |
| 31° to 32° | 0.01 / 0.06 | 0.99 |  |  |  |
| 33° to 34° | 0.10 / 0.71 | 0.90 |  |  |  |
| 35° to 36° | 0.16 / 0.92 | 0.84 |  |  |  |
| 37° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Houston (Hobby): low on Fri Dec 25

Station KHOU: so far high 60.1°F, low 33.1°F, now 48.9°F at 19:53 local std (20 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.99 / 1.00 | 0.01 | LEANING | low 33.1° but within 1° of the next bracket down |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 33.1° |  |

### Los Angeles (LAX): low on Fri Dec 25

Station KLAX: so far high 64.9°F, low 44.1°F, now 63.0°F at 17:53 local std (18 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.02 | 1.00 |  |  |  |
| 44° to 45° | 0.98 / 1.00 | 0.02 | LEANING | low 44.1° but within 1° of the next bracket down |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |
| 50° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |

### Las Vegas: low on Fri Dec 25

Station KLAS: so far high 50.0°F, low 30.9°F, now 46.0°F at 17:56 local std (19 readings). NWS hourly says the rest of the day bottoms near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.01 / 0.02 | 0.99 |  |  |  |
| 31° to 32° | 0.99 / 1.00 | 0.01 | LEANING | low 30.9° but within 1° of the next bracket down |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |

### Miami: low on Fri Dec 25

Station KMIA: so far high 63.0°F, low 54.0°F, now 54.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 48° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.01 / 0.03 | 0.99 |  |  |  |
| 51° to 52° | 0.24 / 0.31 | 0.76 |  |  |  |
| 53° to 54° | 0.66 / 0.73 | 0.34 |  |  |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | low already 54.0° |  |
| 57° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 54.0° |  |

### Minneapolis: low on Fri Dec 25

Station KMSP: so far high 34.0°F, low 7.0°F, now 32.0°F at 19:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 31°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 2° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 3° to 4° | 0.00 / 0.01 | 1.00 |  |  |  |
| 5° to 6° | 0.00 / 0.01 | 1.00 |  |  |  |
| 7° to 8° | 0.99 / 1.00 | 0.01 | LEANING | low 7.0° but within 1° of the next bracket down |  |
| 9° to 10° | 0.00 / 0.01 | 1.00 | DEAD | low already 7.0° |  |
| 11° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 7.0° |  |

### New Orleans: low on Fri Dec 25

Station KMSY: so far high 53.1°F, low 30.9°F, now 44.1°F at 19:53 local std (20 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.98 / 1.00 | 0.02 | LEANING | low 30.9° but within 1° of the next bracket down |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |

### New York (Central Park): low on Fri Dec 25

Station KNYC: so far high 54.0°F, low 36.0°F, now 36.0°F at 20:51 local std (36 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.01 / 0.03 | 0.99 |  |  |  |
| 33° to 34° | 0.48 / 0.57 | 0.52 |  |  |  |
| 35° to 36° | 0.44 / 0.53 | 0.56 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 39° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Oklahoma City: low on Fri Dec 25

Station KOKC: so far high 57.0°F, low 25.0°F, now 46.0°F at 19:52 local std (20 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 20° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.99 / 1.00 | 0.01 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 | LEANING | low 25.0° but within 1° of the next bracket down |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 29° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |

### Philadelphia: low on Fri Dec 25

Station KPHL: so far high 46.9°F, low 36.0°F, now 36.0°F at 20:54 local std (31 readings). NWS hourly says the rest of the day bottoms near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.01 / 0.04 | 0.99 |  |  |  |
| 33° to 34° | 0.46 / 0.56 | 0.54 |  |  |  |
| 35° or above | 0.42 / 0.52 | 0.58 |  |  |  |

### Phoenix: low on Fri Dec 25

Station KPHX: so far high 64.9°F, low 36.0°F, now 55.9°F at 18:51 local std (19 readings). NWS hourly says the rest of the day bottoms near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.01 / 0.02 | 0.99 |  |  |  |
| 35° to 36° | 0.98 / 0.99 | 0.02 | LIKELY | past low, low 36.0° |  |
| 37° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### San Diego: low on Fri Dec 25

Station KSAN: so far high 66.0°F, low 39.9°F, now 60.1°F at 17:51 local std (18 readings). NWS hourly says the rest of the day bottoms near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.02 | 1.00 |  |  |  |
| 39° to 40° | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 39.9° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 45° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### San Antonio: low on Fri Dec 25

Station KSAT: so far high 64.0°F, low 27.0°F, now 51.1°F at 19:51 local std (20 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 23° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 27.0° |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |
| 32° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |

### Louisville: low on Fri Dec 25

Station KSDF: so far high 42.1°F, low 27.0°F, now 37.0°F at 20:56 local std (21 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 19° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 27.0° |  |
| 28° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |

### Seattle: low on Fri Dec 25

Station KSEA: so far high 50.0°F, low 41.0°F, now 44.1°F at 17:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.02 / 0.03 | 0.98 |  |  |  |
| 38° to 39° | 0.49 / 0.62 | 0.51 |  |  |  |
| 40° to 41° | 0.19 / 0.44 | 0.81 |  |  |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 41.0° |  |

### San Francisco (SFO): low on Fri Dec 25

Station KSFO: so far high 55.9°F, low 48.9°F, now 53.1°F at 17:56 local std (19 readings). NWS hourly says the rest of the day bottoms near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.01 / 0.02 | 0.99 |  |  |  |
| 49° to 50° | 0.97 / 0.99 | 0.03 | LEANING | low 48.9° but within 1° of the next bracket down |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.9° |  |
| 53° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.9° |  |

### Trenton: low on Fri Dec 25

Station KTTN: so far high 45.0°F, low 34.0°F, now 34.0°F at 20:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 24° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.06 | 1.00 |  |  |  |
| 31° to 32° | 0.27 / 0.54 | 0.73 |  |  |  |
| 33° or above | 0.21 / 0.53 | 0.79 |  |  |  |
