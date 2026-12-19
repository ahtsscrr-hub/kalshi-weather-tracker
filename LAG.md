# Do weather prices lag the news?
_Updated 2026-12-19 11:53 UTC from 4144 news events._

Each row is a kind of news: a forecast changing by 1°F or more, or a station reading setting a new high/low for the day. Numbers are how far the market's implied temperature moved in the news's direction, in °F, measured from 5 minutes before the tracker saw the news. "Before" is the move in the hour before (the market already knew). If "+15 min" is close to "+3 h", the market reacts fast. If the move keeps growing after 15 minutes, there's a lag a bot could trade.

| News | Source | Events | Avg size | Before (−60 to −5 min) | +15 min | +1 h | +3 h | Share of 3h move in first 15 min |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| forecast | om_gfs | 897 | 1.7° | -0.00° | +0.01° | +0.02° | +0.05° | - |
| forecast | om_hrrr | 897 | 1.7° | -0.00° | +0.01° | +0.02° | +0.05° | - |
| new high | metar | 544 | 2.7° | +0.05° | +0.03° | +0.05° | +0.08° | 42% |
| forecast | nws_grid | 454 | 1.5° | -0.00° | -0.01° | -0.00° | +0.01° | - |
| forecast | om_ecmwf | 401 | 1.7° | +0.01° | +0.01° | +0.02° | +0.02° | - |
| forecast | nws_hourly | 396 | 1.4° | -0.00° | -0.00° | -0.01° | +0.01° | - |
| new low | metar | 388 | 1.8° | +0.12° | +0.14° | +0.21° | +0.26° | 53% |
| forecast | om_nbm | 167 | 1.7° | -0.03° | +0.01° | +0.01° | +0.07° | 19% |

Caveat: forecasts are checked every 30 minutes, so "when the tracker saw it" can be up to 30 minutes after the model actually published. That's still the right clock for a bot running on this setup.
