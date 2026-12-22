# Live bracket tracker

_Updated 2026-12-22 05:50 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 77 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHTNOLA-26DEC22 | 6 | 1.00 | 0.84 | $-0.55 | - |
| KXLOWTDEN-26DEC22 | 6 | 1.02 | 0.90 | $-0.57 | - |
| KXHIGHAUS-26DEC22 | 6 | 1.01 | 0.95 | $-0.65 | - |
| KXHIGHLAX-26DEC22 | 6 | 1.03 | 0.97 | $-0.72 | - |
| KXHIGHPHIL-26DEC22 | 6 | 1.04 | 0.96 | $-0.75 | - |
| KXHIGHTMIN-26DEC22 | 6 | 1.03 | 0.96 | $-0.75 | - |
| KXLOWTPHX-26DEC22 | 6 | 1.04 | 0.89 | $-0.75 | - |
| KXLOWTAUS-26DEC22 | 6 | 1.02 | 0.76 | $-0.78 | $-2.88 |
| KXLOWTSFO-26DEC21 | 6 | 1.07 | 0.98 | $-0.80 | - |
| KXHIGHTSEA-26DEC22 | 6 | 1.03 | 0.95 | $-0.81 | - |
| KXHIGHCHI-26DEC22 | 6 | 1.03 | 0.95 | $-0.82 | - |
| KXHIGHTLV-26DEC22 | 6 | 1.05 | 0.97 | $-0.82 | - |
| KXHIGHMIA-26DEC22 | 6 | 1.05 | 0.96 | $-0.95 | - |
| KXHIGHTSFO-26DEC22 | 6 | 1.06 | 0.93 | $-0.99 | - |
| KXLOWTLAX-26DEC22 | 6 | 1.05 | 0.95 | $-0.99 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Mon Dec 21

Station KAUS: so far high 73.0°F, low 60.1°F, now 66.0°F at 22:53 local std (42 readings). NWS hourly says the rest of the day peaks near 63°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 70° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 73° to 74° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 73.0° |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 |  |  |  |
| 79° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Mon Dec 21

Station KMDW: so far high 45.0°F, low 30.0°F, now 43.0°F at 23:28 local std (24 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LEANING | high 45.0° but within 1° of the next bracket up |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Mon Dec 21

Station KDEN: so far high 64.0°F, low 33.1°F, now 33.1°F at 22:00 local std (24 readings). NWS hourly says the rest of the day peaks near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 59° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 64° to 65° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 64.0° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Mon Dec 21

Station KLAX: so far high 64.0°F, low 55.0°F, now 55.0°F at 20:53 local std (23 readings). NWS hourly says the rest of the day peaks near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 63° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 64° to 65° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 64.0° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Mon Dec 21

Station KDFW: so far high 72.0°F, low 57.9°F, now 66.0°F at 22:53 local std (31 readings). NWS hourly says the rest of the day peaks near 63°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 67° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 72° to 73° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 72.0° |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Mon Dec 21

Station KHOU: so far high 69.1°F, low 57.9°F, now 64.0°F at 22:53 local std (34 readings). NWS hourly says the rest of the day peaks near 64°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 67° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 69.1° |  |
| 68° to 69° | 0.99 / 1.00 | 0.01 | LEANING | high 69.1° but within 1° of the next bracket up |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Mon Dec 21

Station KLAS: so far high 59.0°F, low 50.0°F, now 50.0°F at 20:56 local std (22 readings). NWS hourly says the rest of the day peaks near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | LIKELY | past peak, high 59.0° | **YES at 0.01** |
| 61° to 62° | 0.99 / 1.00 | 0.01 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Mon Dec 21

Station KMSP: so far high 37.9°F, low 30.0°F, now 37.9°F at 22:53 local std (24 readings). NWS hourly says the rest of the day peaks near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 37.9° |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.97 / 1.00 | 0.03 |  |  |  |
| 41° to 42° | 0.00 / 0.04 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: high on Mon Dec 21

Station KMSY: so far high 70.0°F, low 53.1°F, now 60.1°F at 22:53 local std (24 readings). NWS hourly says the rest of the day peaks near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 65° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 70° to 71° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 70.0° |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Mon Dec 21

Station KOKC: so far high 70.0°F, low 37.9°F, now 61.0°F at 23:14 local std (38 readings). NWS hourly says the rest of the day peaks near 58°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 64° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 69° to 70° | 0.99 / 1.00 | 0.01 | LEANING | high 70.0° but within 1° of the next bracket up |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Mon Dec 21

Station KPHX: so far high 70.0°F, low 48.0°F, now 62.1°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 68° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 69° to 70° | 0.99 / 1.00 | 0.01 | LEANING | high 70.0° but within 1° of the next bracket up |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Mon Dec 21

Station KSAN: so far high 64.9°F, low 60.1°F, now 60.1°F at 20:51 local std (25 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 64.9° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Mon Dec 21

Station KSAT: so far high 72.0°F, low 59.0°F, now 63.0°F at 23:21 local std (36 readings). NWS hourly says the rest of the day peaks near 62°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 69° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 72° to 73° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 72.0° |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 |  |  |  |
| 78° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Mon Dec 21

Station KSEA: so far high 39.9°F, low 33.1°F, now 36.0°F at 20:53 local std (30 readings). NWS hourly says the rest of the day peaks near 30°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 39.9° |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 | DEAD | high already 39.9° |  |
| 39° to 40° | 0.99 / 1.00 | 0.01 | LEANING | high 39.9° but within 1° of the next bracket up |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Mon Dec 21

Station KSFO: so far high 55.0°F, low 46.0°F, now 48.9°F at 20:56 local std (27 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 55° to 56° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 55.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Austin (Bergstrom): low on Mon Dec 21

Station KAUS: so far high 73.0°F, low 60.1°F, now 66.0°F at 22:53 local std (42 readings). NWS hourly says the rest of the day bottoms near 63°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 49° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 60.1° |  |

### Chicago (Midway): low on Mon Dec 21

Station KMDW: so far high 45.0°F, low 30.0°F, now 43.0°F at 23:28 local std (24 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 22° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 30.0° |  |
| 31° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.0° |  |

### Dallas (DFW): low on Mon Dec 21

Station KDFW: so far high 72.0°F, low 57.9°F, now 66.0°F at 22:53 local std (31 readings). NWS hourly says the rest of the day bottoms near 63°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 57.9° |  |

### Denver: low on Mon Dec 21

Station KDEN: so far high 64.0°F, low 33.1°F, now 33.1°F at 22:00 local std (24 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.99 / 1.00 | 0.01 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 | DEAD | low already 33.1° |  |
| 38° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 33.1° |  |

### Houston (Hobby): low on Mon Dec 21

Station KHOU: so far high 69.1°F, low 57.9°F, now 64.0°F at 22:53 local std (34 readings). NWS hourly says the rest of the day bottoms near 64°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 57.9° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | low already 57.9° |  |
| 61° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 57.9° |  |

### Los Angeles (LAX): low on Mon Dec 21

Station KLAX: so far high 64.0°F, low 55.0°F, now 55.0°F at 20:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.02 / 0.08 | 0.98 |  |  |  |
| 51° to 52° | 0.24 / 0.35 | 0.76 |  |  |  |
| 53° to 54° | 0.65 / 0.73 | 0.35 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: low on Mon Dec 21

Station KLAS: so far high 59.0°F, low 50.0°F, now 50.0°F at 20:56 local std (22 readings). NWS hourly says the rest of the day bottoms near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.02 | 1.00 |  |  |  |
| 43° to 44° | 0.01 / 0.04 | 0.99 |  |  |  |
| 45° to 46° | 0.12 / 0.20 | 0.88 |  |  |  |
| 47° or above | 0.80 / 0.86 | 0.20 |  |  |  |

### Minneapolis: low on Mon Dec 21

Station KMSP: so far high 37.9°F, low 30.0°F, now 37.9°F at 22:53 local std (24 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 18° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 19° to 20° | 0.00 / 0.01 | 1.00 |  |  |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 30.0° |  |

### New Orleans: low on Mon Dec 21

Station KMSY: so far high 70.0°F, low 53.1°F, now 60.1°F at 22:53 local std (24 readings). NWS hourly says the rest of the day bottoms near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 53.1° |  |

### Oklahoma City: low on Mon Dec 21

Station KOKC: so far high 70.0°F, low 37.9°F, now 61.0°F at 23:14 local std (38 readings). NWS hourly says the rest of the day bottoms near 58°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.99 / 1.00 | 0.01 | LEANING | low 37.9° but within 1° of the next bracket down |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |
| 46° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |

### Phoenix: low on Mon Dec 21

Station KPHX: so far high 70.0°F, low 48.0°F, now 62.1°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 48.0° |  |
| 49° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |

### San Diego: low on Mon Dec 21

Station KSAN: so far high 64.9°F, low 60.1°F, now 60.1°F at 20:51 local std (25 readings). NWS hourly says the rest of the day bottoms near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.02 | 1.00 |  |  |  |
| 54° to 55° | 0.03 / 0.14 | 0.97 |  |  |  |
| 56° or above | 0.89 / 0.95 | 0.11 |  |  |  |

### San Antonio: low on Mon Dec 21

Station KSAT: so far high 72.0°F, low 59.0°F, now 63.0°F at 23:21 local std (36 readings). NWS hourly says the rest of the day bottoms near 62°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.02 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° to 58° | 0.00 / 0.06 | 1.00 |  |  |  |
| 59° or above | 0.94 / 1.00 | 0.06 | LEANING | low 59.0° but within 1° of the next bracket down |  |

### Seattle: low on Mon Dec 21

Station KSEA: so far high 39.9°F, low 33.1°F, now 36.0°F at 20:53 local std (30 readings). NWS hourly says the rest of the day bottoms near 28°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.01 / 0.02 | 0.99 |  |  |  |
| 28° to 29° | 0.02 / 0.05 | 0.98 |  |  |  |
| 30° to 31° | 0.33 / 0.41 | 0.67 |  |  |  |
| 32° to 33° | 0.36 / 0.62 | 0.64 |  |  |  |
| 34° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): low on Mon Dec 21

Station KSFO: so far high 55.0°F, low 46.0°F, now 48.9°F at 20:56 local std (27 readings). NWS hourly says the rest of the day bottoms near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.03 / 0.05 | 0.97 |  |  |  |
| 45° to 46° | 0.95 / 0.98 | 0.05 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |
| 49° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |
