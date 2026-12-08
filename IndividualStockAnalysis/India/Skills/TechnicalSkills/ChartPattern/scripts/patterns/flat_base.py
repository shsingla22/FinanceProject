"""
flat_base.py — the FLAT BASE, a pattern of its own.

The document:
  · Usually a second-stage base, after the stock has advanced 20% or more off
    a cup with handle, saucer with handle or double bottom.
  · Moves straight sideways in a tight price range for at least 5 or 6 weeks.
  · Does not correct more than 10% or 15%.
  · The pivot point is the breakout on high volume.

Finding it: from a high (the highest within two weeks either side), the price
moves sideways without closing above that high and without falling more
than 20% under it; the first close above the base's high after at least three
weeks is the breakout (the rules then ask five weeks and 15%).
"""

from __future__ import annotations

import numpy as np

import config as K
import rules as R
from data import Bars
from patterns import common as C
from patterns.common import Pattern, left_peaks

NAME = "Flat base"
KEY = "flat_base"
STAGES = {"breakout": "Breakout", "forming": "Flat base forming", "failed": "Base broke down — fell more than 20%",
          "stalled": "Stalled — no breakout in six months"}
DETECT_MAX_DEPTH = 0.20
DETECT_MIN_SESSIONS = 15


def trace(b: Bars, i: int) -> Pattern | None:
    n, top = len(b), float(b.h[i])
    low, stage, t = i, "", i
    for t in range(i + 1, n):
        if b.c[t] > top:
            if t - i >= DETECT_MIN_SESSIONS:
                stage = "breakout"
            break
        top = max(top, float(b.h[t]))                      # an intraday high above the start, with no close above it, raises the line
        if b.l[t] < b.l[low]:
            low = t
        if b.l[low] < b.h[i] * (1 - DETECT_MAX_DEPTH):
            stage = "failed"
            break
        if t - i > K.FLAT_MAX_SESSIONS:
            stage = "stalled"
            break
    else:
        stage, t = ("forming" if n - i >= DETECT_MIN_SESSIONS else ""), n
    if not stage:
        return None
    p = Pattern(b.symbol, stage, i, low, peak=float(b.h[i]), cup_low=float(b.l[low]), name=NAME, key=KEY, forming_text="Flat base forming")
    p.end = (t - 1) if stage == "breakout" else min(t, n - 1)
    p.hs = i + int(np.argmax(b.h[i:p.end + 1]))
    p.pivot = float(b.h[p.hs])
    p.breakout = t if stage == "breakout" else None
    p.handle_low = low
    return p


def judge(b: Bars, p: Pattern, mkt, context: list) -> Pattern:
    c = C.general(b, p, p.lip)
    length = (p.breakout if p.breakout is not None else p.end + 1) - p.lip
    c.append(R.Check("flat_length", "Flat base", "It moves sideways for at least 5 or 6 weeks.",
                     f"{length} sessions ({length / K.SESSIONS_PER_WEEK:.1f} weeks) from {b.dates[p.lip]}",
                     length >= K.FLAT_MIN_SESSIONS, True, float(length)))
    d = 1 - p.cup_low / p.pivot
    c.append(R.Check("flat_depth", "Flat base", "It does not correct more than 10% or 15%.",
                     f"{R.pct(d)} from the base's high ₹{p.pivot:,.2f} to its low ₹{p.cup_low:,.2f} ({b.dates[p.low]})",
                     d <= K.FLAT_MAX_DEPTH, True, d))
    c.append(R.Check("flat_depth_usual", "Flat base", "… 10% is the tighter of the two.", f"{R.pct(d)} deep", d <= K.FLAT_USUAL_DEPTH, False, d))
    seg = b.c[p.lip:p.end + 1]
    drift = (C.slope(seg) * (len(seg) - 1)) / float(np.mean(seg)) if len(seg) >= 3 else 0.0
    c.append(R.Check("sideways", "Flat base", "It moves straight sideways in a tight price range.",
                     f"the closes' trend line moves {R.pct(drift, True)} across the base",
                     abs(drift) <= 0.10, True, drift))
    prior = [q for q in context if q.breakout is not None and q.key in ("cup_with_handle", "saucer_with_handle", "double_bottom")
             and 0 < p.lip - q.breakout <= K.FLAT_PRIOR_SESSIONS]
    adv = max(((p.peak / q.pivot - 1, q) for q in prior), key=lambda x: x[0], default=(None, None))
    c.append(R.Check("second_stage", "Flat base", "Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom.",
                     "no breakout from a cup, saucer or double bottom in the six months before" if adv[1] is None else
                     f"{R.pct(adv[0], True)} from the {adv[1].name.lower()} pivot ₹{adv[1].pivot:,.2f} (breakout {b.dates[adv[1].breakout]}) to the base's start",
                     adv[1] is not None and adv[0] >= K.FLAT_PRIOR_ADVANCE, False, adv[0]))
    c += C.breakout_checks(b, p, "The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure).")
    p.checks = c
    p.marks = [(p.hs, p.pivot, f"base high\n₹{p.pivot:,.2f}", "above"), (p.low, p.cup_low, f"low −{d * 100:.0f}%", "below")]
    p.spans = [(p.lip, p.end, "handle")]
    p.status = C.status(b, p, STAGES)
    return p


def detect(b: Bars, mkt, since: str, context: list | None = None) -> list[Pattern]:
    out, taken = [], -1
    for i in left_peaks(b, 10):
        if i <= taken:
            continue                                       # inside a flat base already found
        p = trace(b, i)
        if p is None:
            continue
        taken = p.end
        if b.dates[p.end] >= since or p.end == len(b) - 1:
            out.append(judge(b, p, mkt, context or []))
    return out


METHOD = [
    ("Sideways in a tight range for at least 5 or 6 weeks", "From a high, no close above the base's high for 25 sessions or more; the closes' trend line moving no more than 10% across it (SKILL)"),
    ("Does not correct more than 10% or 15%", "The base's low at most 15% under its high (core); 10% or less preferred"),
    ("Usually after a 20%+ advance off a cup, saucer or double bottom", "One of those broke out in the six months before, and the stock rose 20%+ from its pivot to the flat base's start (a strengthener: 'usually')"),
    ("The pivot is the breakout on high volume", "The first close over the base's high; volume ≥ +40% of the 50-day average (core)"),
]
