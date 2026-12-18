"""Do weather prices lag new information?

Two kinds of news, both timed by when this tracker first saw them:
- a forecast change of at least 1°F (NWS or a model) for today's or tomorrow's high/low,
- a station reading that sets a new high (or low) for the day.

For each, it follows the market's implied temperature (the price-weighted middle of the
brackets) from an hour before to three hours after. If most of the eventual move happens
in the first 15 minutes, the market is fast and there's nothing to catch. If it keeps
drifting the same way for hours, there's a lag worth trading.

Writes data/lag/events.jsonl (one row per news event, appended as each 3-hour window
completes) and LAG.md.
"""
import bisect
import math
import os
from collections import defaultdict
from datetime import datetime, timedelta, timezone

from .config import CITIES, SERIES
from .util import (ROOT, append_jsonl, iso, local_std, now_utc, parse_event_date, parse_iso, read_dir_jsonl,
                   read_jsonl)

LAG_SOURCES = ["nws_grid", "nws_hourly", "om_hrrr", "om_nbm", "om_gfs", "om_ecmwf"]
OFFSETS_MIN = [-60, -5, 15, 60, 180]
DAYS = 5


def _bounds_from_tickers(tickers):
    """Bracket bounds from ticker suffixes: B47.5 = 47-48; the lowest T is "or below", the highest "or above"."""
    ts = [t for t in tickers if t.rsplit("-", 1)[1].startswith("T")]
    tvals = sorted(float(t.rsplit("-", 1)[1][1:]) for t in ts)
    out = {}
    for t in tickers:
        suf = t.rsplit("-", 1)[1]
        try:
            v = float(suf[1:])
        except ValueError:
            continue
        if suf[0] == "B":
            out[t] = (v - 1.0, v + 1.0)  # B47.5 -> 47..48 -> [46.5, 48.5)
        elif suf[0] == "T" and len(tvals) > 1:
            if v == tvals[0]:
                out[t] = (-math.inf, v - 0.5)   # T45 lowest = "44 or below"
            elif v == tvals[-1]:
                out[t] = (v + 0.5, math.inf)    # T52 highest = "53 or above"
    return out


class Event:
    def __init__(self, tickers):
        self.bounds = _bounds_from_tickers(tickers)
        self.series = {t: ([], []) for t in self.bounds}

    def add(self, t, ts, mid):
        if t in self.series:
            self.series[t][0].append(ts)
            self.series[t][1].append(mid)

    def mean_at(self, ts):
        num = den = 0.0
        for t, (tss, mids) in self.series.items():
            i = bisect.bisect_right(tss, ts) - 1
            if i < 0:
                continue
            lo, hi = self.bounds[t]
            c = (lo + hi) / 2 if math.isfinite(lo) and math.isfinite(hi) else (lo + 1 if math.isfinite(lo) else hi - 1)
            num += mids[i] * c
            den += mids[i]
        return num / den if den > 0.5 else None  # need most of the ladder quoted


def _load_events(since):
    rows = read_dir_jsonl("kalshi", since=since)
    by_event = defaultdict(list)
    for r in rows:
        tk = r.get("ticker", "")
        ev = tk.rsplit("-", 1)[0]
        if ev.split("-")[0] in SERIES and r.get("yes_bid") is not None and r.get("yes_ask") is not None:
            by_event[ev].append(r)
    events = {}
    for ev, rs in by_event.items():
        e = Event({r["ticker"] for r in rs})
        for r in sorted(rs, key=lambda r: r["ts"]):
            e.add(r["ticker"], parse_iso(r["ts"]).timestamp(), (r["yes_bid"] + r["yes_ask"]) / 2)
        events[ev] = e
    return events


def run():
    now = now_utc()
    since = (now - timedelta(days=DAYS)).date()
    have = {(r["event"], r["kind_of_news"], r["source"], r["ts"]) for r in read_jsonl("lag/events.jsonl")}
    events = _load_events(since)
    # map (city, kind, target) -> event tickers present
    idx = defaultdict(list)
    for ev in events:
        s = ev.split("-")[0]
        city, kind = SERIES[s]
        d = parse_event_date(ev)
        if d:
            idx[(city, kind, d.isoformat())].append(ev)

    news = []
    # forecast changes
    prev = {}
    for r in sorted(read_dir_jsonl("forecasts", since=since - timedelta(days=1)), key=lambda r: r["ts"]):
        if r.get("source") not in LAG_SOURCES:
            continue
        k = (r["city"], r["source"], r["kind"], r["target"])
        p = prev.get(k)
        prev[k] = r["value"]
        if p is None or abs(r["value"] - p) < 1.0:
            continue
        if r["source"] == "nws_hourly" and (r.get("n_hours") or 24) < 20:
            continue
        news.append(("forecast", r["source"], r["city"], r["kind"], r["target"], r["ts"], r["value"] - p))
    # new daily highs/lows from station readings
    obs = sorted(read_dir_jsonl("obs", since=since - timedelta(days=1)), key=lambda r: r.get("obs_time") or "")
    st_city = {c["station"]: k for k, c in CITIES.items()}
    run_max, run_min = {}, {}
    for r in obs:
        city = st_city.get(r.get("station"))
        if not city or r.get("temp_f") is None or not r.get("obs_time"):
            continue
        t = parse_iso(r["obs_time"])
        day = local_std(t, CITIES[city]["std_offset"]).date().isoformat()
        seen_ts = r.get("ts") or r["obs_time"]  # when the tracker got it
        k = (city, day)
        if k in run_max and r["temp_f"] >= run_max[k] + 1.0:
            news.append(("new_high", "metar", city, "high", day, seen_ts, r["temp_f"] - run_max[k]))
        if k in run_min and r["temp_f"] <= run_min[k] - 1.0:
            news.append(("new_low", "metar", city, "low", day, seen_ts, r["temp_f"] - run_min[k]))
        run_max[k] = max(run_max.get(k, -999), r["temp_f"])
        run_min[k] = min(run_min.get(k, 999), r["temp_f"])

    out = []
    for kind_of_news, source, city, kind, target, ts, delta in news:
        t0 = parse_iso(ts)
        if now - t0 < timedelta(minutes=OFFSETS_MIN[-1] + 10):
            continue
        for ev in idx.get((city, kind, target), []):
            key = (ev, kind_of_news, source, ts)
            if key in have:
                continue
            e = events[ev]
            ms = {o: e.mean_at((t0 + timedelta(minutes=o)).timestamp()) for o in OFFSETS_MIN}
            if ms[-5] is None or any(v is None for v in ms.values()):
                continue
            sgn = 1 if delta > 0 else -1
            have.add(key)
            out.append(dict(event=ev, kind_of_news=kind_of_news, source=source, ts=ts, city=city, kind=kind,
                            target=target, delta=round(delta, 1),
                            moves={str(o): round(sgn * (ms[o] - ms[-5]), 2) for o in OFFSETS_MIN if o != -5}))
    append_jsonl("lag/events.jsonl", out)
    report()
    print(f"lag: {len(out)} new news events measured")


def report():
    from .report import table
    rows = read_jsonl("lag/events.jsonl")
    g = defaultdict(list)
    for r in rows:
        g[(r["kind_of_news"], r["source"])].append(r)
    L = ["# Do weather prices lag the news?",
         f"_Updated {now_utc():%Y-%m-%d %H:%M} UTC from {len(rows)} news events._\n",
         "Each row is a kind of news: a forecast changing by 1°F or more, or a station reading setting a new high/low "
         "for the day. Numbers are how far the market's implied temperature moved in the news's direction, in °F, "
         "measured from 5 minutes before the tracker saw the news. \"Before\" is the move in the hour before (the market "
         "already knew). If \"+15 min\" is close to \"+3 h\", the market reacts fast. If the move keeps growing after "
         "15 minutes, there's a lag a bot could trade.\n"]
    out = []
    for (kn, src), rs in sorted(g.items(), key=lambda kv: -len(kv[1])):
        n = len(rs)
        avg = lambda k: sum(r["moves"][k] for r in rs) / n
        d = sum(abs(r["delta"]) for r in rs) / n
        m15, m60, m180, pre = avg("15"), avg("60"), avg("180"), avg("-60")
        share = f"{100 * m15 / m180:.0f}%" if abs(m180) > 0.05 else "-"
        out.append([kn.replace("_", " "), src, n, f"{d:.1f}°", f"{-pre:+.2f}°", f"{m15:+.2f}°", f"{m60:+.2f}°",
                    f"{m180:+.2f}°", share])
    L.append(table(["News", "Source", "Events", "Avg size", "Before (−60 to −5 min)", "+15 min", "+1 h", "+3 h",
                    "Share of 3h move in first 15 min"], out) if out else "_Not enough data yet._")
    L.append("\nCaveat: forecasts are checked every 30 minutes, so \"when the tracker saw it\" can be up to 30 minutes "
             "after the model actually published. That's still the right clock for a bot running on this setup.")
    with open(os.path.join(ROOT, "LAG.md"), "w") as f:
        f.write("\n".join(L) + "\n")
