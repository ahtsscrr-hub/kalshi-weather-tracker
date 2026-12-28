"""Paper strategy outside weather: buy 95c+ favorites close to their scheduled close.

The backtest found that in Companies, Elections and Financials, sides priced 95c or more
in the final day almost always won. The profit per contract is tiny (fees eat most of it)
and one loss wipes out many wins, so this tracks it with real one-minute prices before
anyone trusts it.

Rule (fav95_nonweather): for markets in those categories scheduled to close within 24
hours, with at least 100 contracts traded, buy whichever side is offered at 95-99c,
once per market. Settled from Kalshi's own result.
"""
from datetime import timedelta

from .config import CONTRACTS_PER_BET, KALSHI_API
from .kalshi import normalize_market
from .strategies import make_bet
from .util import append_jsonl, get_json, iso, now_utc, parse_iso, read_json, read_jsonl, write_json

CATEGORIES = {"Companies", "Elections", "Financials"}
STRATEGY = "fav95_nonweather"
HOURS_AHEAD = 24

# Gas-price long shots (backtest lead, Dec 28): AAA gas-price brackets priced 5-20c about a
# day before their scheduled close won 18-27% of the time. Only the gas series showed it.
GAS_STRATEGY = "gas_longshot_yes"
GAS_PREFIX = "KXAAAGAS"
GAS_WINDOW_H = (18, 30)
MIN_VOLUME = 100
MAX_PAGES = 15


def run():
    cats = (read_json("backtest/state.json", default={}) or {}).get("category", {})
    if not cats:
        print("nonweather: no category map yet")
        return
    now = now_utc()
    decisions = read_jsonl("decisions.jsonl")
    done = {d.get("key") for d in decisions if d["strategy"] == STRATEGY}
    gas_done = {d.get("key") for d in decisions if d["strategy"] == GAS_STRATEGY}
    new, cursor, seen = [], None, 0
    for _ in range(MAX_PAGES):
        params = {"status": "open", "limit": 1000, "min_close_ts": int(now.timestamp()),
                  "max_close_ts": int((now + timedelta(hours=max(HOURS_AHEAD, GAS_WINDOW_H[1]))).timestamp())}
        if cursor:
            params["cursor"] = cursor
        try:
            js = get_json(KALSHI_API + "/markets", params)
        except Exception as e:
            print("nonweather list", e)
            break
        for m in js.get("markets", []) or []:
            seen += 1
            series = (m.get("event_ticker") or "").split("-")[0]
            close = parse_iso(m.get("close_time"))
            hours_left = (close - now).total_seconds() / 3600 if close else 99
            if series.startswith(GAS_PREFIX) and m.get("ticker") not in gas_done \
                    and GAS_WINDOW_H[0] <= hours_left <= GAS_WINDOW_H[1]:
                r = normalize_market(m, iso(now))
                if r.get("yes_bid") is not None and r.get("yes_ask") is not None \
                        and 0.05 <= (r["yes_bid"] + r["yes_ask"]) / 2 < 0.20:
                    b = make_bet(r, "yes", None)
                    if b:
                        gas_done.add(r["ticker"])
                        new.append(dict(ts=iso(now), strategy=GAS_STRATEGY, window="nonweather", key=r["ticker"],
                                        event=r["event"], city="Gas prices", kind="nonweather",
                                        target=close.date().isoformat(), mu=None, sigma=None, sources={},
                                        note=f"YES at {r['yes_ask']:.2f}, {hours_left:.0f}h before close",
                                        close_time=m.get("close_time"), bets=[b]))
            cat = cats.get(series)
            if cat not in CATEGORIES or m.get("ticker") in done or hours_left > HOURS_AHEAD:
                continue
            if float(m.get("volume_fp") or m.get("volume") or 0) < MIN_VOLUME:
                continue
            r = normalize_market(m, iso(now))
            for side in ("yes", "no"):
                ask = r.get(side + "_ask")
                if ask is not None and 0.95 <= ask <= 0.99:
                    b = make_bet(r, side, None)
                    if b:
                        done.add(r["ticker"])
                        new.append(dict(ts=iso(now), strategy=STRATEGY, window="nonweather", key=r["ticker"],
                                        event=r["event"], city=cat, kind="nonweather",
                                        target=close.date().isoformat() if close else "", mu=None, sigma=None,
                                        sources={}, note=f"{cat}: {side.upper()} at {ask:.2f}, closes {m.get('close_time')}",
                                        close_time=m.get("close_time"), bets=[b]))
                    break
        cursor = js.get("cursor")
        if not cursor:
            break
    append_jsonl("decisions.jsonl", new)
    settle_pending(decisions)
    print(f"nonweather: scanned {seen} markets closing within {HOURS_AHEAD}h, {len(new)} new paper bets")


def settle_pending(decisions):
    """Fetch results for this strategy's markets that have closed (weather results come from kalshi.py)."""
    results = read_json("meta/results.json", default={}) or {}
    now = now_utc()
    pending = [d["key"] for d in decisions if d["strategy"] in (STRATEGY, GAS_STRATEGY) and d.get("key") not in results
               and d.get("close_time") and parse_iso(d["close_time"]) < now]
    added = 0
    for i in range(0, min(len(pending), 400), 100):
        batch = pending[i:i + 100]
        try:
            js = get_json(KALSHI_API + "/markets", {"tickers": ",".join(batch), "limit": 100})
        except Exception as e:
            print("nonweather settle", e)
            continue
        for m in js.get("markets", []) or []:
            if m.get("result") in ("yes", "no"):
                r = normalize_market(m, iso(now))
                r["expiration_value"] = m.get("expiration_value")
                results[m["ticker"]] = r
                added += 1
    if added:
        write_json("meta/results.json", results)
    if pending:
        print(f"nonweather: {added} of {len(pending)} closed markets settled")
