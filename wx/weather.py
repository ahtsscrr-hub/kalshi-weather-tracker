"""Weather collectors: NWS forecasts, Open-Meteo models, METAR observations, CLI reports."""
import re
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
from datetime import datetime, timedelta, timezone

from .config import CITIES, OPEN_METEO_MODELS
from .util import (append_jsonl, c_to_f, daily_file, get_json, iso, local_std, now_utc,
                   parse_iso, read_json, write_json)

NWS = "https://api.weather.gov"


# ---------------------------------------------------------------- NWS forecasts
def _duration_hours(s):
    m = re.match(r"P(?:(\d+)D)?(?:T(?:(\d+)H)?)?", s or "")
    if not m:
        return 1
    return int(m.group(1) or 0) * 24 + int(m.group(2) or 0)


def _points(city, c):
    cache = read_json("meta/nws_points.json", default={}) or {}
    if city in cache:
        return cache[city]
    js = get_json(f"{NWS}/points/{c['lat']:.4f},{c['lon']:.4f}")
    p = js["properties"]
    cache[city] = {k: p.get(k) for k in ("forecast", "forecastHourly", "forecastGridData", "gridId", "gridX", "gridY")}
    write_json("meta/nws_points.json", cache)
    return cache[city]


def collect_nws(ts):
    pts_by_city = {}
    for city, c in CITIES.items():  # cached after the first run; sequential so the cache file isn't raced
        try:
            pts_by_city[city] = _points(city, c)
        except Exception as e:
            print("nws points", city, e)
    with ThreadPoolExecutor(max_workers=6) as ex:
        parts = list(ex.map(lambda kv: _nws_city(ts, kv[0], CITIES[kv[0]], kv[1]), pts_by_city.items()))
    return [r for p in parts for r in p]


def _nws_city(ts, city, c, pts):
    rows = []
    off = c["std_offset"]
    if True:
        # 1) gridpoint max/min temperature (the numbers behind the text forecast)
        try:
            g = get_json(pts["forecastGridData"])["properties"]
            for key, kind in (("maxTemperature", "high"), ("minTemperature", "low")):
                block = g.get(key) or {}
                unit = block.get("uom", "")
                for v in block.get("values", []):
                    start_s, dur = v["validTime"].split("/")
                    start = parse_iso(start_s)
                    mid = start + timedelta(hours=_duration_hours(dur) / 2)
                    val = v["value"]
                    if val is None:
                        continue
                    f = c_to_f(val) if "degC" in unit else val
                    rows.append(dict(ts=ts, city=city, source="nws_grid", kind=kind,
                                     target=local_std(mid, off).date().isoformat(), value=round(f, 1)))
        except Exception as e:
            print("nws grid", city, e)
        # 2) the 12-hour text forecast periods
        try:
            per = get_json(pts["forecast"])["properties"]["periods"]
            for p in per:
                start = local_std(parse_iso(p["startTime"]), off)
                t = p["temperature"]
                if isinstance(t, dict):
                    t = t.get("value")
                if t is None:
                    continue
                if p.get("temperatureUnit") == "C":
                    t = c_to_f(t)
                if p.get("isDaytime"):
                    rows.append(dict(ts=ts, city=city, source="nws_text", kind="high",
                                     target=start.date().isoformat(), value=float(t)))
                else:
                    tgt = start.date() + (timedelta(days=1) if start.hour >= 12 else timedelta(0))
                    rows.append(dict(ts=ts, city=city, source="nws_text", kind="low",
                                     target=tgt.isoformat(), value=float(t)))
        except Exception as e:
            print("nws text", city, e)
        # 3) hourly forecast -> max/min per local standard day
        try:
            per = get_json(pts["forecastHourly"])["properties"]["periods"]
            byday = defaultdict(list)
            for p in per:
                t = p["temperature"]
                if isinstance(t, dict):
                    t = t.get("value")
                if t is None:
                    continue
                if p.get("temperatureUnit") == "C":
                    t = c_to_f(t)
                byday[local_std(parse_iso(p["startTime"]), off).date()].append(float(t))
            for d, temps in byday.items():
                rows.append(dict(ts=ts, city=city, source="nws_hourly", kind="high", target=d.isoformat(),
                                 value=max(temps), n_hours=len(temps)))
                rows.append(dict(ts=ts, city=city, source="nws_hourly", kind="low", target=d.isoformat(),
                                 value=min(temps), n_hours=len(temps)))
        except Exception as e:
            print("nws hourly", city, e)
    return rows


# ---------------------------------------------------------------- Open-Meteo models
def collect_open_meteo(ts):
    rows = []
    keys = list(CITIES)
    lats = ",".join(f"{CITIES[k]['lat']:.4f}" for k in keys)
    lons = ",".join(f"{CITIES[k]['lon']:.4f}" for k in keys)
    for source, model in OPEN_METEO_MODELS.items():
        try:
            js = get_json("https://api.open-meteo.com/v1/forecast", {
                "latitude": lats, "longitude": lons, "hourly": "temperature_2m",
                "temperature_unit": "fahrenheit", "timezone": "GMT", "models": model,
                "past_days": 1, "forecast_days": 4})
        except Exception as e:
            print("open-meteo", model, e)
            continue
        if isinstance(js, dict):
            js = [js]
        for city, loc in zip(keys, js):
            off = CITIES[city]["std_offset"]
            h = loc.get("hourly") or {}
            byday = defaultdict(list)
            for t, v in zip(h.get("time", []), h.get("temperature_2m", [])):
                if v is None:
                    continue
                dt = datetime.fromisoformat(t).replace(tzinfo=timezone.utc)
                byday[local_std(dt, off).date()].append(v)
            for d, temps in byday.items():
                if len(temps) < 20:  # need (nearly) the whole local day
                    continue
                rows.append(dict(ts=ts, city=city, source=source, kind="high", target=d.isoformat(),
                                 value=round(max(temps), 1)))
                rows.append(dict(ts=ts, city=city, source=source, kind="low", target=d.isoformat(),
                                 value=round(min(temps), 1)))
    return rows


# ---------------------------------------------------------------- METAR observations
T_GROUP = re.compile(r"^T([01])(\d{3})([01])(\d{3})$")
SIX_HR = re.compile(r"^([12])([01])(\d{3})$")
TIME_GROUP = re.compile(r"\b(\d{2})(\d{2})(\d{2})Z\b")


def _tenths(sign, digits):
    v = int(digits) / 10.0
    return -v if sign == "1" else v


def parse_metar(raw, ref_time):
    """Exact observation time, temperature and 6-hour max/min (all in F) from a raw METAR.

    ref_time (any datetime near the observation) supplies the year and month.
    The 6-hour max (1sTTT) and min (2sTTT) groups only appear in the reports just
    before 00, 06, 12 and 18 UTC; anywhere else a 5-digit token starting with 1 or 2
    is something else (peak wind "PK WND 21030/1506", etc.), so it is ignored.
    """
    out = dict(obs_time=None, temp_f=None, max6_f=None, min6_f=None)
    toks = raw.split()
    tg = TIME_GROUP.search(raw)
    obs = None
    if tg:
        day, hh, mm = int(tg.group(1)), int(tg.group(2)), int(tg.group(3))
        cand = ref_time.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        for months_back in (0, 1):
            c = cand
            if months_back:
                c = (cand - timedelta(days=1)).replace(day=1)
            try:
                t = c.replace(day=day, hour=hh, minute=mm)
            except ValueError:
                continue
            if t <= ref_time + timedelta(hours=2):
                obs = t
                break
    if obs:
        out["obs_time"] = iso(obs)
    if "RMK" in toks:
        rmk = toks[toks.index("RMK") + 1:]
        synoptic = obs is not None and ((obs.hour % 6 == 5 and obs.minute >= 40) or (obs.hour % 6 == 0 and obs.minute <= 15))
        for i, tok in enumerate(rmk):
            m = T_GROUP.match(tok)
            if m:
                out["temp_f"] = round(c_to_f(_tenths(m.group(1), m.group(2))), 1)
                continue
            m = SIX_HR.match(tok)
            if m and synoptic and (i == 0 or rmk[i - 1] != "WND") and "/" not in tok:
                v = round(c_to_f(_tenths(m.group(2), m.group(3))), 1)
                out["max6_f" if m.group(1) == "1" else "min6_f"] = v
    return out


def collect_metar(ts):
    ids = ",".join(c["station"] for c in CITIES.values())
    seen = read_json("meta/metar_seen.json", default={}) or {}
    # fetch back to the oldest "latest reading" across stations (catches up after gaps)
    latest = {}
    for k in seen:
        st, t = k.split("|", 1)
        if t > latest.get(st, ""):
            latest[st] = t
    if any(c["station"] not in latest for c in CITIES.values()):
        hours = 26
    else:
        oldest = min(parse_iso(t) for t in latest.values())
        hours = max(3, min(26, int((now_utc() - oldest).total_seconds() // 3600) + 2))
    try:
        js = get_json("https://aviationweather.gov/api/data/metar",
                      {"ids": ids, "format": "json", "hours": hours})
    except Exception as e:
        print("metar", e)
        return []
    rows = []
    for ob in js or []:
        st = ob.get("icaoId")
        raw = ob.get("rawOb") or ""
        rep = ob.get("reportTime") or ob.get("obsTime")
        ref = datetime.fromtimestamp(rep, timezone.utc) if isinstance(rep, (int, float)) else (parse_iso(rep) if rep else now_utc())
        p = parse_metar(raw, ref)
        if p["temp_f"] is None and ob.get("temp") is not None:
            p["temp_f"] = round(c_to_f(ob["temp"]), 1)
        p["obs_time"] = p["obs_time"] or iso(ref)
        key = f"{st}|{p['obs_time']}"
        if key in seen:
            continue
        seen[key] = 1
        rows.append(dict(ts=ts, station=st, raw=raw, **p))
    # keep the de-dupe set small
    cutoff = iso(now_utc() - timedelta(days=3))
    seen = {k: 1 for k in seen if k.split("|", 1)[1] >= cutoff}
    write_json("meta/metar_seen.json", seen)
    return rows


# ---------------------------------------------------------------- CLI (NWS daily climate report)
CLI_DATE = re.compile(r"CLIMATE SUMMARY FOR\s+([A-Z]+\s+\d{1,2}\s+\d{4})")
CLI_MAX = re.compile(r"^\s*MAXIMUM\s+(-?\d+)", re.M)
CLI_MIN = re.compile(r"^\s*MINIMUM\s+(-?\d+)", re.M)


def collect_cli(ts):
    """Latest NWS CLI products, plus the IEM archive as a backstop."""
    store = read_json("meta/cli.json", default={}) or {}
    new = 0
    for city, c in CITIES.items():
        try:
            lst = get_json(f"{NWS}/products/types/CLI/locations/{c['cli']}")
            for item in (lst.get("@graph") or [])[:3]:
                pid = item.get("id")
                if not pid or f"prod:{pid}" in store:
                    continue
                txt = get_json(f"{NWS}/products/{pid}").get("productText", "")
                d, hi, lo = CLI_DATE.search(txt), CLI_MAX.search(txt), CLI_MIN.search(txt)
                store[f"prod:{pid}"] = 1
                if d and hi:
                    day = datetime.strptime(d.group(1).title(), "%B %d %Y").date().isoformat()
                    key = f"{city}|{day}"
                    prev = store.get(key, {})
                    # a later product for the same day (e.g. the final 1-2am report) wins
                    if not prev or item.get("issuanceTime", "") >= prev.get("issued", ""):
                        up = txt.upper()
                        prelim = "VALID TODAY" in up or ("YESTERDAY" not in up and "TODAY" in up)
                        store[key] = dict(high=int(hi.group(1)), low=int(lo.group(1)) if lo else None,
                                          issued=item.get("issuanceTime"), src="nws_cli", prelim=prelim)
                        new += 1
        except Exception as e:
            print("cli", city, e)
    # IEM archive fills gaps; once every 6 hours is plenty
    year = now_utc().year
    recent_cutoff = (now_utc().date() - timedelta(days=2)).isoformat()
    for k in [k for k, v in store.items() if "|" in k and v.get("src") == "iem_cli" and k.split("|")[1] > recent_cutoff]:
        del store[k]
    for city, c in (CITIES.items() if now_utc().hour % 6 == 0 or not store else []):
        try:
            js = get_json("https://mesonet.agron.iastate.edu/json/cli.py",
                          {"station": c["station"], "year": year})
            for r in js.get("results", []):
                day = r.get("valid")
                key = f"{city}|{day}"
                # the last two days may still be preliminary in the archive; NWS products cover those
                if not day or day > recent_cutoff:
                    continue
                if (key not in store or store[key].get("src") == "iem_cli") and r.get("high") not in (None, "M"):
                    try:
                        store[key] = dict(high=int(r["high"]), low=int(r["low"]) if r.get("low") not in (None, "M") else None,
                                          src="iem_cli")
                        new += 1
                    except (TypeError, ValueError):
                        pass
        except Exception as e:
            print("iem cli", city, e)
    write_json("meta/cli.json", store)
    print(f"cli: {new} new/updated daily reports")


def _changed_only(rows, latest):
    """Keep forecast rows for the next few days whose value changed since the last run.

    data/meta/latest_forecasts.json always holds the current value of every
    forecast, and the daily files hold every change, so the full history can be
    rebuilt without storing thousands of identical rows per hour.
    """
    today = now_utc().date()
    lo, hi = (today - timedelta(days=1)).isoformat(), (today + timedelta(days=3)).isoformat()
    out = []
    for r in rows:
        if not (lo <= r["target"] <= hi):
            continue
        key = f"{r['city']}|{r['source']}|{r['kind']}|{r['target']}"
        prev = latest.get(key)
        latest[key] = dict(value=r["value"], ts=r["ts"], n_hours=r.get("n_hours"))
        if prev is None or prev.get("value") != r["value"]:
            out.append(r)
    return out


def collect(full=True):
    ts = iso(now_utc())
    f = daily_file()
    n3 = append_jsonl("obs/" + f, collect_metar(ts))
    if not full:
        print(f"weather (live pass): {n3} new METARs")
        return
    latest = read_json("meta/latest_forecasts.json", default={}) or {}
    cutoff = (now_utc().date() - timedelta(days=3)).isoformat()
    latest = {k: v for k, v in latest.items() if k.split("|")[3] >= cutoff}
    nws = collect_nws(ts)
    om = collect_open_meteo(ts)
    n1 = append_jsonl("forecasts/" + f, _changed_only(nws, latest))
    n2 = append_jsonl("forecasts/" + f, _changed_only(om, latest))
    write_json("meta/latest_forecasts.json", latest)
    print(f"weather: NWS {len(nws)} values ({n1} changed), models {len(om)} values ({n2} changed), {n3} new METARs")
    collect_cli(ts)
