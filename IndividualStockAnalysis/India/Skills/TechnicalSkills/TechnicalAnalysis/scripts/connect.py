"""
connect.py — the connections between what the chart shows and what the earnings show.

The two documents link them in their own words; each link is one function here:

  1. Earnings before the advance   *Earnings growth* §1: "large percentage earnings increase per share each winner
                                   reported in the latest quarter or the 2 before its major price advance"; "three
                                   out of 4 showed more than 70% … before they took off. Those that did not … did so in
                                   the very next quarter."  → the earnings known at each breakout, and the next result.
  2. Results as the trigger        the price's move on each result; a breakout within a week of the results.
  3. From loose to tight           *Common chart patterns* §9: "the drastic increase in earnings is one of the indicators
                                   of such a change from loose to tight patterns" — the rule that skill could not measure.
  4. Hold or sell                  §11 "time to sell is when the stock has advanced rapidly, is extended materially from
                                   its base and is showing high relative price strength" against *Earnings growth*'s
                                   "if both sales and earnings growth have accelerated for the last 3 quarters you should
                                   not get impatient and sell, hold on".
  5. Warnings under a pattern      "2 quarters of major earnings deceleration can be trouble for the stock"; "insist on
                                   sales growth and also earnings growth" (earnings up without sales).
  6. Newer stocks                  §12 "young growth stocks tend to enjoy fastest earnings between 5-10 years".
  7. The price trend and the       the stock's own trend (above a rising 30-week average, as the ChartPattern skill
     earnings trend                reads the market's) beside a strong latest quarter.

Everything about a pattern is read as of its breakout (or, still forming, of the last day): no later result is used.
"""
from __future__ import annotations

import numpy as np

import settings as T
from results import ESTIMATED, Result, known
from skills import CP, EG

# ---------------------------------------------------------------- the two verdicts, side by side

CHART_STATES = {
    "qualifies_now": "A qualifying pattern — forming now, or broken out in the last month",
    "qualified_earlier": "A qualifying breakout earlier in the year",
    "one_short": "A pattern one core rule short",
    "pattern": "A pattern failing more rules",
    "none": "No pattern in the year",
}
EARNINGS_STATES = {
    "qualifies": "Earnings qualify",
    "one_short": "One core rule short",
    "strong_quarter": "Strong latest quarter only",
    "weak": "Not strong",
    "none": "No results",
}


def chart_state(patterns: list[dict]) -> str:
    """From the ChartPattern skill's patterns of the year (its own records)."""
    recent = CP.K.RECENT_BREAKOUT_SESSIONS
    q = [p for p in patterns if p["qualifies"]]
    if any(p["stage"] == "forming" or p["outcome"]["sessions_since"] <= recent for p in q):
        return "qualifies_now"
    if q:
        return "qualified_earlier"
    if any(len(p["failed_core"]) == 1 for p in patterns):
        return "one_short"
    return "pattern" if patterns else "none"


def earnings_state(r: dict) -> str:
    """From the EarningsGrowth skill's record of the company."""
    if r["qualifies"]:
        return "qualifies"
    if not r["latest"]:
        return "none"
    if len(r["failed_core"]) == 1:
        return "one_short"
    return "strong_quarter" if r.get("_strong") else "weak"


# ---------------------------------------------------------------- 7. the price trend and the earnings trend

def price_trend(b) -> str:
    """The stock's trend on the last day, as the ChartPattern skill reads an index's phase: *uptrend* — the close above
    its 30-week (150-session) average and that average higher than five weeks before; *downtrend* — below it and
    it lower; *sideways* otherwise."""
    n = len(b) - 1
    if n + 1 < T.MA_SESSIONS + T.SLOPE_SESSIONS:
        return "too little history"
    now = float(b.c[n - T.MA_SESSIONS + 1:n + 1].mean())
    then = float(b.c[n - T.SLOPE_SESSIONS - T.MA_SESSIONS + 1:n - T.SLOPE_SESSIONS + 1].mean())
    if b.c[n] > now and now > then:
        return "uptrend"
    if b.c[n] < now and now < then:
        return "downtrend"
    return "sideways"


ALIGNMENTS = {
    "both": "Price and earnings both rising",
    "earnings_ahead": "Earnings ahead of the price",
    "price_ahead": "Price ahead of the earnings",
    "neither": "Neither rising",
    "unknown": "Too little history to compare",
}


def alignment(trend: str, strong: bool | None) -> str:
    """A strong latest quarter (EPS up 25%+ on sales up 20%+) beside the price trend."""
    if strong is None or trend == "too little history":
        return "unknown"
    if strong:
        return "both" if trend == "uptrend" else "earnings_ahead"
    return "price_ahead" if trend == "uptrend" else "neither"


# ---------------------------------------------------------------- the price since the market's last low

def since_low(b, fall: dict | None) -> float | None:
    """The stock's change from the day the market made the low of its last fall of 10%+ to the last day; None where
    the stock has no price on file that early."""
    if not fall or b.dates[0] > fall["low"]:
        return None
    i = next(i for i, d in enumerate(b.dates) if d >= fall["low"])
    return float(b.c[-1] / b.c[i] - 1) if b.c[i] else None


def rs_below_high(rs) -> float | None:
    """How far the relative-strength line (weekly, the ChartPattern skill's) stands below its own high of the last 52
    weeks; None without a line or a last value."""
    if rs is None or len(rs) == 0 or rs[-1] != rs[-1]:
        return None
    return float(1 - rs[-1] / np.nanmax(rs[max(0, len(rs) - 52):]))


# ---------------------------------------------------------------- volume now

def volume_trend(b) -> dict | None:
    """Volume on the last day, in the ChartPattern skill's own measures: *normal* volume (the average of the last 50
    sessions) and what a breakout tomorrow would need over it ("at least 40-50% above normal"); the last two weeks
    against the 50 sessions before them; the volume traded on up days against down days over those 50 sessions; and,
    over the last quarter, the up weeks and the down weeks on 1.5x+ the 10-week average (that skill's accumulation
    and distribution weeks)."""
    K, n = CP.K, len(b) - 1
    normal = b.avg_volume(n + 1, K.NORMAL_VOL_SESSIONS)
    if not normal:
        return None
    r, w = T.VOLUME_RECENT, T.VOLUME_BEFORE
    before = b.avg_volume(n + 1 - r, w)
    a = n + 1 - K.NORMAL_VOL_SESSIONS
    up = float(b.v[a:n + 1][b.c[a:n + 1] > b.c[a - 1:n]].sum()) if a >= 1 else 0.0
    down = float(b.v[a:n + 1][b.c[a:n + 1] < b.c[a - 1:n]].sum()) if a >= 1 else 0.0
    acc, dist, k1 = [], [], int(b.wk[n])
    for k in range(max(1, k1 - T.VOLUME_WEEKS + 1), k1 + 1):
        avg = b.week_avg_volume(k, 10)
        if avg and b.w_v[k] >= K.ACCUM_VOL * avg:
            (acc if b.w_c[k] > b.w_c[k - 1] else dist).append(b.w_dates[k])
    return {"normal": int(normal), "breakout_needs": int(round(normal * (1 + K.BREAKOUT_VOL_MIN))),
            "recent_vs_before": float(b.v[n + 1 - r:n + 1].mean() / before) if before else None,
            "up_vs_down": up / down if down else None, "up_weeks": acc, "down_weeks": dist}


# ---------------------------------------------------------------- 1, 2, 3, 5: one pattern and the earnings

def pattern_link(b, p, tl: list[Result], views: list[dict | None]) -> dict:
    """One pattern of the ChartPattern skill (its Pattern record) against the results timeline. `views[k]` is the
    earnings as known when k quarters had been announced (results.view)."""
    lip, end, bo = p.lip, p.end, p.breakout
    ref = bo if bo is not None else end                         # the breakout session, or the last day examined
    k0, k1 = known(tl, lip), known(tl, ref)
    inside = [r for r in tl if r.session is not None and lip < r.session <= end]
    last = tl[k1 - 1] if k1 else None
    since = (ref - last.session) if last is not None and last.session >= 0 else None
    nxt = next((r for r in tl[k1:] if r.session is not None and r.session > ref), None) if bo is not None else None
    v0, v1 = views[k0], views[k1]
    judged = bool(v1 and v1.get("judged"))
    tight = next((c.passed for c in p.checks if c.key == "tightness"), None)
    drastic = v1["drastic"] if judged else None
    return {
        "known_at_start": k0, "known_at_end": k1,
        "at_start": v0, "at_end": v1,
        "inside": [r.quarter for r in inside],
        "result_before": last.quarter if last else None,
        "sessions_since_results": since,
        "on_results": bool(bo is not None and since is not None and since <= T.ON_RESULTS_SESSIONS),
        "next_result": None if nxt is None else {"quarter": nxt.quarter, "eps_growth": nxt.eps_growth, "eps_kind": nxt.eps_kind,
                                                 "strong": nxt.strong, "sessions_after": nxt.session - ref, "how": nxt.how},
        "drastic": drastic, "tight": tight,
        "loose_to_tight": bool(drastic and tight),
        "decel_two": bool(judged and v1["decel_two"]), "decel_one": bool(judged and v1["decel_one"]),
        "sales_short": bool(judged and v1["sales_short"]),
        "estimated": bool((last is not None and last.how == ESTIMATED) or any(r.how == ESTIMATED for r in inside)),
    }


def earnings_grade(v: dict | None) -> str:
    """The earnings known at a breakout, in the words of *Earnings growth*: its 70% (three of four winners), its 40%
    (the biggest moves), its 25% minimum, or less."""
    if not v or not v.get("judged"):
        return "no year-earlier quarter"
    R = EG.R
    if v["eps_kind"] == R.TURNAROUND:
        return "loss to profit"
    if v["eps_kind"] != R.GROWTH:
        return "a loss"
    g, K = v["eps_growth"], EG.K
    if g >= K.EPS_WINNER_GROWTH:
        return "70%+"
    if g >= K.EPS_BIG_GROWTH:
        return "40–70%"
    if g >= K.EPS_MIN_GROWTH:
        return "25–40%"
    return "0–25%" if g >= 0 else "down"


GRADES = ("70%+", "40–70%", "25–40%", "0–25%", "down", "a loss", "loss to profit", "no year-earlier quarter")


# ---------------------------------------------------------------- 4. hold or sell

def hold_or_sell(pattern: dict, earnings: dict) -> str | None:
    """§11's sell signal on a breakout (the ChartPattern skill's `extended`) beside *Earnings growth*'s "hold on"."""
    e = pattern.get("extended")
    if not e or not e["sell"]:
        return None
    if earnings.get("hold"):
        return "hold"                    # extended with high RS — but sales and earnings have accelerated 3 quarters: hold on
    if "decelerating" in earnings.get("failed_core", []):
        return "sell, earnings decelerating"
    return "sell"


# ---------------------------------------------------------------- words

def pc(x: float | None, signed: bool = True) -> str:
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "—"
    return f"{x * 100:+.1f}%" if signed else f"{x * 100:.1f}%"


def gtxt(g: float | None, kind: str) -> str:
    return EG.R.describe(g, kind) if kind else "—"


def when(r: Result) -> str:
    day = r.announced[:10]
    if r.how == ESTIMATED:
        return f"about {day} (estimated)"
    return f"{day} {r.announced[11:16]}" if len(r.announced) > 10 else f"{day} (time not on file)"


def view_words(v: dict | None) -> str:
    if v is None:
        return "no results had been announced"
    if not v.get("judged"):
        return f"{v['latest']} (no year-earlier quarter on file to compare)"
    return (f"{v['latest']} — EPS {gtxt(v['eps_growth'], v['eps_kind'])}, sales {gtxt(v['sales_growth'], v['sales_kind'])} "
            "on a year earlier")


def trend_words(v: dict | None) -> str:
    """The last three known quarters' EPS growth, and what the EarningsGrowth rules made of them."""
    if not v or not v.get("judged") or not v["recent"]:
        return ""
    run = " → ".join(gtxt(g, k) for _, g, k in v["recent"])
    tags = [t for t, on in (("sales and earnings both accelerating for 3 quarters — *hold on*", v["hold"]),
                            ("accelerating", v["accelerating"] and not v["hold"]),
                            ("two quarters of major deceleration", v["decel_two"]),
                            ("one quarter of major deceleration", v["decel_one"])) if on]
    return f"EPS growth by quarter: {run}" + (f" ({'; '.join(tags)})" if tags else "")


def pattern_words(b, p, link: dict, tl: list[Result]) -> list[str]:
    """The pattern and the earnings, in sentences, for the company's page."""
    by = {r.quarter: r for r in tl}
    out = [f"When the base began ({b.dates[p.lip]}) the latest results known were {view_words(link['at_start'])}."]
    if link["inside"]:
        bits = []
        for q in link["inside"]:
            r = by[q]
            mv = f"; the price {pc(r.reaction['vs_market'])} against the market that session" if r.reaction and r.reaction["vs_market"] is not None else ""
            bits.append(f"{q} (EPS {gtxt(r.eps_growth, r.eps_kind)}, sales {gtxt(r.sales_growth, r.sales_kind)}; announced {when(r)}{mv})")
        out.append(f"While it formed, {len(bits)} result{'s' if len(bits) > 1 else ''} came out: " + "; ".join(bits) + ".")
    else:
        out.append("No results came out while it formed.")
    v1, since = link["at_end"], link["sessions_since_results"]
    if p.breakout is not None:
        s = f"It broke out on {b.dates[p.breakout]}"
        if since is not None:
            s += (f", {'the session the' if since == 0 else f'{since} session' + ('s' if since != 1 else '') + ' after the'} "
                  f"{link['result_before']} results" + (" could first be traded on" if since == 0 else "")
                  + (" — **a breakout on the results**" if link["on_results"] else ""))
        out.append(s + f". The earnings known at the breakout: {view_words(v1)}.")
        n = link["next_result"]
        if n:
            out.append(f"The next results, {n['quarter']}, came {n['sessions_after']} sessions later: EPS {gtxt(n['eps_growth'], n['eps_kind'])}.")
    else:
        out.append(f"Still forming; the earnings known today: {view_words(v1)}"
                   + (f" ({since} sessions since they were announced)." if since is not None else "."))
    t = trend_words(v1)
    if t:
        out.append(t + ".")
    if link["drastic"] is not None:
        tight = {True: "the base is tight (the ChartPattern skill's tight-weeks rule passes)",
                 False: "the base is not tight (the tight-weeks rule fails)", None: "tightness could not be judged"}[link["tight"]]
        out.append(("**§9 — a drastic increase in earnings:** yes" if link["drastic"] else "**§9 — a drastic increase in earnings:** no")
                   + f" (EPS {gtxt(v1['eps_growth'], v1['eps_kind'])} in the latest quarter known; drastic = 40%+ or a loss turned "
                   f"to profit); {tight}" + (" — the change from loose to tight that §9 describes." if link["loose_to_tight"] else "."))
    if link["decel_two"]:
        out.append("**Warning — two quarters of major earnings deceleration** were on record: \"can be trouble for the stock\".")
    elif link["decel_one"]:
        out.append("One quarter of major earnings deceleration was on record: the document waits for a second.")
    if link["sales_short"]:
        out.append("**Earnings without sales:** EPS was up 25%+ but sales under 20% — \"insist on sales growth and also earnings growth\".")
    if link["estimated"]:
        out.append("*(A results date used here is estimated: the announcement is not on file.)*")
    return out
