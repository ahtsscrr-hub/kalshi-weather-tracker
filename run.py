"""Pipeline: collect -> paper decisions -> live bracket tracker -> settle -> report.

  python run.py          full pass: every feed, decisions, settlement, reports
  python run.py live     quick pass: open Kalshi markets + METAR + live tracker only

Each step is isolated so one failing feed never stops the others.
"""
import sys
import traceback

from wx import kalshi, live, report, strategies, weather


def step(name, fn, *a):
    try:
        return fn(*a)
    except Exception:
        print(f"[{name}] FAILED")
        traceback.print_exc()
        return None


if __name__ == "__main__":
    full = (sys.argv[1] if len(sys.argv) > 1 else "full") != "live"
    rows = step("kalshi", kalshi.collect, full)
    step("weather", weather.collect, full)
    if rows:
        step("strategies", strategies.decide, rows)
        step("live", live.run, rows)
    step("report", report.build)
