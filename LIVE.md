# Live bracket tracker

_Updated 2026-12-27 04:35 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 96 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHTMIN-26DEC27 | 6 | 1.02 | 0.92 | $-0.46 | - |
| KXHIGHTOKC-26DEC27 | 6 | 1.02 | 0.92 | $-0.56 | - |
| KXHIGHMIA-26DEC27 | 6 | 1.01 | 0.94 | $-0.57 | - |
| KXHIGHTDC-26DEC27 | 6 | 1.02 | 0.86 | $-0.71 | - |
| KXHIGHTATL-26DEC27 | 6 | 1.05 | 0.97 | $-0.73 | - |
| KXLOWTSFO-26DEC26 | 6 | 1.06 | 0.99 | $-0.78 | - |
| KXLOWTOKC-26DEC26 | 6 | 1.07 | 0.98 | $-0.82 | - |
| KXHIGHNY-26DEC27 | 6 | 1.04 | 0.96 | $-0.83 | - |
| KXHIGHTBOS-26DEC27 | 6 | 1.05 | 0.94 | $-0.94 | - |
| KXLOWTMIA-26DEC27 | 6 | 1.04 | 0.78 | $-0.94 | - |
| KXLOWTSEA-26DEC27 | 6 | 1.05 | 0.85 | $-0.97 | - |
| KXHIGHAUS-26DEC27 | 6 | 1.06 | 0.98 | $-0.98 | - |
| KXHIGHLAX-26DEC27 | 6 | 1.05 | 0.94 | $-0.99 | - |
| KXHIGHTDAL-26DEC27 | 6 | 1.06 | 0.93 | $-0.99 | - |
| KXLOWTPHIL-26DEC27 | 6 | 1.05 | 0.96 | $-0.99 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Sat Dec 26

Station KAUS: so far high 75.0°F, low 32.0°F, now 60.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 70° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 75° to 76° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 75.0° |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 |  |  |  |
| 79° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Sat Dec 26

Station KMDW: so far high 44.1°F, low 36.0°F, now 39.9°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 43° to 44° | 0.99 / 1.00 | 0.01 | LEANING | high 44.1° but within 1° of the next bracket up |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Sat Dec 26

Station KDEN: so far high 44.1°F, low 21.0°F, now 21.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 31°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 44.1° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Sat Dec 26

Station KLAX: so far high 72.0°F, low 48.0°F, now 62.1°F at 19:53 local std (20 readings). NWS hourly says the rest of the day peaks near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 66° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 71° to 72° | 0.99 / 1.00 | 0.01 | LEANING | high 72.0° but within 1° of the next bracket up |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Sat Dec 26

Station KMIA: so far high 75.9°F, low 52.0°F, now 73.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 69°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 72° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 75° to 76° | 0.99 / 1.00 | 0.01 | LEANING | high 75.9° but within 1° of the next bracket up |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 |  |  |  |
| 79° to 80° | 0.00 / 0.01 | 1.00 |  |  |  |
| 81° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Sat Dec 26

Station KNYC: so far high 46.9°F, low 34.0°F, now 44.1°F at 22:51 local std (23 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LEANING | high 46.9° but within 1° of the next bracket up |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Sat Dec 26

Station KPHL: so far high 50.0°F, low 35.1°F, now 39.9°F at 22:54 local std (23 readings). NWS hourly says the rest of the day peaks near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 50° to 51° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 50.0° |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Sat Dec 26

Station KATL: so far high 54.0°F, low 28.0°F, now 44.1°F at 22:52 local std (23 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 48° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 53° to 54° | 0.99 / 1.00 | 0.01 | LEANING | high 54.0° but within 1° of the next bracket up |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Sat Dec 26

Station KBOS: so far high 46.0°F, low 33.1°F, now 42.1°F at 22:54 local std (23 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 45° to 46° | 0.99 / 1.00 | 0.01 | LEANING | high 46.0° but within 1° of the next bracket up |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Sat Dec 26

Station KDFW: so far high 72.0°F, low 44.1°F, now 53.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 71° or above | 0.99 / 1.00 | 0.01 | LOCKED | high already 72.0° |  |

### Washington (DCA): high on Sat Dec 26

Station KDCA: so far high 50.0°F, low 30.9°F, now 39.9°F at 22:52 local std (23 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 50° to 51° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 50.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Sat Dec 26

Station KEWR: so far high 48.0°F, low 30.9°F, now 39.0°F at 22:51 local std (23 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 48° to 49° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Sat Dec 26

Station KHOU: so far high 73.0°F, low 48.0°F, now 62.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 62°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 69° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 72° to 73° | 0.99 / 1.00 | 0.01 | LEANING | high 73.0° but within 1° of the next bracket up |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 |  |  |  |
| 78° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Sat Dec 26

Station KLAS: so far high 54.0°F, low 32.0°F, now 44.1°F at 19:56 local std (20 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 51° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 54.0° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Sat Dec 26

Station KMSP: so far high 37.0°F, low 23.0°F, now 30.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 26°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 37.0° |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 | DEAD | high already 37.0° |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 | DEAD | high already 37.0° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | high already 37.0° |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 | DEAD | high already 37.0° |  |
| 37° or above | 0.99 / 1.00 | 0.01 | LOCKED | high already 37.0° |  |

### New Orleans: high on Sat Dec 26

Station KMSY: so far high 60.1°F, low 37.9°F, now 57.0°F at 21:53 local std (24 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.99 / 1.00 | 0.01 | LEANING | high 60.1° but within 1° of the next bracket up |  |
| 61° to 62° | 0.00 / 0.02 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Sat Dec 26

Station KOKC: so far high 55.0°F, low 37.9°F, now 42.1°F at 21:52 local std (22 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 51° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 | LEANING | high 55.0° but within 1° of the next bracket up |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Sat Dec 26

Station KPHX: so far high 70.0°F, low 36.0°F, now 54.0°F at 20:51 local std (22 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 65° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 70° to 71° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 70.0° |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Sat Dec 26

Station KSAN: so far high 72.0°F, low 43.0°F, now 57.9°F at 19:51 local std (20 readings). NWS hourly says the rest of the day peaks near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 67° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 72° to 73° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 72.0° |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Sat Dec 26

Station KSAT: so far high 73.9°F, low 44.1°F, now 57.9°F at 21:51 local std (24 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 68° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.9° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.9° |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.9° |  |
| 73° to 74° | 0.99 / 1.00 | 0.01 | LEANING | high 73.9° but within 1° of the next bracket up |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Sat Dec 26

Station KSDF: so far high 54.0°F, low 37.9°F, now 44.1°F at 22:56 local std (23 readings). NWS hourly says the rest of the day peaks near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 54.0° |  |
| 56° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Sat Dec 26

Station KSEA: so far high 50.0°F, low 41.0°F, now 41.0°F at 19:53 local std (22 readings). NWS hourly says the rest of the day peaks near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 50° to 51° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 50.0° |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Sat Dec 26

Station KSFO: so far high 60.1°F, low 51.1°F, now 53.1°F at 19:56 local std (29 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 59° to 60° | 0.99 / 1.00 | 0.01 | LEANING | high 60.1° but within 1° of the next bracket up |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Sat Dec 26

Station KTTN: so far high 48.0°F, low 28.9°F, now 37.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 47° to 48° | 0.99 / 1.00 | 0.01 | LEANING | high 48.0° but within 1° of the next bracket up |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Sat Dec 26

Station KATL: so far high 54.0°F, low 28.0°F, now 44.1°F at 22:52 local std (23 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 20° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 28.0° |  |
| 29° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |

### Austin (Bergstrom): low on Sat Dec 26

Station KAUS: so far high 75.0°F, low 32.0°F, now 60.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 32.0° |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 45° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Boston: low on Sat Dec 26

Station KBOS: so far high 46.0°F, low 33.1°F, now 42.1°F at 22:54 local std (23 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 33.1° |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 33.1° |  |

### Chicago (Midway): low on Sat Dec 26

Station KMDW: so far high 44.1°F, low 36.0°F, now 39.9°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.98 / 1.00 | 0.02 | LEANING | low 36.0° but within 1° of the next bracket down |  |
| 38° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Dallas (DFW): low on Sat Dec 26

Station KDFW: so far high 72.0°F, low 44.1°F, now 53.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.02 | 1.00 |  |  |  |
| 43° to 44° | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 44.1° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |

### Washington (DCA): low on Sat Dec 26

Station KDCA: so far high 50.0°F, low 30.9°F, now 39.9°F at 22:52 local std (23 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.02 | 1.00 |  |  |  |
| 30° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 30.9° |  |

### Denver: low on Sat Dec 26

Station KDEN: so far high 44.1°F, low 21.0°F, now 21.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 29°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 21.0° |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 30° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |

### Newark: low on Sat Dec 26

Station KEWR: so far high 48.0°F, low 30.9°F, now 39.0°F at 22:51 local std (23 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 24° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.99 / 1.00 | 0.01 | LEANING | low 30.9° but within 1° of the next bracket down |  |
| 33° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |

### Houston (Hobby): low on Sat Dec 26

Station KHOU: so far high 73.0°F, low 48.0°F, now 62.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.99 / 1.00 | 0.01 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | LIKELY | past low, low 48.0° | **YES at 0.01** |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 51° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |

### Los Angeles (LAX): low on Sat Dec 26

Station KLAX: so far high 72.0°F, low 48.0°F, now 62.1°F at 19:53 local std (20 readings). NWS hourly says the rest of the day bottoms near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.02 | 1.00 |  |  |  |
| 47° to 48° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 48.0° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 53° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |

### Las Vegas: low on Sat Dec 26

Station KLAS: so far high 54.0°F, low 32.0°F, now 44.1°F at 19:56 local std (20 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 32.0° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 37° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Miami: low on Sat Dec 26

Station KMIA: so far high 75.9°F, low 52.0°F, now 73.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 69°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 52.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | low already 52.0° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | low already 52.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | low already 52.0° |  |
| 59° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 52.0° |  |

### Minneapolis: low on Sat Dec 26

Station KMSP: so far high 37.0°F, low 23.0°F, now 30.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 25°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 11° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 12° to 13° | 0.00 / 0.01 | 1.00 |  |  |  |
| 14° to 15° | 0.00 / 0.01 | 1.00 |  |  |  |
| 16° to 17° | 0.00 / 0.01 | 1.00 |  |  |  |
| 18° to 19° | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 23.0° |  |

### New Orleans: low on Sat Dec 26

Station KMSY: so far high 60.1°F, low 37.9°F, now 57.0°F at 21:53 local std (24 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.99 / 1.00 | 0.01 |  |  |  |
| 38° or above | 0.00 / 0.01 | 1.00 | LEANING | low 37.9° but within 1° of the next bracket down |  |

### New York (Central Park): low on Sat Dec 26

Station KNYC: so far high 46.9°F, low 34.0°F, now 44.1°F at 22:51 local std (23 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.99 / 1.00 | 0.01 | LEANING | low 34.0° but within 1° of the next bracket down |  |
| 36° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 34.0° |  |

### Oklahoma City: low on Sat Dec 26

Station KOKC: so far high 55.0°F, low 37.9°F, now 42.1°F at 21:52 local std (22 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.02 | 1.00 |  |  |  |
| 36° to 37° | 0.04 / 0.06 | 0.96 |  |  |  |
| 38° to 39° | 0.94 / 0.96 | 0.06 | LEANING | low 37.9° but within 1° of the next bracket down |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |

### Philadelphia: low on Sat Dec 26

Station KPHL: so far high 50.0°F, low 35.1°F, now 39.9°F at 22:54 local std (23 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 22° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.02 | 1.00 |  |  |  |
| 31° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 35.1° |  |

### Phoenix: low on Sat Dec 26

Station KPHX: so far high 70.0°F, low 36.0°F, now 54.0°F at 20:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.99 / 1.00 | 0.01 | LEANING | low 36.0° but within 1° of the next bracket down |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 40° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### San Diego: low on Sat Dec 26

Station KSAN: so far high 72.0°F, low 43.0°F, now 57.9°F at 19:51 local std (20 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.02 | 1.00 |  |  |  |
| 43° to 44° | 0.98 / 1.00 | 0.02 | LEANING | low 43.0° but within 1° of the next bracket down |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |
| 47° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |

### San Antonio: low on Sat Dec 26

Station KSAT: so far high 73.9°F, low 44.1°F, now 57.9°F at 21:51 local std (24 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° or above | 0.99 / 1.00 | 0.01 | LEANING | low 44.1° but within 1° of the next bracket down |  |

### Louisville: low on Sat Dec 26

Station KSDF: so far high 54.0°F, low 37.9°F, now 44.1°F at 22:56 local std (23 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 37.9° |  |

### Seattle: low on Sat Dec 26

Station KSEA: so far high 50.0°F, low 41.0°F, now 41.0°F at 19:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.11 / 0.17 | 0.89 |  |  |  |
| 40° to 41° | 0.85 / 0.91 | 0.15 |  |  |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 41.0° |  |

### San Francisco (SFO): low on Sat Dec 26

Station KSFO: so far high 60.1°F, low 51.1°F, now 53.1°F at 19:56 local std (29 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.01 / 0.02 | 0.99 |  |  |  |
| 47° to 48° | 0.08 / 0.10 | 0.92 |  |  |  |
| 49° to 50° | 0.90 / 0.91 | 0.10 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |

### Trenton: low on Sat Dec 26

Station KTTN: so far high 48.0°F, low 28.9°F, now 37.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 19° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 28.9° |  |
