# Kalshi weather paper-trading report
_Updated 2026-12-11 03:25 UTC. Paper trading only: no real orders. Each bet is 10 contracts at the ask, with Kalshi's taker fee._

**No settled bets yet.** Bets settle the morning after each market's day.

## Money in vs money out, by strategy

| Strategy | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending (at risk) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `market_favorite` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 14 ($80.51) |
| `market_safe_no` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 11 ($103.71) |
| `nws_edge` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 14 ($57.25) |
| `blend_edge` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 14 ($46.73) |
| `blend_obs_edge` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 14 ($46.73) |
| `blend_safe_no` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 1 ($9.44) |
| `live_dead_no` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 4 ($21.94) |
| `live_likely_yes` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 3 ($0.33) |

Money in = contract cost + fees. Money out = $1 per winning contract.

## By decision time

`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).

| Strategy / window | Settled bets | Won | Win % | Money in | Money out | Net | ROI | Pending |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `blend_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 14 ($46.73) |
| `blend_obs_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 14 ($46.73) |
| `blend_safe_no / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 1 ($9.44) |
| `live_dead_no / D0_live` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 4 ($21.94) |
| `live_likely_yes / D0_live` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 3 ($0.33) |
| `market_favorite / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 14 ($80.51) |
| `market_safe_no / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 11 ($103.71) |
| `nws_edge / D-1_evening` | 0 | 0 | - | $0.00 | $0.00 | $0.00 | - | 14 ($57.25) |

## Net by city

_Nothing settled yet._

## Why: who forecast the temperature best

Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.

_No settled days yet._

## Why: are the model's probabilities better than the market's?

Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.

_No settled days yet._

## Recent settled bets

_None yet._

## Open paper bets

| Day | City | High/low | Strategy | Window | Bucket | Side | Price | Model chance | In |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-12-10 | DEN | low | `live_likely_yes` | D0_live | 30° or above | YES | 0.01 | - | $0.11 |
| 2026-12-10 | EWR | low | `live_likely_yes` | D0_live | 35° to 36° | YES | 0.01 | - | $0.11 |
| 2026-12-10 | SEA | low | `live_dead_no` | D0_live | 36° or below | YES | 0.01 | 100% | $0.11 |
| 2026-12-10 | SEA | low | `live_dead_no` | D0_live | 39° to 40° | NO | 0.78 | 100% | $7.93 |
| 2026-12-10 | SEA | low | `live_dead_no` | D0_live | 41° to 42° | NO | 0.41 | 100% | $4.27 |
| 2026-12-10 | SEA | low | `live_dead_no` | D0_live | 43° to 44° | NO | 0.96 | 100% | $9.63 |
| 2026-12-10 | SFO | low | `live_likely_yes` | D0_live | 48° to 49° | YES | 0.01 | - | $0.11 |
| 2026-12-11 | DEN | high | `blend_edge` | D-1_evening | 63° or above | NO | 0.62 | 93% | $6.37 |
| 2026-12-11 | DEN | low | `blend_edge` | D-1_evening | 33° or above | YES | 0.06 | 42% | $0.64 |
| 2026-12-11 | DEN | high | `blend_obs_edge` | D-1_evening | 63° or above | NO | 0.62 | 93% | $6.37 |
| 2026-12-11 | DEN | low | `blend_obs_edge` | D-1_evening | 33° or above | YES | 0.06 | 42% | $0.64 |
| 2026-12-11 | DEN | low | `blend_safe_no` | D-1_evening | 25° to 26° | NO | 0.94 | 97% | $9.44 |
| 2026-12-11 | DEN | high | `market_favorite` | D-1_evening | 61° to 62° | YES | 0.45 | - | $4.68 |
| 2026-12-11 | DEN | low | `market_favorite` | D-1_evening | 29° to 30° | YES | 0.34 | - | $3.56 |
| 2026-12-11 | DEN | high | `market_safe_no` | D-1_evening | 57° to 58° | NO | 0.91 | - | $9.16 |
| 2026-12-11 | DEN | low | `market_safe_no` | D-1_evening | 25° to 26° | NO | 0.94 | - | $9.44 |
| 2026-12-11 | DEN | low | `market_safe_no` | D-1_evening | 33° or above | NO | 0.97 | - | $9.73 |
| 2026-12-11 | DEN | high | `nws_edge` | D-1_evening | 63° or above | NO | 0.62 | 88% | $6.37 |
| 2026-12-11 | DEN | low | `nws_edge` | D-1_evening | 33° or above | YES | 0.06 | 43% | $0.64 |
| 2026-12-11 | LAS | high | `blend_edge` | D-1_evening | 58° to 59° | NO | 0.36 | 74% | $3.77 |
| 2026-12-11 | LAS | low | `blend_edge` | D-1_evening | 36° or below | YES | 0.02 | 34% | $0.22 |
| 2026-12-11 | LAS | high | `blend_obs_edge` | D-1_evening | 58° to 59° | NO | 0.36 | 74% | $3.77 |
| 2026-12-11 | LAS | low | `blend_obs_edge` | D-1_evening | 36° or below | YES | 0.02 | 34% | $0.22 |
| 2026-12-11 | LAS | high | `market_favorite` | D-1_evening | 58° to 59° | YES | 0.65 | - | $6.66 |
| 2026-12-11 | LAS | low | `market_favorite` | D-1_evening | 41° to 42° | YES | 0.53 | - | $5.48 |
| 2026-12-11 | LAS | low | `market_safe_no` | D-1_evening | 43° to 44° | NO | 0.97 | - | $9.73 |
| 2026-12-11 | LAS | high | `nws_edge` | D-1_evening | 58° to 59° | NO | 0.36 | 74% | $3.77 |
| 2026-12-11 | LAS | low | `nws_edge` | D-1_evening | 39° to 40° | NO | 0.53 | 86% | $5.48 |
| 2026-12-11 | LAX | high | `blend_edge` | D-1_evening | 68° or below | YES | 0.03 | 25% | $0.33 |
| 2026-12-11 | LAX | low | `blend_edge` | D-1_evening | 46° or below | YES | 0.01 | 36% | $0.11 |
| 2026-12-11 | LAX | high | `blend_obs_edge` | D-1_evening | 68° or below | YES | 0.03 | 25% | $0.33 |
| 2026-12-11 | LAX | low | `blend_obs_edge` | D-1_evening | 46° or below | YES | 0.01 | 36% | $0.11 |
| 2026-12-11 | LAX | high | `market_favorite` | D-1_evening | 71° to 72° | YES | 0.48 | - | $4.98 |
| 2026-12-11 | LAX | low | `market_favorite` | D-1_evening | 51° to 52° | YES | 0.46 | - | $4.78 |
| 2026-12-11 | LAX | high | `market_safe_no` | D-1_evening | 73° to 74° | NO | 0.92 | - | $9.26 |
| 2026-12-11 | LAX | low | `market_safe_no` | D-1_evening | 53° to 54° | NO | 0.92 | - | $9.26 |
| 2026-12-11 | LAX | high | `nws_edge` | D-1_evening | 71° to 72° | NO | 0.53 | 74% | $5.48 |
| 2026-12-11 | LAX | low | `nws_edge` | D-1_evening | 55° or above | YES | 0.02 | 20% | $0.22 |
| 2026-12-11 | PHX | high | `blend_edge` | D-1_evening | 71° to 72° | NO | 0.25 | 74% | $2.64 |
| 2026-12-11 | PHX | low | `blend_edge` | D-1_evening | 47° or above | NO | 0.16 | 72% | $1.70 |
| 2026-12-11 | PHX | high | `blend_obs_edge` | D-1_evening | 71° to 72° | NO | 0.25 | 74% | $2.64 |
| 2026-12-11 | PHX | low | `blend_obs_edge` | D-1_evening | 47° or above | NO | 0.16 | 72% | $1.70 |
| 2026-12-11 | PHX | high | `market_favorite` | D-1_evening | 71° to 72° | YES | 0.76 | - | $7.73 |
| 2026-12-11 | PHX | low | `market_favorite` | D-1_evening | 47° or above | YES | 0.85 | - | $8.59 |
| 2026-12-11 | PHX | high | `market_safe_no` | D-1_evening | 69° to 70° | NO | 0.95 | - | $9.54 |
| 2026-12-11 | PHX | high | `nws_edge` | D-1_evening | 71° to 72° | NO | 0.25 | 74% | $2.64 |
| 2026-12-11 | PHX | low | `nws_edge` | D-1_evening | 47° or above | NO | 0.16 | 57% | $1.70 |
| 2026-12-11 | SAN | high | `blend_edge` | D-1_evening | 69° to 70° | NO | 0.57 | 79% | $5.88 |
| 2026-12-11 | SAN | low | `blend_edge` | D-1_evening | 47° to 48° | NO | 0.63 | 88% | $6.47 |
| 2026-12-11 | SAN | high | `blend_obs_edge` | D-1_evening | 69° to 70° | NO | 0.57 | 79% | $5.88 |
| 2026-12-11 | SAN | low | `blend_obs_edge` | D-1_evening | 47° to 48° | NO | 0.63 | 88% | $6.47 |
| 2026-12-11 | SAN | high | `market_favorite` | D-1_evening | 71° to 72° | YES | 0.51 | - | $5.28 |
| 2026-12-11 | SAN | low | `market_favorite` | D-1_evening | 47° to 48° | YES | 0.46 | - | $4.78 |
| 2026-12-11 | SAN | low | `market_safe_no` | D-1_evening | 46° or below | NO | 0.95 | - | $9.54 |
| 2026-12-11 | SAN | low | `market_safe_no` | D-1_evening | 51° to 52° | NO | 0.93 | - | $9.35 |
| 2026-12-11 | SAN | high | `nws_edge` | D-1_evening | 69° to 70° | NO | 0.57 | 81% | $5.88 |
| 2026-12-11 | SAN | low | `nws_edge` | D-1_evening | 47° to 48° | NO | 0.63 | 95% | $6.47 |
| 2026-12-11 | SEA | high | `blend_edge` | D-1_evening | 46° to 47° | NO | 0.39 | 79% | $4.07 |
| 2026-12-11 | SEA | low | `blend_edge` | D-1_evening | 37° to 38° | NO | 0.55 | 74% | $5.68 |
| 2026-12-11 | SEA | high | `blend_obs_edge` | D-1_evening | 46° to 47° | NO | 0.39 | 79% | $4.07 |

## Strategies

- `market_favorite`: Buy YES on the bucket the market likes most (baseline: trust the crowd).
- `market_safe_no`: Buy NO on every bucket priced 90-97c, no model (baseline for high-probability bets).
- `nws_edge`: NWS forecast high/low as a bell curve; take the single best bet with at least 5c expected edge after fees.
- `blend_edge`: Same, but the forecast is an average of NWS + GFS/HRRR/NBM/ECMWF/ICON/GEM, each corrected for its learned bias.
- `blend_obs_edge`: Blend, plus today's observed max/min so far (the high can't finish below what's already happened).
- `blend_safe_no`: Buy NO at 97c or less only where the blend+obs model says YES has a 3% chance or less.
- `live_dead_no`: Live: buy NO on a bracket the observed high/low has already passed (or YES on one already won), whenever it's under 99c.
- `live_likely_yes`: Live: after the afternoon peak (or morning low) looks done, buy YES on the bracket holding it if it's 90c or less.

## Data collected

| Feed | Days stored | Latest file | Rows in latest file |
| :--- | ---: | ---: | ---: |
| kalshi | 1 | 2026-12-11 | 628 |
| forecasts | 1 | 2026-12-11 | 1919 |
| obs | 1 | 2026-12-11 | 400 |

Kalshi temperature series seen: 126. Tracked with weather data: 61. Prices only (not mapped to a US station yet): KXHIGHCEBBR, KXHIGHCEDDB, KXHIGHCEGLL, KXHIGHCEHAM, KXHIGHCLSGG, KXHIGHCLTFM, KXHIGHCMMMX, KXHIGHCRJTT, KXHIGHCRKSI, KXHIGHCSBGR, KXHIGHCVHHH, KXHIGHHOU, KXHIGHOU, KXHIGHTCYYZ, KXHIGHTEBBR, KXHIGHTEDDB, KXHIGHTEDDF, KXHIGHTEGLL, KXHIGHTEHAM, KXHIGHTLFPG, KXHIGHTLSGG, KXHIGHTLTFM, KXHIGHTMMMX, KXHIGHTOMDB, KXHIGHTRJTT, KXHIGHTRKSI, KXHIGHTSBGR, KXHIGHTSDF, KXHIGHTVABB, KXHIGHTVHHH, KXHIGHTWSSS, KXHIGHTYSSY, KXHIGHTZBAA, KXHIGHTZSPD, KXHIGHUS, KXLOWCEBBR, KXLOWCEDDB, KXLOWCEGLL, KXLOWCEHAM, KXLOWCLSGG, KXLOWCLTFM, KXLOWCMMMX, KXLOWCRJTT, KXLOWCRKSI, KXLOWCSBGR, KXLOWCVHHH, KXLOWNYC, KXLOWTCYYZ, KXLOWTEBBR, KXLOWTEDDB, KXLOWTEDDF, KXLOWTEGLL, KXLOWTEHAM, KXLOWTKSAN, KXLOWTLFPG, KXLOWTLSGG, KXLOWTLSSG, KXLOWTLTFM, KXLOWTMMMX, KXLOWTOMDB, KXLOWTPERIOD, KXLOWTRJTT, KXLOWTRKSI, KXLOWTSBGR, KXLOWTSDF, KXLOWTVABB, KXLOWTVHHH, KXLOWTWSSS, KXLOWTYSSY, KXLOWTZBAA, KXLOWTZSPD.

CLI reports stored: 46. Settled Kalshi markets stored: 1152.
