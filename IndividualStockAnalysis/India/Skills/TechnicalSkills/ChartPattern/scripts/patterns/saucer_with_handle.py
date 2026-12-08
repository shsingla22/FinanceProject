"""
saucer_with_handle.py — the SAUCER WITH HANDLE, a pattern of its own.

The document: "Similar to cup and handle. Difference is that it stretches
over a longer period of time, making the pattern shallower."

Finding it: the same left peak, decline, right side and handle as a cup
(cup_with_handle.find), but a base longer than a cup's six months — a cup
of that length is not reported as a cup at all.

Judging it — its own rules, beside the general rules:
  Saucer  longer than a cup's 3–6 months (SKILL: followed up to 15 months) ·
          shallower: 12% to no more than 25% deep (SKILL) · rounded, not a V
          (a saucer is a broad, shallow U) · no more than 2.5x the market's
          decline
  Handle, pivot and breakout — "similar to cup and handle": the cup's handle
          rules, the pivot 5–10% below the peak, the breakout volume.
"""

from __future__ import annotations

import config as K
import rules as R
from data import Bars
from patterns import common as C
from patterns import cup_with_handle as CUP
from patterns.common import Pattern

NAME = "Saucer with handle"
KEY = "saucer_with_handle"
STAGES = {**CUP.STAGES, "cup_forming": "Saucer forming — right side not yet recovered", "no_handle": "Saucer without a handle",
          "failed": "Base failed — the handle broke the saucer's low"}


def judge(b: Bars, p: Pattern, mkt) -> Pattern:
    end_day = p.breakout if p.breakout is not None else p.end
    m = CUP.base_months(b, p)
    p.name, p.key = NAME, KEY
    cup_end = p.rec if p.rec is not None else p.end
    c = C.general(b, p, p.rec if p.hs is not None else None)
    d = p.depth
    c.append(R.Check("saucer_length", "Saucer", "A saucer stretches over a longer period of time than a cup (3–6 months).",
                     f"{m:.1f} months, {b.dates[p.lip]} to {b.dates[end_day]}", m <= K.SAUCER_MAX_MONTHS, True, m))
    c.append(R.Check("saucer_shallow", "Saucer", "… making the pattern shallower.",
                     f"{R.pct(d)} from the left peak ₹{p.peak:,.2f} ({b.dates[p.lip]}) to the low ₹{p.cup_low:,.2f} ({b.dates[p.low]})",
                     K.CUP_DEPTH_MIN <= d <= K.SAUCER_MAX_DEPTH, True, d))
    c.append(CUP.rounded(b, p, cup_end, "saucer"))
    c.append(C.vs_market(b, p, mkt))
    p.marks = [(p.lip, p.peak, f"left peak\n₹{p.peak:,.2f}", "above"), (p.low, p.cup_low, f"saucer low −{d * 100:.0f}%\n₹{p.cup_low:,.2f}", "below")]
    p.spans = [(p.lip, cup_end, "base")]
    return CUP.finish(b, p, c, m, STAGES)


def detect(b: Bars, mkt, since: str, context: list | None = None) -> list[Pattern]:
    return [judge(b, p, mkt) for p in CUP.find(b, since) if CUP.is_saucer_length(b, p)]


METHOD = [
    ("Stretches over a longer period than a cup", "From the left peak to the breakout (or to today) longer than a cup's 6¼ months, up to 15 months (SKILL)"),
    ("Making the pattern shallower", "12% to no more than 25% deep (SKILL)"),
    ("Similar to cup and handle", "Rounded, not a V (40% of weekly closes in the lower third) · no more than 2.5x the market's decline · the cup's handle rules · pivot usually 5–10% under the peak · breakout volume ≥ +40%"),
]
