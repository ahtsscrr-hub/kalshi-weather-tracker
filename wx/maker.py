"""Paper fills for resting (maker) orders.

A paper maker order is a buy resting at its limit price. It counts as filled only if a
later snapshot shows the ask on that side at or below the limit (someone was willing to
sell at our price), within FILL_WINDOW_H hours and before the market closes. Otherwise
it expires unfilled and costs nothing. Checked every run (every minute while the
watcher runs), so fills are judged on one-minute snapshots.

State: data/maker_fills.json {"strategy|key|ticker": {"status": "filled"|"expired", "ts": ...}}
"""
from datetime import timedelta

from .util import iso, now_utc, parse_iso, read_json, read_jsonl, write_json

FILL_WINDOW_H = 6


def order_key(d, b):
    return f"{d['strategy']}|{d.get('key') or d['event'] + '|' + d['window']}|{b['ticker']}"


def update(open_rows):
    now = now_utc()
    state = read_json("maker_fills.json", default={}) or {}
    quotes = {r["ticker"]: r for r in open_rows}
    changed = 0
    for d in read_jsonl("decisions.jsonl"):
        for b in d.get("bets", []):
            if b.get("order") != "maker":
                continue
            k = order_key(d, b)
            if k in state:
                continue
            placed = parse_iso(d["ts"])
            q = quotes.get(b["ticker"])
            ask = None if q is None else (q.get("yes_ask") if b["side"] == "yes" else q.get("no_ask"))
            if ask is not None and ask <= b["price"] and now > placed:
                state[k] = {"status": "filled", "ts": iso(now), "ask_seen": ask}
                changed += 1
            elif now - placed > timedelta(hours=FILL_WINDOW_H) or (q is None and now - placed > timedelta(minutes=30)):
                state[k] = {"status": "expired", "ts": iso(now)}
                changed += 1
    if changed:
        write_json("maker_fills.json", state)
    print(f"maker: {changed} paper orders filled/expired")
