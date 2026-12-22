# Do weather prices lag the news?
_Updated 2026-12-22 08:04 UTC from 6070 news events._

Each row is a kind of news: a forecast changing by 1°F or more, or a station reading setting a new high/low for the day. Numbers are how far the market's implied temperature moved in the news's direction, in °F, measured from 5 minutes before the tracker saw the news. "Before" is the move in the hour before (the market already knew). If "+15 min" is close to "+3 h", the market reacts fast. If the move keeps growing after 15 minutes, there's a lag a bot could trade.

| News | Source | Events | Avg size | Before (−60 to −5 min) | +15 min | +1 h | +3 h | Share of 3h move in first 15 min |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| forecast | om_gfs | 1344 | 1.7° | +0.01° | +0.01° | +0.04° | +0.05° | 27% |
| forecast | om_hrrr | 1344 | 1.7° | +0.01° | +0.01° | +0.03° | +0.05° | 26% |
| new high | metar | 857 | 2.7° | +0.05° | +0.04° | +0.07° | +0.09° | 45% |
| forecast | nws_grid | 641 | 1.5° | +0.00° | +0.00° | +0.01° | +0.02° | - |
| forecast | om_ecmwf | 566 | 1.7° | +0.02° | +0.01° | +0.02° | +0.04° | - |
| forecast | nws_hourly | 554 | 1.4° | +0.01° | +0.00° | +0.00° | +0.02° | - |
| new low | metar | 521 | 1.8° | +0.12° | +0.15° | +0.23° | +0.30° | 49% |
| forecast | om_nbm | 243 | 1.6° | -0.01° | -0.00° | -0.03° | -0.02° | - |

Caveat: forecasts are checked every 30 minutes, so "when the tracker saw it" can be up to 30 minutes after the model actually published. That's still the right clock for a bot running on this setup.
