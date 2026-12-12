"""
rules.py — the document's GENERAL RULES FOR STRONG PRICE PATTERNS, shared by
every pattern, and the Check every rule returns.

  1. A clear and definite price uptrend before the base begins.
  2. At least 30% increase in that prior uptrend.
  3. Tight price areas — small variation from high to low of a week.
  4. Volume drying up near the lows of the pattern.
  5. Big volume increases — accumulation: high volume with price advancing,
     read on WEEKLY volume.

Each function takes the bars and the days that bound the part of the
pattern it judges, uses nothing after the last of them, and returns a Check.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

import config as K
from data import Bars


@dataclass
class Check:
    key: str                 # a short id, e.g. 'prior_uptrend'
    group: str               # 'General', 'Cup', 'Handle', 'Pivot and breakout'
    rule: str                # the document's rule, in its words
    measured: str            # what was measured, in words and numbers
    passed: bool | None      # None: cannot be judged (too little history, or not yet reached)
    core: bool               # a core rule must pass for the pattern to qualify; the others strengthen it
    value: float | None = None

    def __post_init__(self):
        if self.passed is not None:
            self.passed = bool(self.passed)
        if self.value is not None:
            self.value = float(self.value)

    def mark(self) -> str:
        return "n/a" if self.passed is None else ("pass" if self.passed else "FAIL")


def pct(x: float | None, signed: bool = False) -> str:
    if x is None:
        return "—"
    return f"{x * 100:+.1f}%" if signed else f"{x * 100:.1f}%"


# ------------------------------------------------------------- 1 and 2: the prior uptrend

def prior_uptrend(b: Bars, peak_i: int) -> Check:
    """At least 30%: from the lowest low of the year before the left peak (or of
    whatever history there is, if three months or more) to the peak's high."""
    lo_i = max(0, peak_i - K.PRIOR_LOOKBACK)
    span = peak_i - lo_i
    rule = "Look for at least a 30% increase in the prior uptrend."
    if span < K.PRIOR_LOOKBACK_MIN:
        return Check("prior_uptrend", "General", rule, f"only {span} sessions of history before the left peak", None, True)
    base_i = lo_i + int(np.argmin(b.l[lo_i:peak_i]))
    rise = b.h[peak_i] / b.l[base_i] - 1
    return Check("prior_uptrend", "General", rule,
                 f"up {pct(rise)} from ₹{b.l[base_i]:,.2f} ({b.dates[base_i]}) to ₹{b.h[peak_i]:,.2f} ({b.dates[peak_i]})",
                 rise >= K.PRIOR_UPTREND_MIN, True, rise)


def clear_uptrend(b: Bars, peak_i: int) -> Check:
    """'Clear and definite': the left peak is the top of the trend — within 10%
    of the highest high of the year before it, not a lower high under an
    earlier top — and the 30-week average is rising into it."""
    lo_i = max(0, peak_i - K.PRIOR_LOOKBACK)
    rule = "There should be a clear and definite price uptrend before the base begins."
    if peak_i - lo_i < K.PRIOR_LOOKBACK_MIN:
        return Check("clear_uptrend", "General", rule, f"only {peak_i - lo_i} sessions of history before the left peak", None, True)
    top_i = lo_i + int(np.argmax(b.h[lo_i:peak_i + 1]))
    under = 1 - b.h[peak_i] / b.h[top_i]
    ma_now = b.week_ma(peak_i, K.PRIOR_MA_WEEKS)
    back = peak_i - K.PRIOR_MA_RISE_WEEKS * K.SESSIONS_PER_WEEK
    ma_then = b.week_ma(back, K.PRIOR_MA_WEEKS) if back >= 0 else None
    rising = None if ma_now is None or ma_then is None else ma_now > ma_then
    near = under <= K.PEAK_NEAR_HIGH
    measured = (("the left peak is the year's high" if top_i == peak_i else
                 f"the left peak is {pct(under)} under the year's high ₹{b.h[top_i]:,.2f} ({b.dates[top_i]})"
                 + ("" if near else " — a lower high: the stock was not rising into the base"))
                + ("" if rising is None else f"; the 30-week average {'rising' if rising else 'NOT rising'} into the peak"))
    return Check("clear_uptrend", "General", rule, measured, near and rising is not False, True, under)


# ------------------------------------------------------------- 3: tightness

def weekly_range(b: Bars, k: int) -> float:
    return float((b.w_h[k] - b.w_l[k]) / b.w_c[k]) if b.w_c[k] else 0.0


def tightness(b: Bars, start_i: int, end_i: int, ref_end_i: int) -> Check:
    """Tight weeks in the last six weeks up to end_i: a week whose high-to-low
    range is at most 60% of the stock's median weekly range over the year
    before ref_end_i (the start of the base)."""
    k_end, k_ref = int(b.wk[end_i]), int(b.wk[ref_end_i])
    ref = [weekly_range(b, k) for k in range(max(0, k_ref - 52), k_ref)]
    rule = "Constructive patterns have tight price areas — small variation from high to low of a week."
    if len(ref) < 8:
        return Check("tightness", "General", rule, "too little history for the stock's usual weekly range", None, False)
    usual = float(np.median(ref))
    weeks = list(range(max(int(b.wk[start_i]), k_end - K.TIGHT_LAST_WEEKS + 1), k_end + 1))
    tight = [k for k in weeks if weekly_range(b, k) <= K.TIGHT_REL * usual]
    measured = (f"{len(tight)} tight week(s) of the last {len(weeks)} (range ≤ {pct(K.TIGHT_REL * usual)}; the stock's usual "
                f"weekly range {pct(usual)}); ranges " + ", ".join(pct(weekly_range(b, k)) for k in weeks))
    return Check("tightness", "General", rule, measured, len(tight) >= K.TIGHT_MIN_WEEKS, False, float(len(tight)))


# ------------------------------------------------------------- 4: volume dry-up at the lows

def dryup_at_low(b: Bars, start_i: int, low_i: int, end_i: int, peak: float) -> Check:
    """At the bottom of the cup: the quietest week among those trading in
    the lowest quarter of the cup, against the base's average weekly volume."""
    lo = b.l[low_i]
    zone = lo + 0.25 * (peak - lo)
    k0, k1 = int(b.wk[start_i]), int(b.wk[end_i])
    base_avg = float(b.w_v[k0:k1 + 1].mean()) if k1 >= k0 else 0
    low_weeks = [k for k in range(k0, k1 + 1) if b.w_l[k] <= zone]
    rule = "Look for volume dry-ups near the lows of a price pattern."
    if not low_weeks or not base_avg:
        return Check("dryup_low", "General", rule, "no week near the low", None, False)
    k = min(low_weeks, key=lambda x: b.w_v[x])
    ratio = float(b.w_v[k] / base_avg)
    measured = f"the quietest week near the low ({b.w_dates[k]}) traded {pct(ratio)} of the base's average weekly volume"
    return Check("dryup_low", "General", rule, measured, ratio <= K.DRYUP_RATIO, False, ratio)


# ------------------------------------------------------------- 5: accumulation

def accumulation(b: Bars, start_i: int, end_i: int) -> Check:
    """On weekly volume, from start_i to end_i: up weeks on volume at least
    1.5x the 10-week average (accumulation) against down weeks on such
    volume (distribution)."""
    acc, dist = [], []
    for k in range(int(b.wk[start_i]), int(b.wk[end_i]) + 1):
        avg = b.week_avg_volume(k, 10)
        if not avg or k == 0:
            continue
        if b.w_v[k] >= K.ACCUM_VOL * avg:
            (acc if b.w_c[k] > b.w_c[k - 1] else dist).append(b.w_dates[k])
    rule = "Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume)."
    measured = (f"{len(acc)} up week(s) on volume ≥ {K.ACCUM_VOL:g}x the 10-week average"
                + (f" ({', '.join(acc[-4:])})" if acc else "") + f"; {len(dist)} such down week(s)" + (f" ({', '.join(dist[-4:])})" if dist else ""))
    return Check("accumulation", "General", rule, measured, len(acc) >= 1 and len(acc) > len(dist), False, float(len(acc) - len(dist)))


def recent_volume(b: Bars) -> dict | None:
    """The volume of the last three weeks against the ten weeks before them, and how it is moving. Each week — the one
    in progress included — is taken as its average volume a day, so that a short or unfinished week compares fairly
    with the average day of the earlier weeks. With each week's price change: "big volume increases … signal
    accumulation — high volume with price advancing"; heavy volume with the price falling is selling. None with under
    13 weeks of prices."""
    n, base, k1 = K.RECENT_VOL_WEEKS, K.RECENT_VOL_BASE_WEEKS, int(b.wk[-1])
    first = k1 - n + 1
    if first < base:
        return None
    days = lambda k: int(b.w_last[k] - b.w_first[k] + 1)                              # noqa: E731
    before = float(b.w_v[first - base:first].sum()) / sum(days(k) for k in range(first - base, first))
    if not before:
        return None
    weeks = [{"week": b.w_dates[k], "sessions": days(k), "daily": float(b.w_v[k]) / days(k), "vs_before": float(b.w_v[k]) / days(k) / before,
              "price": float(b.w_c[k] / b.w_c[k - 1] - 1)} for k in range(first, k1 + 1)]
    ratio = float(b.w_v[first:k1 + 1].sum()) / sum(w["sessions"] for w in weeks) / before
    price = float(b.w_c[k1] / b.w_c[first - 1] - 1)
    xs = [w["vs_before"] for w in weeks]
    path = "rising" if all(y > x for x, y in zip(xs, xs[1:])) else "falling" if all(y < x for x, y in zip(xs, xs[1:])) else "mixed"
    level = "heavier" if ratio >= K.RECENT_VOL_HEAVY else "lighter" if ratio <= K.DRYUP_RATIO else "about the same"
    move = "up" if price > K.RECENT_PRICE_FLAT else "down" if price < -K.RECENT_PRICE_FLAT else "flat"
    reading = {("heavier", "up"): "buying — heavier volume as the price rises",
               ("heavier", "down"): "selling — heavier volume as the price falls",
               ("heavier", "flat"): "heavier volume with the price flat",
               ("lighter", "down"): "selling drying up — lighter volume as the price falls",
               ("lighter", "up"): "rising on lighter volume",
               ("lighter", "flat"): "quiet — lighter volume with the price flat"}.get((level, move), "volume about the same as before")
    return {"weeks": weeks, "before_daily": before, "vs_before": ratio, "price": price, "path": path, "level": level, "move": move,
            "reading": reading}


def recent_volume_words(v: dict | None) -> str:
    """The last three weeks' volume in a sentence."""
    if not v:
        return "Too little history: under 13 weeks of prices."
    n = len(v["weeks"])
    return (f"The last {n} weeks traded {v['vs_before']:.2f}x the average day of the {K.RECENT_VOL_BASE_WEEKS} weeks before them — {v['level']} — "
            f"week by week {' → '.join(format(w['vs_before'], '.2f') + 'x' for w in v['weeks'])} ({v['path']}), while the price went "
            f"{pct(v['price'], True)}: **{v['reading']}**.")


def recent_volume_cell(v: dict | None) -> str:
    """The same in a table cell: the three weeks together, then week by week."""
    return "—" if not v else f"{v['vs_before']:.2f}x ({' → '.join(format(w['vs_before'], '.2f') for w in v['weeks'])})"


def today(b: Bars) -> list[Check]:
    """The general rules as they stand on the last day, for a company with no
    base in the year: the rise into its latest high, its last weeks'
    tightness, and its accumulation over the last quarter."""
    n = len(b) - 1
    hi = max(0, n - K.PRIOR_LOOKBACK) + int(np.argmax(b.h[max(0, n - K.PRIOR_LOOKBACK):n + 1]))
    out = [prior_uptrend(b, hi), clear_uptrend(b, hi)]
    for c in out:
        c.rule = "Into the latest 52-week high: " + c.rule
    out.append(tightness(b, max(0, n - 30), n, max(0, n - 30)))
    out.append(accumulation(b, max(0, n - 63), n))
    return out
