# Live bracket tracker

_Updated 2026-12-25 04:57 UTC. DEAD = can no longer win. LOCKED = already won. LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._


## Bracket-sum check

Exactly one bracket in each city/day pays $1. If buying YES on all of them costs under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the current asks; the public feed doesn't show how many contracts are available at them.


Checked 96 complete ladders. Locked-in profit available on 0.

| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| KXHIGHAUS-26DEC25 | 6 | 1.02 | 0.95 | $-0.58 | - |
| KXHIGHTPHX-26DEC25 | 6 | 1.02 | 0.93 | $-0.63 | - |
| KXLOWTPHIL-26DEC24 | 6 | 1.06 | 0.91 | $-0.69 | - |
| KXLOWTSEA-26DEC24 | 6 | 1.06 | 0.98 | $-0.71 | - |
| KXLOWTMIN-26DEC24 | 6 | 1.05 | 0.89 | $-0.73 | - |
| KXHIGHLAX-26DEC25 | 6 | 1.05 | 0.98 | $-0.75 | - |
| KXHIGHTSFO-26DEC25 | 6 | 1.03 | 0.90 | $-0.76 | - |
| KXHIGHTDAL-26DEC25 | 6 | 1.04 | 0.96 | $-0.78 | - |
| KXHIGHTBOS-26DEC25 | 6 | 1.03 | 0.95 | $-0.80 | - |
| KXHIGHTLV-26DEC25 | 6 | 1.05 | 0.90 | $-0.96 | - |
| KXHIGHTSAN-26DEC25 | 6 | 1.06 | 0.92 | $-0.97 | - |
| KXHIGHNY-26DEC25 | 6 | 1.05 | 0.95 | $-0.98 | - |
| KXLOWTMIA-26DEC25 | 6 | 1.08 | 0.95 | $-1.35 | $-1.01 |
| KXHIGHTATL-26DEC25 | 6 | 1.06 | 0.98 | $-1.02 | - |
| KXLOWTEWR-26DEC24 | 6 | 1.09 | 0.85 | $-1.05 | - |

## Today's brackets vs observations

### Austin (Bergstrom): high on Thu Dec 24

Station KAUS: so far high 55.0°F, low 27.0°F, now 28.9°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 53° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 55.0° |  |
| 54° to 55° | 0.99 / 1.00 | 0.01 | LEANING | high 55.0° but within 1° of the next bracket up |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 |  |  |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 |  |  |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 |  |  |  |
| 62° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Chicago (Midway): high on Thu Dec 24

Station KMDW: so far high 26.1°F, low 21.0°F, now 21.0°F at 22:53 local std (31 readings). NWS hourly says the rest of the day peaks near 23°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 26.1° |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Denver: high on Thu Dec 24

Station KDEN: so far high 44.1°F, low 9.0°F, now 35.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day peaks near 32°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | high already 44.1° |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 44.1° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Los Angeles (LAX): high on Thu Dec 24

Station KLAX: so far high 66.9°F, low 44.1°F, now 57.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day peaks near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 63° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.9° |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.9° |  |
| 66° to 67° | 0.99 / 1.00 | 0.01 | LEANING | high 66.9° but within 1° of the next bracket up |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Miami: high on Thu Dec 24

Station KMIA: so far high 87.1°F, low 64.9°F, now 64.9°F at 23:53 local std (26 readings). NWS hourly says the rest of the day peaks near 73°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 80° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 87.1° |  |
| 81° to 82° | 0.00 / 0.01 | 1.00 | DEAD | high already 87.1° |  |
| 83° to 84° | 0.00 / 0.01 | 1.00 | DEAD | high already 87.1° |  |
| 85° to 86° | 0.00 / 0.01 | 1.00 | DEAD | high already 87.1° |  |
| 87° to 88° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 87.1° |  |
| 89° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New York (Central Park): high on Thu Dec 24

Station KNYC: so far high 64.9°F, low 57.9°F, now 57.9°F at 23:51 local std (66 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 61° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 64° to 65° | 0.99 / 1.00 | 0.01 | LEANING | high 64.9° but within 1° of the next bracket up |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Philadelphia: high on Thu Dec 24

Station KPHL: so far high 66.9°F, low 48.0°F, now 48.0°F at 23:54 local std (67 readings). NWS hourly says the rest of the day peaks near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 64° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.9° |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 66.9° |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° to 72° | 0.00 / 0.01 | 1.00 |  |  |  |
| 73° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: high on Thu Dec 24

Station KATL: so far high 64.0°F, low 32.0°F, now 32.0°F at 23:52 local std (34 readings). NWS hourly says the rest of the day peaks near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 62° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.0° |  |
| 63° to 64° | 0.99 / 1.00 | 0.01 | LEANING | high 64.0° but within 1° of the next bracket up |  |
| 65° to 66° | 0.00 / 0.01 | 1.00 |  |  |  |
| 67° to 68° | 0.00 / 0.01 | 1.00 |  |  |  |
| 69° to 70° | 0.00 / 0.01 | 1.00 |  |  |  |
| 71° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Boston: high on Thu Dec 24

Station KBOS: so far high 62.1°F, low 51.1°F, now 60.1°F at 23:54 local std (41 readings). NWS hourly says the rest of the day peaks near 62°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 59° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | high already 62.1° |  |
| 62° to 63° | 0.99 / 1.00 | 0.01 |  |  |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 |  |  |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Dallas (DFW): high on Thu Dec 24

Station KDFW: so far high 46.0°F, low 28.9°F, now 37.0°F at 22:53 local std (22 readings). NWS hourly says the rest of the day peaks near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.99 / 1.00 | 0.01 | LEANING | high 46.0° but within 1° of the next bracket up |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Washington (DCA): high on Thu Dec 24

Station KDCA: so far high 68.0°F, low 42.1°F, now 42.1°F at 23:52 local std (51 readings). NWS hourly says the rest of the day peaks near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 65° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 68.0° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 | DEAD | high already 68.0° |  |
| 68° to 69° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 68.0° |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 |  |  |  |
| 74° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Newark: high on Thu Dec 24

Station KEWR: so far high 66.0°F, low 55.0°F, now 55.0°F at 23:51 local std (38 readings). NWS hourly says the rest of the day peaks near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 63° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.0° |  |
| 66° to 67° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 66.0° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Houston (Hobby): high on Thu Dec 24

Station KHOU: so far high 51.1°F, low 36.0°F, now 39.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 35°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 48° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 51° to 52° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 51.1° |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 |  |  |  |
| 57° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Las Vegas: high on Thu Dec 24

Station KLAS: so far high 46.0°F, low 30.0°F, now 42.1°F at 19:56 local std (20 readings). NWS hourly says the rest of the day peaks near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 46.0° |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 46.0° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° to 53° | 0.00 / 0.01 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Minneapolis: high on Thu Dec 24

Station KMSP: so far high 16.0°F, low 10.9°F, now 12.0°F at 22:53 local std (54 readings). NWS hourly says the rest of the day peaks near 11°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 16° or below | 0.99 / 1.00 | 0.01 | LEANING | high 16.0° but within 1° of the next bracket up |  |
| 17° to 18° | 0.00 / 0.01 | 1.00 |  |  |  |
| 19° to 20° | 0.00 / 0.01 | 1.00 |  |  |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 |  |  |  |
| 25° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### New Orleans: high on Thu Dec 24

Station KMSY: so far high 51.1°F, low 41.0°F, now 41.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day peaks near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 45° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | high already 51.1° |  |
| 50° to 51° | 0.99 / 1.00 | 0.01 | LEANING | high 51.1° but within 1° of the next bracket up |  |
| 52° to 53° | 0.00 / 0.13 | 1.00 |  |  |  |
| 54° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Oklahoma City: high on Thu Dec 24

Station KOKC: so far high 42.1°F, low 18.0°F, now 21.9°F at 22:52 local std (25 readings). NWS hourly says the rest of the day peaks near 30°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 41° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 42.1° |  |
| 42° to 43° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 42.1° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 |  |  |  |
| 50° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Phoenix: high on Thu Dec 24

Station KPHX: so far high 57.0°F, low 36.0°F, now 45.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day peaks near 44°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.0° |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 57.0° |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Diego: high on Thu Dec 24

Station KSAN: so far high 64.9°F, low 37.0°F, now 51.1°F at 20:51 local std (21 readings). NWS hourly says the rest of the day peaks near 55°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 63° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 64.9° |  |
| 64° to 65° | 0.99 / 1.00 | 0.01 | LEANING | high 64.9° but within 1° of the next bracket up |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 |  |  |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Antonio: high on Thu Dec 24

Station KSAT: so far high 57.9°F, low 28.0°F, now 34.0°F at 22:51 local std (24 readings). NWS hourly says the rest of the day peaks near 38°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 54° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 57.9° |  |
| 55° to 56° | 0.00 / 0.01 | 1.00 | DEAD | high already 57.9° |  |
| 57° to 58° | 0.99 / 1.00 | 0.01 | LEANING | high 57.9° but within 1° of the next bracket up |  |
| 59° to 60° | 0.00 / 0.01 | 1.00 |  |  |  |
| 61° to 62° | 0.00 / 0.01 | 1.00 |  |  |  |
| 63° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Louisville: high on Thu Dec 24

Station KSDF: so far high 39.9°F, low 28.9°F, now 30.9°F at 22:56 local std (32 readings). NWS hourly says the rest of the day peaks near 30°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 46° or below | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 39.9° |  |
| 47° to 48° | 0.00 / 0.01 | 1.00 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Seattle: high on Thu Dec 24

Station KSEA: so far high 48.0°F, low 39.0°F, now 39.0°F at 20:53 local std (32 readings). NWS hourly says the rest of the day peaks near 43°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | high already 48.0° |  |
| 48° to 49° | 0.99 / 1.00 | 0.01 | LIKELY | past peak, high 48.0° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 |  |  |  |
| 52° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### San Francisco (SFO): high on Thu Dec 24

Station KSFO: so far high 55.9°F, low 43.0°F, now 55.0°F at 19:56 local std (20 readings). NWS hourly says the rest of the day peaks near 53°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 55° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 56° to 57° | 0.84 / 0.89 | 0.16 |  |  |  |
| 58° to 59° | 0.11 / 0.17 | 0.89 |  |  |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 |  |  |  |
| 62° to 63° | 0.00 / 0.01 | 1.00 |  |  |  |
| 64° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Trenton: high on Thu Dec 24

Station KTTN: so far high 66.9°F, low 46.9°F, now 46.9°F at 23:53 local std (58 readings). NWS hourly says the rest of the day peaks near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 63° or below | 0.00 / 0.01 | 1.00 | DEAD | high already 66.9° |  |
| 64° to 65° | 0.00 / 0.01 | 1.00 | DEAD | high already 66.9° |  |
| 66° to 67° | 0.99 / 1.00 | 0.01 | LEANING | high 66.9° but within 1° of the next bracket up |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 |  |  |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 |  |  |  |
| 72° or above | 0.00 / 0.01 | 1.00 |  |  |  |

### Atlanta: low on Thu Dec 24

Station KATL: so far high 64.0°F, low 32.0°F, now 32.0°F at 23:52 local std (34 readings). NWS hourly says the rest of the day bottoms near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 26° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.01 | 1.00 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 |  |  |  |
| 31° to 32° | 0.99 / 1.00 | 0.01 |  |  |  |
| 33° to 34° | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |
| 35° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 32.0° |  |

### Austin (Bergstrom): low on Thu Dec 24

Station KAUS: so far high 55.0°F, low 27.0°F, now 28.9°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 22° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 23° to 24° | 0.01 / 0.03 | 0.99 |  |  |  |
| 25° to 26° | 0.16 / 0.23 | 0.84 |  |  |  |
| 27° to 28° | 0.76 / 0.83 | 0.24 |  |  |  |
| 29° to 30° | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |
| 31° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 27.0° |  |

### Boston: low on Thu Dec 24

Station KBOS: so far high 62.1°F, low 51.1°F, now 60.1°F at 23:54 local std (41 readings). NWS hourly says the rest of the day bottoms near 62°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 53° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 51.1° |  |
| 54° to 55° | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |
| 56° to 57° | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |
| 58° to 59° | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |
| 60° to 61° | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |
| 62° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 51.1° |  |

### Chicago (Midway): low on Thu Dec 24

Station KMDW: so far high 26.1°F, low 21.0°F, now 21.0°F at 22:53 local std (31 readings). NWS hourly says the rest of the day bottoms near 23°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 17° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 18° to 19° | 0.02 / 0.09 | 0.98 |  |  |  |
| 20° to 21° | 0.96 / 0.97 | 0.04 |  |  |  |
| 22° to 23° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |
| 26° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 21.0° |  |

### Dallas (DFW): low on Thu Dec 24

Station KDFW: so far high 46.0°F, low 28.9°F, now 37.0°F at 22:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 33°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 22° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 23° to 24° | 0.00 / 0.02 | 1.00 |  |  |  |
| 25° to 26° | 0.00 / 0.01 | 1.00 |  |  |  |
| 27° to 28° | 0.00 / 0.02 | 1.00 |  |  |  |
| 29° to 30° | 0.98 / 1.00 | 0.02 | LEANING | low 28.9° but within 1° of the next bracket down |  |
| 31° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |

### Washington (DCA): low on Thu Dec 24

Station KDCA: so far high 68.0°F, low 42.1°F, now 42.1°F at 23:52 local std (51 readings). NWS hourly says the rest of the day bottoms near 46°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 38° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 39° to 40° | 0.00 / 0.01 | 1.00 |  |  |  |
| 41° to 42° | 0.99 / 1.00 | 0.01 |  |  |  |
| 43° to 44° | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.00 / 0.01 | 1.00 | DEAD | low already 42.1° |  |
| 47° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 42.1° |  |

### Denver: low on Thu Dec 24

Station KDEN: so far high 44.1°F, low 9.0°F, now 35.1°F at 21:53 local std (22 readings). NWS hourly says the rest of the day bottoms near 30°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 4° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 5° to 6° | 0.00 / 0.01 | 1.00 |  |  |  |
| 7° to 8° | 0.00 / 0.01 | 1.00 |  |  |  |
| 9° to 10° | 0.99 / 1.00 | 0.01 | LEANING | low 9.0° but within 1° of the next bracket down |  |
| 11° to 12° | 0.00 / 0.01 | 1.00 | DEAD | low already 9.0° |  |
| 13° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 9.0° |  |

### Newark: low on Thu Dec 24

Station KEWR: so far high 66.0°F, low 55.0°F, now 55.0°F at 23:51 local std (38 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.05 / 0.11 | 0.95 |  |  |  |
| 55° to 56° | 0.80 / 0.94 | 0.20 |  |  |  |
| 57° to 58° | 0.00 / 0.01 | 1.00 | DEAD | low already 55.0° |  |
| 59° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 55.0° |  |

### Houston (Hobby): low on Thu Dec 24

Station KHOU: so far high 51.1°F, low 36.0°F, now 39.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 34°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.02 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.02 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.03 | 1.00 |  |  |  |
| 34° to 35° | 0.09 / 0.14 | 0.91 |  |  |  |
| 36° to 37° | 0.74 / 0.86 | 0.26 |  |  |  |
| 38° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 36.0° |  |

### Los Angeles (LAX): low on Thu Dec 24

Station KLAX: so far high 66.9°F, low 44.1°F, now 57.0°F at 20:53 local std (21 readings). NWS hourly says the rest of the day bottoms near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 37° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 |  |  |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.99 / 1.00 | 0.01 | LEANING | low 44.1° but within 1° of the next bracket down |  |
| 46° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 44.1° |  |

### Las Vegas: low on Thu Dec 24

Station KLAS: so far high 46.0°F, low 30.0°F, now 42.1°F at 19:56 local std (20 readings). NWS hourly says the rest of the day bottoms near 40°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 23° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.99 / 1.00 | 0.01 | LEANING | low 30.0° but within 1° of the next bracket down |  |
| 32° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 30.0° |  |

### Miami: low on Thu Dec 24

Station KMIA: so far high 87.1°F, low 64.9°F, now 64.9°F at 23:53 local std (26 readings). NWS hourly says the rest of the day bottoms near 73°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 65° or below | 0.99 / 1.00 | 0.01 | LOCKED | low already 64.9° |  |
| 66° to 67° | 0.00 / 0.01 | 1.00 | DEAD | low already 64.9° |  |
| 68° to 69° | 0.00 / 0.01 | 1.00 | DEAD | low already 64.9° |  |
| 70° to 71° | 0.00 / 0.01 | 1.00 | DEAD | low already 64.9° |  |
| 72° to 73° | 0.00 / 0.01 | 1.00 | DEAD | low already 64.9° |  |
| 74° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 64.9° |  |

### Minneapolis: low on Thu Dec 24

Station KMSP: so far high 16.0°F, low 10.9°F, now 12.0°F at 22:53 local std (54 readings). NWS hourly says the rest of the day bottoms near 11°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 6° or below | 0.01 / 0.03 | 0.99 |  |  |  |
| 7° to 8° | 0.06 / 0.13 | 0.94 |  |  |  |
| 9° to 10° | 0.82 / 0.86 | 0.18 |  |  |  |
| 11° to 12° | 0.00 / 0.01 | 1.00 |  |  |  |
| 13° to 14° | 0.00 / 0.01 | 1.00 | DEAD | low already 10.9° |  |
| 15° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 10.9° |  |

### New Orleans: low on Thu Dec 24

Station KMSY: so far high 51.1°F, low 41.0°F, now 41.0°F at 22:53 local std (23 readings). NWS hourly says the rest of the day bottoms near 39°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 29° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.03 | 1.00 |  |  |  |
| 36° to 37° | 0.03 / 0.07 | 0.97 |  |  |  |
| 38° or above | 0.94 / 0.99 | 0.06 |  |  |  |

### New York (Central Park): low on Thu Dec 24

Station KNYC: so far high 64.9°F, low 57.9°F, now 57.9°F at 23:51 local std (66 readings). NWS hourly says the rest of the day bottoms near 56°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 50° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 |  |  |  |
| 53° to 54° | 0.00 / 0.01 | 1.00 |  |  |  |
| 55° to 56° | 0.05 / 0.16 | 0.95 |  |  |  |
| 57° to 58° | 0.83 / 0.92 | 0.17 |  |  |  |
| 59° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 57.9° |  |

### Oklahoma City: low on Thu Dec 24

Station KOKC: so far high 42.1°F, low 18.0°F, now 21.9°F at 22:52 local std (25 readings). NWS hourly says the rest of the day bottoms near 30°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 16° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 17° to 18° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 18.0° |  |
| 19° to 20° | 0.00 / 0.01 | 1.00 | DEAD | low already 18.0° |  |
| 21° to 22° | 0.00 / 0.01 | 1.00 | DEAD | low already 18.0° |  |
| 23° to 24° | 0.00 / 0.01 | 1.00 | DEAD | low already 18.0° |  |
| 25° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 18.0° |  |

### Philadelphia: low on Thu Dec 24

Station KPHL: so far high 66.9°F, low 48.0°F, now 48.0°F at 23:54 local std (67 readings). NWS hourly says the rest of the day bottoms near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 44° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 45° to 46° | 0.01 / 0.04 | 0.99 |  |  |  |
| 47° to 48° | 0.90 / 0.98 | 0.10 |  |  |  |
| 49° to 50° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 51° to 52° | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |
| 53° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 48.0° |  |

### Phoenix: low on Thu Dec 24

Station KPHX: so far high 57.0°F, low 36.0°F, now 45.0°F at 21:51 local std (22 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 27° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.00 / 0.01 | 1.00 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 |  |  |  |
| 32° to 33° | 0.00 / 0.02 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° or above | 0.98 / 1.00 | 0.02 | LEANING | low 36.0° but within 1° of the next bracket down |  |

### San Diego: low on Thu Dec 24

Station KSAN: so far high 64.9°F, low 37.0°F, now 51.1°F at 20:51 local std (21 readings). NWS hourly says the rest of the day bottoms near 51°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 33° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 34° to 35° | 0.00 / 0.01 | 1.00 |  |  |  |
| 36° to 37° | 0.98 / 1.00 | 0.02 | LIKELY | past low, low 37.0° |  |
| 38° to 39° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.0° |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 37.0° |  |
| 42° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 37.0° |  |

### San Antonio: low on Thu Dec 24

Station KSAT: so far high 57.9°F, low 28.0°F, now 34.0°F at 22:51 local std (24 readings). NWS hourly says the rest of the day bottoms near 36°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 23° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.02 | 1.00 |  |  |  |
| 28° to 29° | 0.98 / 1.00 | 0.02 | LEANING | low 28.0° but within 1° of the next bracket down |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |
| 32° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.0° |  |

### Louisville: low on Thu Dec 24

Station KSDF: so far high 39.9°F, low 28.9°F, now 30.9°F at 22:56 local std (32 readings). NWS hourly says the rest of the day bottoms near 30°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 23° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 24° to 25° | 0.00 / 0.01 | 1.00 |  |  |  |
| 26° to 27° | 0.00 / 0.01 | 1.00 |  |  |  |
| 28° to 29° | 0.99 / 1.00 | 0.01 |  |  |  |
| 30° to 31° | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |
| 32° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 28.9° |  |

### Seattle: low on Thu Dec 24

Station KSEA: so far high 48.0°F, low 39.0°F, now 39.0°F at 20:53 local std (32 readings). NWS hourly says the rest of the day bottoms near 42°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 35° or below | 0.03 / 0.04 | 0.97 |  |  |  |
| 36° to 37° | 0.00 / 0.02 | 1.00 |  |  |  |
| 38° to 39° | 0.95 / 0.97 | 0.05 |  |  |  |
| 40° to 41° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.0° |  |
| 42° to 43° | 0.00 / 0.01 | 1.00 | DEAD | low already 39.0° |  |
| 44° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 39.0° |  |

### San Francisco (SFO): low on Thu Dec 24

Station KSFO: so far high 55.9°F, low 43.0°F, now 55.0°F at 19:56 local std (20 readings). NWS hourly says the rest of the day bottoms near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 39° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 40° to 41° | 0.00 / 0.02 | 1.00 |  |  |  |
| 42° to 43° | 0.99 / 1.00 | 0.01 | LIKELY | past low, low 43.0° |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |
| 46° to 47° | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |
| 48° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 43.0° |  |

### Trenton: low on Thu Dec 24

Station KTTN: so far high 66.9°F, low 46.9°F, now 46.9°F at 23:53 local std (58 readings). NWS hourly says the rest of the day bottoms near 52°F.

| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |
| :--- | ---: | ---: | :--- | :--- | :--- |
| 43° or below | 0.00 / 0.01 | 1.00 |  |  |  |
| 44° to 45° | 0.00 / 0.01 | 1.00 |  |  |  |
| 46° to 47° | 0.99 / 1.00 | 0.01 |  |  |  |
| 48° to 49° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.9° |  |
| 50° to 51° | 0.00 / 0.01 | 1.00 | DEAD | low already 46.9° |  |
| 52° or above | 0.00 / 0.01 | 1.00 | DEAD | low already 46.9° |  |
