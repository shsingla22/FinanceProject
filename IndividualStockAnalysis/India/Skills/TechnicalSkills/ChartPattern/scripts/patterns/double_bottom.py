"""
double_bottom.py — the DOUBLE BOTTOM (a W), a pattern of its own.

The document:
  · Looks like a W.
  · The second bottom of the W matches the first or slightly undercuts it by
    1–2 points; where it doesn't match or undercut it may be a faulty pattern.
  · Its depth and horizontal length are similar to a cup's.
  · Pivot: the top right of the W, where the stock comes up after the second
    leg; equal in price to the middle of the W, which stops a little below
    the pattern's peak. With a handle, the handle's peak sets the pivot, and
    the cup's handle rules apply.

Finding it: from a left peak, a first bottom; a rally (the middle of the W)
into the upper half of the base and below the peak; a second bottom between
6% under and 3% over the first, at least two weeks later (the rule then asks 4% / 1%); then the right side. A close
above the middle of the W before any week-long pullback is the breakout
(pivot = the middle). If the right side pulls back for a week first, that is
a handle: its high is the pivot.
"""

from __future__ import annotations

import numpy as np

import config as K
import rules as R
from data import Bars
from patterns import common as C
from patterns.common import Pattern, left_peaks

NAME = "Double bottom"
KEY = "double_bottom"
STAGES = {"breakout": "Breakout", "forming": "Right side of the W forming",
          "failed": "Base failed — fell well under the second bottom", "stalled": "Stalled — no breakout in twelve weeks"}


def _swing_low(b: Bars, k: int, w: int = 5) -> bool:
    lo, hi = max(0, k - w), min(len(b), k + w + 1)
    return b.l[k] <= b.l[lo:hi].min()


def trace(b: Bars, i: int) -> Pattern | None:
    n, peak = len(b), float(b.h[i])
    top = min(n, i + K.MAX_CUP_SESSIONS + 1)
    for c in range(i + K.W_MIN_LEG_SESSIONS + 2, top):
        if b.h[i + 1:c + 1].max() > peak:
            return None
        if not _swing_low(b, c):
            continue
        a = i + 1 + int(np.argmin(b.l[i + 1:c - K.W_MIN_LEG_SESSIONS + 1]))
        la, lc = float(b.l[a]), float(b.l[c])
        low = min(la, lc)
        if 1 - low / peak < K.DETECT_MIN_DEPTH or not (la * 0.94 <= lc <= la * 1.03):
            continue
        m = a + int(np.argmax(b.h[a:c + 1]))
        hm = float(b.h[m])
        if not (low + 0.5 * (peak - low) <= hm < peak) or m in (a, c):
            continue
        p = Pattern(b.symbol, "", i, a if la <= lc else c, peak=peak, cup_low=low, name=NAME, key=KEY, forming_text="Right side of the W forming")
        p.extra = {"first": a, "second": c, "middle": m}
        return _right_side(b, p, c, m)
    return None


def _right_side(b: Bars, p: Pattern, c: int, m: int) -> Pattern:
    n, hm = len(b), float(b.h[m])
    hs, handle, stage, t = c, False, "", c
    for t in range(c + 1, n):
        if not handle and b.c[t] > hm:
            p.breakout, p.hs, p.pivot, stage = t, m, hm, "breakout"
            break
        if handle and b.c[t] > b.h[hs]:
            p.breakout, p.hs, p.pivot, stage = t, hs, float(b.h[hs]), "breakout"
            break
        if b.h[t] >= b.h[hs]:
            hs, handle = t, False
            continue
        if b.h[hs] >= hm * (1 - K.W_RIGHT_NEAR_MIDDLE) and t - hs >= K.HANDLE_MIN_SESSIONS:
            handle = True                                  # a week's pullback near the middle of the W: a handle
        if b.l[t] < p.cup_low * 0.90:
            stage = "failed"
            break
        if t - c > K.HANDLE_TRACK_MAX + 40:
            stage = "stalled"
            break
    else:
        stage, t = "forming", n
    p.stage = stage
    if p.hs is None:
        p.hs, p.pivot = (hs, float(b.h[hs])) if handle else (m, hm)
    p.extra["handle"] = handle and p.hs != m
    p.end = p.breakout - 1 if p.breakout is not None else min(t, n - 1)
    p.rec = c
    if p.extra["handle"] and p.end > p.hs:
        p.handle_low = p.hs + 1 + int(np.argmin(b.l[p.hs + 1:p.end + 1]))
    return p


def judge(b: Bars, p: Pattern, mkt) -> Pattern:
    a, cc, m = p.extra["first"], p.extra["second"], p.extra["middle"]
    end_day = p.breakout if p.breakout is not None else p.end
    mo = C.months(b, p.lip, end_day)
    c = C.general(b, p, cc)
    d = p.depth
    c.append(R.Check("depth", "W", "The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work.",
                     f"{R.pct(d)} from the peak ₹{p.peak:,.2f} ({b.dates[p.lip]}) to the low ₹{p.cup_low:,.2f}",
                     K.CUP_DEPTH_MIN <= d < K.CUP_DEPTH_MAX, True, d))
    c.append(C.vs_market(b, p, mkt))
    lo_m, hi_m = K.BASE_MONTHS
    c.append(R.Check("base_length", "W", "Its horizontal length is similar to a cup's: 3–6 months.",
                     f"{mo:.1f} months, {b.dates[p.lip]} to {b.dates[end_day]}",
                     lo_m - K.BASE_MONTHS_TOLERANCE <= mo <= hi_m + K.BASE_MONTHS_TOLERANCE, True, mo))
    la, lc = float(b.l[a]), float(b.l[cc])
    gap = lc / la - 1
    c.append(R.Check("second_bottom", "W", "The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern.",
                     f"second bottom ₹{lc:,.2f} ({b.dates[cc]}) is {R.pct(gap, True)} against the first ₹{la:,.2f} ({b.dates[a]})",
                     -K.W_UNDERCUT_MAX <= gap <= K.W_MATCH_ABOVE, True, gap))
    mid_below = 1 - b.h[m] / p.peak
    c.append(R.Check("middle", "W", "The middle of the W should stop a little below the pattern's peak price.",
                     f"middle ₹{b.h[m]:,.2f} ({b.dates[m]}) is {R.pct(mid_below)} below the peak ₹{p.peak:,.2f}",
                     0 < mid_below <= K.W_MIDDLE_BELOW_PEAK, True, mid_below))
    c.append(R.Check("pivot_place", "Pivot and breakout", "The pivot equals the middle of the W; with a handle, the handle's peak sets it.",
                     (f"a handle formed: its high ₹{p.pivot:,.2f} ({b.dates[p.hs]}) is the pivot" if p.extra["handle"] else
                      f"no handle: the pivot is the middle of the W, ₹{p.pivot:,.2f}"), True, False))
    if p.extra["handle"]:
        c += C.handle_checks(b, p, mo)
    c += C.breakout_checks(b, p, "Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle).")
    p.checks = c
    p.marks = [(p.lip, p.peak, f"peak\n₹{p.peak:,.2f}", "above"), (a, la, "1st bottom", "below"),
               (m, float(b.h[m]), "middle of the W", "above"), (cc, lc, f"2nd bottom {gap * 100:+.1f}%", "below")]
    p.spans = [(p.lip, cc, "base")] + ([(p.hs, p.end, "handle")] if p.extra["handle"] else [])
    p.status = C.status(b, p, STAGES)
    return p


def detect(b: Bars, mkt, since: str, context: list | None = None) -> list[Pattern]:
    seen, out = set(), []
    for i in left_peaks(b):
        p = trace(b, i)
        if p is None:
            continue
        key = (p.extra["first"], p.extra["second"])
        if key in seen:
            continue
        seen.add(key)
        if b.dates[p.end] >= since or p.end == len(b) - 1:
            out.append(judge(b, p, mkt))
    return out


METHOD = [
    ("Looks like a W", "From a left peak: a first bottom, a rally into the upper half of the base (the middle), a second bottom at least two weeks later, the right side"),
    ("Second bottom matches the first or slightly undercuts it (1–2 points)", "From 4% under to 1% above the first bottom (SKILL: points on a US stock read as up to 4%)"),
    ("Depth and length similar to a cup", "12% to under 50% deep; 3–6 months; no more than 2.5x the market's decline"),
    ("The middle of the W a little below the peak", "Within 15% under the pattern's peak (SKILL)"),
    ("Pivot = the middle of the W; with a handle, the handle's peak; the cup's handle rules", "A close above the middle before any week-long pullback is the breakout; a week's pullback near the middle is a handle, judged by the cup's handle rules"),
    ("Breakout volume", "≥ +40% of the 50-day average (the cup's rule)"),
]
