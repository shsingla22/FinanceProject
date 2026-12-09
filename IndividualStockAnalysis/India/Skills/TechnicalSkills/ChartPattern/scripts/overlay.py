"""
overlay.py — sections 9 to 12 of the updated *Common chart patterns*, laid over
every pattern the seven pattern modules find. The patterns' own rules are not
changed: these rules are added to each pattern's checks, and a pattern
qualifies only when its own core rules AND these core rules pass.

  9. Wide and loose structures are failure prone
     · declining too much and taking too long (40% and 6 months)        core
     · the RS line declining throughout the pattern                     core
     · RS improvement as long as the RS decline it offsets              core
     · tight bases, less volume, improving RS (the RS part)             strengthens
     · a drastic increase in earnings                                   not measured (no earnings in the data)
 10. Detecting faulty patterns and base structures
     · 7–8 weeks of consolidation (flat base 5–6, square box 4–7;
       high tight flags excepted)                                       core
     · heavy selling volume in the base                                 core
     · three bottoms                                                    core
     · head and shoulders is a weaker pattern                           strengthens
     · a cup with a wedging handle                                      core (already the handle rule `no_wedge`)
 11. Use relative price strength correctly
     · performing better than the general market as it emerges          core
     · extended from its base with high RS: the time to sell            a status on breakouts (extended())
 12. Newer stocks
     · new issues of the last 10–15 years; 5–10 years the fastest       a flag on the company (listing())
     · newcomers bouncing back from bear-market lows                    a watch list (bounce())

Everything is measured up to the pattern's last base day (the day before a
breakout), as the pattern's own rules are: nothing later is read.
"""

from __future__ import annotations

import csv
import datetime as dt
from functools import lru_cache

import numpy as np

import config as K
import rules as R
from data import STORE, Bars
from patterns.common import Pattern, months

G9, G10, G11 = "Wide and loose (§9)", "Faulty structure (§10)", "Relative strength (§9, §11)"
KEYS = ("wide_loose", "consolidation", "heavy_selling", "three_bottoms", "head_shoulders",
        "rs_in_base", "rs_recovery", "rs_outperform", "rs_improving")          # the checks this module adds

METHOD = [
    ("§9 The stock declining too much and taking too much time is a weak and loose pattern (40% and 6 months to the second bottom)",
     "Core: fails when the base is 40%+ deep AND 6+ months pass from its start to its low (a W: to its second bottom)"),
    ("§9 The declining trend of the RS line throughout the faulty pattern",
     "Core: the RS line (close ÷ Nifty 500) averaged over the base's first, middle and last third — fails when each third is lower "
     "than the one before and the base ends below where it began"),
    ("§9 RS improvement proportional to the RS decline (3 months do not offset 7)",
     "Core: when the RS line fell 15%+ from its 52-week high and is still more than 5% under it, it must have been rising "
     "for at least as many weeks as it was falling"),
    ("§9 Tight bases, less volume at the base and improving RS should be looked for",
     "Strengthens: the RS line higher than six weeks before (tightness and the volume dry-up are the general rules)"),
    ("§9 A drastic increase in earnings", "Not measured: the skill reads prices and volume only"),
    ("§10 7–8 weeks of consolidation; flat bases 5–6 weeks; a square box 4–7 weeks; high tight flags excepted",
     "Core: 7+ weeks from the base's start to its last day; a flat base 5+; any base of 4–7 weeks no deeper than 15% (a square box); "
     "not applied to a high tight flag"),
    ("§10 Heavy selling volume in the base is a red flag",
     "Core: fails with two or more down weeks on 2x+ the 10-week average volume, outnumbering the up weeks on such volume"),
    ("§10 Three bottoms is a red flag",
     "Core: weekly bars trading in the lowest quarter of the base, a new one counted after a weekly close back above the midpoint and "
     "3+ weeks after the last — fails at three"),
    ("§10 Head and shoulders is a weaker pattern",
     "Strengthens: no head-and-shoulders bottom — three swing lows (5% zigzag), the middle the base's low, the shoulders 2+ weeks "
     "away, within 5% of each other and 3%+ above the head"),
    ("§10 A cup with a wedging handle is a faulty pattern", "Core: the handle rule `no_wedge` (lows and highs both rising), already applied"),
    ("§11 Buy stocks performing better than the general market as they emerge from sound bases",
     "Core: over the six months to the base's last day the stock rose more (or fell less) than the Nifty 500"),
    ("§11 The time to sell: advanced rapidly, extended from the base, high RS",
     "On breakouts: the last close 20%+ above the pivot with the RS line within 2% of its 52-week high — flagged *sell (§11)*"),
    ("§12 New issues of the last 10–15 years; young growth stocks 5–10 years in business",
     "Each company's NSE listing date (NSE's list of equities): listed within 15 years is a newer stock; 5–10 years flagged *young*"),
    ("§12 Newcomers retreating to new lows in a bear market — watch them when they bounce back",
     "A newer stock whose 52-week low came while the Nifty 500 was in a correction, now 25%+ above that low and above a rising "
     "10-week average"),
]


# ------------------------------------------------------------- the relative strength line

_DAYS: dict[int, tuple] = {}


def _series(mkt) -> tuple[np.ndarray, np.ndarray]:
    """The market's days and closes, in order (kept per market object)."""
    hit = _DAYS.get(id(mkt))
    if hit is None or hit[0] is not mkt or hit[3] != len(mkt):
        if len(_DAYS) > 8:
            _DAYS.clear()
        days = sorted(mkt)
        hit = (mkt, np.array(days), np.array([mkt[d] for d in days], dtype=float), len(mkt))
        _DAYS[id(mkt)] = hit
    return hit[1], hit[2]


def rs_weekly(b: Bars, mkt) -> np.ndarray | None:
    """The stock's weekly close divided by the Nifty 500's close of the same day (the last
    index close on or before it), one value per week; None without market data."""
    if not mkt:
        return None
    cache = getattr(b, "_rs_cache", None)
    if cache is not None and cache[0] is mkt and cache[1] == len(b.w_c):
        return cache[2]
    days, closes = _series(mkt)
    pos = np.searchsorted(days, np.array(b.w_dates), side="right") - 1
    out = np.full(len(b.w_c), np.nan)
    ok = pos >= 0
    out[ok] = b.w_c[ok] / closes[pos[ok]]
    b._rs_cache = (mkt, len(b.w_c), out)
    return out


def _mkt_change(mkt, a: str, z: str) -> float | None:
    days, closes = _series(mkt)
    ia = int(np.searchsorted(days, a, side="right")) - 1
    iz = int(np.searchsorted(days, z, side="right")) - 1
    if ia < 0 or iz < 0:
        return None
    return float(closes[iz] / closes[ia] - 1)


def _last_low(p: Pattern) -> int:
    """The base's last bottom: a W's second bottom, otherwise its lowest day."""
    return p.extra.get("second", p.low) if p.key == "double_bottom" else p.low


# ------------------------------------------------------------- 9. wide and loose

def wide_loose(b: Bars, p: Pattern) -> R.Check:
    lo = _last_low(p)
    mo = months(b, p.lip, lo)
    d = p.depth
    bad = d >= K.WIDE_LOOSE_DEPTH and mo >= K.WIDE_LOOSE_MONTHS
    return R.Check("wide_loose", G9, "Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top "
                   "and 6 months to the second bottom) — failure prone.",
                   f"{R.pct(d)} down from the top, {mo:.1f} months from the start ({b.dates[p.lip]}) to the "
                   f"{'second bottom' if p.key == 'double_bottom' else 'low'} ({b.dates[lo]})"
                   + (" — too deep and too long" if bad else ""), not bad, True, d)


def rs_in_base(b: Bars, p: Pattern, rs: np.ndarray | None) -> R.Check:
    rule = "A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern."
    if rs is None:
        return R.Check("rs_in_base", G11, rule, "no market data", None, True)
    k0, k1 = int(b.wk[p.lip]), int(b.wk[p.end])
    xs = rs[k0:k1 + 1]
    if len(xs) < 3 or np.isnan(xs).any():
        return R.Check("rs_in_base", G11, rule, "the base is too short to read a trend in the RS line", None, True)
    thirds = [float(np.mean(t)) for t in np.array_split(xs, 3)]
    falling = thirds[0] > thirds[1] > thirds[2] and xs[-1] < xs[0]
    return R.Check("rs_in_base", G11, rule,
                   f"the RS line (vs the {K.RS_INDEX}) over the base's thirds: {thirds[1] / thirds[0] * 100:.0f} then "
                   f"{thirds[2] / thirds[0] * 100:.0f} (first third = 100); {R.pct(xs[-1] / xs[0] - 1, True)} from the base's start to its end"
                   + (" — falling throughout" if falling else ""), not falling, True, float(xs[-1] / xs[0] - 1))


def rs_recovery(b: Bars, p: Pattern, rs: np.ndarray | None) -> R.Check:
    rule = ("The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement "
            "does not offset a 7-month decline).")
    if rs is None:
        return R.Check("rs_recovery", G11, rule, "no market data", None, True)
    k1 = int(b.wk[p.end])
    k0 = max(0, k1 - 51)
    xs = rs[k0:k1 + 1]
    if len(xs) < 26 or np.isnan(xs).any():
        return R.Check("rs_recovery", G11, rule, "under six months of RS history", None, True)
    hi = int(np.argmax(xs))
    lo = hi + int(np.argmin(xs[hi:]))
    fall, under = 1 - xs[lo] / xs[hi], 1 - xs[-1] / xs[hi]
    when = lambda j: b.w_dates[k0 + j]                                                    # noqa: E731
    if fall < K.RS_RECOVERY_FALL or under <= K.RS_NEAR_HIGH:
        return R.Check("rs_recovery", G11, rule,
                       f"the RS line is {R.pct(under)} under its 52-week high ({when(hi)})"
                       + ("" if fall < K.RS_RECOVERY_FALL else f", back from a {R.pct(fall)} fall")
                       + " — no RS decline left to offset", True, True, 0.0)
    down_w, up_w = lo - hi, len(xs) - 1 - lo
    return R.Check("rs_recovery", G11, rule,
                   f"the RS line fell {R.pct(fall)} over {down_w} weeks ({when(hi)} → {when(lo)}) and has improved for {up_w} weeks "
                   f"since; still {R.pct(under)} under its high", up_w >= down_w, True, float(up_w - down_w))


def rs_improving(b: Bars, p: Pattern, rs: np.ndarray | None) -> R.Check:
    rule = "Tight bases, with less volume at the base and improving relative price strength, should be looked for."
    k1 = int(b.wk[p.end])
    k0 = k1 - K.RS_IMPROVING_WEEKS
    if rs is None or k0 < 0 or np.isnan(rs[k0]) or np.isnan(rs[k1]):
        return R.Check("rs_improving", G11, rule, "no RS line for those weeks", None, False)
    ch = rs[k1] / rs[k0] - 1
    return R.Check("rs_improving", G11, rule, f"the RS line {R.pct(ch, True)} over the base's last {K.RS_IMPROVING_WEEKS} weeks",
                   ch > 0, False, float(ch))


# ------------------------------------------------------------- 10. faulty structures

def consolidation(b: Bars, p: Pattern) -> R.Check | None:
    if p.key == "high_tight_flag":                     # "with the exception of high tight flags which are tough to interpret"
        return None
    weeks = (p.end - p.lip + 1) / K.SESSIONS_PER_WEEK
    box = K.BOX_WEEKS[0] <= weeks <= K.BOX_WEEKS[1] and p.depth <= K.BOX_MAX_DEPTH
    flat = p.key == "flat_base" and weeks >= K.FLAT_MIN_WEEKS
    ok = weeks >= K.MIN_CONSOLIDATION_WEEKS or flat or box
    why = ("" if weeks >= K.MIN_CONSOLIDATION_WEEKS else " — a flat base of 5+ weeks" if flat else
           f" — a square box (4–7 weeks, {R.pct(p.depth)} deep)" if box else " — too short")
    return R.Check("consolidation", G10, "The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square "
                   "box 4–7 weeks; high tight flags excepted).", f"{weeks:.1f} weeks, {b.dates[p.lip]} to {b.dates[p.end]}{why}", ok, True, weeks)


def heavy_selling(b: Bars, p: Pattern) -> R.Check:
    down, up = [], []
    for k in range(int(b.wk[p.lip]) + 1, int(b.wk[p.end]) + 1):
        avg = b.week_avg_volume(k, 10)
        if avg and b.w_v[k] >= K.HEAVY_SELL_VOL * avg:
            (down if b.w_c[k] < b.w_c[k - 1] else up).append(b.w_dates[k])
    bad = len(down) >= K.HEAVY_SELL_WEEKS and len(down) > len(up)
    return R.Check("heavy_selling", G10, "Heavy selling volume in the base is a red flag.",
                   f"{len(down)} down week(s) on {K.HEAVY_SELL_VOL:g}x+ the 10-week average volume" + (f" ({', '.join(down[-4:])})" if down else "")
                   + f"; {len(up)} up week(s) on such volume", not bad, True, float(len(down) - len(up)))


def _base_to(p: Pattern) -> int:
    return p.hs if (p.hs is not None and p.hs > p.low) else p.end


def bottoms(b: Bars, p: Pattern) -> list[int]:
    """The base's bottoms, on weekly bars: a week trading in the lowest quarter of the base; the next counts only
    after a week CLOSES back above the base's midpoint, and at least three weeks later. Returns week numbers."""
    lo, top = p.cup_low, p.peak
    zone, mid = lo + K.BOTTOM_ZONE * (top - lo), lo + K.BOTTOM_RALLY * (top - lo)
    out, armed = [], True
    for k in range(int(b.wk[p.lip]), int(b.wk[_base_to(p)]) + 1):
        if armed and b.w_l[k] <= zone and (not out or k - out[-1] >= K.BOTTOM_MIN_WEEKS):
            out.append(k)
            armed = False
        elif not armed and b.w_c[k] >= mid:
            armed = True
    return out


def three_bottoms(b: Bars, p: Pattern) -> R.Check:
    bs = bottoms(b, p)
    return R.Check("three_bottoms", G10, "Three bottoms is a red flag, not a good pattern.",
                   f"{len(bs)} bottom(s) in the lowest quarter of the base" + (f" (weeks to {', '.join(b.w_dates[k] for k in bs[:5])})" if bs else "")
                   + f", each after a weekly close back above its midpoint and {K.BOTTOM_MIN_WEEKS}+ weeks after the one before",
                   len(bs) < 3, True, float(len(bs)))


def swing_lows(b: Bars, a: int, z: int, th: float) -> list[int]:
    """Lows of a zigzag (a swing of `th` either way) from day a, a high, to day z."""
    lows, down = [], True
    ext = a
    for t in range(a + 1, z + 1):
        if down:
            if b.l[t] < b.l[ext]:
                ext = t
            elif b.h[t] >= b.l[ext] * (1 + th):
                lows.append(ext)
                down, ext = False, t
        else:
            if b.h[t] > b.h[ext]:
                ext = t
            elif b.l[t] <= b.h[ext] * (1 - th):
                down, ext = True, t
    return lows


def head_shoulders(b: Bars, p: Pattern) -> R.Check:
    ls = swing_lows(b, p.lip, _base_to(p), K.HS_SWING)
    found = None
    gap = K.HS_MIN_WEEKS * K.SESSIONS_PER_WEEK
    for x, y, z in zip(ls, ls[1:], ls[2:]):
        l1, l2, l3 = b.l[x], b.l[y], b.l[z]
        if (l2 <= p.cup_low * 1.01                                  # the head is the base's low
                and y - x >= gap and z - y >= gap                   # shoulders weeks away from it, not a wiggle
                and l2 <= l1 * (1 - K.HS_HEAD_BELOW) and l2 <= l3 * (1 - K.HS_HEAD_BELOW)
                and abs(l1 - l3) / max(l1, l3) <= K.HS_SHOULDERS_MATCH):
            found = (x, y, z)
    return R.Check("head_shoulders", G10, "A head and shoulders is a weaker pattern.",
                   "no head-and-shoulders bottom in the base" if found is None else
                   "a head-and-shoulders bottom: shoulders " + f"{b.dates[found[0]]} ₹{b.l[found[0]]:,.2f} and {b.dates[found[2]]} ₹{b.l[found[2]]:,.2f}, "
                   f"head {b.dates[found[1]]} ₹{b.l[found[1]]:,.2f}", found is None, False)


# ------------------------------------------------------------- 11. performing better than the market

def rs_outperform(b: Bars, p: Pattern, mkt) -> R.Check:
    rule = "Buy stocks performing better than the general market just as they begin to emerge from sound bases."
    a = p.end - K.RS_OUTPERFORM_SESSIONS
    if not mkt or a < 0:
        return R.Check("rs_outperform", G11, rule, "no market data" if not mkt else "under six months of history", None, True)
    own = b.c[p.end] / b.c[a] - 1
    idx = _mkt_change(mkt, b.dates[a], b.dates[p.end])
    if idx is None:
        return R.Check("rs_outperform", G11, rule, "no market data for those days", None, True)
    return R.Check("rs_outperform", G11, rule,
                   f"six months to {b.dates[p.end]}: the stock {R.pct(own, True)}, the {K.RS_INDEX} {R.pct(idx, True)}",
                   own > idx, True, float(own - idx))


# ------------------------------------------------------------- all of them, on one pattern

def checks(b: Bars, p: Pattern, mkt) -> list[R.Check]:
    # the bars as they stood on the base's last day: the week holding it ends there, so no later day (the
    # breakout's) enters a weekly bar
    if p.end < len(b) - 1:
        b = b.upto(p.end)
    rs = rs_weekly(b, mkt)
    out = [wide_loose(b, p), consolidation(b, p), heavy_selling(b, p), three_bottoms(b, p), head_shoulders(b, p),
           rs_in_base(b, p, rs), rs_recovery(b, p, rs), rs_outperform(b, p, mkt), rs_improving(b, p, rs)]
    return [c for c in out if c is not None]


def extended(b: Bars, p: Pattern, mkt) -> dict | None:
    """§11, after a breakout: 'the time to sell is when the stock has advanced rapidly, is extended materially from its base
    and is showing high relative price strength' — the last close 20%+ above the pivot, the RS line at a 52-week high."""
    if p.breakout is None or not p.pivot:
        return None
    gain = float(b.c[-1] / p.pivot - 1)
    rs = rs_weekly(b, mkt)
    at_high = None
    if rs is not None and not np.isnan(rs[-1]):
        xs = rs[max(0, len(rs) - 52):]
        at_high = bool(rs[-1] >= np.nanmax(xs) * (1 - 0.02))
    return {"gain": round(gain, 4), "rs_at_high": at_high, "sell": bool(gain >= K.EXTENDED and at_high)}


# ------------------------------------------------------------- 12. newer stocks

@lru_cache(maxsize=1)
def _listings() -> dict[str, str]:
    path = STORE / "_listings.csv"
    if not path.exists():
        return {}
    with open(path, newline="") as fh:
        return {r["symbol"]: r["listed"] for r in csv.DictReader(fh) if r.get("listed")}


def listing(symbol: str, as_of: str) -> dict | None:
    day = _listings().get(symbol)
    if not day:
        return None
    years = (dt.date.fromisoformat(as_of) - dt.date.fromisoformat(day)).days / 365.25
    return {"listed": day, "years": round(years, 1), "new_issue": years <= K.NEW_ISSUE_YEARS,
            "young": K.YOUNG_YEARS[0] <= years <= K.YOUNG_YEARS[1]}


def bounce(b: Bars, market) -> dict | None:
    """A 52-week low made while the Nifty 500 was in a correction, after a fall of 15%+ and 20+ sessions after
    listing, the close now 25%+ above it and above a rising 10-week average."""
    n = len(b) - 1
    a = max(0, n - 251)
    lo = a + int(np.argmin(b.l[a:n + 1]))
    if market is None or not hasattr(market, "phase") or market.phase(b.dates[lo]) != "correction":
        return None
    if lo < K.BOUNCE_MIN_HISTORY or b.l[lo] > float(np.max(b.h[max(0, lo - 251):lo])) * (1 - K.BOUNCE_PRIOR_FALL):
        return None                                    # not a retreat to new lows: too soon after listing, or no fall before it
    up = float(b.c[n] / b.l[lo] - 1)
    ma, ma_before = b.week_ma(n, 10), b.week_ma(max(0, n - 5), 10)
    if up >= K.BOUNCE_FROM_LOW and ma and ma_before and b.c[n] > ma and ma > ma_before:
        return {"low": round(float(b.l[lo]), 2), "low_date": b.dates[lo], "up": round(up, 4)}
    return None
