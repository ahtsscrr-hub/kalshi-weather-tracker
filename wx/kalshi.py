"""Kalshi public market data (no account needed, read-only)."""
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta

from .config import KALSHI_API, SERIES
from .util import append_jsonl, daily_file, get_json, iso, now_utc, read_json, write_json

TEMP_SERIES_RE = re.compile(r"^KX(HIGH|LOW)")


def _price(m, name):
    """Kalshi moved to *_dollars string fields; older payloads use integer cents."""
    v = m.get(name + "_dollars")
    if v not in (None, ""):
        try:
            return round(float(v), 4)
        except ValueError:
            pass
    v = m.get(name)
    if isinstance(v, (int, float)):
        return round(v / 100.0, 4)
    return None


def _num(m, *names):
    for n in names:
        v = m.get(n)
        if v not in (None, ""):
            try:
                return float(v)
            except (TypeError, ValueError):
                pass
    return None


def normalize_market(m, ts):
    yes_bid, yes_ask = _price(m, "yes_bid"), _price(m, "yes_ask")
    no_bid, no_ask = _price(m, "no_bid"), _price(m, "no_ask")
    if no_ask is None and yes_bid is not None:
        no_ask = round(1 - yes_bid, 4)
    if no_bid is None and yes_ask is not None:
        no_bid = round(1 - yes_ask, 4)
    return {
        "ts": ts,
        "ticker": m.get("ticker"),
        "event": m.get("event_ticker"),
        "series": (m.get("event_ticker") or "").split("-")[0],
        "sub": m.get("yes_sub_title") or m.get("subtitle"),
        "strike_type": m.get("strike_type"),
        "floor": _num(m, "floor_strike"),
        "cap": _num(m, "cap_strike"),
        "yes_bid": yes_bid, "yes_ask": yes_ask, "no_bid": no_bid, "no_ask": no_ask,
        "last": _price(m, "last_price"),
        "volume": _num(m, "volume_fp", "volume"),
        "oi": _num(m, "open_interest_fp", "open_interest"),
        "status": m.get("status"),
        "result": m.get("result") or None,
        "close_time": m.get("close_time"),
    }


def discover_series(force=False):
    """Refresh the list of temperature series once a day."""
    meta = read_json("meta/series.json", default={}) or {}
    today = now_utc().date().isoformat()
    if meta.get("_refreshed") == today and not force:
        return meta
    found = {}
    cursor = None
    for _ in range(20):
        params = {"category": "Climate and Weather", "limit": 200}
        if cursor:
            params["cursor"] = cursor
        try:
            js = get_json(KALSHI_API + "/series", params)
        except Exception as e:
            print("series discovery failed:", e)
            break
        for s in js.get("series", []) or []:
            t = s.get("ticker", "")
            if TEMP_SERIES_RE.match(t) and (s.get("frequency") in ("daily", "custom", None)):
                found[t] = {
                    "title": s.get("title"),
                    "frequency": s.get("frequency"),
                    "settlement_sources": s.get("settlement_sources"),
                    "fee_type": s.get("fee_type"),
                    "fee_multiplier": s.get("fee_multiplier"),
                    "mapped": t in SERIES,
                }
        cursor = js.get("cursor")
        if not cursor:
            break
    if found:
        found["_refreshed"] = today
        write_json("meta/series.json", found)
        return found
    return meta


def collect(full=True):
    """full=False (the quick live pass) only refreshes open markets of mapped series."""
    ts = iso(now_utc())
    if full:
        meta = discover_series()
        tickers = sorted(set(SERIES) | {t for t in meta if not t.startswith("_")})
    else:
        meta = read_json("meta/series.json", default={}) or {}
        tickers = sorted(t for t in SERIES if t in meta) or sorted(SERIES)
    rows, rules = [], read_json("meta/event_rules.json", default={}) or {}
    results = read_json("meta/results.json", default={}) or {}
    new_results = 0
    min_close = int((now_utc() - timedelta(days=4)).timestamp())
    active_series = 0
    def fetch(t):
        out = {"t": t, "open": None, "settled": None}
        try:
            out["open"] = get_json(KALSHI_API + "/events", {"series_ticker": t, "status": "open",
                                                            "with_nested_markets": "true", "limit": 20})
        except Exception as e:
            print("kalshi open", t, e)
        if full:  # recently settled markets give the official outcome
            try:
                out["settled"] = get_json(KALSHI_API + "/markets", {"series_ticker": t, "status": "settled",
                                                                    "min_close_ts": min_close, "limit": 200})
            except Exception as e:
                print("kalshi settled", t, e)
        return out

    with ThreadPoolExecutor(max_workers=6) as ex:
        fetched = list(ex.map(fetch, tickers))
    for f in fetched:
        got = False
        for ev in (f["open"] or {}).get("events", []) or []:
            for m in ev.get("markets", []) or []:
                rows.append(normalize_market(m, ts))
                got = True
            if ev.get("event_ticker") and ev["event_ticker"] not in rules:
                ms = ev.get("markets") or [{}]
                rules[ev["event_ticker"]] = (ms[0].get("rules_primary") or "")[:600]
        for m in (f["settled"] or {}).get("markets", []) or []:
            tk = m.get("ticker")
            got = True
            if tk and m.get("result") in ("yes", "no") and tk not in results:
                r = normalize_market(m, ts)
                r["expiration_value"] = m.get("expiration_value")
                r["settled_ts"] = m.get("settlement_ts") or m.get("close_time")
                results[tk] = r
                new_results += 1
        active_series += got
    write_json("meta/event_rules.json", rules)
    write_json("meta/results.json", results)
    # meta/markets.json: static info + latest quote for every open market.
    # Daily files: one compact row per market whenever its quote changes.
    markets = read_json("meta/markets.json", default={}) or {}
    quote_keys = ("yes_bid", "yes_ask", "no_bid", "no_ask", "last")
    changed = []
    for r in rows:
        prev = markets.get(r["ticker"])
        if prev is None or any(prev.get(k) != r.get(k) for k in quote_keys):
            changed.append({k: r[k] for k in ("ts", "ticker", "volume", "oi") + quote_keys})
        markets[r["ticker"]] = r
    keep_after = (now_utc() - timedelta(days=5)).isoformat()
    markets = {k: v for k, v in markets.items() if (v.get("close_time") or "9") >= keep_after}
    write_json("meta/markets.json", markets)
    n = append_jsonl("kalshi/" + daily_file(), changed)
    print(f"kalshi: {len(rows)} open markets, {n} changed quotes from {active_series} active series, {new_results} new settlements")
    return rows
