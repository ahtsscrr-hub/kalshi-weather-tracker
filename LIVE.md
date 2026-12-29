# Live bracket tracker

_Updated 2026-12-29 03:59 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 96 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHTSFO-26DEC28 | 6 | 1.04 | 0.97 | $-0.46 | - |
| KXHIGHTLV-26DEC29 | 6 | 1.01 | 0.92 | $-0.53 | - |
| KXHIGHTHOU-26DEC29 | 6 | 1.02 | 0.92 | $-0.57 | - |
| KXHIGHAUS-26DEC29 | 6 | 1.02 | 0.96 | $-0.62 | - |
| KXLOWTAUS-26DEC29 | 6 | 1.01 | 0.91 | $-0.68 | $-1.43 |
| KXLOWTSFO-26DEC28 | 6 | 1.06 | 0.98 | $-0.69 | - |
| KXHIGHTOKC-26DEC29 | 6 | 1.03 | 0.91 | $-0.71 | - |
| KXLOWTCHI-26DEC29 | 6 | 1.03 | 0.92 | $-0.80 | - |
| KXHIGHLAX-26DEC29 | 6 | 1.04 | 0.96 | $-0.81 | - |
| KXLOWTLAX-26DEC29 | 6 | 1.04 | 0.94 | $-0.84 | - |
| KXLOWTNYC-26DEC29 | 6 | 1.04 | 0.93 | $-0.84 | - |
| KXHIGHNY-26DEC29 | 6 | 1.04 | 0.96 | $-0.85 | - |
| KXHIGHTSEA-26DEC29 | 6 | 1.04 | 0.95 | $-0.88 | - |
| KXLOWTDEN-26DEC29 | 6 | 1.03 | 0.87 | $-0.88 | - |
| KXLOWTMIA-26DEC29 | 6 | 1.04 | 0.94 | $-0.88 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Mon Dec 28

Station KAUS: so far high 66.0°F, low 26.1°F, now 48.9°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 61° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 66° to 67° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 66.0° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Mon Dec 28

Station KMDW: so far high 42.1°F, low 28.0°F, now 36.0°F at 21:53 local std (24 readings). NWS hourly says the rest of the day peaks near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 42.1° |  |
| 41° to 42° | 0.99 / 1.00 | 0.01 | LEANING | high 42.1° but within 1° of the next bracket up |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Mon Dec 28

Station KDEN: so far high 48.9°F, low 12.9°F, now 30.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.9° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.9° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Mon Dec 28

Station KLAX: so far high 71.1°F, low 50.0°F, now 63.0°F at 19:53 local std (21 readings). NWS hourly says the rest of the day peaks near 61°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 67° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 | DEAD | high already 71.1° |  |
| 70° to 71° | 0.99 / 1.00 | 0.01 | LEANING | high 71.1° but within 1° of the next bracket up |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Mon Dec 28

Station KMIA: so far high 66.9°F, low 59.0°F, now 59.0°F at 22:53 local std (25 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 68° or below | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 66.9° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Mon Dec 28

Station KNYC: so far high 46.0°F, low 39.9°F, now 42.1°F at 22:51 local std (54 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Mon Dec 28

Station KPHL: so far high 46.0°F, low 43.0°F, now 43.0°F at 22:54 local std (71 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.99 / 1.00 | 0.01 | LEANING | high 46.0° but within 1° of the next bracket up |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Mon Dec 28

Station KATL: so far high 48.0°F, low 35.1°F, now 37.0°F at 22:52 local std (25 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 48° to 49° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Mon Dec 28

Station KBOS: so far high 50.0°F, low 39.9°F, now 50.0°F at 22:54 local std (51 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 49° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 50° to 51° | 0.93 / 0.97 | 0.07 |  |  |  |
| 52° to 53° | 0.03 / 0.07 | 0.97 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Mon Dec 28

Station KDFW: so far high 61.0°F, low 32.0°F, now 44.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 57° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 | DEAD | high already 61.0° |  |
| 60° to 61° | 0.99 / 1.00 | 0.01 | LEANING | high 61.0° but within 1° of the next bracket up |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 |  |  |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 |  |  |  |
| 66° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Mon Dec 28

Station KDCA: so far high 46.0°F, low 42.1°F, now 43.0°F at 22:52 local std (52 readings). NWS hourly says the rest of the day peaks near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Mon Dec 28

Station KEWR: so far high 45.0°F, low 42.1°F, now 43.0°F at 22:51 local std (32 readings). NWS hourly says the rest of the day peaks near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 45.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Mon Dec 28

Station KHOU: so far high 64.0°F, low 42.1°F, now 46.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 59° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 64° to 65° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 64.0° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Mon Dec 28

Station KLAS: so far high 55.9°F, low 37.0°F, now 48.0°F at 19:56 local std (20 readings). NWS hourly says the rest of the day peaks near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.9° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.9° |  |
| 55° to 56° | 0.99 / 1.00 | 0.01 | LEANING | high 55.9° but within 1° of the next bracket up |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Mon Dec 28

Station KMSP: so far high 37.0°F, low 28.9°F, now 34.0°F at 21:53 local std (37 readings). NWS hourly says the rest of the day peaks near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 37.0° |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 | DEAD | high already 37.0° |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 | DEAD | high already 37.0° |  |
| 36° to 37° | 0.99 / 1.00 | 0.01 | LEANING | high 37.0° but within 1° of the next bracket up |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: high on Mon Dec 28

Station KMSY: so far high 55.9°F, low 46.0°F, now 46.9°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.9° |  |
| 55° to 56° | 0.99 / 1.00 | 0.01 | LEANING | high 55.9° but within 1° of the next bracket up |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Mon Dec 28

Station KOKC: so far high 53.1°F, low 28.9°F, now 37.0°F at 21:52 local std (22 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 53.1° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 53.1° |  |
| 53° to 54° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 53.1° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Mon Dec 28

Station KPHX: so far high 73.9°F, low 46.0°F, now 60.1°F at 20:51 local std (21 readings). NWS hourly says the rest of the day peaks near 62°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 71° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.9° |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° to 75° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 73.9° |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 |  |  |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 |  |  |  |
| 80° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Mon Dec 28

Station KSAN: so far high 73.0°F, low 46.0°F, now 64.9°F at 19:51 local std (21 readings). NWS hourly says the rest of the day peaks near 61°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 68° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 73° to 74° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 73.0° |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Mon Dec 28

Station KSAT: so far high 68.0°F, low 33.1°F, now 45.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 61° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 68.0° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | high already 68.0° |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 | DEAD | high already 68.0° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 | DEAD | high already 68.0° |  |
| 68° to 69° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 68.0° |  |
| 70° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Mon Dec 28

Station KSDF: so far high 46.9°F, low 34.0°F, now 34.0°F at 22:56 local std (28 readings). NWS hourly says the rest of the day peaks near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | high already 46.9° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.9° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Mon Dec 28

Station KSEA: so far high 55.0°F, low 46.0°F, now 46.9°F at 19:53 local std (20 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 54° or above | 0.99 / 1.00 | 0.01 | LOCKED | high already 55.0° |  |

### San Francisco (SFO): high on Mon Dec 28

Station KSFO: so far high 55.9°F, low 48.9°F, now 53.1°F at 19:56 local std (38 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.9° |  |
| 55° to 56° | 0.97 / 0.99 | 0.03 | LEANING | high 55.9° but within 1° of the next bracket up |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Mon Dec 28

Station KTTN: so far high 45.0°F, low 42.1°F, now 42.1°F at 22:53 local std (49 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.99 / 1.00 | 0.01 | LEANING | high 45.0° but within 1° of the next bracket up |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Mon Dec 28

Station KATL: so far high 48.0°F, low 35.1°F, now 37.0°F at 22:52 local std (25 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.03 | 1.00 |  |  |  |
| 34° to 35° | 0.97 / 1.00 | 0.03 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |
| 40° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 35.1° |  |

### Austin (Bergstrom): low on Mon Dec 28

Station KAUS: so far high 66.0°F, low 26.1°F, now 48.9°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 26.1° |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 | DEAD | low already 26.1° |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 | DEAD | low already 26.1° |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 | DEAD | low already 26.1° |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 | DEAD | low already 26.1° |  |
| 36° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 26.1° |  |

### Boston: low on Mon Dec 28

Station KBOS: so far high 50.0°F, low 39.9°F, now 50.0°F at 22:54 local std (51 readings). NWS hourly says the rest of the day bottoms near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.99 / 1.00 | 0.01 | LEANING | low 39.9° but within 1° of the next bracket down |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 48° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### Chicago (Midway): low on Mon Dec 28

Station KMDW: so far high 42.1°F, low 28.0°F, now 36.0°F at 21:53 local std (24 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 23° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.99 / 1.00 | 0.01 | LEANING | low 28.0° but within 1° of the next bracket down |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 32° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |

### Dallas (DFW): low on Mon Dec 28

Station KDFW: so far high 61.0°F, low 32.0°F, now 44.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.98 / 1.00 | 0.02 | LEANING | low 32.0° but within 1° of the next bracket down |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 36° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Washington (DCA): low on Mon Dec 28

Station KDCA: so far high 46.0°F, low 42.1°F, now 43.0°F at 22:52 local std (52 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.02 | 1.00 |  |  |  |
| 39° to 40° | 0.02 / 0.04 | 0.98 |  |  |  |
| 41° to 42° | 0.94 / 0.99 | 0.06 |  |  |  |
| 43° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: low on Mon Dec 28

Station KDEN: so far high 48.9°F, low 12.9°F, now 30.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 31°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 17° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 12.9° |  |
| 18° to 19° | 0.00 / 0.01 | 1.00 | DEAD | low already 12.9° |  |
| 20° to 21° | 0.00 / 0.01 | 1.00 | DEAD | low already 12.9° |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 | DEAD | low already 12.9° |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 | DEAD | low already 12.9° |  |
| 26° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 12.9° |  |

### Newark: low on Mon Dec 28

Station KEWR: so far high 45.0°F, low 42.1°F, now 43.0°F at 22:51 local std (32 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.02 | 1.00 |  |  |  |
| 39° to 40° | 0.03 / 0.06 | 0.97 |  |  |  |
| 41° to 42° | 0.93 / 0.98 | 0.07 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 42.1° |  |

### Houston (Hobby): low on Mon Dec 28

Station KHOU: so far high 64.0°F, low 42.1°F, now 46.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.01 / 0.02 | 0.99 |  |  |  |
| 40° to 41° | 0.98 / 1.00 | 0.02 |  |  |  |
| 42° or above | 0.00 / 0.01 | 1.00 | LEANING | low 42.1° but within 1° of the next bracket down |  |

### Los Angeles (LAX): low on Mon Dec 28

Station KLAX: so far high 71.1°F, low 50.0°F, now 63.0°F at 19:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 50.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | low already 50.0° |  |
| 53° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 50.0° |  |

### Las Vegas: low on Mon Dec 28

Station KLAS: so far high 55.9°F, low 37.0°F, now 48.0°F at 19:56 local std (20 readings). NWS hourly says the rest of the day bottoms near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.99 / 1.00 | 0.01 | LEANING | low 37.0° but within 1° of the next bracket down |  |
| 39° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.0° |  |

### Miami: low on Mon Dec 28

Station KMIA: so far high 66.9°F, low 59.0°F, now 59.0°F at 22:53 local std (25 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 53° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.01 / 0.06 | 0.99 |  |  |  |
| 56° to 57° | 0.38 / 0.50 | 0.62 |  |  |  |
| 58° to 59° | 0.39 / 0.54 | 0.61 |  |  |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | low already 59.0° |  |
| 62° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 59.0° |  |

### Minneapolis: low on Mon Dec 28

Station KMSP: so far high 37.0°F, low 28.9°F, now 34.0°F at 21:53 local std (37 readings). NWS hourly says the rest of the day bottoms near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 18° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 19° to 20° | 0.00 / 0.01 | 1.00 |  |  |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 28.9° |  |

### New Orleans: low on Mon Dec 28

Station KMSY: so far high 55.9°F, low 46.0°F, now 46.9°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.01 / 0.04 | 0.99 |  |  |  |
| 41° to 42° | 0.15 / 0.31 | 0.85 |  |  |  |
| 43° to 44° | 0.68 / 0.81 | 0.32 |  |  |  |
| 45° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): low on Mon Dec 28

Station KNYC: so far high 46.0°F, low 39.9°F, now 42.1°F at 22:51 local std (54 readings). NWS hourly says the rest of the day bottoms near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.02 / 0.06 | 0.98 |  |  |  |
| 39° to 40° | 0.95 / 0.98 | 0.05 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 47° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### Oklahoma City: low on Mon Dec 28

Station KOKC: so far high 53.1°F, low 28.9°F, now 37.0°F at 21:52 local std (22 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.99 / 1.00 | 0.01 | LEANING | low 28.9° but within 1° of the next bracket down |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |

### Philadelphia: low on Mon Dec 28

Station KPHL: so far high 46.0°F, low 43.0°F, now 43.0°F at 22:54 local std (71 readings). NWS hourly says the rest of the day bottoms near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.02 | 1.00 |  |  |  |
| 40° to 41° | 0.03 / 0.06 | 0.97 |  |  |  |
| 42° to 43° | 0.95 / 0.97 | 0.05 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |
| 46° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |

### Phoenix: low on Mon Dec 28

Station KPHX: so far high 73.9°F, low 46.0°F, now 60.1°F at 20:51 local std (21 readings). NWS hourly says the rest of the day bottoms near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.99 / 1.00 | 0.01 |  |  |  |
| 45° or above | 0.00 / 0.01 | 1.00 | LIKELY | past low, low 46.0° | **YES at 0.01** |

### San Diego: low on Mon Dec 28

Station KSAN: so far high 73.0°F, low 46.0°F, now 64.9°F at 19:51 local std (21 readings). NWS hourly says the rest of the day bottoms near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LEANING | low 46.0° but within 1° of the next bracket down |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |
| 50° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |

### San Antonio: low on Mon Dec 28

Station KSAT: so far high 68.0°F, low 33.1°F, now 45.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 33.1° |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 | DEAD | low already 33.1° |  |
| 38° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 33.1° |  |

### Louisville: low on Mon Dec 28

Station KSDF: so far high 46.9°F, low 34.0°F, now 34.0°F at 22:56 local std (28 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.07 | 1.00 |  |  |  |
| 33° to 34° | 0.89 / 0.97 | 0.11 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 | DEAD | low already 34.0° |  |
| 37° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 34.0° |  |

### Seattle: low on Mon Dec 28

Station KSEA: so far high 55.0°F, low 46.0°F, now 46.9°F at 19:53 local std (20 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.10 / 0.11 | 0.90 |  |  |  |
| 43° to 44° | 0.60 / 0.67 | 0.40 |  |  |  |
| 45° or above | 0.26 / 0.32 | 0.74 |  |  |  |

### San Francisco (SFO): low on Mon Dec 28

Station KSFO: so far high 55.9°F, low 48.9°F, now 53.1°F at 19:56 local std (38 readings). NWS hourly says the rest of the day bottoms near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.01 / 0.04 | 0.99 |  |  |  |
| 49° to 50° | 0.97 / 0.98 | 0.03 | LEANING | low 48.9° but within 1° of the next bracket down |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.9° |  |
| 53° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.9° |  |

### Trenton: low on Mon Dec 28

Station KTTN: so far high 45.0°F, low 42.1°F, now 42.1°F at 22:53 local std (49 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.02 | 1.00 |  |  |  |
| 40° to 41° | 0.22 / 0.30 | 0.78 |  |  |  |
| 42° to 43° | 0.72 / 0.77 | 0.28 |  |  |  |
| 44° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 42.1° |  |
