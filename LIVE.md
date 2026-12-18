# Live bracket tracker

_Updated 2026-12-18 05:20 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 78 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHAUS-26DEC18 | 6 | 0.98 | 0.92 | $-0.26 | $-1.23 |
| KXHIGHTDC-26DEC18 | 6 | 0.99 | 0.91 | $-0.31 | - |
| KXLOWTDAL-26DEC17 | 6 | 1.04 | 0.98 | $-0.46 | - |
| KXLOWTHOU-26DEC17 | 6 | 1.05 | 0.99 | $-0.57 | - |
| KXHIGHTEWR-26DEC18 | 6 | 1.03 | 0.96 | $-0.66 | - |
| KXHIGHTSFO-26DEC18 | 6 | 1.02 | 0.93 | $-0.72 | - |
| KXHIGHNY-26DEC18 | 6 | 1.04 | 0.97 | $-0.74 | - |
| KXHIGHLAX-26DEC18 | 6 | 1.03 | 0.97 | $-0.75 | - |
| KXHIGHTOKC-26DEC18 | 6 | 1.04 | 0.96 | $-0.76 | - |
| KXHIGHTHOU-26DEC18 | 6 | 1.05 | 0.96 | $-0.96 | $-0.82 |
| KXHIGHTLV-26DEC18 | 6 | 1.05 | 0.95 | $-0.88 | - |
| KXHIGHTMIN-26DEC18 | 6 | 1.04 | 0.91 | $-0.88 | - |
| KXHIGHTATL-26DEC18 | 6 | 1.04 | 0.93 | $-0.91 | - |
| KXHIGHTDAL-26DEC18 | 6 | 1.05 | 0.98 | $-0.94 | - |
| KXHIGHTBOS-26DEC18 | 6 | 1.06 | 1.00 | $-0.97 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Thu Dec 17

Station KAUS: so far high 62.1°F, low 36.0°F, now 36.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 61° to 62° | 0.99 / 1.00 | 0.01 | LEANING | high 62.1° but within 1° of the next bracket up |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Thu Dec 17

Station KMDW: so far high 34.0°F, low 30.9°F, now 34.0°F at 22:53 local std (39 readings). NWS hourly says the rest of the day peaks near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 34.0° |  |
| 34° to 35° | 0.99 / 1.00 | 0.01 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Thu Dec 17

Station KDEN: so far high 53.1°F, low 19.0°F, now 28.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 27°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 53.1° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | high already 53.1° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | high already 53.1° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | high already 53.1° |  |
| 53° to 54° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 53.1° |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Thu Dec 17

Station KLAX: so far high 75.9°F, low 52.0°F, now 60.1°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 61°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 71° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 | DEAD | high already 75.9° |  |
| 74° to 75° | 0.00 / 0.01 | 1.00 |  |  |  |
| 76° to 77° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 75.9° |  |
| 78° to 79° | 0.00 / 0.01 | 1.00 |  |  |  |
| 80° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Thu Dec 17

Station KDFW: so far high 57.0°F, low 39.0°F, now 45.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 41°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 52° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 57.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Thu Dec 17

Station KHOU: so far high 64.0°F, low 45.0°F, now 51.1°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 63° to 64° | 0.99 / 1.00 | 0.01 | LEANING | high 64.0° but within 1° of the next bracket up |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Thu Dec 17

Station KLAS: so far high 59.0°F, low 37.9°F, now 46.9°F at 20:56 local std (21 readings). NWS hourly says the rest of the day peaks near 48°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 59.0° |  |
| 59° to 60° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 59.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Thu Dec 17

Station KMSP: so far high 35.1°F, low 21.9°F, now 21.9°F at 22:53 local std (34 readings). NWS hourly says the rest of the day peaks near 20°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 35.1° |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 | DEAD | high already 35.1° |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 | DEAD | high already 35.1° |  |
| 34° to 35° | 0.99 / 1.00 | 0.01 | LEANING | high 35.1° but within 1° of the next bracket up |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: high on Thu Dec 17

Station KMSY: so far high 64.0°F, low 45.0°F, now 45.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 58° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 63° to 64° | 0.99 / 1.00 | 0.01 | LEANING | high 64.0° but within 1° of the next bracket up |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Thu Dec 17

Station KOKC: so far high 52.0°F, low 32.0°F, now 33.1°F at 22:52 local std (23 readings). NWS hourly says the rest of the day peaks near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 48° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 52.0° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | high already 52.0° |  |
| 51° to 52° | 0.99 / 1.00 | 0.01 | LEANING | high 52.0° but within 1° of the next bracket up |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Thu Dec 17

Station KPHX: so far high 73.0°F, low 44.1°F, now 55.9°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 54°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 68° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 73° to 74° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 73.0° |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Thu Dec 17

Station KSAN: so far high 73.0°F, low 45.0°F, now 55.9°F at 20:51 local std (21 readings). NWS hourly says the rest of the day peaks near 59°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 70° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 | DEAD | high already 73.0° |  |
| 73° to 74° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 73.0° |  |
| 75° to 76° | 0.00 / 0.01 | 1.00 |  |  |  |
| 77° to 78° | 0.00 / 0.01 | 1.00 |  |  |  |
| 79° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Thu Dec 17

Station KSAT: so far high 64.9°F, low 39.9°F, now 43.0°F at 22:51 local std (23 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 60° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° to 66° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 64.9° |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Thu Dec 17

Station KSEA: so far high 48.0°F, low 43.0°F, now 46.9°F at 20:53 local std (24 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 47° to 48° | 0.06 / 0.12 | 0.94 |  |  |  |
| 49° to 50° | 0.80 / 0.89 | 0.20 |  |  |  |
| 51° to 52° | 0.05 / 0.09 | 0.95 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Thu Dec 17

Station KSFO: so far high 60.1°F, low 48.0°F, now 54.0°F at 20:56 local std (26 readings). NWS hourly says the rest of the day peaks near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 56° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | high already 60.1° |  |
| 59° to 60° | 0.99 / 1.00 | 0.01 | LEANING | high 60.1° but within 1° of the next bracket up |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° to 64° | 0.00 / 0.01 | 1.00 |  |  |  |
| 65° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Austin (Bergstrom): low on Thu Dec 17

Station KAUS: so far high 62.1°F, low 36.0°F, now 36.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 32° or below | 0.10 / 0.20 | 0.90 |  |  |  |
| 33° to 34° | 0.81 / 0.88 | 0.19 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |
| 41° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Chicago (Midway): low on Thu Dec 17

Station KMDW: so far high 34.0°F, low 30.9°F, now 34.0°F at 22:53 local std (39 readings). NWS hourly says the rest of the day bottoms near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 22° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.02 | 1.00 |  |  |  |
| 31° or above | 0.98 / 1.00 | 0.02 | LEANING | low 30.9° but within 1° of the next bracket down |  |

### Dallas (DFW): low on Thu Dec 17

Station KDFW: so far high 57.0°F, low 39.0°F, now 45.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.98 / 0.99 | 0.02 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.0° |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.0° |  |

### Denver: low on Thu Dec 17

Station KDEN: so far high 53.1°F, low 19.0°F, now 28.0°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 26°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 17° or below | 0.00 / 0.03 | 1.00 |  |  |  |
| 18° to 19° | 0.97 / 1.00 | 0.03 | LIKELY | past low, low 19.0° |  |
| 20° to 21° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.0° |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.0° |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 | DEAD | low already 19.0° |  |
| 26° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 19.0° |  |

### Houston (Hobby): low on Thu Dec 17

Station KHOU: so far high 64.0°F, low 45.0°F, now 51.1°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 |  |  |  |
| 43° to 44° | 0.01 / 0.02 | 0.99 |  |  |  |
| 45° to 46° | 0.98 / 0.99 | 0.02 | LEANING | low 45.0° but within 1° of the next bracket down |  |
| 47° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |

### Los Angeles (LAX): low on Thu Dec 17

Station KLAX: so far high 75.9°F, low 52.0°F, now 60.1°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 57°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.03 | 1.00 |  |  |  |
| 52° to 53° | 0.99 / 1.00 | 0.01 | LEANING | low 52.0° but within 1° of the next bracket down |  |
| 54° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 52.0° |  |

### Las Vegas: low on Thu Dec 17

Station KLAS: so far high 59.0°F, low 37.9°F, now 46.9°F at 20:56 local std (21 readings). NWS hourly says the rest of the day bottoms near 47°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.99 / 1.00 | 0.01 | LEANING | low 37.9° but within 1° of the next bracket down |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.9° |  |

### Minneapolis: low on Thu Dec 17

Station KMSP: so far high 35.1°F, low 21.9°F, now 21.9°F at 22:53 local std (34 readings). NWS hourly says the rest of the day bottoms near 20°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 16° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 17° to 18° | 0.00 / 0.03 | 1.00 |  |  |  |
| 19° to 20° | 0.16 / 0.54 | 0.84 |  |  |  |
| 21° to 22° | 0.48 / 0.78 | 0.52 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.9° |  |
| 25° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 21.9° |  |

### New Orleans: low on Thu Dec 17

Station KMSY: so far high 64.0°F, low 45.0°F, now 45.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 40° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.00 / 0.02 | 1.00 |  |  |  |
| 43° to 44° | 0.30 / 0.53 | 0.70 |  |  |  |
| 45° to 46° | 0.43 / 0.68 | 0.57 |  |  |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |
| 49° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |

### Oklahoma City: low on Thu Dec 17

Station KOKC: so far high 52.0°F, low 32.0°F, now 33.1°F at 22:52 local std (23 readings). NWS hourly says the rest of the day bottoms near 37°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 25° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.02 | 1.00 |  |  |  |
| 28° to 29° | 0.03 / 0.12 | 0.97 |  |  |  |
| 30° to 31° | 0.88 / 0.91 | 0.12 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Phoenix: low on Thu Dec 17

Station KPHX: so far high 73.0°F, low 44.1°F, now 55.9°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.02 | 1.00 |  |  |  |
| 44° to 45° | 0.98 / 1.00 | 0.02 | LEANING | low 44.1° but within 1° of the next bracket down |  |
| 46° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |

### San Diego: low on Thu Dec 17

Station KSAN: so far high 73.0°F, low 45.0°F, now 55.9°F at 20:51 local std (21 readings). NWS hourly says the rest of the day bottoms near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 45.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |
| 52° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 45.0° |  |

### San Antonio: low on Thu Dec 17

Station KSAT: so far high 64.9°F, low 39.9°F, now 43.0°F at 22:51 local std (23 readings). NWS hourly says the rest of the day bottoms near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 34° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 35° to 36° | 0.00 / 0.01 | 1.00 |  |  |  |
| 37° to 38° | 0.00 / 0.02 | 1.00 |  |  |  |
| 39° to 40° | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 39.9° |  |
| 41° to 42° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |
| 43° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.9° |  |

### Seattle: low on Thu Dec 17

Station KSEA: so far high 48.0°F, low 43.0°F, now 46.9°F at 20:53 local std (24 readings). NWS hourly says the rest of the day bottoms near 49°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.02 | 1.00 |  |  |  |
| 42° to 43° | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 43.0° |  |
| 44° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |

### San Francisco (SFO): low on Thu Dec 17

Station KSFO: so far high 60.1°F, low 48.0°F, now 54.0°F at 20:56 local std (26 readings). NWS hourly says the rest of the day bottoms near 50°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.98 / 1.00 | 0.02 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | LEANING | low 48.0° but within 1° of the next bracket down |  |
| 50° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
