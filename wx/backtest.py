"""Price-accuracy backtest on resolved Kalshi markets, weather and non-weather.

For each settled market, Kalshi's public candlestick endpoint gives the hourly bid/ask
over its final days. Comparing the price at each point with what actually happened shows
where the market is miscalibrated (e.g. long shots overpriced, favorites underpriced),
by category, by price level, by time before close, and for weather by local hour.

Runs as its own workflow every few hours with a fixed request budget, working through a
queue of series (US weather first, then Economics, Mentions, Sports, ...), so the
history builds up over a few days without slowing the one-minute watcher.

Storage:
  data/backtest/markets.jsonl  one row per settled market: result, close, hourly mids
  data/backtest/state.json     the series queue and what's been scanned
  BACKTEST.md                  the analysis
"""
import math
import os
import time
from collections import defaultdict
from datetime import datetime, timedelta, timezone

from .config import CITIES, KALSHI_API, SERIES
from .kalshi import _price
from .util import (ROOT, append_jsonl, get_json, iso, kalshi_fee, local_std, now_utc, parse_event_date,
                   parse_iso, read_json, read_jsonl, write_json)

CATEGORIES = ["Climate and Weather", "Economics", "Mentions", "Sports", "Financials", "Politics",
              "Companies", "Entertainment", "Science and Technology", "World", "Elections", "Crypto"]
BUDGET = 1500           # API calls per run
PER_SERIES = 25         # markets per series per scan (weather: all brackets of ~15 days)
LOOKBACK_DAYS = 90
HOURS_BEFORE = 72       # hourly candles kept per market
MIN_VOLUME = 100        # contracts traded; skip dead markets
RESCAN_DAYS = 7


class Budget:
    def __init__(self, n):
        self.left = n

    def get(self, *a, **k):
        if self.left <= 0:
            raise StopIteration
        self.left -= 1
        time.sleep(0.08)
        return get_json(*a, **k)


def refresh_queue(state, bud):
    if state.get("queue_built") == now_utc().date().isoformat() and state.get("queue"):
        return
    cats = {}
    for cat in CATEGORIES:
        try:
            js = bud.get(KALSHI_API + "/series", {"category": cat})
        except StopIteration:
            raise
        except Exception as e:
            print("backtest series", cat, e)
            continue
        for s in js.get("series", []) or []:
            t = s.get("ticker")
            if not t:
                continue
            if cat == "Climate and Weather" and t not in SERIES:
                continue  # weather: only the US stations we track
            cats[t] = cat
    state["category"] = cats
    # weather first, then round-robin across the other categories so each gets coverage
    by_cat = defaultdict(list)
    for t, c in sorted(cats.items()):
        by_cat[c].append(t)
    order = list(by_cat.pop("Climate and Weather", []))
    while any(by_cat.values()):
        for c in list(by_cat):
            if by_cat[c]:
                order.append(by_cat[c].pop(0))
    state["queue"] = order
    state["queue_built"] = now_utc().date().isoformat()


def collect():
    state = read_json("backtest/state.json", default={}) or {}
    done = state.setdefault("markets_done", {})
    scanned = state.setdefault("series_scanned", {})
    bud = Budget(BUDGET)
    rows = []
    try:
        refresh_queue(state, bud)
        today = now_utc().date()
        min_close = int((now_utc() - timedelta(days=LOOKBACK_DAYS)).timestamp())
        for series in state.get("queue", []):
            last = scanned.get(series)
            if last and (today - parse_iso(last + "T00:00:00Z").date()).days < RESCAN_DAYS:
                continue
            cat = state["category"].get(series, "?")
            js = bud.get(KALSHI_API + "/markets", {"series_ticker": series, "status": "settled",
                                                  "min_close_ts": min_close, "limit": 200})
            ms = [m for m in js.get("markets", []) or []
                  if m.get("result") in ("yes", "no") and m.get("ticker") not in done
                  and (float(m.get("volume_fp") or m.get("volume") or 0) >= MIN_VOLUME)]
            ms.sort(key=lambda m: m.get("close_time") or "", reverse=True)
            limit = 90 if cat == "Climate and Weather" else PER_SERIES
            for m in ms[:limit]:
                close = parse_iso(m.get("close_time"))
                if not close:
                    continue
                end = int(close.timestamp())
                try:
                    cj = bud.get(f"{KALSHI_API}/series/{series}/markets/{m['ticker']}/candlesticks",
                                 {"start_ts": end - HOURS_BEFORE * 3600, "end_ts": end, "period_interval": 60})
                except StopIteration:
                    raise
                except Exception as e:
                    print("candles", m["ticker"], e)
                    done[m["ticker"]] = 0
                    continue
                pts = []
                for c in cj.get("candlesticks", []) or []:
                    b = _num((c.get("yes_bid") or {}).get("close_dollars"))
                    a = _num((c.get("yes_ask") or {}).get("close_dollars"))
                    if b is None or a is None or not (0 < a <= 1) or b < 0 or a < b:
                        continue
                    pts.append([int(c["end_period_ts"]), round(b, 3), round(a, 3)])
                done[m["ticker"]] = 1
                if pts:
                    rows.append(dict(t=m["ticker"], s=series, c=cat, r=1 if m["result"] == "yes" else 0,
                                     close=end, v=float(m.get("volume_fp") or m.get("volume") or 0),
                                     st=m.get("strike_type"), p=pts, **_sched_fields(m)))
            scanned[series] = today.isoformat()
    except StopIteration:
        pass
    append_jsonl(f"backtest/markets-{now_utc():%Y-%m}.jsonl", rows)
    write_json("backtest/state.json", state)
    print(f"backtest: {len(rows)} markets added, {BUDGET - bud.left} API calls, "
          f"{sum(1 for v in scanned.values())}/{len(state.get('queue', []))} series scanned")


def _all_rows():
    """markets.jsonl (Dec 2026, frozen) plus monthly markets-YYYY-MM.jsonl files."""
    d = os.path.join(ROOT, "data", "backtest")
    rows = []
    for name in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if name.startswith("markets") and name.endswith(".jsonl"):
            rows.extend(read_jsonl(f"backtest/{name}"))
    return rows


def _ts(v):
    t = parse_iso(v) if v else None
    return int(t.timestamp()) if t else None


def _sched_fields(m):
    """When the market was SCHEDULED to close. close_time is the actual close, which for
    markets that can close early (e.g. "will X happen by Jan 17") moves up to the moment
    the answer became YES. Measuring "hours before close" from that leaks the answer."""
    return dict(sched=_ts(m.get("expected_expiration_time")) or _ts(m.get("latest_expiration_time")),
                early=bool(m.get("can_close_early")), open=_ts(m.get("open_time")))


def backfill_meta(budget=4500):
    """Fetch scheduled-close metadata for markets collected before it was stored."""
    meta = read_json("backtest/meta.json", default={}) or {}
    need = defaultdict(set)
    for r in _all_rows():
        if "sched" not in r and r["t"] not in meta:
            need[r["s"]].add(r["t"])
    bud = Budget(budget)
    got = 0
    try:
        for series, tickers in sorted(need.items()):
            for path in ("/markets", "/historical/markets"):
                cursor, missing = None, set(tickers) - set(meta)
                for _ in range(20):
                    if not missing:
                        break
                    params = {"series_ticker": series, "limit": 1000}
                    if path == "/markets":
                        params["status"] = "settled"
                    if cursor:
                        params["cursor"] = cursor
                    try:
                        js = bud.get(KALSHI_API + path, params)
                    except StopIteration:
                        raise
                    except Exception as e:
                        print("meta", path, series, e)
                        break
                    for m in js.get("markets", []) or []:
                        if m.get("ticker") in missing:
                            meta[m["ticker"]] = _sched_fields(m)
                            missing.discard(m["ticker"])
                            got += 1
                    cursor = js.get("cursor")
                    if not cursor:
                        break
                for t in missing:
                    meta.setdefault(t, None) if path == "/historical/markets" else None
    except StopIteration:
        pass
    write_json("backtest/meta.json", meta)
    left = sum(1 for ts in need.values() for t in ts if t not in meta)
    print(f"backtest meta: {got} markets filled, {left} still missing, {budget - bud.left} calls")


def _num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


# ------------------------------------------------------------------ analysis
BUCKETS = [(0, .05), (.05, .10), (.10, .20), (.20, .40), (.40, .60), (.60, .80), (.80, .90), (.90, .95), (.95, 1.0001)]
CHECKPOINTS = [1, 6, 24, 48]  # hours before close


def _at(pts, ts):
    """Last candle at or before ts."""
    best = None
    for p in pts:
        if p[0] <= ts:
            best = p
        else:
            break
    return best


def calib_table(samples):
    """samples: (bid, ask, y). Rows per price bucket with after-fee edge for each side."""
    g = defaultdict(list)
    for b, a, y in samples:
        mid = (a + b) / 2
        for lo, hi in BUCKETS:
            if lo <= mid < hi:
                g[(lo, hi)].append((b, a, y))
                break
    rows = []
    for (lo, hi) in BUCKETS:
        xs = g.get((lo, hi))
        if not xs:
            continue
        n = len(xs)
        rate = sum(y for _, _, y in xs) / n
        mid = sum((a + b) / 2 for b, a, _ in xs) / n
        ask = sum(a for _, a, _ in xs) / n
        bid = sum(b for b, _, _ in xs) / n
        # Laplace-smoothed rate for the error bar: with 0 losses in n, the true loss rate
        # could still be around 1/n, which matters when the edge is a fraction of a cent
        pa = (sum(y for _, _, y in xs) + 1) / (n + 2)
        se = math.sqrt(pa * (1 - pa) / n)
        yes_edge = rate - ask - kalshi_fee(ask, 100) / 100
        no_edge = (1 - rate) - (1 - bid) - kalshi_fee(1 - bid, 100) / 100
        best = max(yes_edge, no_edge)
        flag = ""
        if best > 2 * se and n >= 30:
            flag = "**buy YES**" if yes_edge >= no_edge else "**buy NO**"
        rows.append([f"{int(lo * 100)}-{min(100, int(round(hi * 100)))}¢", n, f"{100 * mid:.1f}%", f"{100 * rate:.1f}%",
                     f"{100 * (rate - mid):+.1f} ± {100 * se:.1f}", f"{100 * yes_edge:+.1f}¢", f"{100 * no_edge:+.1f}¢", flag])
    return rows


def report():
    from .report import table
    rows = _all_rows()
    seen, ms = set(), []
    for r in rows:
        if r["t"] not in seen:
            seen.add(r["t"])
            ms.append(r)
    L = ["# Kalshi price-accuracy backtest",
         f"_Updated {now_utc():%Y-%m-%d %H:%M} UTC from {len(ms)} settled markets (last {LOOKBACK_DAYS} days, "
         f"at least {MIN_VOLUME} contracts traded), using Kalshi's hourly bid/ask history._\n",
         "How to read it: each row groups moments when a market's midpoint was in that price range. "
         "\"Won\" is how often those markets actually resolved YES. If the market were perfectly calibrated, Won would "
         "equal Price. The last columns are the profit per contract from buying at the ask (YES) or selling at the bid "
         "(buying NO), after Kalshi's taker fee. A bold flag means that edge is more than two standard errors above zero "
         "with at least 30 samples. The ± uses a smoothed win rate, so a perfect record in a few hundred samples still "
         "allows for the occasional loss. Brackets of the same event move together (one surprise moves all of them), so "
         "even the ± is optimistic.\n"]
    meta = read_json("backtest/meta.json", default={}) or {}
    for m in ms:
        if "sched" not in m and meta.get(m["t"]):
            m.update(meta[m["t"]])
    by_cat = defaultdict(list)
    for m in ms:
        by_cat[m["c"]].append(m)
    hdr = ["Price", "Samples", "Avg price", "Won", "Won − price (pts)", "Buy YES edge", "Buy NO edge", ""]

    def samples_at(mm, h, anchor):
        """Price h hours before the anchor, for markets still open at that moment.
        anchor="sched": the scheduled close, known in advance (no look-ahead).
        anchor="actual": the actual close; leaks the answer for markets that close early."""
        out = []
        for m in mm:
            ref = m.get("sched") if anchor == "sched" else m["close"]
            if not ref:
                continue
            t = ref - h * 3600
            if t >= m["close"]:
                continue  # already closed (resolved early) at that moment: nothing to trade
            p = _at(m["p"], t)
            if p and t - p[0] <= 2 * 3600:
                out.append((p[1], p[2], m["r"]))
        return out

    with_sched = sum(1 for m in ms if m.get("sched"))
    early = sum(1 for m in ms if m.get("early"))
    L.append("## Look-ahead check\n")
    L.append(f"Kalshi's close time is when a market actually closed. Markets that can close early (\"will X happen by "
             f"Jan 17?\") close the moment the answer turns YES, so measuring \"24 hours before close\" from the actual "
             f"close picks a moment when the answer was about to be known. That makes YES look underpriced. The tables "
             f"below measure from each market's **scheduled** close instead, which a trader knows in advance, and skip "
             f"markets that had already closed by then. {with_sched} of {len(ms)} markets have a scheduled close on file; "
             f"{early} of those can close early.\n")
    comp = []
    for cat, mm in sorted(by_cat.items(), key=lambda kv: -len(kv[1])):
        for h in (1, 24):
            for anchor in ("actual", "sched"):
                xs = [(b, a, y) for b, a, y in samples_at(mm, h, anchor) if (a + b) / 2 >= 0.95]
                ys = [(b, a, y) for b, a, y in samples_at(mm, h, anchor) if 0.40 <= (a + b) / 2 < 0.60]
                if not xs and not ys:
                    continue
                f = lambda zs: "-" if not zs else f"{100 * sum(y for *_, y in zs) / len(zs):.1f}% ({len(zs)})"
                comp.append([cat, f"{h}h", "actual close (old)" if anchor == "actual" else "scheduled close", f(ys), f(xs)])
    L.append(table(["Category", "Before close", "Measured from", "40-60¢ markets: won", "95¢+ markets: won"], comp)
             if comp else "_No data._")

    L.append("\n## Summary by category (price 24 hours before scheduled close)\n")
    summ = []
    for cat, mm in sorted(by_cat.items(), key=lambda kv: -len(kv[1])):
        samples = samples_at(mm, 24, "sched")
        if not samples:
            continue
        br = sum(((b + a) / 2 - y) ** 2 for b, a, y in samples) / len(samples)
        ls = [(b, a, y) for b, a, y in samples if (a + b) / 2 < 0.10]
        ls_txt = "-" if not ls else f"{100 * sum((a + b) / 2 for b, a, _ in ls) / len(ls):.1f}% priced, {100 * sum(y for *_, y in ls) / len(ls):.1f}% won ({len(ls)})"
        summ.append([cat, len(mm), len(samples), f"{br:.4f}", ls_txt])
    L.append(table(["Category", "Markets", "Samples at 24h", "Brier score of price", "Long shots (<10¢)"], summ) if summ else "_No data yet._")

    for cat, mm in sorted(by_cat.items(), key=lambda kv: -len(kv[1])):
        L.append(f"\n## {cat} ({len(mm)} markets), measured from scheduled close\n")
        for h in CHECKPOINTS:
            samples = samples_at(mm, h, "sched")
            if len(samples) < 20:
                continue
            L.append(f"**{h} hour{'s' if h > 1 else ''} before scheduled close** ({len(samples)} markets)\n")
            L.append(table(hdr, calib_table(samples)))
            L.append("")

    # weather by local hour
    wx = by_cat.get("Climate and Weather", [])
    if wx:
        L.append("\n## Weather: how accurate are prices at each local hour?\n")
        L.append("Every hourly price of every bracket, grouped by the city's local standard time and whether it's the "
                 "day before or the day itself. Lower Brier = prices closer to what happened. The long-shot columns show "
                 "whether brackets priced under 10¢ win less often than their price says.\n")
        g = defaultdict(list)
        for m in wx:
            city, _ = SERIES.get(m["s"], (None, None))
            target = parse_event_date(m["t"].rsplit("-", 1)[0])
            if city not in CITIES or not target:
                continue
            off = CITIES[city]["std_offset"]
            for ts, b, a in m["p"]:
                lt = local_std(datetime.fromtimestamp(ts, timezone.utc), off)
                dd = (lt.date() - target).days
                if dd in (-1, 0):
                    g[(dd, lt.hour)].append((b, a, m["r"]))
        rows = []
        for (dd, hr) in sorted(g):
            xs = g[(dd, hr)]
            br = sum(((b + a) / 2 - y) ** 2 for b, a, y in xs) / len(xs)
            ls = [(b, a, y) for b, a, y in xs if (a + b) / 2 < 0.10]
            rows.append(["day before" if dd == -1 else "day of", f"{hr:02d}:00", len(xs), f"{br:.4f}",
                         "-" if not ls else f"{100 * sum((a + b) / 2 for b, a, _ in ls) / len(ls):.1f}%",
                         "-" if not ls else f"{100 * sum(y for *_, y in ls) / len(ls):.1f}% ({len(ls)})"])
        L.append(table(["Day", "Local hour", "Bracket-hours", "Brier score", "Long shots: avg price", "Long shots: won"], rows))

    with open(os.path.join(ROOT, "BACKTEST.md"), "w") as f:
        f.write("\n".join(L) + "\n")
    print(f"backtest report: {len(ms)} markets")
