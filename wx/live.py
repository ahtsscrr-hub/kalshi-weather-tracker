"""Live bracket tracker.

For each open market day, follow the settlement station's observations and work out:
- DEAD: brackets that can no longer win (the high is already above them, or the low
  already below them),
- LOCKED: brackets that have already won ("53 or above" once 53 has been reached),
- LIKELY: the bracket holding today's high once the afternoon peak has passed (or the
  low once the morning minimum has passed), when the rest-of-day forecast can't beat it.

These sit next to the current Kalshi prices in LIVE.md, and two paper strategies trade
them so the report shows whether the flags actually make money after fees.

Observed values are conservative: hourly METAR readings (plus the 6-hour max/min groups)
can only under-state the true high and over-state the true low, so a DEAD or LOCKED flag
is only raised once the reading is a full degree past the line.
"""
import math
import os
from collections import defaultdict
from datetime import timedelta

from .config import CITIES, SERIES
from .strategies import bucket_bounds, make_bet
from .weather import parse_metar
from . import ladder
from .util import ROOT, append_jsonl, iso, local_std, now_utc, parse_event_date, parse_iso, read_dir_jsonl, read_json, read_jsonl

HIGH_PEAK_DONE_HOUR = 16   # local standard time; daily highs are nearly always in by then
LOW_TROUGH_DONE_HOUR = 10  # lows usually come around sunrise (but not always: cold fronts)


def day_obs(city, target, rows):
    c = CITIES[city]
    off = c["std_offset"]
    temps, maxes, mins, times = [], [], [], []
    last = None
    for r in rows:
        if r.get("station") != c["station"] or not r.get("obs_time"):
            continue
        if r.get("raw"):
            r = dict(r, **{k: v for k, v in parse_metar(r["raw"], parse_iso(r["obs_time"])).items() if k != "obs_time" or v})
        t = parse_iso(r["obs_time"])
        if local_std(t, off).date() != target:
            continue
        times.append(t)
        if r.get("temp_f") is not None:
            temps.append(r["temp_f"])
            if last is None or t > last[0]:
                last = (t, r["temp_f"])
        # 6-hour max/min groups cover the whole 6 hours, not just the reading;
        # use them only when those 6 hours sit inside the settlement day
        if local_std(t - timedelta(hours=6), off).date() == target:
            if r.get("max6_f") is not None:
                maxes.append(r["max6_f"])
            if r.get("min6_f") is not None:
                mins.append(r["min6_f"])
    if not temps:
        return None
    hi = max(temps + maxes)
    lo = min(temps + mins)
    # "complete" = readings from within 90 minutes of local midnight and no gap over 3 hours.
    # LIKELY flags need it; DEAD/LOCKED don't (a reading that's already past the line is real).
    times.sort()
    start = local_std(times[0], off)
    gaps = [(b - a).total_seconds() / 3600 for a, b in zip(times, times[1:])]
    complete = start.hour * 60 + start.minute <= 90 and (max(gaps) if gaps else 0) <= 3
    return dict(complete=complete, hi=hi, lo=lo, hi_floor=math.floor(hi + 1e-9), lo_ceil=math.ceil(lo - 1e-9),
                now_temp=last[1], now_time=last[0], n=len(temps))


def classify(m, kind, ob, rest_fc, local_now, target):
    """Return (status, reason) for one bracket."""
    b = bucket_bounds(m)
    if not b:
        return None, ""
    lo, hi = b
    day_over = local_now.date() > target
    if kind == "high":
        h = ob["hi_floor"]  # official high is at least this
        if hi <= h - 0.5:
            return "DEAD", f"high already {ob['hi']:.1f}°"
        if math.isinf(hi) and lo <= h - 0.5:
            return "LOCKED", f"high already {ob['hi']:.1f}°"
        peak_done = ob["complete"] and day_over or ob["complete"] and (local_now.hour >= HIGH_PEAK_DONE_HOUR and ob["now_temp"] <= ob["hi"] - 2
                                 and (rest_fc is None or rest_fc < ob["hi"] - 1))
        if peak_done and lo <= math.floor(ob["hi"] + 0.5) < hi:
            # the true high can sit between hourly readings, so only trust it with a
            # full degree of room below the bracket's top
            if hi - ob["hi"] < 1.0:
                return "LEANING", f"high {ob['hi']:.1f}° but within 1° of the next bracket up"
            return "LIKELY", ("day over" if day_over else "past peak") + f", high {ob['hi']:.1f}°"
    else:
        l = ob["lo_ceil"]  # official low is at most this
        if lo >= l + 0.5:
            return "DEAD", f"low already {ob['lo']:.1f}°"
        if math.isinf(lo) and hi >= l + 0.5:
            return "LOCKED", f"low already {ob['lo']:.1f}°"
        trough_done = ob["complete"] and day_over or ob["complete"] and (local_now.hour >= LOW_TROUGH_DONE_HOUR and ob["now_temp"] >= ob["lo"] + 3
                                   and rest_fc is not None and rest_fc > ob["lo"] + 1)
        if trough_done and lo <= math.floor(ob["lo"] + 0.5) < hi:
            if ob["lo"] - lo < 1.0:
                return "LEANING", f"low {ob['lo']:.1f}° but within 1° of the next bracket down"
            return "LIKELY", ("day over" if day_over else "past low") + f", low {ob['lo']:.1f}°"
    return None, ""


def run(open_rows):
    now = now_utc()
    latest = read_json("meta/latest_forecasts.json", default={}) or {}
    obs_rows = read_dir_jsonl("obs", since=now.date() - timedelta(days=2))
    decisions = read_jsonl("decisions.jsonl")
    done = {(d["strategy"], d.get("key", d["event"])) for d in decisions}

    by_event = defaultdict(list)
    for r in open_rows:
        if r.get("status") in ("active", "open", None) and r.get("event"):
            by_event[r["event"]].append(r)

    sections, new = [], []
    for event, mk in sorted(by_event.items()):
        series = event.split("-")[0]
        if series not in SERIES:
            continue
        city, kind = SERIES[series]
        target = parse_event_date(event)
        if city not in CITIES or not target:
            continue
        local_now = local_std(now, CITIES[city]["std_offset"])
        # live from the start of the day until the market settles next morning
        if not (local_now.date() == target or (local_now.date() == target + timedelta(days=1) and local_now.hour < 12)):
            continue
        ob = day_obs(city, target, obs_rows)
        if not ob:
            continue
        fc = latest.get(f"{city}|nws_hourly|{kind}|{target.isoformat()}")
        rest_fc = fc["value"] if fc and (fc.get("n_hours") or 24) < 24 else None
        rows = []
        for m in sorted(mk, key=lambda m: (bucket_bounds(m) or (0, 0))[0]):
            status, why = classify(m, kind, ob, rest_fc, local_now, target)
            flag, bet, strat = "", None, None
            if status == "DEAD" and m.get("no_ask") and m["no_ask"] < 0.99:
                bet, strat = make_bet(m, "no", 1.0), "live_dead_no"
            elif status == "LOCKED" and m.get("yes_ask") and m["yes_ask"] < 0.99:
                bet, strat = make_bet(m, "yes", 1.0), "live_dead_no"
            elif status == "LIKELY" and m.get("yes_ask") and m["yes_ask"] <= 0.90:
                bet, strat = make_bet(m, "yes", None), "live_likely_yes"
            if bet and (bet["ev_per_contract"] is None or bet["ev_per_contract"] > 0):
                flag = f"**{bet['side'].upper()} at {bet['price']:.2f}**"
                key = f"{event}|{m['ticker']}"
                if (strat, key) not in done:
                    done.add((strat, key))
                    new.append(dict(ts=iso(now), strategy=strat, window="D0_live", key=key, event=event,
                                    city=city, kind=kind, target=target.isoformat(), mu=None, sigma=None,
                                    sources={}, obs_max=ob["hi"], obs_min=ob["lo"], note=why, bets=[bet]))
            px = lambda v: "-" if v is None else f"{v:.2f}"
            rows.append(f"| {m.get('sub') or m['ticker']} | {px(m.get('yes_bid'))} / {px(m.get('yes_ask'))} | "
                        f"{px(m.get('no_ask'))} | {status or ''} | {why} | {flag} |")
        head = (f"### {CITIES[city]['name']}: {kind} on {target:%a %b %d}\n\n"
                f"Station {CITIES[city]['station']}: so far high {ob['hi']:.1f}°F, low {ob['lo']:.1f}°F, "
                f"now {ob['now_temp']:.1f}°F at {local_std(ob['now_time'], CITIES[city]['std_offset']):%H:%M} local std "
                f"({ob['n']} readings" + ("" if ob["complete"] else ", day not fully covered yet so no LIKELY flags") + ")." + (f" NWS hourly says the rest of the day {'peaks' if kind == 'high' else 'bottoms'} "
                                            f"near {rest_fc:.0f}°F." if rest_fc is not None else "") + "\n")
        table = ["| Bracket | YES bid / ask | NO ask | Status | Why | Paper bet |",
                 "| :--- | ---: | ---: | :--- | :--- | :--- |"] + rows
        sections.append(head + "\n" + "\n".join(table))

    # bracket-sum check across every complete ladder (all cities, all days)
    lrows = ladder.check(open_rows)
    lnew = ladder.paper_bets(lrows, done)
    new += lnew
    append_jsonl("decisions.jsonl", new)
    out = ["# Live bracket tracker",
           f"_Updated {now:%Y-%m-%d %H:%M} UTC. DEAD = can no longer win. LOCKED = already won. "
           "LIKELY = holds today's high/low, the peak (or low point) looks done, and the reading is at least 1° clear of the next bracket. "
           "LEANING = same, but too close to the edge to bet on (the true value can fall between hourly readings). "
           "Readings are hourly METARs, which can only understate the true high, so DEAD/LOCKED wait for a full "
           "degree of margin. Kalshi settles on The Weather Company's figure, which can differ from NWS by a degree._\n"]
    out += ["## Bracket-sum check", "Exactly one bracket in each city/day pays $1. If buying YES on all of them costs "
            "under $1 a set after fees (or NO on all of them costs under $N-1), the profit is locked in. Prices are the "
            "current asks; the public feed doesn't show how many contracts are available at them.\n",
            ladder.table(lrows), "## Today's brackets vs observations"]
    out += sections or ["_No market day is in progress right now._"]
    with open(os.path.join(ROOT, "LIVE.md"), "w") as f:
        f.write("\n\n".join(out) + "\n")
    print(f"live: {len(sections)} market days tracked, {len(new) - len(lnew)} new live paper bets, {len(lrows)} ladders checked, {len(lnew)} ladder arbs")
    return new
