import gzip
import json
import math
import os
import time
import urllib.error
import urllib.request
from datetime import date, datetime, timedelta, timezone

from .config import MAKER_FEE_RATE, TAKER_FEE_RATE, USER_AGENT

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")


def now_utc():
    return datetime.now(timezone.utc).replace(microsecond=0)


def iso(dt):
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_iso(s):
    if s is None:
        return None
    s = s.strip().replace("Z", "+00:00")
    if " " in s and "T" not in s:
        s = s.replace(" ", "T")
    dt = datetime.fromisoformat(s)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def local_std(dt, std_offset):
    """UTC datetime -> naive datetime in local standard time."""
    return (dt.astimezone(timezone.utc) + timedelta(hours=std_offset)).replace(tzinfo=None)


def get_json(url, params=None, headers=None, retries=3, timeout=30):
    if params:
        from urllib.parse import urlencode
        url = url + ("&" if "?" in url else "?") + urlencode(params, doseq=True)
    h = {"User-Agent": USER_AGENT, "Accept": "application/json, application/geo+json"}
    if headers:
        h.update(headers)
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=h)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                raw = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    raw = gzip.decompress(raw)
                return json.loads(raw.decode("utf-8"))
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (400, 404):
                break
            time.sleep(2 * (attempt + 1))
        except Exception as e:  # network blips
            last = e
            time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"GET failed {url}: {last}")


def append_jsonl(relpath, rows):
    if not rows:
        return 0
    path = os.path.join(DATA, relpath)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a") as f:
        for r in rows:
            f.write(json.dumps(r, separators=(",", ":"), sort_keys=True) + "\n")
    return len(rows)


def read_jsonl(relpath):
    path = os.path.join(DATA, relpath)
    if not os.path.exists(path):
        return []
    out = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    return out


def read_dir_jsonl(subdir, since=None):
    """Read all daily files data/<subdir>/YYYY-MM-DD.jsonl (optionally since a date)."""
    d = os.path.join(DATA, subdir)
    if not os.path.isdir(d):
        return []
    rows = []
    for name in sorted(os.listdir(d)):
        if not name.endswith(".jsonl"):
            continue
        if since and name[:10] < since.isoformat():
            continue
        rows.extend(read_jsonl(os.path.join(subdir, name)))
    return rows


def write_json(relpath, obj):
    path = os.path.join(DATA, relpath)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(obj, f, indent=1, sort_keys=True)


def read_json(relpath, default=None):
    path = os.path.join(DATA, relpath)
    if not os.path.exists(path):
        return default
    try:
        with open(path) as f:
            return json.load(f)
    except json.JSONDecodeError as e:  # e.g. a bad merge; don't let one file stop every run
        print("WARNING unreadable", relpath, e)
        return default


def kalshi_fee(price, contracts, maker=False):
    """Kalshi trading fee in dollars, rounded up to the next cent (the conservative
    rounding non-direct members see). Taker 0.07*C*P*(1-P); maker 0.0175*C*P*(1-P)
    (many series charge makers nothing, so the maker figure is a worst case)."""
    rate = MAKER_FEE_RATE if maker else TAKER_FEE_RATE
    raw = rate * contracts * price * (1 - price)
    return math.ceil(round(raw * 100, 6)) / 100


def c_to_f(c):
    return c * 9.0 / 5.0 + 32.0


def norm_cdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def daily_file(dt=None):
    dt = dt or now_utc()
    return dt.date().isoformat() + ".jsonl"


def parse_event_date(event_ticker):
    """KXHIGHNY-26DEC08 -> date(2026, 12, 8)."""
    try:
        part = event_ticker.split("-")[1]
        return datetime.strptime(part[:7], "%y%b%d").date()
    except Exception:
        return None
