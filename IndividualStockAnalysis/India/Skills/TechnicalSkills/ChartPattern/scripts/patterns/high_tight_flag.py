"""
high_tight_flag.py — the HIGH TIGHT FLAG, a pattern of its own (rare).

The document:
  · Occurs in few stocks, during a bull market.
  · Begins with the stock moving 100%–120% in a very short time (4–8 weeks):
    the pole.
  · It then corrects sideways no more than 10%–25%, usually in 3, 4, 5 weeks:
    the flag.
  · Volume subsides at the flag, and rises suddenly at the buy point.
  · Tight closes at the flag. The strongest pattern, but very risky.

Finding it: the flag's top is a high that is the highest within two weeks
either side; the pole's start is the lowest low two to nine weeks before it,
and the pole must have risen 90% or more; the flag then runs without falling
more than 30% under the top, until a close above the flag's high.
"""

from __future__ import annotations

import numpy as np

import config as K
import rules as R
from data import Bars
from patterns import common as C
from patterns.common import Pattern, left_peaks

NAME = "High tight flag"
KEY = "high_tight_flag"
STAGES = {"breakout": "Breakout", "forming": "Flag forming", "failed": "Flag broke down — fell more than 30%",
          "stalled": "Stalled — no breakout in ten weeks"}


def trace(b: Bars, top: int) -> Pattern | None:
    n = len(b)
    a, z = max(0, top - 45), top - 10
    if z <= a:
        return None
    s = a + int(np.argmin(b.l[a:z]))
    gain = b.h[top] / b.l[s] - 1
    if gain < 0.90:
        return None
    hi, low, stage, t = float(b.h[top]), top, "", top
    for t in range(top + 1, n):
        if b.c[t] > hi:
            stage = "breakout" if t - top >= 5 else ""
            break
        hi = max(hi, float(b.h[t]))
        if b.l[t] < b.l[low]:
            low = t
        if b.l[low] < b.h[top] * 0.70:
            stage = "failed"
            break
        if t - top > 50:
            stage = "stalled"
            break
    else:
        stage, t = ("forming" if n - top >= 5 else ""), n
    if not stage:
        return None
    p = Pattern(b.symbol, stage, top, low, peak=float(b.h[top]), cup_low=float(b.l[low]), name=NAME, key=KEY, forming_text="Flag forming")
    p.end = (t - 1) if stage == "breakout" else min(t, n - 1)
    p.hs = top + int(np.argmax(b.h[top:p.end + 1]))
    p.pivot = float(b.h[p.hs])
    p.breakout = t if stage == "breakout" else None
    p.handle_low = low
    p.extra = {"pole_start": s, "gain": float(gain)}
    return p


def judge(b: Bars, p: Pattern, mkt) -> Pattern:
    s, top = p.extra["pole_start"], p.lip
    c = C.general(b, p, top, low_from=s)
    gain = p.extra["gain"]
    c.append(R.Check("pole_gain", "Pole", "The stock moves 100%–120% in a very short period: the pole.",
                     f"up {R.pct(gain)} from ₹{b.l[s]:,.2f} ({b.dates[s]}) to ₹{p.peak:,.2f} ({b.dates[top]})",
                     gain >= K.HTF_POLE_MIN, True, gain))
    weeks = (top - s) / K.SESSIONS_PER_WEEK
    lo_w, hi_w = K.HTF_POLE_WEEKS
    c.append(R.Check("pole_weeks", "Pole", "… in 4–8 weeks.", f"{top - s} sessions ({weeks:.1f} weeks)", lo_w - 0.5 <= weeks <= hi_w + 0.5, True, weeks))
    d = 1 - p.cup_low / p.peak
    c.append(R.Check("flag_depth", "Flag", "It then corrects sideways no more than 10%–25%: the flag.",
                     f"{R.pct(d)} from the top ₹{p.peak:,.2f} to the flag's low ₹{p.cup_low:,.2f} ({b.dates[p.low]})",
                     d <= K.HTF_FLAG_MAX_DEPTH, True, d))
    fl = ((p.breakout if p.breakout is not None else p.end + 1) - top) / K.SESSIONS_PER_WEEK
    lo_f, hi_f = K.HTF_FLAG_WEEKS
    c.append(R.Check("flag_weeks", "Flag", "… usually in 3, 4, 5 weeks.", f"{fl:.1f} weeks", lo_f - 0.5 <= fl <= hi_f + 0.5, False, fl))
    pole_vol = float(b.v[s:top + 1].mean())
    flag_vol = float(b.v[top + 1:p.end + 1].mean()) if p.end > top else None
    ratio = flag_vol / pole_vol if flag_vol and pole_vol else None
    c.append(R.Check("flag_volume", "Flag", "Volume subsides at the flag.",
                     "—" if ratio is None else f"the flag's average daily volume is {R.pct(ratio)} of the pole's",
                     None if ratio is None else ratio <= K.DRYUP_RATIO, True, ratio))
    k0, k1 = int(b.wk[top]), int(b.wk[p.end])
    closes = b.w_c[k0:k1 + 1]
    spread = float(closes.max() / closes.min() - 1) if len(closes) else 0.0
    c.append(R.Check("tight_closes", "Flag", "Tight closes at the flag.",
                     f"the flag's {len(closes)} weekly closes lie within {R.pct(spread)} of one another", spread <= K.HTF_TIGHT_CLOSES, False, spread))
    ph = mkt.phase(b.dates[top]) if hasattr(mkt, "phase") else None
    c.append(R.Check("bull_market", "Market", "It occurs in few stocks during a bull market.",
                     "no market data" if ph is None else f"the Nifty 500 was in {ph if ph != 'mixed' else 'a mixed phase'} when the pole topped ({b.dates[top]})",
                     None if ph is None else ph == "uptrend", False))
    c += C.breakout_checks(b, p, "Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure).")
    p.checks = c
    p.marks = [(s, float(b.l[s]), f"pole start ₹{b.l[s]:,.2f}", "below"), (top, p.peak, f"flag top +{gain * 100:.0f}%", "above"),
               (p.low, p.cup_low, f"flag low −{d * 100:.0f}%", "below")]
    p.spans = [(s, top, "pole"), (top, p.end, "handle")]
    p.status = C.status(b, p, STAGES)
    return p


def detect(b: Bars, mkt, since: str, context: list | None = None) -> list[Pattern]:
    out = []
    for top in left_peaks(b, 10):
        p = trace(b, top)
        if p is not None and (b.dates[p.end] >= since or p.end == len(b) - 1):
            out.append(judge(b, p, mkt))
    return out


METHOD = [
    ("The pole: 100–120% in a very short time (4–8 weeks)", "From the lowest low two to nine weeks before the flag's top: up 100% or more, in 4–8 weeks (± half a week)"),
    ("The flag: corrects sideways no more than 10–25%, usually in 3–5 weeks", "The flag's low at most 25% under the top (core); 3–5 weeks long (a strengthener: 'usually')"),
    ("Volume subsides at the flag", "The flag's average daily volume at most 75% of the pole's (SKILL)"),
    ("Tight closes at the flag", "The flag's weekly closes within 10% of one another (SKILL; a strengthener)"),
    ("During a bull market", "The Nifty 500 in an uptrend (above its rising 30-week average) when the pole topped (a strengthener)"),
    ("Volume suddenly rises at the buy point", "The first close over the flag's high on volume ≥ +40% of the 50-day average"),
]
