"""
common.py — what every pattern shares: the Pattern record, the general rules
of the document applied to a base, the handle rules (the cup's, which the
saucer and the double bottom reuse — "the same rules apply to the handle as
in the cup with a handle"), the breakout rules, and the status line.
"""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field

import numpy as np

import config as K
import rules as R
from data import Bars

LIVE = ("forming",)                  # a pattern still building, not yet broken out
JUDGED = ("breakout", "forming")     # the stages a pattern can qualify in


@dataclass
class Pattern:
    symbol: str
    stage: str                         # breakout · forming · and each pattern's own (failed, stalled, …)
    lip: int                           # where the base begins (the left peak; a flag's pole starts at `start`)
    low: int                           # the base's lowest day
    rec: int | None = None             # where the right side came back (a cup, a W)
    hs: int | None = None              # the day whose high is the pivot
    end: int | None = None             # the base's last day (the day before the breakout, or the last day examined)
    breakout: int | None = None
    handle_low: int | None = None
    peak: float = 0.0                  # the base's high at its start
    cup_low: float = 0.0               # the base's lowest low
    pivot: float | None = None
    market_decline: float | None = None
    checks: list[R.Check] = field(default_factory=list)
    status: str = ""
    name: str = "Cup with handle"
    key: str = "cup_with_handle"
    forming_text: str = "Handle forming"
    marks: list = field(default_factory=list)    # (day, price, label, 'above' | 'below') for the chart
    spans: list = field(default_factory=list)    # (first day, last day, 'base' | 'handle' | 'pole' | 'flag')
    extra: dict = field(default_factory=dict)

    @property
    def depth(self) -> float:
        return 1 - self.cup_low / self.peak if self.peak else 0.0

    def qualifies(self) -> bool:
        return self.stage in JUDGED and all(c.passed is not False for c in self.checks if c.core)

    def failed_core(self) -> list[R.Check]:
        return [c for c in self.checks if c.core and c.passed is False]

    def score(self) -> float:
        judged = [c for c in self.checks if c.passed is not None]
        return sum(1 for c in judged if c.passed) / len(judged) if judged else 0.0


def left_peaks(b: Bars, w: int = K.LIP_WINDOW) -> list[int]:
    """Days whose high is the highest within w sessions either side (the first of equal highs)."""
    n = len(b)
    out = []
    for i in range(1, n - 1):
        lo, hi = max(0, i - w), min(n, i + w + 1)
        if b.h[i] >= b.h[lo:hi].max() and (i == lo or b.h[i] > b.h[lo:i].max()):
            out.append(i)
    return out


def slope(y: np.ndarray) -> float:
    return float(np.polyfit(np.arange(len(y)), y, 1)[0]) if len(y) >= 3 else 0.0


def months(b: Bars, a: int, z: int) -> float:
    return (dt.date.fromisoformat(b.dates[z]) - dt.date.fromisoformat(b.dates[a])).days / 30.44


# ------------------------------------------------------------- the general rules, on a base

def general(b: Bars, p: Pattern, tight_from: int | None, low_from: int | None = None) -> list[R.Check]:
    """G1–G5 on the base: the uptrend into its start (p.lip), tightness in its
    last six weeks, volume drying up at its low, accumulation from its low."""
    out = [R.clear_uptrend(b, p.lip), R.prior_uptrend(b, p.lip)]
    if tight_from is not None and p.end is not None:
        out.append(R.tightness(b, tight_from, p.end, p.lip))
    # the cup's lows lie before its handle; a flat base's, a flag's or a second base's run to its end
    to = p.hs if (p.hs is not None and p.hs > p.low) else p.end
    out.append(R.dryup_at_low(b, p.lip, p.low, to, p.peak))
    out.append(R.accumulation(b, low_from if low_from is not None else p.low, p.end))
    return out


def vs_market(b: Bars, p: Pattern, mkt) -> R.Check:
    from data import market_decline
    p.market_decline = market_decline(mkt, b.dates[p.lip], b.dates[p.low])
    md, d = p.market_decline, p.depth
    return R.Check("vs_market", "Base", "A downturn more than 2.5 times the market's decline is too wide and loose.",
                   "no market data for those weeks" if md is None else
                   f"{R.pct(d)} against the Nifty 500's {R.pct(md)} over the same weeks: {d / md:.1f}x" if md > 0 else
                   f"{R.pct(d)} while the Nifty 500 did not fall at all over the same weeks",
                   None if md is None else d <= K.MARKET_MULT * md, True, (d / md) if md else None)


# ------------------------------------------------------------- the handle (the cup's rules)

def handle_checks(b: Bars, p: Pattern, base_months: float) -> list[R.Check]:
    """H1–H7 — the cup with handle's handle rules, on p.hs … p.end."""
    c = []
    hs, end = p.hs, p.end
    length = (p.breakout - hs) if p.breakout is not None else (end - hs + 1)
    c.append(R.Check("handle_length", "Handle", "A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks.",
                     f"{length} sessions ({length / K.SESSIONS_PER_WEEK:.1f} weeks) from {b.dates[hs]}",
                     K.HANDLE_MIN_SESSIONS <= length <= K.HANDLE_MAX_SESSIONS, True, float(length)))
    if p.handle_low is None:
        return c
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
    wedge = len(lows) >= 4 and slope(lows) > 0 and slope(highs) > 0
    c.append(R.Check("no_wedge", "Handle", "Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern).",
                     "too short to judge" if len(lows) < 4 else
                     f"lows {'rising' if slope(lows) > 0 else 'falling or flat'}, highs {'rising' if slope(highs) > 0 else 'falling or flat'}",
                     None if len(lows) < 4 else not wedge, True))
    big = p.depth >= K.BIG_CUP_DEPTH or base_months > K.BASE_MONTHS[1]
    cap = K.HANDLE_MAX_DROP_BIG if big else K.HANDLE_MAX_DROP
    c.append(R.Check("handle_drop", "Handle", "The price drop in a handle should be contained within 10–12%, unless the base is very big.",
                     f"{R.pct(drop)} from the pivot ₹{p.pivot:,.2f}" + (f" (a big base: up to {R.pct(cap)} allowed)" if big else ""),
                     drop <= cap, True, drop))
    return c


def find_handle(b: Bars, p: Pattern, start: int, ceiling: float, floor: float) -> Pattern:
    """From `start` (the right side back near the top), the handle: each new
    high restarts it; the breakout is the first CLOSE above the handle's high
    after at least a week of handle. A right side running 3% past `ceiling`
    before any handle is a base without a handle; a fall below `floor` fails
    the base; twelve weeks without a breakout stall it."""
    n = len(b)
    hs, stage, t = start, "", start
    for t in range(start + 1, n):
        if b.h[t] > ceiling * (1 + K.RIGHT_SIDE_OVER) and t - hs < K.HANDLE_MIN_SESSIONS:
            stage = "no_handle"
            break
        if b.c[t] > b.h[hs] and t - hs >= K.HANDLE_MIN_SESSIONS:
            p.breakout, stage = t, "breakout"
            break
        if b.h[t] >= b.h[hs]:
            hs = t
            continue
        if b.l[t] < floor:
            stage = "failed"
            break
        if t - hs > K.HANDLE_TRACK_MAX:
            stage = "stalled"
            break
    else:
        stage = "forming" if (n - hs) >= K.HANDLE_MIN_SESSIONS else "too_early"
        t = n
    p.stage, p.hs, p.pivot = stage, hs, float(b.h[hs])
    if p.breakout is not None:
        p.end = p.breakout - 1
    elif stage in ("forming", "too_early"):
        p.end = n - 1
    else:
        p.end = min(t, n - 1)
    if p.end > hs:
        p.handle_low = hs + 1 + int(np.argmin(b.l[hs + 1:p.end + 1]))
    return p


# ------------------------------------------------------------- the pivot and the breakout

def breakout_checks(b: Bars, p: Pattern, rule: str = "On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more.") -> list[R.Check]:
    if p.breakout is None:
        return [R.Check("breakout_volume", "Pivot and breakout", rule, "no breakout yet", None, True)]
    bo = p.breakout
    avg = b.avg_volume(bo, K.NORMAL_VOL_SESSIONS)
    up = (b.v[bo] / avg - 1) if avg else None
    rng = b.h[bo] - b.l[bo]
    pos = (b.c[bo] - b.l[bo]) / rng if rng else 1.0
    return [R.Check("breakout_volume", "Pivot and breakout", rule,
                    "—" if up is None else f"{R.pct(up, True)} against the 50-day average on {b.dates[bo]}"
                    + (" — a major breakout" if up is not None and up >= K.BREAKOUT_VOL_MAJOR else ""),
                    None if up is None else up >= K.BREAKOUT_VOL_MIN, True, up),
            R.Check("charges_up", "Pivot and breakout", "The stock charges upward from the base.",
                    f"closed ₹{b.c[bo]:,.2f}, {R.pct(b.c[bo] / p.pivot - 1, True)} over the pivot, in the {'upper' if pos >= 0.5 else 'lower'} half of the day's range",
                    pos >= 0.5, False, float(pos))]


def status(b: Bars, p: Pattern, stages: dict[str, str]) -> str:
    last = float(b.c[-1])
    if p.stage == "breakout":
        bv = next((ck for ck in p.checks if ck.key == "breakout_volume"), None)
        s = (f"Breakout on {b.dates[p.breakout]} over the pivot ₹{p.pivot:,.2f}"
             + (f" on volume {R.pct(bv.value, True)} vs normal" if bv and bv.value is not None else "")
             + f"; last close ₹{last:,.2f}, {R.pct(last / p.pivot - 1, True)} from the pivot")
        floor = b.l[p.handle_low] if p.handle_low is not None else None
        if floor is not None and last < floor:
            s += " — since fallen below the base's last low"
        return s
    if p.stage == "forming":
        since = p.hs if p.forming_text.startswith("Handle") else p.lip
        return (f"{p.forming_text} for {p.end - since + 1} sessions; pivot ₹{p.pivot:,.2f} is {R.pct(p.pivot / last - 1)} above the last close ₹{last:,.2f}")
    return stages.get(p.stage, p.stage)
