# Live bracket tracker

_Updated 2026-12-20 04:59 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 78 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHTHOU-26DEC20 | 6 | 1.00 | 0.90 | $-0.47 | - |
| KXHIGHTNOLA-26DEC20 | 6 | 1.00 | 0.88 | $-0.48 | - |
| KXHIGHTLV-26DEC20 | 6 | 1.01 | 0.91 | $-0.55 | - |
| KXHIGHMIA-26DEC20 | 6 | 1.02 | 0.94 | $-0.67 | - |
| KXHIGHTMIN-26DEC20 | 6 | 1.02 | 0.91 | $-0.69 | - |
| KXHIGHLAX-26DEC20 | 6 | 1.03 | 0.97 | $-0.73 | - |
| KXHIGHPHIL-26DEC20 | 6 | 1.03 | 0.94 | $-0.73 | - |
| KXHIGHTDAL-26DEC20 | 6 | 1.03 | 0.96 | $-0.74 | - |
| KXHIGHAUS-26DEC20 | 6 | 1.02 | 0.95 | $-0.75 | $-1.02 |
| KXHIGHNY-26DEC20 | 6 | 1.04 | 0.97 | $-0.75 | - |
| KXHIGHTSATX-26DEC20 | 6 | 1.02 | 0.89 | $-0.75 | $-1.59 |
| KXHIGHDEN-26DEC20 | 6 | 1.05 | 0.98 | $-0.85 | - |
| KXHIGHCHI-26DEC20 | 6 | 1.04 | 0.98 | $-0.87 | - |
| KXLOWTDAL-26DEC20 | 6 | 1.04 | 0.80 | $-0.88 | - |
| KXLOWTSFO-26DEC20 | 6 | 1.04 | 0.76 | $-0.88 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Sat Dec 19

Station KAUS: so far high 66.0°F, low 28.0°F, now 48.9°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 59° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 66° to 67° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 66.0° |  |
| 68° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Sat Dec 19

Station KMDW: so far high 41.0°F, low 21.9°F, now 41.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 41.0° |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | high already 41.0° |  |
| 40° to 41° | 0.89 / 0.97 | 0.11 |  |  |  |
| 42° to 43° | 0.03 / 0.10 | 0.97 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Sat Dec 19

Station KDEN: so far high 62.1°F, low 39.0°F, now 46.9°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LEANING | high 62.1° but within 1° of the next bracket up |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Sat Dec 19

Station KLAX: so far high 75.9°F, low 51.1°F, now 64.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 65°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 73° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° to 77° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 75.9° |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 |  |  |  |
| 80° to 81° | 0.00 / 0.01 | 1.00 |  |  |  |
| 82° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Sat Dec 19

Station KDFW: so far high 62.1°F, low 32.0°F, now 46.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LEANING | high 62.1° but within 1° of the next bracket up |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Sat Dec 19

Station KHOU: so far high 63.0°F, low 45.0°F, now 52.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 59° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | high already 63.0° |  |
| 62° to 63° | 0.99 / 1.00 | 0.01 | LEANING | high 63.0° but within 1° of the next bracket up |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 |  |  |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Sat Dec 19

Station KLAS: so far high 64.0°F, low 43.0°F, now 51.1°F at 20:56 local std (21 readings). NWS hourly says the rest of the day peaks near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 61° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 64° to 65° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 64.0° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Sat Dec 19

Station KMSP: so far high 43.0°F, low 23.0°F, now 37.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | high already 43.0° |  |
| 42° to 43° | 0.99 / 1.00 | 0.01 | LEANING | high 43.0° but within 1° of the next bracket up |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: high on Sat Dec 19

Station KMSY: so far high 55.0°F, low 44.1°F, now 44.1°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 55° to 56° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 55.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 |  |  |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Sat Dec 19

Station KOKC: so far high 59.0°F, low 25.0°F, now 43.0°F at 22:52 local std (23 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 59° to 60° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 59.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Sat Dec 19

Station KPHX: so far high 73.9°F, low 46.0°F, now 57.9°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 69° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.9° |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.9° |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° to 75° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 73.9° |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 |  |  |  |
| 78° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Sat Dec 19

Station KSAN: so far high 73.0°F, low 46.0°F, now 61.0°F at 20:51 local std (21 readings). NWS hourly says the rest of the day peaks near 61°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 71° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 72° to 73° | 0.99 / 1.00 | 0.01 | LEANING | high 73.0° but within 1° of the next bracket up |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° to 77° | 0.00 / 0.01 | 1.00 |  |  |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 |  |  |  |
| 80° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Sat Dec 19

Station KSAT: so far high 66.0°F, low 36.0°F, now 55.0°F at 22:51 local std (23 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 65° to 66° | 0.99 / 1.00 | 0.01 | LEANING | high 66.0° but within 1° of the next bracket up |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Sat Dec 19

Station KSEA: so far high 45.0°F, low 37.9°F, now 39.9°F at 20:53 local std (35 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | high already 45.0° |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LEANING | high 45.0° but within 1° of the next bracket up |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Sat Dec 19

Station KSFO: so far high 59.0°F, low 46.0°F, now 54.0°F at 20:56 local std (21 readings). NWS hourly says the rest of the day peaks near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 59° or below | 0.00 / 0.01 | 1.00 | LEANING | high 59.0° but within 1° of the next bracket up |  |
| 60° to 61° | 0.99 / 1.00 | 0.01 |  |  |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 |  |  |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 |  |  |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Austin (Bergstrom): low on Sat Dec 19

Station KAUS: so far high 66.0°F, low 28.0°F, now 48.9°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 28.0° |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 37° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |

### Chicago (Midway): low on Sat Dec 19

Station KMDW: so far high 41.0°F, low 21.9°F, now 41.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 16° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 17° to 18° | 0.00 / 0.01 | 1.00 |  |  |  |
| 19° to 20° | 0.00 / 0.01 | 1.00 |  |  |  |
| 21° to 22° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 21.9° |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.9° |  |
| 25° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 21.9° |  |

### Dallas (DFW): low on Sat Dec 19

Station KDFW: so far high 62.1°F, low 32.0°F, now 46.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 32.0° |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Denver: low on Sat Dec 19

Station KDEN: so far high 62.1°F, low 39.0°F, now 46.9°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 28° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.02 | 1.00 |  |  |  |
| 37° or above | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 39.0° |  |

### Houston (Hobby): low on Sat Dec 19

Station KHOU: so far high 63.0°F, low 45.0°F, now 52.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° or above | 0.99 / 1.00 | 0.01 | LEANING | low 45.0° but within 1° of the next bracket down |  |

### Los Angeles (LAX): low on Sat Dec 19

Station KLAX: so far high 75.9°F, low 51.1°F, now 64.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 60°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 47° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 51.1° |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |
| 56° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |

### Las Vegas: low on Sat Dec 19

Station KLAS: so far high 64.0°F, low 43.0°F, now 51.1°F at 20:56 local std (21 readings). NWS hourly says the rest of the day bottoms near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 43.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |
| 46° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |

### Minneapolis: low on Sat Dec 19

Station KMSP: so far high 43.0°F, low 23.0°F, now 37.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 15° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 16° to 17° | 0.00 / 0.01 | 1.00 |  |  |  |
| 18° to 19° | 0.00 / 0.01 | 1.00 |  |  |  |
| 20° to 21° | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 23.0° |  |
| 24° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 23.0° |  |

### New Orleans: low on Sat Dec 19

Station KMSY: so far high 55.0°F, low 44.1°F, now 44.1°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 36° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.02 | 1.00 |  |  |  |
| 39° to 40° | 0.03 / 0.08 | 0.97 |  |  |  |
| 41° to 42° | 0.61 / 0.81 | 0.39 |  |  |  |
| 43° to 44° | 0.16 / 0.28 | 0.84 |  |  |  |
| 45° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: low on Sat Dec 19

Station KOKC: so far high 59.0°F, low 25.0°F, now 43.0°F at 22:52 local std (23 readings). NWS hourly says the rest of the day bottoms near 45°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 21° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 25.0° |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |
| 30° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 25.0° |  |

### Phoenix: low on Sat Dec 19

Station KPHX: so far high 73.9°F, low 46.0°F, now 57.9°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 46.0° |  |
| 47° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |

### San Diego: low on Sat Dec 19

Station KSAN: so far high 73.0°F, low 46.0°F, now 61.0°F at 20:51 local std (21 readings). NWS hourly says the rest of the day bottoms near 58°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LEANING | low 46.0° but within 1° of the next bracket down |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |
| 52° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |

### San Antonio: low on Sat Dec 19

Station KSAT: so far high 66.0°F, low 36.0°F, now 55.0°F at 22:51 local std (23 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 30° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.00 / 0.01 | 1.00 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 36.0° |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 39° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Seattle: low on Sat Dec 19

Station KSEA: so far high 45.0°F, low 37.9°F, now 39.9°F at 20:53 local std (35 readings). NWS hourly says the rest of the day bottoms near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.06 / 0.12 | 0.94 |  |  |  |
| 38° to 39° | 0.89 / 0.94 | 0.11 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |

### San Francisco (SFO): low on Sat Dec 19

Station KSFO: so far high 59.0°F, low 46.0°F, now 54.0°F at 20:56 local std (21 readings). NWS hourly says the rest of the day bottoms near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LEANING | low 46.0° but within 1° of the next bracket down |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |
| 50° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 46.0° |  |
