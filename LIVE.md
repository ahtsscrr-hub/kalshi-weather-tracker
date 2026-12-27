# Live bracket tracker

_Updated 2026-12-27 05:38 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 77 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHTOKC-26DEC27 | 6 | 1.00 | 0.92 | $-0.35 | - |
| KXHIGHNY-26DEC27 | 6 | 1.01 | 0.94 | $-0.54 | - |
| KXHIGHTATL-26DEC27 | 6 | 1.04 | 0.96 | $-0.56 | - |
| KXHIGHMIA-26DEC27 | 6 | 1.01 | 0.94 | $-0.58 | - |
| KXLOWTOKC-26DEC26 | 6 | 1.06 | 0.99 | $-0.68 | - |
| KXHIGHTDAL-26DEC27 | 6 | 1.03 | 0.94 | $-0.71 | - |
| KXHIGHTMIN-26DEC27 | 6 | 1.05 | 0.97 | $-0.73 | - |
| KXHIGHCHI-26DEC27 | 6 | 1.03 | 0.93 | $-0.76 | - |
| KXHIGHPHIL-26DEC27 | 6 | 1.03 | 0.95 | $-0.82 | - |
| KXHIGHTBOS-26DEC27 | 6 | 1.04 | 0.93 | $-0.84 | - |
| KXLOWTMIA-26DEC27 | 6 | 1.03 | 0.75 | $-0.84 | - |
| KXLOWTMIN-26DEC27 | 6 | 1.05 | 0.78 | $-0.87 | - |
| KXHIGHTDC-26DEC27 | 6 | 1.04 | 0.88 | $-0.93 | - |
| KXHIGHLAX-26DEC27 | 6 | 1.05 | 0.96 | $-0.98 | - |
| KXLOWTPHX-26DEC27 | 6 | 1.05 | 0.78 | $-0.99 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Sat Dec 26

Station KAUS: so far high 75.0°F, low 32.0°F, now 57.9°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 70° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.0° |  |
| 75° to 76° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 75.0° |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 |  |  |  |
| 79° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Sat Dec 26

Station KMDW: so far high 44.1°F, low 36.0°F, now 39.9°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 43° to 44° | 0.99 / 1.00 | 0.01 | LEANING | high 44.1° but within 1° of the next bracket up |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Sat Dec 26

Station KDEN: so far high 44.1°F, low 21.0°F, now 21.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 31°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 44.1° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Sat Dec 26

Station KLAX: so far high 72.0°F, low 48.0°F, now 60.1°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 66° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 71° to 72° | 0.99 / 1.00 | 0.01 | LEANING | high 72.0° but within 1° of the next bracket up |  |
| 73° to 74° | 0.00 / 0.01 | 1.00 |  |  |  |
| 75° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Sat Dec 26

Station KDFW: so far high 72.0°F, low 44.1°F, now 51.1°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 71° or above | 0.99 / 1.00 | 0.01 | LOCKED | high already 72.0° |  |

### Houston (Hobby): high on Sat Dec 26

Station KHOU: so far high 73.0°F, low 48.0°F, now 63.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 69° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 72° to 73° | 0.99 / 1.00 | 0.01 | LEANING | high 73.0° but within 1° of the next bracket up |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 |  |  |  |
| 78° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Sat Dec 26

Station KLAS: so far high 54.0°F, low 32.0°F, now 43.0°F at 20:56 local std (21 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 51° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 | DEAD | high already 54.0° |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 54.0° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Sat Dec 26

Station KMSP: so far high 37.0°F, low 23.0°F, now 30.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 26°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 37.0° |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 | DEAD | high already 37.0° |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 | DEAD | high already 37.0° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | high already 37.0° |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 | DEAD | high already 37.0° |  |
| 37° or above | 0.99 / 1.00 | 0.01 | LOCKED | high already 37.0° |  |

### New Orleans: high on Sat Dec 26

Station KMSY: so far high 60.1°F, low 37.9°F, now 57.0°F at 22:53 local std (25 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.99 / 1.00 | 0.01 | LEANING | high 60.1° but within 1° of the next bracket up |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Sat Dec 26

Station KOKC: so far high 55.0°F, low 37.9°F, now 41.0°F at 22:52 local std (23 readings). NWS hourly says the rest of the day peaks near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 51° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 | LEANING | high 55.0° but within 1° of the next bracket up |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Sat Dec 26

Station KPHX: so far high 70.0°F, low 36.0°F, now 52.0°F at 21:51 local std (23 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 65° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 | DEAD | high already 70.0° |  |
| 70° to 71° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 70.0° |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Sat Dec 26

Station KSAN: so far high 72.0°F, low 43.0°F, now 55.0°F at 20:51 local std (21 readings). NWS hourly says the rest of the day peaks near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 67° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 | DEAD | high already 72.0° |  |
| 72° to 73° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 72.0° |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Sat Dec 26

Station KSAT: so far high 73.9°F, low 44.1°F, now 55.0°F at 22:51 local std (25 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 68° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.9° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.9° |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.9° |  |
| 73° to 74° | 0.99 / 1.00 | 0.01 | LEANING | high 73.9° but within 1° of the next bracket up |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Sat Dec 26

Station KSEA: so far high 50.0°F, low 41.0°F, now 42.1°F at 20:53 local std (23 readings). NWS hourly says the rest of the day peaks near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | high already 50.0° |  |
| 50° to 51° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 50.0° |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Sat Dec 26

Station KSFO: so far high 60.1°F, low 51.1°F, now 52.0°F at 20:56 local std (30 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 59° to 60° | 0.99 / 1.00 | 0.01 | LEANING | high 60.1° but within 1° of the next bracket up |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Austin (Bergstrom): low on Sat Dec 26

Station KAUS: so far high 75.0°F, low 32.0°F, now 57.9°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 32.0° |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 45° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Chicago (Midway): low on Sat Dec 26

Station KMDW: so far high 44.1°F, low 36.0°F, now 39.9°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.99 / 1.00 | 0.01 | LEANING | low 36.0° but within 1° of the next bracket down |  |
| 38° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Dallas (DFW): low on Sat Dec 26

Station KDFW: so far high 72.0°F, low 44.1°F, now 51.1°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 44.1° |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 |  |  |  |
| 47° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |

### Denver: low on Sat Dec 26

Station KDEN: so far high 44.1°F, low 21.0°F, now 21.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 29°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 21.0° |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 30° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |

### Houston (Hobby): low on Sat Dec 26

Station KHOU: so far high 73.0°F, low 48.0°F, now 63.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 42° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.99 / 1.00 | 0.01 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | LIKELY | past low, low 48.0° | **YES at 0.01** |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 51° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |

### Los Angeles (LAX): low on Sat Dec 26

Station KLAX: so far high 72.0°F, low 48.0°F, now 60.1°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.02 | 1.00 |  |  |  |
| 47° to 48° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 48.0° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 53° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |

### Las Vegas: low on Sat Dec 26

Station KLAS: so far high 54.0°F, low 32.0°F, now 43.0°F at 20:56 local std (21 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 32.0° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 37° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Minneapolis: low on Sat Dec 26

Station KMSP: so far high 37.0°F, low 23.0°F, now 30.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 25°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 11° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 12° to 13° | 0.00 / 0.01 | 1.00 |  |  |  |
| 14° to 15° | 0.00 / 0.01 | 1.00 |  |  |  |
| 16° to 17° | 0.00 / 0.01 | 1.00 |  |  |  |
| 18° to 19° | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° or above | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 23.0° |  |

### New Orleans: low on Sat Dec 26

Station KMSY: so far high 60.1°F, low 37.9°F, now 57.0°F at 22:53 local std (25 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.99 / 1.00 | 0.01 |  |  |  |
| 38° or above | 0.00 / 0.01 | 1.00 | LEANING | low 37.9° but within 1° of the next bracket down |  |

### Oklahoma City: low on Sat Dec 26

Station KOKC: so far high 55.0°F, low 37.9°F, now 41.0°F at 22:52 local std (23 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.02 | 1.00 |  |  |  |
| 36° to 37° | 0.01 / 0.02 | 0.99 |  |  |  |
| 38° to 39° | 0.98 / 0.99 | 0.02 | LEANING | low 37.9° but within 1° of the next bracket down |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |

### Phoenix: low on Sat Dec 26

Station KPHX: so far high 70.0°F, low 36.0°F, now 52.0°F at 21:51 local std (23 readings). NWS hourly says the rest of the day bottoms near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 31° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.99 / 1.00 | 0.01 | LEANING | low 36.0° but within 1° of the next bracket down |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 40° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### San Diego: low on Sat Dec 26

Station KSAN: so far high 72.0°F, low 43.0°F, now 55.0°F at 20:51 local std (21 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.02 | 1.00 |  |  |  |
| 43° to 44° | 0.98 / 1.00 | 0.02 | LEANING | low 43.0° but within 1° of the next bracket down |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |
| 47° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |

### San Antonio: low on Sat Dec 26

Station KSAT: so far high 73.9°F, low 44.1°F, now 55.0°F at 22:51 local std (25 readings). NWS hourly says the rest of the day bottoms near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° or above | 0.99 / 1.00 | 0.01 | LEANING | low 44.1° but within 1° of the next bracket down |  |

### Seattle: low on Sat Dec 26

Station KSEA: so far high 50.0°F, low 41.0°F, now 42.1°F at 20:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.05 / 0.14 | 0.95 |  |  |  |
| 40° to 41° | 0.89 / 0.96 | 0.11 |  |  |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 41.0° |  |

### San Francisco (SFO): low on Sat Dec 26

Station KSFO: so far high 60.1°F, low 51.1°F, now 52.0°F at 20:56 local std (30 readings). NWS hourly says the rest of the day bottoms near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.02 | 1.00 |  |  |  |
| 47° to 48° | 0.08 / 0.15 | 0.92 |  |  |  |
| 49° to 50° | 0.87 / 0.93 | 0.13 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |
