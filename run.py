"""Hourly pipeline: collect -> paper decisions -> settle -> report.

Each step is isolated so one failing feed never stops the others.
"""
import sys
import traceback

from wx import kalshi, report, strategies, weather


def step(name, fn, *a):
    try:
        return fn(*a)
    except Exception:
        print(f"[{name}] FAILED")
        traceback.print_exc()
        return None


if __name__ == "__main__":
    only = sys.argv[1] if len(sys.argv) > 1 else "all"
    rows = None
    if only in ("all", "collect"):
        rows = step("kalshi", kalshi.collect)
        step("weather", weather.collect)
    if only in ("all", "decide") and rows:
        step("strategies", strategies.decide, rows)
    if only in ("all", "report"):
        step("report", report.build)
