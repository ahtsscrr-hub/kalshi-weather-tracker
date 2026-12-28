"""Settle paper bets against official Kalshi results and write REPORT.md."""
import math
import os
from collections import defaultdict
from datetime import timedelta

from .config import CITIES, CONTRACTS_PER_BET, SERIES
from .maker import order_key
from .strategies import BLEND_SOURCES, MODEL_SOURCES, actual_for, get_bias, learn
from .util import ROOT, now_utc, read_json, read_jsonl, write_json

ORDER = ["market_favorite", "market_safe_no", "market_safe_no_97", "longshot_no", "nws_edge", "blend_edge", "blend_obs_edge", "blend_safe_no",
         "blend_maker", "calib_edge", "fade_nws_edge", "fade_blend_edge", "live_dead_no", "live_likely_yes", "ladder_arb",
         "fav95_nonweather", "gas_longshot_yes"]
DESCR = {
    "market_favorite": "Buy YES on the bucket the market likes most (baseline: trust the crowd).",
    "market_safe_no": "Buy NO on every bucket priced 90-97c, no model (baseline for high-probability bets).",
    "nws_edge": "NWS forecast high/low as a bell curve; take the single best bet with at least 5c expected edge after fees.",
    "blend_edge": "Same, but the forecast is an average of NWS + GFS/HRRR/NBM/ECMWF/ICON/GEM, each corrected for its learned bias.",
    "blend_obs_edge": "Blend, plus today's observed max/min so far (the high can't finish below what's already happened).",
    "blend_safe_no": "Buy NO at 97c or less only where the blend+obs model says YES has a 3% chance or less.",
    "blend_maker": "Same model as blend_obs_edge, but a resting buy at the bid (3c edge needed). Counts only if a later price snapshot trades through it within 6 hours; unfilled orders cost nothing.",
    "market_safe_no_97": "Stricter safe NO: buy NO only on buckets priced 97-99c (no model).",
    "longshot_no": "Long-shot fade: buy NO on every bracket whose YES midpoint is under 10c (no model), at up to 99c.",
    "calib_edge": "Blend+obs model odds averaged 50/50 with the market's midpoint (the raw model has been overconfident); bet only where a 3c edge remains after fees.",
    "fade_nws_edge": "Take the opposite side of every nws_edge bet, at the ask.",
    "fade_blend_edge": "Take the opposite side of every blend_edge bet, at the ask.",
    "fav95_nonweather": "Outside weather: in Companies, Elections and Financials markets scheduled to close within 24 hours, buy whichever side is offered at 95-99c (backtest idea). By-category results are in the \"Net by city\" table.",
    "gas_longshot_yes": "Outside weather: buy YES on AAA gas-price brackets priced 5-20c (midpoint) 18-30 hours before their scheduled close (backtest lead from Dec 28).",
    "ladder_arb": "Buy YES on every bracket (or NO on every bracket) of a city/day when the whole set costs less than it's guaranteed to pay, after fees.",
    "live_dead_no": "Live: buy NO on a bracket the observed high/low has already passed (or YES on one already won), whenever it's under 99c.",
    "live_likely_yes": "Live: after the afternoon peak (or morning low) looks done, buy YES on the bracket holding it if it's 90c or less.",
}


def money(x):
    return f"-${-x:,.2f}" if x < 0 else f"${x:,.2f}"


def settle():
    """Attach outcomes to every bet; return flat list of bet records."""
    results = read_json("meta/results.json", default={}) or {}
    fills = read_json("maker_fills.json", default={}) or {}
    bets = []
    void = {(v["strategy"], v["key"]) for v in (read_json("voided.json", default=[]) or [])}
    for d in read_jsonl("decisions.jsonl"):
        if (d["strategy"], d.get("key", d["event"])) in void:
            continue  # bets made by a rule that was later found to be buggy (see data/voided.json)
        for b in d.get("bets", []):
            r = results.get(b["ticker"])
            rec = dict(b, strategy=d["strategy"], window=d["window"], city=d["city"], kind=d["kind"],
                       target=d["target"], event=d["event"], money_in=round(b["cost"] + b["fee"], 2))
            if b.get("order") == "maker":
                f = fills.get(order_key(d, b), {}).get("status")
                rec["fill"] = f or "resting"
                if f != "filled":
                    rec["settled"] = False
                    rec["unfilled"] = f == "expired"
                    if rec["unfilled"]:
                        rec["money_in"] = 0.0
                    bets.append(rec)
                    continue
            if r and r.get("result") in ("yes", "no"):
                rec["settled"] = True
                rec["won"] = r["result"] == b["side"]
                rec["money_out"] = float(b["contracts"]) if rec["won"] else 0.0
            else:
                rec["settled"] = False
            bets.append(rec)
    return bets


def table(headers, rows, align=None):
    align = align or ["l"] + ["r"] * (len(headers) - 1)
    sep = ["---:" if a == "r" else ":---" for a in align]
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join(sep) + " |"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def scoreboard(bets, key):
    g = defaultdict(lambda: dict(n=0, won=0, mi=0.0, mo=0.0, pend=0, pend_in=0.0, rets=[]))
    for b in bets:
        s = g[key(b)]
        if b["settled"]:
            s["rets"].append((b["money_out"] - b["money_in"]) / b["money_in"] if b["money_in"] else 0.0)
            s["n"] += 1
            s["won"] += b["won"]
            s["mi"] += b["money_in"]
            s["mo"] += b["money_out"]
        elif not b.get("unfilled"):
            s["pend"] += 1
            s["pend_in"] += b["money_in"]
    return g


def roi_se(s):
    """Standard error of ROI from per-bet returns (bets are equal size, so the mean
    per-bet return approximates ROI). ROI within about 2 SE of zero is noise."""
    r = s.get("rets") or []
    n = len(r)
    if n < 2:
        return None
    m = sum(r) / n
    return (sum((x - m) ** 2 for x in r) / (n - 1)) ** 0.5 / n ** 0.5


MIN_BETS_FOR_LEADER = 30


def score_rows(g, keys):
    rows = []
    for k in keys:
        s = g.get(k)
        if not s:
            rows.append([f"`{k}`" if isinstance(k, str) else k, 0, "-", "-", "$0.00", "$0.00", "$0.00", "-", 0])
            continue
        net = s["mo"] - s["mi"]
        se = roi_se(s)
        rows.append([f"`{k}`" if isinstance(k, str) else k, s["n"], s["won"],
                     f"{100 * s['won'] / s['n']:.0f}%" if s["n"] else "-",
                     money(s["mi"]), money(s["mo"]), money(net),
                     (f"{100 * net / s['mi']:+.1f}%" + ("" if se is None else f" ± {100 * se:.0f}%")) if s["mi"] else "-",
                     f"{s['pend']} ({money(s['pend_in'])})"])
    return rows


def accuracy(decisions, results_by_event, cli):
    """Mean absolute error of every forecast source, the strategies' mu and the market."""
    err = defaultdict(list)
    seen = set()
    for d in decisions:
        a = actual_for(d["event"], d["kind"], d["city"], d["target"], results_by_event, cli)
        if a is None:
            continue
        k = (d["event"], d["window"])
        if k not in seen:
            seen.add(k)
            for s, v in (d.get("sources") or {}).items():
                err[(s, d["window"])].append(a - v)
            if d.get("market_mean") is not None:
                err[("market (price-implied)", d["window"])].append(a - d["market_mean"])
        if d.get("mu") is not None and d["strategy"] in ("nws_edge", "blend_edge"):
            err[(f"{d['strategy']} (bias-corrected)", d["window"])].append(a - d["mu"])
    return err


def brier(decisions, results):
    """Brier score of model probabilities vs the market's own prices, per strategy."""
    out = defaultdict(lambda: [0.0, 0.0, 0])
    for d in decisions:
        if not d.get("probs"):
            continue
        for suf, p in d["probs"].items():
            r = results.get(f"{d['event']}-{suf}")
            m = (d.get("mkt") or {}).get(suf)
            if not r or r.get("result") not in ("yes", "no") or m is None:
                continue
            y = 1.0 if r["result"] == "yes" else 0.0
            o = out[(d["strategy"], d["window"])]
            o[0] += (p - y) ** 2
            o[1] += (m - y) ** 2
            o[2] += 1
    return out


def health():
    rows = []
    for sub in ("kalshi", "forecasts", "obs"):
        d = os.path.join(ROOT, "data", sub)
        files = sorted(f for f in os.listdir(d) if f.endswith(".jsonl")) if os.path.isdir(d) else []
        n = 0
        if files:
            with open(os.path.join(d, files[-1])) as f:
                n = sum(1 for _ in f)
        rows.append([sub, len(files), files[-1][:10] if files else "-", n])
    return rows


def build():
    now = now_utc()
    results = read_json("meta/results.json", default={}) or {}
    results_by_event = defaultdict(list)
    for r in results.values():
        results_by_event[r["event"]].append(r)
    cli = read_json("meta/cli.json", default={}) or {}
    decisions = read_jsonl("decisions.jsonl")
    bets = settle()
    settled = [b for b in bets if b["settled"]]

    L = []
    L.append("# Kalshi weather paper-trading report")
    L.append(f"_Updated {now:%Y-%m-%d %H:%M} UTC. Paper trading only: no real orders. "
             f"Each bet is {CONTRACTS_PER_BET} contracts at the ask, with Kalshi's taker fee._\n")

    # ---- headline
    g = scoreboard(bets, lambda b: b["strategy"])
    # Rank by how sure we are the strategy beats zero (ROI / its standard error), not raw ROI,
    # and only once it has enough settled bets. A strategy selling insurance can top a raw ROI
    # ranking right up until the day it doesn't.
    eligible = [k for k in g if g[k]["mi"] > 0 and g[k]["n"] >= MIN_BETS_FOR_LEADER and roi_se(g[k])]
    ranked = sorted(eligible, key=lambda k: ((g[k]["mo"] - g[k]["mi"]) / g[k]["mi"]) / roi_se(g[k]), reverse=True)
    if ranked:
        best = ranked[0]
        s = g[best]
        roi, se = (s["mo"] - s["mi"]) / s["mi"], roi_se(s)
        verdict = ("clearly ahead of breaking even" if roi > 2 * se else
                   "clearly losing" if roi < -2 * se else "not yet distinguishable from breaking even")
        L.append(f"**Most convincing so far: `{best}`**, {money(s['mo'] - s['mi'])} on {money(s['mi'])} put in "
                 f"across {s['n']} settled bets ({100 * roi:+.1f}% ± {100 * se:.0f}%), {verdict}. "
                 f"{DESCR.get(best, '')}\n")
    elif any(g[k]["n"] for k in g):
        L.append(f"**No leader yet:** no strategy has {MIN_BETS_FOR_LEADER} settled bets.\n")
    else:
        L.append("**No settled bets yet.** Bets settle the morning after each market's day.\n")
    L.append("_ROI ± is one standard error. Anything within about two standard errors of 0% could still be luck. "
             "Strategies that collect small amounts most days (safe NOs, dead-bracket NOs) can look great until one bad loss._\n")

    L.append("## Money in vs money out, by strategy\n")
    L.append(table(["Strategy", "Settled bets", "Won", "Win %", "Money in", "Money out", "Net", "ROI", "Pending (at risk)"],
                   score_rows(g, ORDER)))
    L.append("\nMoney in = contract cost + fees. Money out = $1 per winning contract.\n")

    L.append("## By decision time\n")
    L.append("`D-1_evening` decides 4-9pm local the day before. `D0_morning` decides 7-11am local on the day. `D0_live` bets are placed whenever a live flag appears (see LIVE.md).\n")
    gw = scoreboard(bets, lambda b: f"{b['strategy']} / {b['window']}")
    L.append(table(["Strategy / window", "Settled bets", "Won", "Win %", "Money in", "Money out", "Net", "ROI", "Pending"],
                   score_rows(gw, sorted(gw))))

    L.append("\n## Net by city\n")
    cities = sorted({b["city"] for b in settled})
    if cities:
        gc = defaultdict(float)
        for b in settled:
            gc[(b["strategy"], b["city"])] += b["money_out"] - b["money_in"]
        rows = [[f"`{s}`"] + [money(gc[(s, c)]) if (s, c) in gc else "-" for c in cities] for s in ORDER]
        L.append(table(["Strategy"] + cities, rows))
    else:
        L.append("_Nothing settled yet._")

    # ---- costs
    L.append("\n## What each bet really costs\n")
    L.append("Every paper bet buys at the ask (maker orders at their limit). Spread paid = ask minus the bid/ask midpoint, "
             "the hidden cost of crossing the spread. Breakeven = the win rate the bets need just to get money back "
             "after fees. A strategy only makes money if its actual win rate beats its breakeven.\n")
    rows = []
    for st in ORDER:
        bs = [b for b in bets if b["strategy"] == st and not b.get("unfilled") and b.get("fill") != "resting"]
        if not bs:
            continue
        n = len(bs)
        fees = sum(b["fee"] for b in bs)
        sp_bs = [b for b in bs if b.get("spread_cost") is not None]
        spread = sum(b["spread_cost"] for b in sp_bs)
        cost = sum(b["cost"] for b in bs)
        be = sum(b.get("breakeven", b["price"] + b["fee"] / b["contracts"]) for b in bs) / n
        st_set = [b for b in bs if b["settled"]]
        wr = f"{100 * sum(b['won'] for b in st_set) / len(st_set):.0f}%" if st_set else "-"
        pm = [b["p_model"] for b in bs if b.get("p_model") is not None]
        rows.append([f"`{st}`", n, money(cost), money(fees),
                     money(spread) + ("" if len(sp_bs) == n else f" ({len(sp_bs)} bets)") if sp_bs else "not logged yet",
                     f"{100 * be:.0f}%", wr,
                     f"{100 * sum(pm) / len(pm):.0f}%" if pm else "-",
                     f"{100 * (fees + spread) / cost:.1f}%" if cost else "-"])
    L.append(table(["Strategy", "Bets", "Contract cost", "Fees", "Spread paid", "Breakeven win rate", "Actual win rate",
                    "Model's win chance", "Fees+spread as % of cost"], rows) if rows else "_No bets yet._")
    mk = [b for b in bets if b.get("order") == "maker"]
    if mk:
        nf = sum(1 for b in mk if b.get("fill") == "filled")
        ne = sum(1 for b in mk if b.get("fill") == "expired")
        L.append(f"\nMaker orders: {len(mk)} placed, {nf} filled, {ne} expired unfilled, {len(mk) - nf - ne} still resting"
                 + (f" (fill rate {100 * nf / (nf + ne):.0f}% of decided orders)." if nf + ne else "."))

    # ---- per-station bias
    L.append("\n## Bias correction by station\n")
    L.append("Average correction added to the blend's forecasts for each settlement station, in °F (+ means the "
             "forecasts have been running cold there, so they get nudged up). It starts from a 60-day backfill of model "
             "forecasts against the NWS climate report and keeps learning from each settled day.\n")
    bias, _ = learn(decisions, results_by_event, cli)
    rows = []
    for city in [c for c in CITIES if c in {v[0] for v in SERIES.values()}]:
        r = [city]
        for kind in ("high", "low"):
            for w in ("D-1_evening", "D0_morning"):
                vals = [get_bias(bias, s, kind, w, city) for s in BLEND_SOURCES if (s, kind, w) in bias]
                r.append(f"{sum(vals) / len(vals):+.1f}" if vals else "-")
        rows.append(r)
    L.append(table(["Station", "High, day before", "High, morning of", "Low, day before", "Low, morning of"], rows))

    # ---- why
    L.append("\n## Why: who forecast the temperature best\n")
    L.append("Error = official value minus forecast, in °F. The market row uses the temperature implied by bucket prices. "
             "If a forecast source has lower error than the market, a strategy built on it has a real chance of an edge.\n")
    err = accuracy(decisions, results_by_event, cli)
    rows = []
    for (src, w), e in sorted(err.items(), key=lambda kv: (kv[0][1], sum(abs(x) for x in kv[1]) / len(kv[1]))):
        n = len(e)
        rows.append([src, w, n, f"{sum(abs(x) for x in e) / n:.2f}", f"{sum(e) / n:+.2f}",
                     f"{100 * sum(1 for x in e if abs(x) < 1.0) / n:.0f}%"])
    L.append(table(["Source", "Window", "Days", "Avg miss °F", "Bias °F (+ = ran cold)", "Within 1°F"], rows)
             if rows else "_No settled days yet._")

    L.append("\n## Why: are the model's probabilities better than the market's?\n")
    L.append("Brier score (lower is better) on every bucket. If the model beats the market here, its bets should profit over time.\n")
    br = brier(decisions, results)
    rows = [[f"`{s}`", w, n, f"{m / n:.4f}", f"{mk / n:.4f}", "model" if m < mk else "market"]
            for (s, w), (m, mk, n) in sorted(br.items())]
    L.append(table(["Strategy", "Window", "Buckets", "Model Brier", "Market Brier", "Better"], rows)
             if rows else "_No settled days yet._")

    L.append("\n## Recent settled bets\n")
    recent = sorted(settled, key=lambda b: (b["target"], b["strategy"]), reverse=True)[:30]
    rows = [[b["target"], b["city"], b["kind"], f"`{b['strategy']}`", b["window"], b.get("sub") or b["ticker"],
             b["side"].upper(), f"{b['price']:.2f}", money(b["money_in"]), money(b["money_out"]),
             "won" if b["won"] else "lost"] for b in recent]
    L.append(table(["Day", "City", "High/low", "Strategy", "Window", "Bucket", "Side", "Price", "In", "Out", "Result"], rows)
             if rows else "_None yet._")

    L.append("\n## Open paper bets\n")
    pend = sorted((b for b in bets if not b["settled"]), key=lambda b: (b["target"], b["city"], b["strategy"]))
    rows = [[b["target"], b["city"], b["kind"], f"`{b['strategy']}`", b["window"], b.get("sub") or b["ticker"],
             b["side"].upper(), f"{b['price']:.2f}", "-" if b.get("p_model") is None else f"{b['p_model']:.0%}",
             money(b["money_in"])] for b in pend[:60]]
    L.append(table(["Day", "City", "High/low", "Strategy", "Window", "Bucket", "Side", "Price", "Model chance", "In"], rows)
             if rows else "_None right now._")

    L.append("\n## Strategies\n")
    for s in ORDER:
        L.append(f"- `{s}`: {DESCR[s]}")

    L.append("\n## Data collected\n")
    L.append(table(["Feed", "Days stored", "Latest file", "Rows in latest file"], health()))
    meta = read_json("meta/series.json", default={}) or {}
    unmapped = sorted(t for t, v in meta.items() if not t.startswith("_") and not v.get("mapped"))
    L.append(f"\nKalshi temperature series seen: {sum(1 for t in meta if not t.startswith('_'))}. "
             f"Tracked with weather data: {sum(1 for t in meta if t in SERIES)}. "
             f"Prices only (not mapped to a US station yet): {', '.join(unmapped) if unmapped else 'none'}.")
    voided = read_json("voided.json", default=[]) or []
    if voided:
        L.append(f"\nVoided paper decisions (made by a rule later found buggy, excluded from all scoring): {len(voided)}. "
                 "Reasons: " + "; ".join(sorted({v.get('reason', '') for v in voided})) + ". See data/voided.json.")
    L.append(f"\nCLI reports stored: {sum(1 for k in cli if '|' in k)}. Settled Kalshi markets stored: {len(results)}.")

    with open(os.path.join(ROOT, "REPORT.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # machine-readable summary for anything that wants it
    write_json("summary.json", {
        "updated": now.isoformat(),
        "strategies": {k: dict(v) for k, v in g.items()},
    })
    print(f"report: {len(bets)} bets ({len(settled)} settled)")
