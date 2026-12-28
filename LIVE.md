# Live bracket tracker

_Updated 2026-12-28 04:22 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 96 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHTHOU-26DEC28 | 6 | 1.00 | 0.93 | $-0.41 | - |
| KXHIGHTEWR-26DEC27 | 6 | 1.04 | 0.97 | $-0.46 | - |
| KXLOWTDAL-26DEC27 | 6 | 1.05 | 0.97 | $-0.57 | - |
| KXLOWTSEA-26DEC27 | 6 | 1.05 | 0.98 | $-0.57 | - |
| KXLOWTMIN-26DEC28 | 6 | 1.06 | 0.99 | $-0.71 | - |
| KXHIGHDEN-26DEC28 | 6 | 1.03 | 0.92 | $-0.74 | - |
| KXHIGHNY-26DEC27 | 6 | 1.06 | 1.00 | $-0.74 | - |
| KXLOWTNOLA-26DEC27 | 6 | 1.03 | 0.77 | $-0.77 | - |
| KXLOWTATL-26DEC28 | 6 | 1.03 | 0.86 | $-0.80 | - |
| KXLOWTOKC-26DEC27 | 6 | 1.07 | 0.97 | $-0.80 | - |
| KXHIGHTSFO-26DEC28 | 6 | 1.03 | 0.92 | $-0.82 | - |
| KXHIGHNY-26DEC28 | 6 | 1.04 | 0.98 | $-0.83 | - |
| KXHIGHTSEA-26DEC28 | 6 | 1.04 | 0.97 | $-0.83 | - |
| KXHIGHCHI-26DEC28 | 6 | 1.04 | 0.98 | $-0.85 | - |
| KXLOWTSDF-26DEC27 | 6 | 1.08 | 0.99 | $-0.89 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Sun Dec 27

Station KAUS: so far high 63.0°F, low 35.1°F, now 35.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 63° to 64° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 63.0° |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Sun Dec 27

Station KMDW: so far high 45.0°F, low 33.1°F, now 33.1°F at 21:53 local std (25 readings). NWS hourly says the rest of the day peaks near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LEANING | high 45.0° but within 1° of the next bracket up |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Sun Dec 27

Station KDEN: so far high 54.0°F, low 19.9°F, now 30.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 53° to 54° | 0.99 / 1.00 | 0.01 | LEANING | high 54.0° but within 1° of the next bracket up |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Sun Dec 27

Station KLAX: so far high 72.0°F, low 48.0°F, now 64.0°F at 19:53 local std (20 readings). NWS hourly says the rest of the day peaks near 64°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 70° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 71° to 72° | 0.99 / 1.00 | 0.01 | LEANING | high 72.0° but within 1° of the next bracket up |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 |  |  |  |
| 79° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Sun Dec 27

Station KMIA: so far high 79.0°F, low 64.9°F, now 68.0°F at 23:10 local std (24 readings). NWS hourly says the rest of the day peaks near 71°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 75° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 79.0° |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 | DEAD | high already 79.0° |  |
| 78° to 79° | 0.99 / 1.00 | 0.01 | LEANING | high 79.0° but within 1° of the next bracket up |  |
| 80° to 81° | 0.00 / 0.01 | 1.00 |  |  |  |
| 82° to 83° | 0.00 / 0.01 | 1.00 |  |  |  |
| 84° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Sun Dec 27

Station KNYC: so far high 46.9°F, low 35.1°F, now 46.0°F at 23:12 local std (25 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 46° to 47° | 0.93 / 0.94 | 0.07 |  |  |  |
| 48° to 49° | 0.07 / 0.08 | 0.93 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Sun Dec 27

Station KPHL: so far high 48.0°F, low 32.0°F, now 45.0°F at 22:54 local std (23 readings). NWS hourly says the rest of the day peaks near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 48° to 49° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Sun Dec 27

Station KATL: so far high 43.0°F, low 37.9°F, now 42.1°F at 22:52 local std (35 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.99 / 1.00 | 0.01 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Sun Dec 27

Station KBOS: so far high 48.9°F, low 35.1°F, now 41.0°F at 22:54 local std (22 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.9° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Sun Dec 27

Station KDFW: so far high 57.9°F, low 39.0°F, now 44.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 57.9° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.9° |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 | LEANING | high 57.9° but within 1° of the next bracket up |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Sun Dec 27

Station KDCA: so far high 46.0°F, low 34.0°F, now 42.1°F at 22:52 local std (23 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Sun Dec 27

Station KEWR: so far high 46.0°F, low 33.1°F, now 44.1°F at 22:51 local std (24 readings). NWS hourly says the rest of the day peaks near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 45° to 46° | 0.97 / 0.99 | 0.03 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Sun Dec 27

Station KHOU: so far high 64.9°F, low 48.9°F, now 52.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 64.9° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Sun Dec 27

Station KLAS: so far high 60.1°F, low 37.0°F, now 46.0°F at 19:56 local std (20 readings). NWS hourly says the rest of the day peaks near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 59° to 60° | 0.99 / 1.00 | 0.01 | LEANING | high 60.1° but within 1° of the next bracket up |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Sun Dec 27

Station KMSP: so far high 39.9°F, low 18.0°F, now 30.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 30°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 39.9° |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 | DEAD | high already 39.9° |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 | DEAD | high already 39.9° |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 | DEAD | high already 39.9° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | high already 39.9° |  |
| 35° or above | 0.99 / 1.00 | 0.01 | LOCKED | high already 39.9° |  |

### New Orleans: high on Sun Dec 27

Station KMSY: so far high 61.0°F, low 52.0°F, now 52.0°F at 21:53 local std (26 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 61.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Sun Dec 27

Station KOKC: so far high 54.0°F, low 32.0°F, now 36.0°F at 21:52 local std (22 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 51° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 54.0° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Sun Dec 27

Station KPHX: so far high 71.1°F, low 41.0°F, now 55.9°F at 20:51 local std (21 readings). NWS hourly says the rest of the day peaks near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 66° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 71° to 72° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 71.1° |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Sun Dec 27

Station KSAN: so far high 70.0°F, low 44.1°F, now 61.0°F at 19:51 local std (21 readings). NWS hourly says the rest of the day peaks near 61°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 69° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 70° to 71° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 70.0° |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 |  |  |  |
| 78° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Sun Dec 27

Station KSAT: so far high 64.9°F, low 36.0°F, now 44.1°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 61° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 64° to 65° | 0.99 / 1.00 | 0.01 | LEANING | high 64.9° but within 1° of the next bracket up |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Sun Dec 27

Station KSDF: so far high 46.0°F, low 37.9°F, now 39.0°F at 23:09 local std (29 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 45° to 46° | 0.99 / 1.00 | 0.01 | LEANING | high 46.0° but within 1° of the next bracket up |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Sun Dec 27

Station KSEA: so far high 51.1°F, low 41.0°F, now 48.0°F at 19:53 local std (22 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 51° to 52° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 51.1° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Sun Dec 27

Station KSFO: so far high 55.0°F, low 46.9°F, now 53.1°F at 19:56 local std (33 readings). NWS hourly says the rest of the day peaks near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 55° or below | 0.92 / 1.00 | 0.08 |  |  |  |
| 56° to 57° | 0.00 / 0.04 | 1.00 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 |  |  |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 |  |  |  |
| 64° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Sun Dec 27

Station KTTN: so far high 46.0°F, low 28.0°F, now 43.0°F at 23:12 local std (25 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Sun Dec 27

Station KATL: so far high 43.0°F, low 37.9°F, now 42.1°F at 22:52 local std (35 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 37.9° |  |

### Austin (Bergstrom): low on Sun Dec 27

Station KAUS: so far high 63.0°F, low 35.1°F, now 35.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.99 / 1.00 | 0.01 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |
| 44° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |

### Boston: low on Sun Dec 27

Station KBOS: so far high 48.9°F, low 35.1°F, now 41.0°F at 22:54 local std (22 readings). NWS hourly says the rest of the day bottoms near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.99 / 1.00 | 0.01 | LEANING | low 35.1° but within 1° of the next bracket down |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |
| 39° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |

### Chicago (Midway): low on Sun Dec 27

Station KMDW: so far high 45.0°F, low 33.1°F, now 33.1°F at 21:53 local std (25 readings). NWS hourly says the rest of the day bottoms near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.12 / 0.18 | 0.88 |  |  |  |
| 31° to 32° | 0.65 / 0.69 | 0.35 |  |  |  |
| 33° to 34° | 0.12 / 0.19 | 0.88 |  |  |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 33.1° |  |

### Dallas (DFW): low on Sun Dec 27

Station KDFW: so far high 57.9°F, low 39.0°F, now 44.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.01 / 0.02 | 0.99 |  |  |  |
| 38° to 39° | 0.96 / 0.99 | 0.04 | LIKELY | past low, low 39.0° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.0° |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.0° |  |

### Washington (DCA): low on Sun Dec 27

Station KDCA: so far high 46.0°F, low 34.0°F, now 42.1°F at 22:52 local std (23 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 19° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 34.0° |  |

### Denver: low on Sun Dec 27

Station KDEN: so far high 54.0°F, low 19.9°F, now 30.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 29°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 18° or below | 0.05 / 0.11 | 0.95 |  |  |  |
| 19° to 20° | 0.90 / 0.94 | 0.10 | LIKELY | past low, low 19.9° |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.9° |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.9° |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.9° |  |
| 27° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 19.9° |  |

### Newark: low on Sun Dec 27

Station KEWR: so far high 46.0°F, low 33.1°F, now 44.1°F at 22:51 local std (24 readings). NWS hourly says the rest of the day bottoms near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.99 / 1.00 | 0.01 | LEANING | low 33.1° but within 1° of the next bracket down |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 33.1° |  |

### Houston (Hobby): low on Sun Dec 27

Station KHOU: so far high 64.9°F, low 48.9°F, now 52.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.12 / 0.14 | 0.88 |  |  |  |
| 46° to 47° | 0.42 / 0.62 | 0.58 |  |  |  |
| 48° to 49° | 0.22 / 0.31 | 0.78 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.9° |  |

### Los Angeles (LAX): low on Sun Dec 27

Station KLAX: so far high 72.0°F, low 48.0°F, now 64.0°F at 19:53 local std (20 readings). NWS hourly says the rest of the day bottoms near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.02 | 1.00 |  |  |  |
| 48° to 49° | 0.99 / 1.00 | 0.01 | LEANING | low 48.0° but within 1° of the next bracket down |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 54° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |

### Las Vegas: low on Sun Dec 27

Station KLAS: so far high 60.1°F, low 37.0°F, now 46.0°F at 19:56 local std (20 readings). NWS hourly says the rest of the day bottoms near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.99 / 1.00 | 0.01 | LEANING | low 37.0° but within 1° of the next bracket down |  |
| 39° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.0° |  |

### Miami: low on Sun Dec 27

Station KMIA: so far high 79.0°F, low 64.9°F, now 68.0°F at 23:10 local std (24 readings). NWS hourly says the rest of the day bottoms near 70°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.02 | 1.00 |  |  |  |
| 65° to 66° | 0.98 / 1.00 | 0.02 | LEANING | low 64.9° but within 1° of the next bracket down |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 | DEAD | low already 64.9° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | low already 64.9° |  |
| 71° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 64.9° |  |

### Minneapolis: low on Sun Dec 27

Station KMSP: so far high 39.9°F, low 18.0°F, now 30.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 30°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 8° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 9° to 10° | 0.00 / 0.01 | 1.00 |  |  |  |
| 11° to 12° | 0.00 / 0.01 | 1.00 |  |  |  |
| 13° to 14° | 0.00 / 0.01 | 1.00 |  |  |  |
| 15° to 16° | 0.00 / 0.01 | 1.00 |  |  |  |
| 17° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 18.0° |  |

### New Orleans: low on Sun Dec 27

Station KMSY: so far high 61.0°F, low 52.0°F, now 52.0°F at 21:53 local std (26 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.02 | 1.00 |  |  |  |
| 45° to 46° | 0.02 / 0.05 | 0.98 |  |  |  |
| 47° to 48° | 0.18 / 0.22 | 0.82 |  |  |  |
| 49° to 50° | 0.50 / 0.58 | 0.50 |  |  |  |
| 51° or above | 0.07 / 0.15 | 0.93 |  |  |  |

### New York (Central Park): low on Sun Dec 27

Station KNYC: so far high 46.9°F, low 35.1°F, now 46.0°F at 23:12 local std (25 readings). NWS hourly says the rest of the day bottoms near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 35.1° |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |
| 40° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |

### Oklahoma City: low on Sun Dec 27

Station KOKC: so far high 54.0°F, low 32.0°F, now 36.0°F at 21:52 local std (22 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.02 | 1.00 |  |  |  |
| 30° to 31° | 0.01 / 0.04 | 0.99 |  |  |  |
| 32° to 33° | 0.96 / 0.98 | 0.04 | LEANING | low 32.0° but within 1° of the next bracket down |  |
| 34° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Philadelphia: low on Sun Dec 27

Station KPHL: so far high 48.0°F, low 32.0°F, now 45.0°F at 22:54 local std (23 readings). NWS hourly says the rest of the day bottoms near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.99 / 1.00 | 0.01 | LEANING | low 32.0° but within 1° of the next bracket down |  |
| 34° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Phoenix: low on Sun Dec 27

Station KPHX: so far high 71.1°F, low 41.0°F, now 55.9°F at 20:51 local std (21 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.99 / 1.00 | 0.01 | LEANING | low 41.0° but within 1° of the next bracket down |  |
| 43° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 41.0° |  |

### San Diego: low on Sun Dec 27

Station KSAN: so far high 70.0°F, low 44.1°F, now 61.0°F at 19:51 local std (21 readings). NWS hourly says the rest of the day bottoms near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.02 | 1.00 |  |  |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LEANING | low 44.1° but within 1° of the next bracket down |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |
| 50° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |

### San Antonio: low on Sun Dec 27

Station KSAT: so far high 64.9°F, low 36.0°F, now 44.1°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 36.0° |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 46° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Louisville: low on Sun Dec 27

Station KSDF: so far high 46.0°F, low 37.9°F, now 39.0°F at 23:09 local std (29 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.01 / 0.05 | 0.99 |  |  |  |
| 37° to 38° | 0.98 / 0.99 | 0.02 |  |  |  |
| 39° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |

### Seattle: low on Sun Dec 27

Station KSEA: so far high 51.1°F, low 41.0°F, now 48.0°F at 19:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.02 | 1.00 |  |  |  |
| 41° to 42° | 0.98 / 0.99 | 0.02 | LEANING | low 41.0° but within 1° of the next bracket down |  |
| 43° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 41.0° |  |

### San Francisco (SFO): low on Sun Dec 27

Station KSFO: so far high 55.0°F, low 46.9°F, now 53.1°F at 19:56 local std (33 readings). NWS hourly says the rest of the day bottoms near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.02 | 1.00 |  |  |  |
| 46° to 47° | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 46.9° |  |
| 48° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 46.9° |  |

### Trenton: low on Sun Dec 27

Station KTTN: so far high 46.0°F, low 28.0°F, now 43.0°F at 23:12 local std (25 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 22° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 28.0° |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 31° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
