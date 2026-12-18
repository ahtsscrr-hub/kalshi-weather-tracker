"""Paper-trading strategies. Nothing here places orders: it only writes decisions to
data/decisions.jsonl, which settle.py scores later against official outcomes.

Each strategy decides once per (event, window). Every decision is logged even when
it makes no bet, so forecast accuracy and calibration can be measured for all of them.
"""
import math
from collections import defaultdict
from datetime import date, timedelta

from .config import CITIES, CONTRACTS_PER_BET, SERIES, WINDOWS
from .util import (append_jsonl, iso, kalshi_fee, local_std, norm_cdf, now_utc, parse_event_date,
                   parse_iso, read_dir_jsonl, read_json, read_jsonl)

MODEL_SOURCES = ["nws_grid", "nws_text", "nws_hourly", "om_best", "om_gfs", "om_hrrr",
                 "om_nbm", "om_ecmwf", "om_icon", "om_gem"]
# The blend skips sources that duplicate another (NWS text = grid, best_match = a mix of the others)
BLEND_SOURCES = ["nws_grid", "nws_hourly", "om_gfs", "om_hrrr", "om_nbm", "om_ecmwf", "om_icon", "om_gem"]
MAKER_MIN_EDGE = 0.03  # maker orders also face adverse selection, which the fill test measures
MIN_EDGE = 0.05  # dollars of expected value per contract, after fees


# ------------------------------------------------------------------ probability helpers
def bucket_bounds(m):
    """Continuous temperature range [lo, hi) that makes this market resolve YES.

    Settlement temperatures are whole degrees, so "47-48" means 46.5 <= X < 48.5,
    "above 52" means X >= 52.5 and "below 45" means X < 44.5.
    """
    st, fl, cp = m.get("strike_type"), m.get("floor"), m.get("cap")
    if st == "between" and fl is not None and cp is not None:
        return fl - 0.5, cp + 0.5
    if st == "greater" and fl is not None:
        return fl + 0.5, math.inf
    if st == "less" and cp is not None:
        return -math.inf, cp - 0.5
    return None


def prob_in(lo, hi, mu, sigma, floor_obs=None, ceil_obs=None):
    """P(lo <= X < hi) for X ~ Normal(mu, sigma), optionally truncated by what has
    already been observed today (the high can't end below the max so far)."""
    def cdf(x):
        if x == math.inf:
            return 1.0
        if x == -math.inf:
            return 0.0
        return norm_cdf((x - mu) / sigma)
    a, b = -math.inf, math.inf
    if floor_obs is not None:
        a = floor_obs - 0.5
    if ceil_obs is not None:
        b = ceil_obs + 0.5
    denom = cdf(b) - cdf(a)
    if denom < 1e-6:
        return None
    lo2, hi2 = max(lo, a), min(hi, b)
    if hi2 <= lo2:
        return 0.0
    return max(0.0, min(1.0, (cdf(hi2) - cdf(lo2)) / denom))


# ------------------------------------------------------------------ learned corrections
def actual_for(event, kind, city, target, results_by_event, cli):
    """Official value: Kalshi's expiration value, else the NWS CLI report."""
    for r in results_by_event.get(event, []):
        try:
            return float(r.get("expiration_value"))
        except (TypeError, ValueError):
            pass
    c = cli.get(f"{city}|{target}")
    if c and not cli_is_prelim(c, target):
        v = c.get("high" if kind == "high" else "low")
        if v is not None:
            return float(v)
    return None


def cli_is_prelim(c, target):
    """NWS issues a same-afternoon CLI before the day is over; only the one issued after
    local midnight (08Z covers every CONUS zone) is final."""
    if c.get("prelim") is not None:
        return c["prelim"]
    issued = c.get("issued")
    if c.get("src") == "nws_cli" and issued:
        t = target if isinstance(target, str) else target.isoformat()
        nxt = (date.fromisoformat(t) + timedelta(days=1)).isoformat()
        return issued < f"{nxt}T08:00"
    return False


BIAS_K_POOL = 10   # pooled bias shrinks toward 0 until it has ~10 days behind it
BIAS_K_CITY = 5    # a station's own bias shrinks toward the pooled one until ~5 days


def learn(decisions, results_by_event, cli):
    """Per-source bias (pooled and per station) and per-strategy error spread.

    Errors are official value minus forecast, so a positive bias means the source ran
    cold and gets nudged up. History comes from the tracker's own decisions plus a
    60-day backfill of model forecasts (data/meta/backfill_errors.json)."""
    src_err = defaultdict(list)       # (source, kind, window, city) -> actual - forecast
    strat_err = defaultdict(list)     # (strategy, window) -> actual - mu
    seen_src = set()
    for d in decisions:
        a = actual_for(d["event"], d["kind"], d["city"], d["target"], results_by_event, cli)
        if a is None:
            continue
        if d.get("mu") is not None:
            strat_err[(d["strategy"], d["window"])].append(a - d["mu"])
        k = (d["event"], d["window"])
        if k not in seen_src:
            seen_src.add(k)
            for s, v in (d.get("sources") or {}).items():
                src_err[(s, d["kind"], d["window"], d["city"])].append(a - v)
    for key, errs in (read_json("meta/backfill_errors.json", default={}) or {}).items():
        s, kind, window, city = key.split("|")
        src_err[(s, kind, window, city)].extend(errs)
    pooled = defaultdict(list)
    for (s, kind, window, city), errs in src_err.items():
        pooled[(s, kind, window)].extend(errs)
    bias = {}
    for k, errs in pooled.items():
        n = len(errs)
        bias[k] = sum(errs) / (n + BIAS_K_POOL)
    for (s, kind, window, city), errs in src_err.items():
        pb = bias[(s, kind, window)]
        bias[(s, kind, window, city)] = (sum(errs) + BIAS_K_CITY * pb) / (len(errs) + BIAS_K_CITY)
    spread = {}
    for k, errs in strat_err.items():
        n = len(errs)
        if n >= 5:
            m = sum(errs) / n
            spread[k] = (math.sqrt(sum((e - m) ** 2 for e in errs) / (n - 1)), n)
    return bias, spread


def calibrated_sigma(strategy, window, spread):
    prior = WINDOWS[window]["prior_sigma"]
    if (strategy, window) in spread:
        s, n = spread[(strategy, window)]
        return math.sqrt((n * s * s + 10 * prior * prior) / (n + 10))
    return prior


# ------------------------------------------------------------------ observations
def obs_extremes(target, city):
    """Max/min observed so far on the target local-standard day (METAR)."""
    c = CITIES[city]
    rows = read_dir_jsonl("obs", since=target - timedelta(days=1))
    temps = []
    for r in rows:
        if r.get("station") != c["station"] or r.get("temp_f") is None:
            continue
        t = parse_iso(r["obs_time"])
        if local_std(t, c["std_offset"]).date() == target:
            temps.append(r["temp_f"])
    if not temps:
        return None, None
    return math.floor(max(temps) + 0.5), math.floor(min(temps) + 0.5)  # half-up, not banker's rounding


# ------------------------------------------------------------------ bet helpers
def make_bet(m, side, p_side, order="taker", limit=None):
    """A paper order for CONTRACTS_PER_BET contracts.

    Taker: buys at the ask now. Maker: rests a buy at `limit` (default: the current bid)
    and only counts if the market later trades through it (see wx/maker.py).
    Every bet records bid, ask, spread cost, fee and its true breakeven win rate.
    """
    bid = m["yes_bid"] if side == "yes" else m["no_bid"]
    ask = m["yes_ask"] if side == "yes" else m["no_ask"]
    price = ask if order == "taker" else (limit if limit is not None else bid)
    if price is None or price <= 0 or price >= 1:
        return None
    fee = kalshi_fee(price, CONTRACTS_PER_BET, maker=(order == "maker"))
    cost = round(price * CONTRACTS_PER_BET, 2)
    mid = round((bid + ask) / 2, 4) if bid is not None and ask is not None else None
    ev = None if p_side is None else round(p_side - price - fee / CONTRACTS_PER_BET, 4)
    return dict(ticker=m["ticker"], sub=m.get("sub"), side=side, order=order, price=price, bid=bid, ask=ask,
                mid=mid, contracts=CONTRACTS_PER_BET, cost=cost, fee=fee,
                spread_cost=None if mid is None else round((price - mid) * CONTRACTS_PER_BET, 3),
                breakeven=round(price + fee / CONTRACTS_PER_BET, 4),
                p_model=None if p_side is None else round(p_side, 4), ev_per_contract=ev)


def best_edge_bet(markets, probs, min_edge=MIN_EDGE):
    best = None
    for m in markets:
        p = probs.get(m["ticker"])
        if p is None:
            continue
        for side, ps in (("yes", p), ("no", 1 - p)):
            b = make_bet(m, side, ps)
            if b and b["ev_per_contract"] >= min_edge and (best is None or b["ev_per_contract"] > best["ev_per_contract"]):
                best = b
    return [best] if best else []


# ------------------------------------------------------------------ strategies
def get_bias(bias, s, kind, window, city):
    return bias.get((s, kind, window, city), bias.get((s, kind, window), 0.0))


def model_mu(sources, kind, window, bias, use, city=None):
    vals = []
    for s in use:
        if s in sources:
            vals.append(sources[s] + get_bias(bias, s, kind, window, city))
    if not vals:
        return None, None
    mu = sum(vals) / len(vals)
    spread = math.sqrt(sum((v - mu) ** 2 for v in vals) / len(vals)) if len(vals) > 1 else 0.0
    return mu, spread


def run_strategies(ctx):
    """Return {strategy_name: (mu, sigma, probs, bets, note)} for one event/window."""
    out = {}
    mk, kind, window, sources = ctx["markets"], ctx["kind"], ctx["window"], ctx["sources"]
    bias, spread = ctx["bias"], ctx["spread"]
    lo_obs = ctx["obs_max"] if kind == "high" else None
    hi_obs = ctx["obs_min"] if kind == "low" else None

    def probs_for(mu, sigma, use_obs):
        pr = {}
        for m in mk:
            b = bucket_bounds(m)
            if b:
                pr[m["ticker"]] = prob_in(b[0], b[1], mu, sigma,
                                          lo_obs if use_obs else None, hi_obs if use_obs else None)
        return pr

    # 1. Market favorite (baseline: trust the crowd, buy the most likely bucket)
    fav = max((m for m in mk if m.get("yes_ask")), key=lambda m: m["yes_ask"], default=None)
    out["market_favorite"] = (None, None, {}, [b for b in [fav and make_bet(fav, "yes", None)] if b],
                              "buy YES on the market's top bucket")

    # 2. Market safe NO (baseline for Aiden's style: buy NO at 90-97c, no model)
    bets = [b for m in mk if m.get("no_ask") and 0.90 <= m["no_ask"] <= 0.97
            for b in [make_bet(m, "no", None)] if b]
    out["market_safe_no"] = (None, None, {}, bets, "buy NO on every bucket priced 90-97c")

    # 2b. Strict safe NO: only 97-99c
    bets = [b for m in mk if m.get("no_ask") and 0.97 <= m["no_ask"] <= 0.99
            for b in [make_bet(m, "no", None)] if b]
    out["market_safe_no_97"] = (None, None, {}, bets, "buy NO on every bucket priced 97-99c")

    # 2c. Long-shot fade: long shots tend to be overpriced in betting markets, so sell YES
    #     (buy NO) on every bracket whose YES midpoint is under 10c
    bets = [b for m in mk if m.get("yes_bid") is not None and m.get("yes_ask") is not None
            and (m["yes_bid"] + m["yes_ask"]) / 2 < 0.10 and m.get("no_ask") and m["no_ask"] <= 0.99
            for b in [make_bet(m, "no", None)] if b]
    out["longshot_no"] = (None, None, {}, bets, "buy NO on every bracket whose YES midpoint is under 10c")

    # 3. NWS only
    nws = sources.get("nws_grid", sources.get("nws_text"))
    if nws is not None:
        mu = nws + get_bias(bias, "nws_grid" if "nws_grid" in sources else "nws_text", kind, window, ctx["city"])
        sg = calibrated_sigma("nws_edge", window, spread)
        pr = probs_for(mu, sg, False)
        out["nws_edge"] = (mu, sg, pr, best_edge_bet(mk, pr), "NWS forecast vs price, best +EV bet")

    # 4. Blend of every forecast source (bias-corrected)
    mu, sp = model_mu(sources, kind, window, bias, BLEND_SOURCES, ctx["city"])
    if mu is not None:
        sg = max(calibrated_sigma("blend_edge", window, spread), sp)
        pr = probs_for(mu, sg, False)
        out["blend_edge"] = (mu, sg, pr, best_edge_bet(mk, pr), "all-model blend vs price, best +EV bet")

        # 5. Blend + what's already been observed today
        sg2 = max(calibrated_sigma("blend_obs_edge", window, spread), sp)
        pr2 = probs_for(mu, sg2, True)
        out["blend_obs_edge"] = (mu, sg2, pr2, best_edge_bet(mk, pr2),
                                 "blend truncated by today's observed max/min")

        # 6. Blend-confirmed safe NO (Aiden's style with a model filter)
        bets = []
        for m in mk:
            p = pr2.get(m["ticker"])
            if p is not None and p <= 0.03 and m.get("no_ask") and m["no_ask"] <= 0.97:
                b = make_bet(m, "no", 1 - p)
                if b and b["ev_per_contract"] > 0:
                    bets.append(b)
        out["blend_safe_no"] = (mu, sg2, pr2, bets, "NO at <=97c only where the blend says <=3% YES")

        # 7. Same blend+obs model, but as a resting maker order at the bid
        best = None
        for m in mk:
            p = pr2.get(m["ticker"])
            if p is None:
                continue
            for side, ps in (("yes", p), ("no", 1 - p)):
                b = make_bet(m, side, ps, order="maker")
                if b and b["ev_per_contract"] >= MAKER_MIN_EDGE and (best is None or b["ev_per_contract"] > best["ev_per_contract"]):
                    best = b
        out["blend_maker"] = (mu, sg2, pr2, [best] if best else [],
                              "blend+obs, resting buy at the bid; counts only if filled")
    # 8. Calibrated edge: the model has been overconfident, so shrink its odds halfway
    #    to the market's midpoint and bet only if a 3c edge still remains after fees
    if "blend_obs_edge" in out:
        mu2, sg2, pr2 = out["blend_obs_edge"][:3]
        cal = {}
        for m in mk:
            p = pr2.get(m["ticker"])
            if p is None or m.get("yes_bid") is None or m.get("yes_ask") is None:
                continue
            cal[m["ticker"]] = 0.5 * p + 0.5 * (m["yes_bid"] + m["yes_ask"]) / 2
        out["calib_edge"] = (mu2, sg2, cal, best_edge_bet(mk, cal, min_edge=0.03),
                             "blend+obs odds averaged 50/50 with the market midpoint, bet if 3c edge remains")

    # 9. Fade the edge picks: buy the other side of every nws_edge / blend_edge bet
    by_ticker = {m["ticker"]: m for m in mk}
    for src, name in (("nws_edge", "fade_nws_edge"), ("blend_edge", "fade_blend_edge")):
        if src not in out:
            continue
        mu_s, sg_s, pr_s, bets_s, _ = out[src]
        fades = []
        for b in bets_s:
            m = by_ticker.get(b["ticker"])
            other = "no" if b["side"] == "yes" else "yes"
            p = pr_s.get(b["ticker"])
            fb = m and make_bet(m, other, None if p is None else (p if other == "yes" else 1 - p))
            if fb:
                fades.append(fb)
        out[name] = (mu_s, sg_s, pr_s, fades, f"the opposite side of each {src} bet")
    return out


def decide(open_rows):
    now = now_utc()
    decisions = read_jsonl("decisions.jsonl")
    done = {(d["strategy"], d["window"], d["event"]) for d in decisions}
    results = read_json("meta/results.json", default={}) or {}
    results_by_event = defaultdict(list)
    for r in results.values():
        results_by_event[r["event"]].append(r)
    cli = read_json("meta/cli.json", default={}) or {}
    latest = read_json("meta/latest_forecasts.json", default={}) or {}
    bias, spread = learn(decisions, results_by_event, cli)

    by_event = defaultdict(list)
    for r in open_rows:
        if r.get("status") in ("active", "open", None) and r.get("event"):
            by_event[r["event"]].append(r)

    new = []
    for event, mk in sorted(by_event.items()):
        series = event.split("-")[0]
        if series not in SERIES:
            continue
        city, kind = SERIES[series]
        target = parse_event_date(event)
        if not target or city not in CITIES:
            continue
        local_now = local_std(now, CITIES[city]["std_offset"])
        for wname, w in WINDOWS.items():
            if local_now.date() != target + timedelta(days=w["day_offset"]):
                continue
            if not (w["start_hour"] <= local_now.hour < w["end_hour"]):
                continue
            sources = {}
            for s in MODEL_SOURCES:
                v = latest.get(f"{city}|{s}|{kind}|{target.isoformat()}")
                if not v:
                    continue
                # a partial-day hourly forecast on the day itself only covers the rest of the day
                if s == "nws_hourly" and (v.get("n_hours") or 24) < 20:
                    continue
                sources[s] = v["value"]
            omax, omin = obs_extremes(target, city) if w["day_offset"] == 0 else (None, None)
            ctx = dict(markets=mk, kind=kind, window=wname, city=city, sources=sources, bias=bias, spread=spread,
                       obs_max=omax, obs_min=omin)
            for strat, (mu, sg, pr, bets, note) in run_strategies(ctx).items():
                if (strat, wname, event) in done:
                    continue
                market_mean = market_implied_mean(mk)
                new.append(dict(ts=iso(now), strategy=strat, window=wname, event=event, city=city,
                                kind=kind, target=target.isoformat(),
                                mu=None if mu is None else round(mu, 2),
                                sigma=None if sg is None else round(sg, 2),
                                market_mean=market_mean, sources=sources, obs_max=omax, obs_min=omin,
                                bias={s: round(get_bias(bias, s, kind, wname, city), 2) for s in sources},
                                probs={k.split("-")[-1]: round(v, 3) for k, v in pr.items() if v is not None},
                                mkt={m["ticker"].split("-")[-1]: round((m["yes_bid"] + m["yes_ask"]) / 2, 3)
                                     for m in mk if m.get("yes_bid") is not None and m.get("yes_ask") is not None},
                                mkt_bid={m["ticker"].split("-")[-1]: m.get("yes_bid") for m in mk},
                                mkt_ask={m["ticker"].split("-")[-1]: m.get("yes_ask") for m in mk},
                                bets=bets))
    append_jsonl("decisions.jsonl", new)
    nb = sum(len(d["bets"]) for d in new)
    print(f"strategies: {len(new)} new decisions, {nb} paper bets")
    return new


def market_implied_mean(mk):
    """The market's own expected temperature, from bucket mid prices."""
    num = den = 0.0
    for m in mk:
        b = bucket_bounds(m)
        if not b or m.get("yes_bid") is None or m.get("yes_ask") is None:
            continue
        lo, hi = b
        mid_t = (lo + hi) / 2 if math.isfinite(lo) and math.isfinite(hi) else (lo + 1 if math.isfinite(lo) else hi - 1)
        p = (m["yes_bid"] + m["yes_ask"]) / 2
        num += p * mid_t
        den += p
    return round(num / den, 2) if den > 0 else None
