"""
base_on_base.py — the BASE ON TOP OF A BASE, a pattern of its own.

The document:
  · A powerful stock breaks out of its base and advances, but cannot make the
    normal 20–30% because the general market begins another leg down.
  · It pulls back and builds a second back-and-forth consolidation just on
    top of its previous base.
  · The general market averages keep making new lows.
  · When the bearish phase is over, this stock is the first to emerge to new
    highs.

Finding it: every breakout of another base of the stock (cup, saucer, double
bottom, flat base); its first top within eight weeks after the breakout, less
than 30% over the pivot; from there, a consolidation that stays within 15% of
the first base's pivot, until a close above the consolidation's high.
"""

from __future__ import annotations

import numpy as np

import config as K
import rules as R
from data import Bars
from patterns import common as C
from patterns.common import Pattern

NAME = "Base on top of base"
KEY = "base_on_base"
STAGES = {"breakout": "Breakout", "forming": "Second base forming", "failed": "The second base fell back into the first",
          "stalled": "Stalled — no breakout in six months"}
FIRST = ("cup_with_handle", "saucer_with_handle", "double_bottom", "flat_base")


def trace(b: Bars, q: Pattern) -> Pattern | None:
    """After the first base's breakout, the advance runs while each new close high comes within two weeks of the last;
    once two weeks pass under the top, that is the second base, and the first close over its high is its breakout.
    Read the same on every day: the top never moves once a base has formed under it."""
    n, b1 = len(b), q.breakout
    if b1 is None or b1 + 3 >= n:
        return None
    top, hi, low, stage, t = b1, float(b.h[b1]), None, "", b1
    for t in range(b1 + 1, n):
        if b.c[t] > hi:
            if t - top >= 10:
                stage = "breakout"
                break
            top, hi, low = t, float(b.h[t]), None        # still advancing: a new top
            if top - b1 > 40:
                return None                                # an advance longer than eight weeks is not a short one
            continue
        hi = max(hi, float(b.h[t]))
        if low is None or b.l[t] < b.l[low]:
            low = t
        if b.l[low] < q.pivot * 0.85:
            stage = "failed"
            break
        if t - top > K.BOB_MAX_SESSIONS:
            stage = "stalled"
            break
    else:
        stage, t = ("forming" if n - top >= 10 else ""), n
    if not stage or low is None or b.h[top] / q.pivot - 1 >= 0.30:
        return None
    p = Pattern(b.symbol, stage, top, low, peak=float(b.h[top]), cup_low=float(b.l[low]), name=NAME, key=KEY, forming_text="Second base forming")
    p.end = (t - 1) if stage == "breakout" else min(t, n - 1)
    p.hs = top + int(np.argmax(b.h[top:p.end + 1]))
    p.pivot = float(b.h[p.hs])
    p.breakout = t if stage == "breakout" else None
    p.handle_low = low
    p.extra = {"first": q}
    return p


def judge(b: Bars, p: Pattern, mkt) -> Pattern:
    q = p.extra["first"]
    c = C.general(b, p, p.lip, low_from=q.breakout)
    # the uptrend the general rules ask for is the one before the whole structure — into the first base, not the second
    first_g = {"clear_uptrend": R.clear_uptrend(b, q.lip), "prior_uptrend": R.prior_uptrend(b, q.lip)}
    for k, g in first_g.items():
        g.measured = f"into the first base ({b.dates[q.lip]}): " + g.measured
    c = [first_g.get(x.key, x) for x in c]
    adv = p.peak / q.pivot - 1
    c.append(R.Check("first_base", "First base", "A powerful stock breaks out of its base …",
                     f"a {q.name.lower()} broke out on {b.dates[q.breakout]} over ₹{q.pivot:,.2f}", True, False))
    c.append(R.Check("short_advance", "First base", "… and advances, but cannot make the normal 20–30%.",
                     f"it rose {R.pct(adv, True)} over that pivot, to ₹{p.peak:,.2f} on {b.dates[p.lip]}",
                     adv < K.BOB_ADVANCE_MAX, True, adv))
    under = 1 - p.cup_low / q.pivot
    c.append(R.Check("on_top", "Second base", "It builds a second consolidation just on top of its previous base.",
                     f"the second base's low ₹{p.cup_low:,.2f} is {R.pct(abs(under))} {'under' if under > 0 else 'above'} the first base's pivot ₹{q.pivot:,.2f}",
                     under <= K.BOB_ON_TOP, True, under))
    length = (p.breakout if p.breakout is not None else p.end + 1) - p.lip
    c.append(R.Check("second_length", "Second base", "A back-and-forth price consolidation (SKILL: four weeks or more).",
                     f"{length} sessions ({length / K.SESSIONS_PER_WEEK:.1f} weeks)", length >= K.BOB_MIN_SESSIONS, True, float(length)))
    lows = mkt.new_lows(b.dates[p.lip], b.dates[p.end]) if hasattr(mkt, "new_lows") else []
    c.append(R.Check("market_new_lows", "Market", "The general market averages keep making new lows.",
                     f"the Nifty 500 made {len(lows)} new three-month low(s) during the second base"
                     + (f" (the last on {lows[-1]})" if lows else ""), len(lows) >= K.BOB_MARKET_LOWS, True, float(len(lows))))
    if p.breakout is not None and hasattr(mkt, "below_high"):
        bo = p.breakout
        own_high = b.c[bo] >= b.c[max(0, bo - 251):bo + 1].max()
        gap = mkt.below_high(b.dates[bo])
        c.append(R.Check("first_to_emerge", "Market", "When the bearish phase is over, this stock is the first to emerge to new highs.",
                         f"on {b.dates[bo]} the stock {'closed at a 52-week high' if own_high else 'did not close at a 52-week high'}; the Nifty 500 stood "
                         f"{R.pct(gap)} under its own", bool(own_high and gap is not None and gap >= K.BOB_LEADER_GAP), False, gap))
    c += C.breakout_checks(b, p, "Breakout volume at least 40–50% above normal (the cup's measure).")
    p.checks = c
    p.marks = [(q.breakout, float(b.c[q.breakout]), "1st breakout", "below"), (p.lip, p.peak, f"top +{adv * 100:.0f}%", "above"),
               (p.low, p.cup_low, "2nd base low", "below")]
    p.spans = [(q.lip, q.end, "base"), (p.lip, p.end, "handle")]
    p.status = C.status(b, p, STAGES)
    return p


def detect(b: Bars, mkt, since: str, context: list | None = None) -> list[Pattern]:
    out, seen = [], set()
    for q in sorted((q for q in context or [] if q.key in FIRST and q.breakout is not None), key=lambda q: q.breakout):
        p = trace(b, q)
        if p is None or p.lip in seen:
            continue
        seen.add(p.lip)
        if b.dates[p.end] >= since or p.end == len(b) - 1:
            out.append(judge(b, p, mkt))
    return out


METHOD = [
    ("A powerful stock breaks out of its base but cannot make the normal 20–30%", "A breakout from a cup, saucer, double bottom or flat base of the stock; its high in the eight weeks after under 20% over the pivot (core)"),
    ("A second consolidation just on top of the previous base", "From that high, a back-and-forth base of four weeks or more whose low is no more than 10% under the first pivot (SKILL)"),
    ("The general market averages keep making new lows", "The Nifty 500 makes two or more new three-month lows during the second base (SKILL; core)"),
    ("First to emerge to new highs when the bearish phase ends", "At the breakout the stock closes at a 52-week high while the Nifty 500 is still 5%+ under its own (a strengthener)"),
    ("Breakout", "The first close over the second base's high; volume ≥ +40% of the 50-day average (the cup's measure)"),
]
