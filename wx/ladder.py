"""Bracket-sum (ladder) check.

A city/day's brackets cover every possible temperature exactly once, so exactly one
pays $1. That gives two risk-free checks per event:
- buy YES on every bracket: costs the sum of YES asks (+ fees), always pays $1;
- buy NO on every bracket: costs the sum of NO asks (+ fees), always pays $(N-1).
If either costs less than it pays after fees, it's a locked-in profit (as long as the
quoted size is really there; the public feed doesn't show depth). The ladder_arb paper
strategy takes it, 10 sets at a time.
"""
import math
from collections import defaultdict

from .config import CONTRACTS_PER_BET
from .strategies import bucket_bounds, make_bet
from .config import KALSHI_API
from .util import get_json, iso, kalshi_fee, now_utc

C = CONTRACTS_PER_BET


def ladder(mk):
    """Brackets sorted low to high, or None if they don't tile the whole number line."""
    bs = []
    for m in mk:
        b = bucket_bounds(m)
        if not b:
            return None
        bs.append((b, m))
    bs.sort(key=lambda x: x[0][0])
    if not bs or bs[0][0][0] != -math.inf or bs[-1][0][1] != math.inf:
        return None
    for (b1, _), (b2, _) in zip(bs, bs[1:]):
        if abs(b1[1] - b2[0]) > 1e-9:
            return None
    return [m for _, m in bs]


def check(open_rows):
    by_event = defaultdict(list)
    for r in open_rows:
        if r.get("status") in ("active", "open", None) and r.get("event"):
            by_event[r["event"]].append(r)
    out = []
    for event, mk in sorted(by_event.items()):
        lad = ladder(mk)
        if not lad:
            continue
        n = len(lad)
        row = dict(event=event, n=n)
        asks = [m.get("yes_ask") for m in lad]
        bids = [m.get("yes_bid") for m in lad]
        noasks = [m.get("no_ask") for m in lad]
        if all(a is not None and 0 < a < 1 for a in asks):
            cost = sum(a * C for a in asks) + sum(kalshi_fee(a, C) for a in asks)
            row["sum_yes_ask"] = round(sum(asks), 3)
            row["all_yes_profit"] = round(C - cost, 2)
        if all(b is not None for b in bids):
            row["sum_yes_bid"] = round(sum(bids), 3)
        if all(a is not None and 0 < a < 1 for a in noasks):
            cost = sum(a * C for a in noasks) + sum(kalshi_fee(a, C) for a in noasks)
            row["all_no_profit"] = round(C * (n - 1) - cost, 2)
        row["markets"] = lad
        out.append(row)
    return out


def paper_bets(rows, done):
    """Decision rows for ladder_arb wherever a set locks in a profit after fees."""
    new = []
    for r in rows:
        for side, key in (("yes", "all_yes_profit"), ("no", "all_no_profit")):
            if r.get(key) is None or r[key] <= 0:
                continue
            dk = f"{r['event']}|all_{side}"
            if ("ladder_arb", dk) in done:
                continue
            bets = [b for m in r["markets"] for b in [make_bet(m, side, None)] if b]
            if len(bets) != r["n"]:
                continue
            depth = check_depth(bets)
            if depth is False:
                continue  # the quoted asks don't have 10 contracts behind them
            done.add(("ladder_arb", dk))
            series = r["event"].split("-")[0]
            new.append(dict(ts=iso(now_utc()), strategy="ladder_arb", window="ladder", key=dk, event=r["event"],
                            city=series, kind="ladder", target=r["event"].split("-")[1] if "-" in r["event"] else "",
                            mu=None, sigma=None, sources={}, note=f"buy {side.upper()} on all {r['n']} brackets, "
                            f"locked profit ${r[key]:.2f} per {C} sets", depth_checked=depth, bets=bets))
    return new


def _levels(book, side):
    """[(price_dollars, qty)] of resting bids on one side, from either payload format."""
    for k in (side + "_dollars", side):
        lv = book.get(k)
        if lv:
            out = []
            for p, q in lv:
                p = float(p)
                out.append((p / 100 if k == side and p > 1 else p, float(q)))
            return out
    return []


def check_depth(bets):
    """True if every leg has at least C contracts at its quoted ask (public order book),
    False if any leg doesn't, None if the book couldn't be read."""
    for b in bets:
        try:
            js = get_json(f"{KALSHI_API}/markets/{b['ticker']}/orderbook")
        except Exception:
            return None
        book = js.get("orderbook_fp") or js.get("orderbook") or {}
        # buying YES at a = selling into NO bids at 1-a, and vice versa
        opp = _levels(book, "no" if b["side"] == "yes" else "yes")
        need = 1 - b["price"] - 1e-9
        if sum(q for p, q in opp if p >= need) < b["contracts"]:
            return False
    return True


def table(rows, top=15):
    """Markdown: every event with a locked profit, plus the closest misses."""
    def best(r):
        return max(r.get("all_yes_profit", -99), r.get("all_no_profit", -99))
    rs = sorted(rows, key=best, reverse=True)
    pos = [r for r in rs if best(r) > 0]
    show = pos + [r for r in rs if best(r) <= 0][:max(0, top - len(pos))]
    lines = [f"Checked {len(rows)} complete ladders. Locked-in profit available on {len(pos)}.\n",
             "| Event | Brackets | Sum of YES asks | Sum of YES bids | Buy all YES: profit per 10 sets | Buy all NO: profit per 10 sets |",
             "| :--- | ---: | ---: | ---: | ---: | ---: |"]
    f = lambda v, fmt: "-" if v is None else fmt.format(v)
    for r in show:
        lines.append(f"| {r['event']} | {r['n']} | {f(r.get('sum_yes_ask'), '{:.2f}')} | {f(r.get('sum_yes_bid'), '{:.2f}')} | "
                     f"{f(r.get('all_yes_profit'), '${:.2f}')} | {f(r.get('all_no_profit'), '${:.2f}')} |")
    return "\n".join(lines)
