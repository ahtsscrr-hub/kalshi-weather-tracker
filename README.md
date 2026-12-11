# Kalshi weather paper-trading tracker

Collects weather forecasts, station observations, official climate reports and
Kalshi daily temperature market prices (full pass hourly, quick live pass on the half hour), makes **paper** picks with
six strategies side by side, settles them against Kalshi's official results
(fees included) and writes [REPORT.md](REPORT.md).

[LIVE.md](LIVE.md) is the live bracket tracker: for every market day in progress it shows
the settlement station's high/low so far next to current prices, and flags brackets that
are DEAD (already passed), LOCKED (already won) or LIKELY (holds the high after the
afternoon peak). Two live paper strategies trade those flags so the report shows
whether they pay after fees.

No account, API key or real orders. Everything here is public data.

## What it collects

| Feed | Source | Stored in |
| --- | --- | --- |
| Kalshi prices (every KXHIGH*/KXLOW* series) | api.elections.kalshi.com, public | `data/kalshi/` (each quote change), `data/meta/markets.json` |
| Official outcomes | Kalshi settled markets (`result`, `expiration_value`) | `data/meta/results.json` |
| NWS gridpoint max/min, text forecast, hourly forecast | api.weather.gov | `data/forecasts/` (each change) |
| Weather models: GFS, HRRR, NBM, ECMWF, ICON, GEM, best-match | Open-Meteo | `data/forecasts/` |
| Station observations (METAR, tenths of a degree) | aviationweather.gov | `data/obs/` |
| NWS daily climate reports (CLI) | api.weather.gov products + IEM archive | `data/meta/cli.json` |

## Strategies

See the bottom of REPORT.md. Each decides once at 4-9pm local the day before
(`D-1_evening`) and once at 7-11am local on the day (`D0_morning`). Each bet is 10
contracts at the ask plus Kalshi's taker fee (`ceil(0.07 x C x P x (1-P))`).

Forecast bias and spread are learned from settled history, so the model strategies
improve as data builds up.

## Running

`python run.py` (full pass) or `python run.py live` (prices + station readings only). Stdlib only, Python 3.11+. GitHub Actions runs it on a schedule
(`.github/workflows/collect.yml`) and commits the data back. Run it by hand from the
Actions tab with "Run workflow".

Note: Kalshi's daily temperature series now name The Weather Company as the
settlement source; the tracker uses Kalshi's own settled result for money, and the
NWS CLI only for forecast-accuracy stats.
