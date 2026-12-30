# Live bracket tracker

_Updated 2026-12-30 04:33 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 96 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHAUS-26DEC30 | 6 | 1.01 | 0.93 | $-0.49 | - |
| KXLOWTSFO-26DEC29 | 6 | 1.05 | 0.99 | $-0.57 | - |
| KXHIGHMIA-26DEC30 | 6 | 1.02 | 0.96 | $-0.60 | - |
| KXLOWTPHIL-26DEC29 | 6 | 1.05 | 0.81 | $-0.63 | - |
| KXHIGHTSEA-26DEC30 | 6 | 1.02 | 0.95 | $-0.65 | - |
| KXLOWTSAN-26DEC29 | 6 | 1.06 | 0.99 | $-0.71 | - |
| KXHIGHLAX-26DEC30 | 6 | 1.03 | 0.97 | $-0.73 | - |
| KXLOWTCHI-26DEC29 | 6 | 1.06 | 0.96 | $-0.74 | - |
| KXHIGHNY-26DEC30 | 6 | 1.04 | 0.98 | $-0.82 | - |
| KXLOWTDEN-26DEC29 | 6 | 1.07 | 0.96 | $-0.82 | - |
| KXLOWTLAX-26DEC30 | 6 | 1.04 | 0.94 | $-0.82 | - |
| KXLOWTMIN-26DEC30 | 6 | 1.07 | 0.99 | $-0.82 | - |
| KXHIGHTBOS-26DEC30 | 6 | 1.04 | 0.98 | $-0.84 | - |
| KXLOWTSEA-26DEC29 | 6 | 1.07 | 1.00 | $-0.84 | - |
| KXHIGHTSFO-26DEC29 | 6 | 1.05 | 0.95 | $-0.86 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Tue Dec 29

Station KAUS: so far high 57.9°F, low 27.0°F, now 46.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 57° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 57.9° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 |  |  |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 |  |  |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 |  |  |  |
| 66° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Tue Dec 29

Station KMDW: so far high 43.0°F, low 32.0°F, now 33.1°F at 21:53 local std (23 readings). NWS hourly says the rest of the day peaks near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 42° to 43° | 0.99 / 1.00 | 0.01 | LEANING | high 43.0° but within 1° of the next bracket up |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Tue Dec 29

Station KDEN: so far high 44.1°F, low 21.0°F, now 28.9°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 44.1° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Tue Dec 29

Station KLAX: so far high 62.1°F, low 53.1°F, now 57.9°F at 19:53 local std (24 readings). NWS hourly says the rest of the day peaks near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 61° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 62° to 63° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 62.1° |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 |  |  |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Tue Dec 29

Station KMIA: so far high 62.1°F, low 55.9°F, now 60.1°F at 22:53 local std (24 readings). NWS hourly says the rest of the day peaks near 58°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 65° or below | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 62.1° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Tue Dec 29

Station KNYC: so far high 45.0°F, low 37.9°F, now 37.9°F at 22:51 local std (27 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.99 / 1.00 | 0.01 | LEANING | high 45.0° but within 1° of the next bracket up |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Tue Dec 29

Station KPHL: so far high 48.0°F, low 42.1°F, now 42.1°F at 22:54 local std (24 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 48° to 49° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Tue Dec 29

Station KATL: so far high 48.0°F, low 30.9°F, now 35.1°F at 22:52 local std (23 readings). NWS hourly says the rest of the day peaks near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 47° to 48° | 0.99 / 1.00 | 0.01 | LEANING | high 48.0° but within 1° of the next bracket up |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Tue Dec 29

Station KBOS: so far high 50.0°F, low 36.0°F, now 36.0°F at 22:54 local std (39 readings). NWS hourly says the rest of the day peaks near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 49° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 50° to 51° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 50.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Tue Dec 29

Station KDFW: so far high 57.9°F, low 32.0°F, now 48.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 57.9° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.9° |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 | LEANING | high 57.9° but within 1° of the next bracket up |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Tue Dec 29

Station KDCA: so far high 51.1°F, low 39.0°F, now 41.0°F at 22:52 local std (32 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 51° to 52° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 51.1° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Tue Dec 29

Station KEWR: so far high 46.9°F, low 39.9°F, now 39.9°F at 22:51 local std (25 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LEANING | high 46.9° but within 1° of the next bracket up |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Tue Dec 29

Station KHOU: so far high 61.0°F, low 41.0°F, now 48.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 61.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Tue Dec 29

Station KLAS: so far high 55.9°F, low 36.0°F, now 55.0°F at 19:56 local std (20 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.9° |  |
| 55° to 56° | 0.97 / 1.00 | 0.03 |  |  |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Tue Dec 29

Station KMSP: so far high 34.0°F, low 30.9°F, now 32.0°F at 21:53 local std (31 readings). NWS hourly says the rest of the day peaks near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 34.0° |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 | DEAD | high already 34.0° |  |
| 34° to 35° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 34.0° |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: high on Tue Dec 29

Station KMSY: so far high 62.1°F, low 36.0°F, now 53.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 55° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 62° to 63° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 62.1° |  |
| 64° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Tue Dec 29

Station KOKC: so far high 57.0°F, low 27.0°F, now 39.9°F at 21:52 local std (22 readings). NWS hourly says the rest of the day peaks near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 57.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Tue Dec 29

Station KPHX: so far high 69.1°F, low 51.1°F, now 57.9°F at 20:51 local std (21 readings). NWS hourly says the rest of the day peaks near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 64° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 69° to 70° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 69.1° |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Tue Dec 29

Station KSAN: so far high 66.0°F, low 57.9°F, now 63.0°F at 19:51 local std (24 readings). NWS hourly says the rest of the day peaks near 58°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 65° to 66° | 0.99 / 1.00 | 0.01 | LEANING | high 66.0° but within 1° of the next bracket up |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Tue Dec 29

Station KSAT: so far high 60.1°F, low 33.1°F, now 48.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 59° to 60° | 0.99 / 1.00 | 0.01 | LEANING | high 60.1° but within 1° of the next bracket up |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Tue Dec 29

Station KSDF: so far high 46.0°F, low 33.1°F, now 33.1°F at 22:56 local std (33 readings). NWS hourly says the rest of the day peaks near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Tue Dec 29

Station KSEA: so far high 51.1°F, low 43.0°F, now 46.9°F at 19:53 local std (20 readings). NWS hourly says the rest of the day peaks near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 51° to 52° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 51.1° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Tue Dec 29

Station KSFO: so far high 57.0°F, low 48.9°F, now 52.0°F at 19:56 local std (27 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 55° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 56° to 57° | 0.65 / 0.67 | 0.35 |  |  |  |
| 58° to 59° | 0.30 / 0.34 | 0.70 |  |  |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 |  |  |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 |  |  |  |
| 64° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Tue Dec 29

Station KTTN: so far high 46.9°F, low 39.0°F, now 39.0°F at 22:53 local std (24 readings). NWS hourly says the rest of the day peaks near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.9° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Tue Dec 29

Station KATL: so far high 48.0°F, low 30.9°F, now 35.1°F at 22:52 local std (23 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.02 | 1.00 |  |  |  |
| 31° to 32° | 0.98 / 1.00 | 0.02 | LEANING | low 30.9° but within 1° of the next bracket down |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.9° |  |

### Austin (Bergstrom): low on Tue Dec 29

Station KAUS: so far high 57.9°F, low 27.0°F, now 46.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 27.0° |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |
| 36° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |

### Boston: low on Tue Dec 29

Station KBOS: so far high 50.0°F, low 36.0°F, now 36.0°F at 22:54 local std (39 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.79 / 0.89 | 0.21 |  |  |  |
| 36° to 37° | 0.11 / 0.23 | 0.89 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 44° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Chicago (Midway): low on Tue Dec 29

Station KMDW: so far high 43.0°F, low 32.0°F, now 33.1°F at 21:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.07 / 0.08 | 0.93 |  |  |  |
| 30° to 31° | 0.89 / 0.94 | 0.11 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Dallas (DFW): low on Tue Dec 29

Station KDFW: so far high 57.9°F, low 32.0°F, now 48.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.99 / 1.00 | 0.01 | LEANING | low 32.0° but within 1° of the next bracket down |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 36° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Washington (DCA): low on Tue Dec 29

Station KDCA: so far high 51.1°F, low 39.0°F, now 41.0°F at 22:52 local std (32 readings). NWS hourly says the rest of the day bottoms near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 32° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.04 / 0.10 | 0.96 |  |  |  |
| 39° to 40° | 0.87 / 0.98 | 0.13 |  |  |  |
| 41° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.0° |  |

### Denver: low on Tue Dec 29

Station KDEN: so far high 44.1°F, low 21.0°F, now 28.9°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 31°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 19° or below | 0.03 / 0.07 | 0.97 |  |  |  |
| 20° to 21° | 0.93 / 0.96 | 0.07 | LIKELY | past low, low 21.0° |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 28° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |

### Newark: low on Tue Dec 29

Station KEWR: so far high 46.9°F, low 39.9°F, now 39.9°F at 22:51 local std (25 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.02 | 1.00 |  |  |  |
| 36° to 37° | 0.01 / 0.04 | 0.99 |  |  |  |
| 38° to 39° | 0.53 / 0.90 | 0.47 |  |  |  |
| 40° to 41° | 0.31 / 0.57 | 0.69 |  |  |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### Houston (Hobby): low on Tue Dec 29

Station KHOU: so far high 61.0°F, low 41.0°F, now 48.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 32° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.02 | 1.00 |  |  |  |
| 41° or above | 0.98 / 1.00 | 0.02 | LEANING | low 41.0° but within 1° of the next bracket down |  |

### Los Angeles (LAX): low on Tue Dec 29

Station KLAX: so far high 62.1°F, low 53.1°F, now 57.9°F at 19:53 local std (24 readings). NWS hourly says the rest of the day bottoms near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.01 / 0.03 | 0.99 |  |  |  |
| 52° to 53° | 0.97 / 1.00 | 0.03 | LIKELY | past low, low 53.1° |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: low on Tue Dec 29

Station KLAS: so far high 55.9°F, low 36.0°F, now 55.0°F at 19:56 local std (20 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.99 / 1.00 | 0.01 | LEANING | low 36.0° but within 1° of the next bracket down |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 40° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Miami: low on Tue Dec 29

Station KMIA: so far high 62.1°F, low 55.9°F, now 60.1°F at 22:53 local std (24 readings). NWS hourly says the rest of the day bottoms near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° or above | 0.99 / 1.00 | 0.01 | LEANING | low 55.9° but within 1° of the next bracket down |  |

### Minneapolis: low on Tue Dec 29

Station KMSP: so far high 34.0°F, low 30.9°F, now 32.0°F at 21:53 local std (31 readings). NWS hourly says the rest of the day bottoms near 31°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 17° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 18° to 19° | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° or above | 0.98 / 1.00 | 0.02 |  |  |  |

### New Orleans: low on Tue Dec 29

Station KMSY: so far high 62.1°F, low 36.0°F, now 53.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.99 / 1.00 | 0.01 | LEANING | low 36.0° but within 1° of the next bracket down |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 40° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### New York (Central Park): low on Tue Dec 29

Station KNYC: so far high 45.0°F, low 37.9°F, now 37.9°F at 22:51 local std (27 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.03 / 0.12 | 0.97 |  |  |  |
| 36° to 37° | 0.85 / 0.91 | 0.15 |  |  |  |
| 38° to 39° | 0.05 / 0.15 | 0.95 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |
| 44° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |

### Oklahoma City: low on Tue Dec 29

Station KOKC: so far high 57.0°F, low 27.0°F, now 39.9°F at 21:52 local std (22 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.99 / 1.00 | 0.01 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 | LIKELY | past low, low 27.0° | **YES at 0.01** |
| 28° to 29° | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |
| 30° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |

### Philadelphia: low on Tue Dec 29

Station KPHL: so far high 48.0°F, low 42.1°F, now 42.1°F at 22:54 local std (24 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.01 / 0.02 | 0.99 |  |  |  |
| 38° to 39° | 0.01 / 0.06 | 0.99 |  |  |  |
| 40° to 41° | 0.79 / 0.94 | 0.21 |  |  |  |
| 42° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: low on Tue Dec 29

Station KPHX: so far high 69.1°F, low 51.1°F, now 57.9°F at 20:51 local std (21 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.02 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.02 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.02 | 1.00 |  |  |  |
| 49° or above | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 51.1° |  |

### San Diego: low on Tue Dec 29

Station KSAN: so far high 66.0°F, low 57.9°F, now 63.0°F at 19:51 local std (24 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 48° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.04 / 0.06 | 0.96 |  |  |  |
| 57° or above | 0.95 / 0.96 | 0.05 |  |  |  |

### San Antonio: low on Tue Dec 29

Station KSAT: so far high 60.1°F, low 33.1°F, now 48.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 33.1° |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 | DEAD | low already 33.1° |  |
| 38° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 33.1° |  |

### Louisville: low on Tue Dec 29

Station KSDF: so far high 46.0°F, low 33.1°F, now 33.1°F at 22:56 local std (33 readings). NWS hourly says the rest of the day bottoms near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.02 | 1.00 |  |  |  |
| 29° to 30° | 0.15 / 0.39 | 0.85 |  |  |  |
| 31° to 32° | 0.45 / 0.86 | 0.55 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 33.1° |  |

### Seattle: low on Tue Dec 29

Station KSEA: so far high 51.1°F, low 43.0°F, now 46.9°F at 19:53 local std (20 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.01 / 0.02 | 0.99 |  |  |  |
| 41° to 42° | 0.05 / 0.07 | 0.95 |  |  |  |
| 43° or above | 0.94 / 0.95 | 0.06 |  |  |  |

### San Francisco (SFO): low on Tue Dec 29

Station KSFO: so far high 57.0°F, low 48.9°F, now 52.0°F at 19:56 local std (27 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.01 / 0.02 | 0.99 |  |  |  |
| 49° to 50° | 0.98 / 0.99 | 0.02 | LEANING | low 48.9° but within 1° of the next bracket down |  |
| 51° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.9° |  |

### Trenton: low on Tue Dec 29

Station KTTN: so far high 46.9°F, low 39.0°F, now 39.0°F at 22:53 local std (24 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.02 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.02 | 1.00 |  |  |  |
| 36° to 37° | 0.16 / 0.24 | 0.84 |  |  |  |
| 38° to 39° | 0.65 / 0.85 | 0.35 |  |  |  |
| 40° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.0° |  |
