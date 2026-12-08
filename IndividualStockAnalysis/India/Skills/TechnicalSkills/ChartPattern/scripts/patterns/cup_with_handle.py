"""
cup_with_handle.py — the CUP WITH HANDLE.

A base whose cup lasts longer than six months is not a cup: it is left to
the SAUCER WITH HANDLE (saucer_with_handle.py), a separate pattern with its
own rules, which finds its bases the same way (`find`) and judges them
differently.

Finding the shape (permissive — the rules then judge it):
  left peak  a high that is the highest within three weeks either side
  cup        the decline from it to the lowest low, until the right side
             is back within 12% of the peak and in the upper half of the
             base (a decline under 10% is not looked at)
  handle     from the right side's high, the pullback before the price
             CLOSES above that high; the high is the pivot, the close above
             it the breakout. A right side that runs 3% above the left peak
             before any pullback of a week is a base without a handle.

Judging it — config.py has every number:
  Cup     depth 12% to under 50% (usually up to 33%) · no more than 2.5x the
          market's decline over the same weeks · rounded, not a narrow V ·
          the base 3–6 months long
  Handle  more than a week, up to six · a downward shakeout · volume drying
          up near its lows · in the upper half of the base · above the
          10-week moving average · not wedging upward · a drop within
          10–12% (15% for a very big base)
  Pivot   usually 5–10% below the previous peak · the breakout on volume at
          least 40–50% above normal · the stock charging upward
  plus the general rules (rules.py).
"""

from __future__ import annotations

import config as K
import rules as R
from data import Bars
from patterns import common as C
from patterns.common import Pattern, left_peaks          # noqa: F401  (left_peaks is part of this module's surface)

NAME = "Cup with handle"
KEY = "cup_with_handle"
STAGES = {
    "breakout": "Breakout",
    "forming": "Handle forming",
    "too_early": "Right side at the high — handle not yet formed",
    "cup_forming": "Cup forming — right side not yet recovered",
    "no_handle": "Cup without a handle",
    "failed": "Base failed — the handle broke the cup's low",
    "stalled": "Handle stalled — no breakout in twelve weeks",
}


def trace(b: Bars, i: int) -> Pattern | None:
    """The cup and handle that start at left peak i, or None."""
    n, peak = len(b), float(b.h[i])
    low = rec = None
    j = i
    for j in range(i + 1, min(n, i + K.MAX_CUP_SESSIONS + 1)):
        if low is None or b.l[j] < b.l[low]:
            low = j
        lo = float(b.l[low])
        back = max(peak * (1 - K.RIGHT_SIDE_NEAR), lo + K.HANDLE_UPPER_HALF * (peak - lo))
        if 1 - lo / peak >= K.DETECT_MIN_DEPTH and j > low and b.h[j] >= back:
            rec = j
            break
        if b.h[j] > peak:
            return None                                    # back above the peak before any cup worth the name
    if low is None:
        return None
    if rec is None:
        if j == n - 1 and 1 - b.l[low] / peak >= K.DETECT_MIN_DEPTH:
            return Pattern(b.symbol, "cup_forming", i, low, peak=peak, cup_low=float(b.l[low]), end=n - 1)
        return None
    p = Pattern(b.symbol, "", i, low, rec=rec, peak=peak, cup_low=float(b.l[low]))
    return C.find_handle(b, p, rec, peak, p.cup_low)


def find(b: Bars, since: str) -> list[Pattern]:
    """Every cup whose handle starts on or after `since` (or that is still
    forming on the last day), one per handle: where several left peaks lead
    to the same handle, the highest is the left peak."""
    by_handle: dict[tuple, Pattern] = {}
    for i in left_peaks(b):
        p = trace(b, i)
        if p is None:
            continue
        key = (p.hs if p.hs is not None else -1, p.stage, p.low)
        if key not in by_handle or p.peak > by_handle[key].peak:
            by_handle[key] = p
    last = len(b) - 1
    out = [p for p in by_handle.values() if b.dates[p.hs if p.hs is not None else p.low] >= since or p.end == last]
    forming = [p for p in out if p.stage == "cup_forming"]
    out = [p for p in out if p.stage != "cup_forming"] + ([max(forming, key=lambda p: p.lip)] if forming else [])
    return sorted(out, key=lambda p: p.lip)


def base_months(b: Bars, p: Pattern) -> float:
    return C.months(b, p.lip, p.breakout if p.breakout is not None else p.end)


def is_saucer_length(b: Bars, p: Pattern) -> bool:
    """Longer than a cup's 3–6 months (with the quarter-month tolerance): the saucer's, not the cup's."""
    return base_months(b, p) > K.BASE_MONTHS[1] + K.BASE_MONTHS_TOLERANCE


def judge(b: Bars, p: Pattern, mkt) -> Pattern:
    end_day = p.breakout if p.breakout is not None else p.end
    m = base_months(b, p)
    p.name, p.key = NAME, KEY
    cup_end = p.rec if p.rec is not None else p.end
    c = C.general(b, p, p.rec if p.hs is not None else None)
    d = p.depth
    c.append(R.Check("depth", "Cup", "The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work.",
                     f"{R.pct(d)} from the left peak ₹{p.peak:,.2f} ({b.dates[p.lip]}) to the low ₹{p.cup_low:,.2f} ({b.dates[p.low]})",
                     K.CUP_DEPTH_MIN <= d < K.CUP_DEPTH_MAX, True, d))
    c.append(R.Check("depth_usual", "Cup", "The usual range tops out a little above 33%.", f"{R.pct(d)} deep",
                     d <= K.CUP_DEPTH_USUAL_MAX, False, d))
    c.append(C.vs_market(b, p, mkt))
    c.append(rounded(b, p, cup_end, "cup"))
    lo_m, hi_m = K.BASE_MONTHS
    c.append(R.Check("base_length", "Cup", "The base can be 3–6 months long.", f"{m:.1f} months, {b.dates[p.lip]} to {b.dates[end_day]}",
                     lo_m - K.BASE_MONTHS_TOLERANCE <= m <= hi_m + K.BASE_MONTHS_TOLERANCE, True, m))
    p.marks = [(p.lip, p.peak, f"left peak\n₹{p.peak:,.2f}", "above"), (p.low, p.cup_low, f"cup low −{d * 100:.0f}%\n₹{p.cup_low:,.2f}", "below")]
    p.spans = [(p.lip, cup_end, "base")]
    return finish(b, p, c, m, STAGES)


def rounded(b: Bars, p: Pattern, cup_end: int, word: str) -> R.Check:
    kw0, kw1 = int(b.wk[p.lip]), int(b.wk[cup_end])
    third = p.cup_low + K.ROUND_LOWER_PART * (p.peak - p.cup_low)
    low_weeks = [k for k in range(kw0, kw1 + 1) if b.w_c[k] <= third]
    share = len(low_weeks) / max(1, kw1 - kw0 + 1)
    return R.Check("rounded", word.capitalize(), f"The bottom of the {word} should be a rounded U rather than a narrow V.",
                   f"{len(low_weeks)} of the {word}'s {kw1 - kw0 + 1} weekly closes ({R.pct(share)}) in its lower third (≤ ₹{third:,.2f})",
                   len(low_weeks) >= K.ROUND_MIN_WEEKS and share >= K.ROUND_MIN_SHARE, True, share)


def finish(b: Bars, p: Pattern, c: list, m: float, stages: dict) -> Pattern:
    """The handle, the pivot and the breakout — the same for a cup and a saucer — and the status line."""
    if p.hs is None or p.stage == "no_handle":
        p.checks = c
        p.status = (f"{stages['cup_forming']}: {R.pct(1 - b.c[-1] / p.peak)} below the left peak, {R.pct(p.depth)} deep so far" if p.hs is None else
                    f"{stages['no_handle']}: the right side ran past the left peak ₹{p.peak:,.2f} on {b.dates[p.end]} without a pullback of a week")
        return p
    c += C.handle_checks(b, p, m)
    below = 1 - p.pivot / p.peak
    lo_p, hi_p = K.PIVOT_BELOW_PEAK
    c.append(R.Check("pivot_place", "Pivot and breakout", "Pivot points usually happen 5–10% below the stock's previous peak.",
                     f"pivot ₹{p.pivot:,.2f} is {R.pct(below)} {'below' if below >= 0 else 'ABOVE'} the left peak ₹{p.peak:,.2f}",
                     lo_p <= below <= hi_p, False, below))
    c += C.breakout_checks(b, p)
    p.checks = c
    p.spans.append((p.hs, p.end, "handle"))
    p.status = C.status(b, p, stages)
    return p


def detect(b: Bars, mkt, since: str, context: list | None = None) -> list[Pattern]:
    """The cups: every base `find` gives whose length is a cup's (a longer one is a saucer's)."""
    return [judge(b, p, mkt) for p in find(b, since) if not is_saucer_length(b, p)]


METHOD = [
    ("Cup: correction 12–15% to upwards of 33%; deep 50% cuts don't work", "Depth from the left peak's high to the base's low: 12% to under 50% (core); 33% or less preferred"),
    ("Cup: a downturn over 2.5x the market's is too wide and loose", "The Nifty 500's deepest fall (closes) between the left peak and the low; the base at most 2.5x it"),
    ("Cup: rounded U, not a narrow V", "At least 40% of the base's weekly closes, and at least three, in its lower third"),
    ("Cup: base 3–6 months", "Left peak to the breakout (or to today), within a quarter-month"),
    ("Handle: more than 1–2 weeks, up to 6 · downward shakeout · volume drying up · upper half · above the 10-week average · no upward wedge · drop within 10–12%",
     "5–30 sessions · the handle's low after its first three days and under their low · the quietest 5 sessions ≤ 75% of normal · low above the base's midpoint · low above the 10-week average that day · lows and highs not both rising · ≤ 12% (15% for a base ≥ 33% deep or over six months)"),
    ("Pivot 5–10% below the previous peak; breakout volume 40–50% above normal", "The handle's high against the left peak (a strengthener) · the breakout day's volume ≥ +40% of the 50-day average (core)"),
]
