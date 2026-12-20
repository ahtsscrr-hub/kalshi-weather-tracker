# Do weather prices lag the news?
_Updated 2026-12-20 11:27 UTC from 4754 news events._

Each row is a kind of news: a forecast changing by 1°F or more, or a station reading setting a new high/low for the day. Numbers are how far the market's implied temperature moved in the news's direction, in °F, measured from 5 minutes before the tracker saw the news. "Before" is the move in the hour before (the market already knew). If "+15 min" is close to "+3 h", the market reacts fast. If the move keeps growing after 15 minutes, there's a lag a bot could trade.

| News | Source | Events | Avg size | Before (−60 to −5 min) | +15 min | +1 h | +3 h | Share of 3h move in first 15 min |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| forecast | om_gfs | 1024 | 1.7° | +0.01° | +0.01° | +0.03° | +0.05° | - |
| forecast | om_hrrr | 1024 | 1.7° | +0.01° | +0.01° | +0.03° | +0.05° | - |
| new high | metar | 634 | 2.7° | +0.05° | +0.03° | +0.05° | +0.06° | 46% |
| forecast | nws_grid | 524 | 1.5° | +0.00° | -0.00° | -0.00° | +0.01° | - |
| forecast | nws_hourly | 455 | 1.4° | +0.00° | -0.00° | +0.00° | +0.02° | - |
| new low | metar | 454 | 1.8° | +0.11° | +0.15° | +0.23° | +0.31° | 50% |
| forecast | om_ecmwf | 437 | 1.6° | +0.01° | +0.01° | +0.02° | +0.02° | - |
| forecast | om_nbm | 202 | 1.6° | -0.02° | +0.01° | +0.00° | +0.04° | - |

Caveat: forecasts are checked every 30 minutes, so "when the tracker saw it" can be up to 30 minutes after the model actually published. That's still the right clock for a bot running on this setup.
