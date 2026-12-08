"""
ascending_base.py — the ASCENDING BASE, a pattern of its own.

The document:
  · Occurs midway along a move up, after the stock has run up off an
    earlier base.
  · Three 10%–20% pullbacks, each low higher than the one before.
  · Each pullback occurs because the general market is declining at the time.
  · (Examples: Boeing's 13-week and Redman Industries' 11-week ascending bases.)
  · Pivot: as soon as the stock makes a new high after the third pullback.

Finding it: the swings of the price (a move of 8% or more either way makes a
swing high or low); three consecutive pullbacks of 8%–25% whose lows rise
and whose highs hold near or above the one before; the breakout is the first
close above the highest of the three highs.
"""

from __future__ import annotations

import config as K
import rules as R
from data import Bars
from patterns import common as C
from patterns.common import Pattern

NAME = "Ascending base"
KEY = "ascending_base"
STAGES = {"breakout": "Breakout", "forming": "Ascending base forming", "failed": "Broke under the third pullback's low",
          "stalled": "Stalled — no new high in twelve weeks"}


def swings(b: Bars, th: float = K.ASC_ZIGZAG, provisional: bool = True) -> list[tuple[int, str]]:
    """Alternating swing highs ('H') and lows ('L'): a move of `th` or more off the last extreme confirms it. The low of
    the pullback under way on the last day is added as provisional, so a base reads the same the day before its
    breakout as on it (the breakout itself is often the rally that would confirm that low)."""
    out: list[tuple[int, str]] = []
    hi = lo = 0
    trend = None
    for i in range(1, len(b)):
        if b.h[i] > b.h[hi]:
            hi = i
        if b.l[i] < b.l[lo]:
            lo = i
        if trend != "down" and b.l[i] <= b.h[hi] * (1 - th) and hi > (out[-1][0] if out else -1):
            out.append((hi, "H"))
            trend, lo = "down", i
        elif trend != "up" and b.h[i] >= b.l[lo] * (1 + th) and lo > (out[-1][0] if out else -1):
            out.append((lo, "L"))
            trend, hi = "up", i
    if provisional and trend == "down" and out and out[-1][1] == "H" and lo > out[-1][0]:
        out.append((lo, "L"))                              # the low of a pullback still under way: provisional
    return out


def trace(b: Bars, seq: list[tuple[int, str]]) -> Pattern | None:
    (h1, _), (l1, _), (h2, _), (l2, _), (h3, _), (l3, _) = seq
    pulls = [1 - b.l[l] / b.h[h] for h, l in ((h1, l1), (h2, l2), (h3, l3))]
    if not all(0.08 <= x <= 0.25 for x in pulls):
        return None
    if not (b.l[l2] >= b.l[l1] * 0.97 and b.l[l3] >= b.l[l2] * 0.97 and b.h[h2] >= b.h[h1] * 0.97 and b.h[h3] >= b.h[h2] * 0.97):
        return None
    n = len(b)
    top = max((h1, h2, h3), key=lambda i: b.h[i])
    pivot, stage, t = float(b.h[top]), "", l3
    for t in range(l3 + 1, n):
        if b.c[t] > pivot:
            stage = "breakout"
            break
        if b.l[t] < b.l[l3]:
            stage = "failed"
            break
        if t - l3 > K.HANDLE_TRACK_MAX:
            stage = "stalled"
            break
    else:
        stage, t = "forming", n
    p = Pattern(b.symbol, stage, h1, l1, peak=float(b.h[h1]), cup_low=float(b.l[l1]), name=NAME, key=KEY, forming_text="Ascending base forming")
    p.hs, p.pivot = top, pivot
    p.end = (t - 1) if stage == "breakout" else min(t, n - 1)
    p.breakout = t if stage == "breakout" else None
    p.handle_low = l3
    p.extra = {"legs": [(h1, l1), (h2, l2), (h3, l3)], "pulls": pulls}
    return p


def judge(b: Bars, p: Pattern, mkt, context: list) -> Pattern:
    legs, pulls = p.extra["legs"], p.extra["pulls"]
    c = C.general(b, p, legs[2][1])
    lo_p, hi_p = K.ASC_PULLBACK
    c.append(R.Check("three_pullbacks", "Ascending base", "Three 10%–20% pullbacks.",
                     "; ".join(f"{R.pct(x)} ({b.dates[h]} → {b.dates[l]})" for x, (h, l) in zip(pulls, legs)),
                     all(lo_p <= x <= hi_p for x in pulls), True))
    lows = [float(b.l[l]) for _, l in legs]
    c.append(R.Check("higher_lows", "Ascending base", "Each low in price during the sell-off higher than the preceding one.",
                     " → ".join(f"₹{x:,.2f}" for x in lows), lows[0] < lows[1] < lows[2], True))
    falls = [mkt.change(b.dates[h], b.dates[l]) if hasattr(mkt, "change") else None for h, l in legs]
    c.append(R.Check("market_pullbacks", "Market", "Each pullback occurs due to the general market declining at the time.",
                     "Nifty 500 over each pullback: " + "; ".join("—" if f is None else R.pct(f, True) for f in falls),
                     None if None in falls else all(f <= -K.ASC_MARKET_DOWN for f in falls), True))
    earlier = [q for q in context if q.breakout is not None and q.key != KEY and 0 < p.lip - q.breakout <= K.FLAT_PRIOR_SESSIONS]
    c.append(R.Check("after_a_base", "Ascending base", "It occurs midway along a move up, after the stock has run up off an earlier base.",
                     "no breakout from another base in the six months before" if not earlier else
                     f"a {earlier[-1].name.lower()} broke out on {b.dates[earlier[-1].breakout]}, {R.pct(p.peak / earlier[-1].pivot - 1, True)} under the first high",
                     bool(earlier), False))
    weeks = ((p.breakout if p.breakout is not None else p.end) - p.lip) / K.SESSIONS_PER_WEEK
    lo_w, hi_w = K.ASC_WEEKS
    c.append(R.Check("asc_weeks", "Ascending base", "Examples run 11 and 13 weeks (SKILL: 9–18 weeks).", f"{weeks:.1f} weeks", lo_w <= weeks <= hi_w, False, weeks))
    c += C.breakout_checks(b, p, "The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure).")
    p.checks = c
    p.marks = [(h, float(b.h[h]), f"high {k + 1}", "above") for k, (h, _) in enumerate(legs)] + \
              [(l, float(b.l[l]), f"−{x * 100:.0f}%", "below") for x, (_, l) in zip(pulls, legs)]
    p.spans = [(p.lip, p.end, "base")]
    p.status = C.status(b, p, STAGES)
    return p


def detect(b: Bars, mkt, since: str, context: list | None = None) -> list[Pattern]:
    sw = swings(b)
    out, used = [], set()
    for k in range(len(sw) - 5):
        seq = sw[k:k + 6]
        if [x[1] for x in seq] != ["H", "L", "H", "L", "H", "L"] or seq[0][0] in used:
            continue
        p = trace(b, seq)
        if p is None:
            continue
        used.update(x[0] for x in seq)
        if b.dates[p.end] >= since or p.end == len(b) - 1:
            out.append(judge(b, p, mkt, context or []))
    return out


METHOD = [
    ("Three 10–20% pullbacks", "Swing highs and lows (a move of 8%+ either way); three consecutive pullbacks each 10–20% deep (core)"),
    ("Each low higher than the preceding one", "The three lows strictly rising (core)"),
    ("Each pullback due to the general market declining", "The Nifty 500 down 2% or more over each pullback (SKILL; core)"),
    ("Midway along a move up, after a run-up off an earlier base", "The general rules' 30% prior rise (core); another base's breakout in the six months before (a strengthener)"),
    ("11- and 13-week examples", "9–18 weeks from the first high to the breakout (SKILL; a strengthener)"),
    ("Pivot: a new high after the third pullback", "The first close over the highest of the three highs; volume ≥ +40% of the 50-day average"),
]
