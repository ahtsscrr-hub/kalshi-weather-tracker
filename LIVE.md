# Live bracket tracker

_Updated 2026-12-18 03:45 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 96 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXLOWTPHIL-26DEC18 | 6 | 0.98 | 0.83 | $-0.25 | - |
| KXHIGHTLV-26DEC18 | 6 | 1.00 | 0.92 | $-0.39 | - |
| KXHIGHCHI-26DEC18 | 6 | 1.01 | 0.94 | $-0.49 | - |
| KXHIGHLAX-26DEC18 | 6 | 1.01 | 0.94 | $-0.55 | - |
| KXHIGHCHI-26DEC17 | 6 | 1.05 | 0.97 | $-0.57 | - |
| KXLOWTHOU-26DEC17 | 6 | 1.05 | 0.98 | $-0.57 | - |
| KXHIGHTEWR-26DEC18 | 6 | 1.02 | 0.94 | $-0.58 | - |
| KXHIGHTOKC-26DEC18 | 6 | 1.03 | 0.96 | $-0.69 | - |
| KXLOWTNYC-26DEC17 | 6 | 1.06 | 0.97 | $-0.69 | - |
| KXHIGHAUS-26DEC18 | 6 | 1.07 | 0.97 | $-1.20 | $-0.75 |
| KXHIGHTHOU-26DEC18 | 6 | 1.06 | 0.97 | $-1.12 | $-0.77 |
| KXHIGHNY-26DEC18 | 6 | 1.04 | 0.97 | $-0.78 | - |
| KXHIGHTMIN-26DEC18 | 6 | 1.03 | 0.92 | $-0.78 | - |
| KXLOWTDEN-26DEC17 | 6 | 1.07 | 0.96 | $-0.78 | - |
| KXHIGHTBOS-26DEC18 | 6 | 1.04 | 0.98 | $-0.79 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Thu Dec 17

Station KAUS: so far high 62.1°F, low 37.9°F, now 37.9°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LEANING | high 62.1° but within 1° of the next bracket up |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Thu Dec 17

Station KMDW: so far high 34.0°F, low 30.9°F, now 34.0°F at 21:28 local std (35 readings). NWS hourly says the rest of the day peaks near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 34.0° |  |
| 34° to 35° | 0.97 / 0.99 | 0.03 |  |  |  |
| 36° to 37° | 0.00 / 0.02 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Thu Dec 17

Station KDEN: so far high 53.1°F, low 19.0°F, now 34.0°F at 19:53 local std (20 readings). NWS hourly says the rest of the day peaks near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 53.1° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | high already 53.1° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | high already 53.1° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 53.1° |  |
| 53° to 54° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 53.1° |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Thu Dec 17

Station KLAX: so far high 75.9°F, low 52.0°F, now 64.0°F at 18:53 local std (19 readings). NWS hourly says the rest of the day peaks near 62°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 71° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° to 77° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 75.9° |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 |  |  |  |
| 80° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Thu Dec 17

Station KMIA: so far high 73.9°F, low 71.1°F, now 72.0°F at 21:53 local std (34 readings). NWS hourly says the rest of the day peaks near 73°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 71° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.9° |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° to 75° | 0.99 / 1.00 | 0.01 |  |  |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 |  |  |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 |  |  |  |
| 80° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Thu Dec 17

Station KNYC: so far high 44.1°F, low 36.0°F, now 39.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 43° to 44° | 0.99 / 1.00 | 0.01 | LEANING | high 44.1° but within 1° of the next bracket up |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Thu Dec 17

Station KPHL: so far high 44.1°F, low 32.0°F, now 36.0°F at 21:54 local std (22 readings). NWS hourly says the rest of the day peaks near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 43° to 44° | 0.99 / 1.00 | 0.01 | LEANING | high 44.1° but within 1° of the next bracket up |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Thu Dec 17

Station KATL: so far high 51.1°F, low 30.9°F, now 43.0°F at 21:52 local std (22 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 49° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 50° to 51° | 0.99 / 1.00 | 0.01 | LEANING | high 51.1° but within 1° of the next bracket up |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Thu Dec 17

Station KBOS: so far high 43.0°F, low 34.0°F, now 37.0°F at 21:54 local std (22 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 42° to 43° | 0.99 / 1.00 | 0.01 | LEANING | high 43.0° but within 1° of the next bracket up |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Thu Dec 17

Station KDFW: so far high 57.0°F, low 39.0°F, now 43.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 57.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Thu Dec 17

Station KDCA: so far high 46.0°F, low 30.0°F, now 39.9°F at 21:52 local std (22 readings). NWS hourly says the rest of the day peaks near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Thu Dec 17

Station KEWR: so far high 44.1°F, low 33.1°F, now 36.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 44.1° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Thu Dec 17

Station KHOU: so far high 64.0°F, low 45.0°F, now 55.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 63° to 64° | 0.99 / 1.00 | 0.01 | LEANING | high 64.0° but within 1° of the next bracket up |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Thu Dec 17

Station KLAS: so far high 59.0°F, low 37.9°F, now 50.0°F at 18:56 local std (19 readings). NWS hourly says the rest of the day peaks near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 59° to 60° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 59.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Thu Dec 17

Station KMSP: so far high 35.1°F, low 26.1°F, now 26.1°F at 20:53 local std (32 readings). NWS hourly says the rest of the day peaks near 26°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 35.1° |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 | DEAD | high already 35.1° |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 | DEAD | high already 35.1° |  |
| 34° to 35° | 0.99 / 1.00 | 0.01 | LEANING | high 35.1° but within 1° of the next bracket up |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: high on Thu Dec 17

Station KMSY: so far high 64.0°F, low 48.0°F, now 48.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 63° to 64° | 0.99 / 1.00 | 0.01 | LEANING | high 64.0° but within 1° of the next bracket up |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Thu Dec 17

Station KOKC: so far high 52.0°F, low 32.0°F, now 35.1°F at 20:52 local std (21 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 48° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 52.0° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | high already 52.0° |  |
| 51° to 52° | 0.99 / 1.00 | 0.01 | LEANING | high 52.0° but within 1° of the next bracket up |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Thu Dec 17

Station KPHX: so far high 73.0°F, low 44.1°F, now 57.9°F at 19:51 local std (20 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 68° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 73° to 74° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 73.0° |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Thu Dec 17

Station KSAN: so far high 73.0°F, low 45.0°F, now 61.0°F at 18:51 local std (19 readings). NWS hourly says the rest of the day peaks near 62°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 70° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 73° to 74° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 73.0° |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 |  |  |  |
| 79° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Thu Dec 17

Station KSAT: so far high 64.9°F, low 39.9°F, now 44.1°F at 20:51 local std (21 readings). NWS hourly says the rest of the day peaks near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 64.9° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Thu Dec 17

Station KSDF: so far high 42.1°F, low 30.0°F, now 37.0°F at 22:09 local std (44 readings). NWS hourly says the rest of the day peaks near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 42.1° |  |
| 41° to 42° | 0.99 / 1.00 | 0.01 | LEANING | high 42.1° but within 1° of the next bracket up |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Thu Dec 17

Station KSEA: so far high 48.0°F, low 43.0°F, now 46.9°F at 18:53 local std (22 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 47° to 48° | 0.04 / 0.05 | 0.96 |  |  |  |
| 49° to 50° | 0.83 / 0.87 | 0.17 |  |  |  |
| 51° to 52° | 0.07 / 0.12 | 0.93 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Thu Dec 17

Station KSFO: so far high 60.1°F, low 48.0°F, now 55.9°F at 18:56 local std (24 readings). NWS hourly says the rest of the day peaks near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 59° to 60° | 0.99 / 1.00 | 0.01 | LEANING | high 60.1° but within 1° of the next bracket up |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Thu Dec 17

Station KTTN: so far high 44.1°F, low 30.9°F, now 32.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 31°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 44.1° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Thu Dec 17

Station KATL: so far high 51.1°F, low 30.9°F, now 43.0°F at 21:52 local std (22 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 24° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.98 / 1.00 | 0.02 | LEANING | low 30.9° but within 1° of the next bracket down |  |
| 33° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |

### Austin (Bergstrom): low on Thu Dec 17

Station KAUS: so far high 62.1°F, low 37.9°F, now 37.9°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 32° or below | 0.09 / 0.18 | 0.91 |  |  |  |
| 33° to 34° | 0.33 / 0.40 | 0.67 |  |  |  |
| 35° to 36° | 0.37 / 0.42 | 0.63 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |
| 41° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |

### Boston: low on Thu Dec 17

Station KBOS: so far high 43.0°F, low 34.0°F, now 37.0°F at 21:54 local std (22 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.02 | 1.00 |  |  |  |
| 33° to 34° | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 34.0° |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 34.0° |  |

### Chicago (Midway): low on Thu Dec 17

Station KMDW: so far high 34.0°F, low 30.9°F, now 34.0°F at 21:28 local std (35 readings). NWS hourly says the rest of the day bottoms near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 22° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.03 / 0.11 | 0.97 |  |  |  |
| 31° or above | 0.90 / 0.97 | 0.10 | LEANING | low 30.9° but within 1° of the next bracket down |  |

### Dallas (DFW): low on Thu Dec 17

Station KDFW: so far high 57.0°F, low 39.0°F, now 43.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.02 | 1.00 |  |  |  |
| 36° to 37° | 0.03 / 0.08 | 0.97 |  |  |  |
| 38° to 39° | 0.90 / 0.94 | 0.10 |  |  |  |
| 40° to 41° | 0.00 / 0.02 | 1.00 | DEAD | low already 39.0° |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.0° |  |

### Washington (DCA): low on Thu Dec 17

Station KDCA: so far high 46.0°F, low 30.0°F, now 39.9°F at 21:52 local std (22 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° or above | 0.99 / 1.00 | 0.01 | LEANING | low 30.0° but within 1° of the next bracket down |  |

### Denver: low on Thu Dec 17

Station KDEN: so far high 53.1°F, low 19.0°F, now 34.0°F at 19:53 local std (20 readings). NWS hourly says the rest of the day bottoms near 26°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 17° or below | 0.01 / 0.04 | 0.99 |  |  |  |
| 18° to 19° | 0.95 / 0.99 | 0.05 | LIKELY | past low, low 19.0° |  |
| 20° to 21° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.0° |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.0° |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.0° |  |
| 26° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 19.0° |  |

### Newark: low on Thu Dec 17

Station KEWR: so far high 44.1°F, low 33.1°F, now 36.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.02 | 1.00 |  |  |  |
| 32° to 33° | 0.98 / 1.00 | 0.02 |  |  |  |
| 34° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): low on Thu Dec 17

Station KHOU: so far high 64.0°F, low 45.0°F, now 55.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.02 | 1.00 |  |  |  |
| 45° to 46° | 0.98 / 0.99 | 0.02 | LEANING | low 45.0° but within 1° of the next bracket down |  |
| 47° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |

### Los Angeles (LAX): low on Thu Dec 17

Station KLAX: so far high 75.9°F, low 52.0°F, now 64.0°F at 18:53 local std (19 readings). NWS hourly says the rest of the day bottoms near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.03 | 1.00 |  |  |  |
| 52° to 53° | 0.98 / 1.00 | 0.02 | LEANING | low 52.0° but within 1° of the next bracket down |  |
| 54° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 52.0° |  |

### Las Vegas: low on Thu Dec 17

Station KLAS: so far high 59.0°F, low 37.9°F, now 50.0°F at 18:56 local std (19 readings). NWS hourly says the rest of the day bottoms near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.99 / 1.00 | 0.01 | LEANING | low 37.9° but within 1° of the next bracket down |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |

### Miami: low on Thu Dec 17

Station KMIA: so far high 73.9°F, low 71.1°F, now 72.0°F at 21:53 local std (34 readings). NWS hourly says the rest of the day bottoms near 72°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° to 70° | 0.99 / 1.00 | 0.01 |  |  |  |
| 71° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: low on Thu Dec 17

Station KMSP: so far high 35.1°F, low 26.1°F, now 26.1°F at 20:53 local std (32 readings). NWS hourly says the rest of the day bottoms near 20°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 16° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 17° to 18° | 0.00 / 0.04 | 1.00 |  |  |  |
| 19° to 20° | 0.17 / 0.25 | 0.83 |  |  |  |
| 21° to 22° | 0.48 / 0.63 | 0.52 |  |  |  |
| 23° to 24° | 0.16 / 0.27 | 0.84 |  |  |  |
| 25° or above | 0.00 / 0.02 | 1.00 |  |  |  |

### New Orleans: low on Thu Dec 17

Station KMSY: so far high 64.0°F, low 48.0°F, now 48.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.02 | 1.00 |  |  |  |
| 43° to 44° | 0.17 / 0.26 | 0.83 |  |  |  |
| 45° to 46° | 0.50 / 0.63 | 0.50 |  |  |  |
| 47° to 48° | 0.24 / 0.29 | 0.76 |  |  |  |
| 49° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |

### New York (Central Park): low on Thu Dec 17

Station KNYC: so far high 44.1°F, low 36.0°F, now 39.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.01 / 0.04 | 0.99 |  |  |  |
| 35° to 36° | 0.96 / 0.98 | 0.04 | LIKELY | past low, low 36.0° |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 39° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Oklahoma City: low on Thu Dec 17

Station KOKC: so far high 52.0°F, low 32.0°F, now 35.1°F at 20:52 local std (21 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.02 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.09 | 1.00 |  |  |  |
| 30° to 31° | 0.42 / 0.51 | 0.58 |  |  |  |
| 32° to 33° | 0.42 / 0.54 | 0.58 | LEANING | low 32.0° but within 1° of the next bracket down |  |
| 34° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Philadelphia: low on Thu Dec 17

Station KPHL: so far high 44.1°F, low 32.0°F, now 36.0°F at 21:54 local std (22 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 23° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° or above | 0.99 / 1.00 | 0.01 | LEANING | low 32.0° but within 1° of the next bracket down |  |

### Phoenix: low on Thu Dec 17

Station KPHX: so far high 73.0°F, low 44.1°F, now 57.9°F at 19:51 local std (20 readings). NWS hourly says the rest of the day bottoms near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.02 | 1.00 |  |  |  |
| 44° to 45° | 0.98 / 1.00 | 0.02 | LEANING | low 44.1° but within 1° of the next bracket down |  |
| 46° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |

### San Diego: low on Thu Dec 17

Station KSAN: so far high 73.0°F, low 45.0°F, now 61.0°F at 18:51 local std (19 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 45.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |
| 52° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |

### San Antonio: low on Thu Dec 17

Station KSAT: so far high 64.9°F, low 39.9°F, now 44.1°F at 20:51 local std (21 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.01 / 0.03 | 0.99 |  |  |  |
| 39° to 40° | 0.97 / 1.00 | 0.03 | LIKELY | past low, low 39.9° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 43° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### Louisville: low on Thu Dec 17

Station KSDF: so far high 42.1°F, low 30.0°F, now 37.0°F at 22:09 local std (44 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 24° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 30.0° |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 | DEAD | low already 30.0° |  |
| 33° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.0° |  |

### Seattle: low on Thu Dec 17

Station KSEA: so far high 48.0°F, low 43.0°F, now 46.9°F at 18:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.01 / 0.02 | 0.99 |  |  |  |
| 42° to 43° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 43.0° |  |
| 44° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |

### San Francisco (SFO): low on Thu Dec 17

Station KSFO: so far high 60.1°F, low 48.0°F, now 55.9°F at 18:56 local std (24 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.98 / 1.00 | 0.02 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |

### Trenton: low on Thu Dec 17

Station KTTN: so far high 44.1°F, low 30.9°F, now 32.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 29°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 18° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 19° to 20° | 0.00 / 0.01 | 1.00 |  |  |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° or above | 0.99 / 1.00 | 0.01 |  |  |  |
