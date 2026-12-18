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
                                     st=m.get("strike_type"), p=pts))
            scanned[series] = today.isoformat()
    except StopIteration:
        pass
    append_jsonl("backtest/markets.jsonl", rows)
    write_json("backtest/state.json", state)
    print(f"backtest: {len(rows)} markets added, {BUDGET - bud.left} API calls, "
          f"{sum(1 for v in scanned.values())}/{len(state.get('queue', []))} series scanned")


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
        se = math.sqrt(max(rate * (1 - rate), 1e-4) / n)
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
    rows = read_jsonl("backtest/markets.jsonl")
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
         "with at least 30 samples. Prices from the same market at different hours aren't independent, so treat the "
         "± as optimistic.\n"]
    by_cat = defaultdict(list)
    for m in ms:
        by_cat[m["c"]].append(m)
    hdr = ["Price", "Samples", "Avg price", "Won", "Won − price (pts)", "Buy YES edge", "Buy NO edge", ""]
    L.append("## Summary by category (price 24 hours before close)\n")
    summ = []
    for cat, mm in sorted(by_cat.items(), key=lambda kv: -len(kv[1])):
        samples = []
        for m in mm:
            p = _at(m["p"], m["close"] - 24 * 3600)
            if p:
                samples.append((p[1], p[2], m["r"]))
        if not samples:
            continue
        br = sum(((b + a) / 2 - y) ** 2 for b, a, y in samples) / len(samples)
        ls = [(b, a, y) for b, a, y in samples if (a + b) / 2 < 0.10]
        ls_txt = "-" if not ls else f"{100 * sum((a + b) / 2 for b, a, _ in ls) / len(ls):.1f}% priced, {100 * sum(y for *_, y in ls) / len(ls):.1f}% won ({len(ls)})"
        summ.append([cat, len(mm), len(samples), f"{br:.4f}", ls_txt])
    L.append(table(["Category", "Markets", "Samples at 24h", "Brier score of price", "Long shots (<10¢)"], summ) if summ else "_No data yet._")

    for cat, mm in sorted(by_cat.items(), key=lambda kv: -len(kv[1])):
        L.append(f"\n## {cat} ({len(mm)} markets)\n")
        for h in CHECKPOINTS:
            samples = []
            for m in mm:
                p = _at(m["p"], m["close"] - h * 3600)
                if p:
                    samples.append((p[1], p[2], m["r"]))
            if len(samples) < 20:
                continue
            L.append(f"**{h} hour{'s' if h > 1 else ''} before close** ({len(samples)} markets)\n")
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
