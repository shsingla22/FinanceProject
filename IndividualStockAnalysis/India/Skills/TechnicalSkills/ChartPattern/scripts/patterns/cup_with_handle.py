"""
cup_with_handle.py — the CUP WITH HANDLE, by the document's rules.

Finding the shape (permissive — the rules then judge it):
  left peak  a high that is the highest within three weeks either side
  cup        the decline from it to the lowest low, until the right side
             is back within 12% of the peak and in the upper half of the
             base (a decline under 10% is not looked at)
  handle     from the right side's high, the pullback before the price
             CLOSES above that high; the high is the pivot, the close above
             it the breakout. A right side that runs 3% above the left peak
             before any pullback of a week is a cup without a handle.

Judging it — the document's rules (config.py has every number):
  Cup     depth 12% to under 50% (usually up to 33%) · no more than 2.5x the
          market's decline over the same weeks · rounded, not a narrow V ·
          the base 3–6 months long
  Handle  more than a week, up to six · a downward shakeout · volume drying
          up near its lows · in the upper half of the base · above the
          10-week moving average · not wedging upward · a drop within
          10–12% (15% for a very big cup)
  Pivot   usually 5–10% below the previous peak · the breakout on volume at
          least 40–50% above normal (major: +200% and more) · the stock
          charging upward from the handle
  plus the general rules (rules.py): the prior uptrend of 30%+, tightness,
  volume dry-up at the lows, accumulation.

A pattern QUALIFIES when every core rule passes (a rule that cannot be
judged yet — the breakout volume of a handle still forming — does not count
against it).
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

import config as K
import rules as R
from data import Bars, market_decline

NAME = "Cup with handle"
STAGES = {
    "breakout": "Breakout",
    "handle_forming": "Handle forming",
    "handle_too_short": "Right side at the high — handle not yet formed",
    "cup_forming": "Cup forming — right side not yet recovered",
    "cup_without_handle": "Cup without a handle",
    "failed_below_cup": "Base failed — the handle broke the cup's low",
    "stalled": "Handle stalled — no breakout in twelve weeks",
}


@dataclass
class Pattern:
    symbol: str
    stage: str
    lip: int
    low: int
    rec: int | None = None
    hs: int | None = None              # the handle's start: the right side's high, the pivot
    end: int | None = None             # the handle's last day (the day before the breakout, or the last day examined)
    breakout: int | None = None
    handle_low: int | None = None
    peak: float = 0.0
    cup_low: float = 0.0
    pivot: float | None = None
    market_decline: float | None = None
    checks: list[R.Check] = field(default_factory=list)
    status: str = ""
    name: str = NAME

    @property
    def depth(self) -> float:
        return 1 - self.cup_low / self.peak

    def qualifies(self) -> bool:
        return self.stage in ("breakout", "handle_forming") and all(c.passed is not False for c in self.checks if c.core)

    def failed_core(self) -> list[R.Check]:
        return [c for c in self.checks if c.core and c.passed is False]

    def score(self) -> float:
        judged = [c for c in self.checks if c.passed is not None]
        return sum(1 for c in judged if c.passed) / len(judged) if judged else 0.0


# ------------------------------------------------------------- finding the shape

def left_peaks(b: Bars) -> list[int]:
    n, w = len(b), K.LIP_WINDOW
    out = []
    for i in range(1, n - 1):
        lo, hi = max(0, i - w), min(n, i + w + 1)
        if b.h[i] >= b.h[lo:hi].max() and (i == lo or b.h[i] > b.h[lo:i].max()):
            out.append(i)
    return out


def trace(b: Bars, i: int) -> Pattern | None:
    """The cup and handle that start at left peak i, or None."""
    n, peak = len(b), float(b.h[i])
    low = None
    rec = None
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
    hs, stage, t = rec, "", rec
    for t in range(rec + 1, n):
        if b.h[t] > peak * (1 + K.RIGHT_SIDE_OVER) and t - hs < K.HANDLE_MIN_SESSIONS:
            stage = "cup_without_handle"
            break
        if b.c[t] > b.h[hs] and t - hs >= K.HANDLE_MIN_SESSIONS:
            p.breakout, stage = t, "breakout"
            break
        if b.h[t] >= b.h[hs]:
            hs = t
            continue
        if b.l[t] < p.cup_low:
            stage = "failed_below_cup"
            break
        if t - hs > K.HANDLE_TRACK_MAX:
            stage = "stalled"
            break
    else:
        stage = "handle_forming" if (n - hs) >= K.HANDLE_MIN_SESSIONS else "handle_too_short"
        t = n
    p.stage, p.hs, p.pivot = stage, hs, float(b.h[hs])
    p.end = (p.breakout - 1) if p.breakout is not None else min(t, n - 1) if stage != "handle_forming" else n - 1
    if stage == "cup_without_handle":
        p.end = t
    if stage == "handle_too_short":
        p.end = n - 1
    if p.end > hs:
        p.handle_low = hs + 1 + int(np.argmin(b.l[hs + 1:p.end + 1]))
    return p


def find(b: Bars, since: str) -> list[Pattern]:
    """Every cup the bars show whose handle starts on or after `since` (or
    that is still forming on the last day), one per handle: where several
    left peaks lead to the same handle, the highest is the left peak."""
    by_handle: dict[tuple, Pattern] = {}
    for i in left_peaks(b):
        p = trace(b, i)
        if p is None:
            continue
        key = (p.hs if p.hs is not None else -1, p.stage, p.low)
        if key not in by_handle or p.peak > by_handle[key].peak:
            by_handle[key] = p
    last = len(b) - 1
    out = []
    for p in by_handle.values():
        anchor = p.hs if p.hs is not None else p.low
        if b.dates[anchor] >= since or p.end == last:
            out.append(p)
    # a cup still forming is only the latest one
    forming = [p for p in out if p.stage == "cup_forming"]
    out = [p for p in out if p.stage != "cup_forming"] + ([max(forming, key=lambda p: p.lip)] if forming else [])
    return sorted(out, key=lambda p: p.lip)


# ------------------------------------------------------------- judging it

def _slope(y: np.ndarray) -> float:
    return float(np.polyfit(np.arange(len(y)), y, 1)[0]) if len(y) >= 3 else 0.0


def judge(b: Bars, p: Pattern, mkt: dict[str, float]) -> Pattern:
    c = []
    cup_end = p.rec if p.rec is not None else p.end
    # ---- general rules
    c.append(R.clear_uptrend(b, p.lip))
    c.append(R.prior_uptrend(b, p.lip))
    if p.hs is not None:
        c.append(R.tightness(b, p.rec, p.end, p.lip))
    c.append(R.dryup_at_low(b, p.lip, p.low, p.hs if p.hs is not None else p.end, p.peak))
    c.append(R.accumulation(b, p.low, p.end))
    # ---- the cup
    d = p.depth
    c.append(R.Check("depth", "Cup", "The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work.",
                     f"{R.pct(d)} from the left peak ₹{p.peak:,.2f} ({b.dates[p.lip]}) to the low ₹{p.cup_low:,.2f} ({b.dates[p.low]})",
                     K.CUP_DEPTH_MIN <= d < K.CUP_DEPTH_MAX, True, d))
    c.append(R.Check("depth_usual", "Cup", "The usual range tops out a little above 33%.", f"{R.pct(d)} deep",
                     d <= K.CUP_DEPTH_USUAL_MAX, False, d))
    p.market_decline = market_decline(mkt, b.dates[p.lip], b.dates[p.low])
    md = p.market_decline
    c.append(R.Check("vs_market", "Cup", "A downturn more than 2.5 times the market's decline is too wide and loose.",
                     "no market data for those weeks" if md is None else
                     f"{R.pct(d)} against the Nifty 500's {R.pct(md)} over the same weeks: {d / md:.1f}x" if md > 0 else
                     f"{R.pct(d)} while the Nifty 500 did not fall at all over the same weeks",
                     None if md is None else d <= K.MARKET_MULT * md, True, (d / md) if md else None))
    kw0, kw1 = int(b.wk[p.lip]), int(b.wk[cup_end])
    third = p.cup_low + K.ROUND_LOWER_PART * (p.peak - p.cup_low)
    low_weeks = [k for k in range(kw0, kw1 + 1) if b.w_c[k] <= third]
    share = len(low_weeks) / max(1, kw1 - kw0 + 1)
    c.append(R.Check("rounded", "Cup", "The bottom should be a rounded U rather than a narrow V.",
                     f"{len(low_weeks)} of the cup's {kw1 - kw0 + 1} weekly closes ({R.pct(share)}) in its lower third (≤ ₹{third:,.2f})",
                     len(low_weeks) >= K.ROUND_MIN_WEEKS and share >= K.ROUND_MIN_SHARE, True, share))
    end_day = p.breakout if p.breakout is not None else p.end
    import datetime as _dt
    months = (_dt.date.fromisoformat(b.dates[end_day]) - _dt.date.fromisoformat(b.dates[p.lip])).days / 30.44
    lo_m, hi_m = K.BASE_MONTHS
    c.append(R.Check("base_length", "Cup", "The base can be 3–6 months long.",
                     f"{months:.1f} months, {b.dates[p.lip]} to {b.dates[end_day]}",
                     lo_m - K.BASE_MONTHS_TOLERANCE <= months <= hi_m + K.BASE_MONTHS_TOLERANCE, True, months))
    if p.hs is None:
        p.checks = c
        p.status = f"{STAGES[p.stage]}: {R.pct(1 - b.c[-1] / p.peak)} below the left peak, {R.pct(d)} deep so far"
        return p
    if p.stage == "cup_without_handle":                   # no handle to judge: the cup's own rules only
        p.checks = c
        p.status = f"{STAGES[p.stage]}: the right side ran past the left peak ₹{p.peak:,.2f} on {b.dates[p.end]} without a pullback of a week"
        return p
    # ---- the handle
    hs, end = p.hs, p.end
    length = (p.breakout - hs) if p.breakout is not None else (end - hs + 1)
    c.append(R.Check("handle_length", "Handle", "A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks.",
                     f"{length} sessions ({length / K.SESSIONS_PER_WEEK:.1f} weeks) from {b.dates[hs]}",
                     K.HANDLE_MIN_SESSIONS <= length <= K.HANDLE_MAX_SESSIONS, True, float(length)))
    if p.handle_low is not None:
        hl, hlow = p.handle_low, float(b.l[p.handle_low])
        drop = 1 - hlow / p.pivot
        first = float(b.l[hs:min(hs + 3, end + 1)].min())
        shake = hl > hs + 2 and hlow <= first * (1 - K.SHAKEOUT_UNDERCUT)
        c.append(R.Check("shakeout", "Handle", "The handle has a downward shakeout.",
                         f"low ₹{hlow:,.2f} on {b.dates[hl]}, " + (f"{R.pct(1 - hlow / first)} under its first days' low" if hl > hs + 2
                                                                    else "made in its first days — no later undercut"),
                         None if end - hs < 3 else shake, True))
        base_vol = b.avg_volume(hs, K.NORMAL_VOL_SESSIONS)
        days = np.arange(hs + 1, end + 1)
        roll = [float(b.v[max(hs + 1, k - 4):k + 1].mean()) for k in days] if len(days) else []
        ratio = (min(roll) / base_vol) if roll and base_vol else None
        c.append(R.Check("handle_dryup", "Handle", "Volume may dry up near the lows of the handle.",
                         "—" if ratio is None else f"the quietest five sessions traded {R.pct(ratio)} of the 50-day average before the handle",
                         None if ratio is None else ratio <= K.DRYUP_RATIO, False, ratio))
        half = p.cup_low + K.HANDLE_UPPER_HALF * (p.peak - p.cup_low)
        c.append(R.Check("upper_half", "Handle", "The handle forms in the upper half of the base (handles in the bottom half are weak).",
                         f"handle low ₹{hlow:,.2f} against the base's midpoint ₹{half:,.2f}", hlow >= half, True, hlow / half - 1))
        ma = b.week_ma(hl, K.HANDLE_MA_WEEKS)
        c.append(R.Check("above_10wk", "Handle", "The handle forms above the 10-week moving average (below it is weak).",
                         "too little history for the 10-week average" if ma is None else
                         f"handle low ₹{hlow:,.2f} against the 10-week average ₹{ma:,.2f} that day",
                         None if ma is None else hlow >= ma, True, None if ma is None else hlow / ma - 1))
        seg = slice(hs + 1, end + 1)
        lows, highs = b.l[seg], b.h[seg]
        wedge = len(lows) >= 4 and _slope(lows) > 0 and _slope(highs) > 0
        c.append(R.Check("no_wedge", "Handle", "Upward wedging of the handle is error prone.",
                         "too short to judge" if len(lows) < 4 else
                         f"lows {'rising' if _slope(lows) > 0 else 'falling or flat'}, highs {'rising' if _slope(highs) > 0 else 'falling or flat'}",
                         None if len(lows) < 4 else not wedge, True))
        big = p.depth >= K.BIG_CUP_DEPTH or months > K.BASE_MONTHS[1]
        cap = K.HANDLE_MAX_DROP_BIG if big else K.HANDLE_MAX_DROP
        c.append(R.Check("handle_drop", "Handle", "The price drop in a handle should be contained within 10–12%, unless the cup is very big.",
                         f"{R.pct(drop)} from the pivot ₹{p.pivot:,.2f}" + (f" (a big cup: up to {R.pct(cap)} allowed)" if big else ""),
                         drop <= cap, True, drop))
    # ---- the pivot and the breakout
    below = 1 - p.pivot / p.peak
    lo_p, hi_p = K.PIVOT_BELOW_PEAK
    c.append(R.Check("pivot_place", "Pivot and breakout", "Pivot points usually happen 5–10% below the stock's previous peak.",
                     f"pivot ₹{p.pivot:,.2f} is {R.pct(below)} {'below' if below >= 0 else 'ABOVE'} the left peak ₹{p.peak:,.2f}",
                     lo_p <= below <= hi_p, False, below))
    if p.breakout is not None:
        bo = p.breakout
        avg = b.avg_volume(bo, K.NORMAL_VOL_SESSIONS)
        up = (b.v[bo] / avg - 1) if avg else None
        c.append(R.Check("breakout_volume", "Pivot and breakout", "On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more.",
                         "—" if up is None else f"{R.pct(up, True)} against the 50-day average on {b.dates[bo]}"
                         + (" — a major breakout" if up is not None and up >= K.BREAKOUT_VOL_MAJOR else ""),
                         None if up is None else up >= K.BREAKOUT_VOL_MIN, True, up))
        rng = b.h[bo] - b.l[bo]
        pos = (b.c[bo] - b.l[bo]) / rng if rng else 1.0
        c.append(R.Check("charges_up", "Pivot and breakout", "The stock charges upward from the handle.",
                         f"closed ₹{b.c[bo]:,.2f}, {R.pct(b.c[bo] / p.pivot - 1, True)} over the pivot, in the {'upper' if pos >= 0.5 else 'lower'} half of the day's range",
                         pos >= 0.5, False, float(pos)))
    else:
        c.append(R.Check("breakout_volume", "Pivot and breakout", "On the breakout, volume should be at least 40–50% above normal.",
                         "no breakout yet", None, True))
    p.checks = c
    p.status = status(b, p)
    return p


def status(b: Bars, p: Pattern) -> str:
    last = float(b.c[-1])
    if p.stage == "breakout":
        bv = next((ck for ck in p.checks if ck.key == "breakout_volume"), None)
        s = (f"Breakout on {b.dates[p.breakout]} over the pivot ₹{p.pivot:,.2f}"
             + (f" on volume {R.pct(bv.value, True)} vs normal" if bv and bv.value is not None else "")
             + f"; last close ₹{last:,.2f}, {R.pct(last / p.pivot - 1, True)} from the pivot")
        if p.handle_low is not None and last < b.l[p.handle_low]:
            s += " — since fallen below the handle's low"
        return s
    if p.stage == "handle_forming":
        return (f"Handle forming for {p.end - p.hs + 1} sessions; pivot ₹{p.pivot:,.2f} is {R.pct(p.pivot / last - 1)} above the last close ₹{last:,.2f}")
    return STAGES.get(p.stage, p.stage)


def detect(b: Bars, mkt: dict[str, float], since: str) -> list[Pattern]:
    return [judge(b, p, mkt) for p in find(b, since)]
