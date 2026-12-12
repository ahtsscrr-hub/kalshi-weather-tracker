"""One-off history so per-station bias correction works from day one.

Open-Meteo's Previous Runs API keeps what each model forecast 24 hours ahead
(temperature_2m_previous_day1). Comparing those with the NWS CLI daily high/low for
each settlement station over the last 60 days gives every model a per-station bias
for the day-before window right away, instead of waiting two months for it.

Writes data/meta/backfill_errors.json: {"source|kind|D-1_evening|CITY": [actual - forecast, ...]}.
Runs automatically once (and again every 30 days to refresh).
"""
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone

from .config import CITIES, OPEN_METEO_MODELS
from .util import get_json, local_std, now_utc, read_json, write_json

DAYS = 60


def needed():
    meta = read_json("meta/backfill_meta.json", default={}) or {}
    last = meta.get("ran")
    return not last or (now_utc().date() - date.fromisoformat(last)).days >= 30


def run():
    if not needed():
        return
    cli = read_json("meta/cli.json", default={}) or {}
    keys = list(CITIES)
    lats = ",".join(f"{CITIES[k]['lat']:.4f}" for k in keys)
    lons = ",".join(f"{CITIES[k]['lon']:.4f}" for k in keys)
    errors = defaultdict(list)
    ok_models = []
    last_day = (now_utc().date() - timedelta(days=2)).isoformat()
    for source, model in OPEN_METEO_MODELS.items():
        try:
            js = get_json("https://previous-runs-api.open-meteo.com/v1/forecast", {
                "latitude": lats, "longitude": lons, "hourly": "temperature_2m_previous_day1",
                "temperature_unit": "fahrenheit", "timezone": "GMT", "models": model,
                "past_days": DAYS, "forecast_days": 1}, timeout=90)
        except Exception as e:
            print("backfill", model, e)
            continue
        if isinstance(js, dict):
            js = [js]
        n = 0
        for city, loc in zip(keys, js):
            off = CITIES[city]["std_offset"]
            h = loc.get("hourly") or {}
            byday = defaultdict(list)
            for t, v in zip(h.get("time", []), h.get("temperature_2m_previous_day1", [])):
                if v is None:
                    continue
                dt = datetime.fromisoformat(t).replace(tzinfo=timezone.utc)
                byday[local_std(dt, off).date().isoformat()].append(v)
            for d, temps in byday.items():
                if len(temps) < 20 or d > last_day:
                    continue
                c = cli.get(f"{city}|{d}")
                if not c or c.get("prelim"):
                    continue
                if c.get("high") is not None:
                    errors[f"{source}|high|D-1_evening|{city}"].append(round(c["high"] - max(temps), 1))
                    n += 1
                if c.get("low") is not None:
                    errors[f"{source}|low|D-1_evening|{city}"].append(round(c["low"] - min(temps), 1))
        if n:
            ok_models.append(source)
        print(f"backfill: {source} {n} station-days")
    if errors:
        write_json("meta/backfill_errors.json", dict(errors))
        write_json("meta/backfill_meta.json", {"ran": now_utc().date().isoformat(), "days": DAYS, "models": ok_models})
