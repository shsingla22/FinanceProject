"""
rating.py — a rating for each company: a score from 0 to 100 and a grade (A+ to E) for its earnings, for its chart,
and overall.

The two skills' verdicts stay pass or fail. A rating says *how far* a company is from each rule: sales up 19.7%
against a 20% rule fails the rule and still scores nearly as much as 20%. Each measure is read off a line through a
few points (settings.py: the documents' own figures where they give them — 25%, 40% and 70% for a quarter's EPS; 25%,
36% and 50% for the 3-year rate; 17% and 25–50% for return on equity — and this skill's where they do not).

  earnings   six parts: the latest quarter's growth, the quality of the earnings, the trend of quarterly growth, the
             annual record, return on equity, the industry group — every rule of the EarningsGrowth skill, graded
  chart      four parts: the pattern (how many of its core rules pass, and whether its breakout holds), the price
             trend, the relative strength, the volume — the last 3 weeks among it
  overall    the average of the two

Nothing here is judged again: the measures are the two skills' own, read from their records.
"""
from __future__ import annotations

import connect as CN
import settings as T
from rows import lead


def scale(x: float | None, pts: tuple) -> float | None:
    """The score at x on the line through the points (value, score); flat beyond the first and the last."""
    if x is None:
        return None
    if x <= pts[0][0]:
        return float(pts[0][1])
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x <= x1:
            return float(y0 + (y1 - y0) * (x - x0) / (x1 - x0))
    return float(pts[-1][1])


def grade(score: float | None) -> str:
    if score is None:
        return "—"
    return next(g for floor, g in T.GRADES if score >= floor)


def _mean(items: list[tuple]) -> float | None:
    """The weighted average of (weight, score) over the scores that are there."""
    have = [(w, s) for w, s in items if s is not None]
    return sum(w * s for w, s in have) / sum(w for w, _ in have) if have else None


def _part(key: str, parts: tuple, items: list[tuple]) -> dict:
    """One part of a rating: its items as (name, weight, score, what was measured)."""
    name, weight = next((n, w) for k, n, w in parts if k == key)
    return {"key": key, "name": name, "weight": weight, "score": _mean([(w, s) for _, w, s, _ in items]),
            "items": [{"name": n, "weight": w, "score": s, "measured": m} for n, w, s, m in items]}


def _total(parts: list[dict]) -> float | None:
    return _mean([(p["weight"], p["score"]) for p in parts])


# ---------------------------------------------------------------- earnings

def earnings(e: dict, last3: list[bool], years_up: int | None) -> dict | None:
    """The earnings rating, from the EarningsGrowth skill's record of the company (every rule with its measured
    value), whether each of its last three quarters' EPS was up 25%+ (or a loss turned to profit), and the number of
    the last 3 years in which EPS rose (None: under four years on file)."""
    if not e["latest"]:
        return None
    ck = {x["key"]: x for x in e["checks"]}
    res = lambda k: ck[k]["result"] if k in ck else "n/a"                               # noqa: E731
    val = lambda k: ck[k].get("value") if k in ck else None                             # noqa: E731
    m = lambda k: ck[k]["measured"] if k in ck else "—"                                 # noqa: E731

    def graded(k: str, pts: tuple, no_rate_pass: float) -> float | None:
        """A rule's score from its measured value; a pass with no rate (a loss turned to profit) and a fail with
        none (a loss) are given; a rule that cannot be judged has no score."""
        if res(k) == "n/a":
            return None
        if val(k) is None:
            return float(no_rate_pass) if res(k) == "pass" else 0.0
        return scale(val(k), pts)
    growth = _part("growth", T.RATE_EARNINGS, [
        ("EPS on the same quarter a year earlier", 40, graded("eps_latest", T.RATE_EPS, T.RATE_TURNAROUND), m("eps_latest")),
        ("… with exceptional items taken out", 25, graded("excl_one_offs", T.RATE_EPS, T.RATE_TURNAROUND), m("excl_one_offs")),
        ("Sales", 35, graded("sales_growth", T.RATE_SALES, 0), m("sales_growth"))])
    quality = _part("quality", T.RATE_EARNINGS, [
        ("Operating profit", 30, graded("operations", T.RATE_OPERATING, T.RATE_TURNAROUND), m("operations")),
        ("Operating margin", 30, graded("margin_steady", T.RATE_MARGIN, 75), m("margin_steady")),
        ("Profit against sales", 25, graded("pat_vs_sales", T.RATE_PAT_SALES, T.RATE_PAT_TURNAROUND), m("pat_vs_sales")),
        ("Dilution", 15, None if res("no_dilution") == "n/a" else 100.0 if res("no_dilution") == "pass" else scale(val("no_dilution"), T.RATE_DILUTION),
         m("no_dilution"))])
    strong = list(last3)
    state = (None if res("decelerating") == "n/a" else "two" if res("decelerating") == "FAIL" else "one" if e["one_quarter_decel"] else
             "hold" if e["hold"] else "accelerating" if e["accelerating"] else "none")
    words = {"two": "two quarters of major deceleration", "one": "one quarter of major deceleration", "none": "neither accelerating nor decelerating",
             "accelerating": "accelerating", "hold": "sales and earnings both accelerating for 3 quarters", None: "too few quarters"}[state]
    trend = _part("trend", T.RATE_EARNINGS, [
        ("The last three quarters at 25%+", 35, 100.0 * sum(strong) / len(strong) if strong else None,
         f"{sum(strong)} of {len(strong)}" if strong else "no quarter to compare"),
        ("Acceleration and deceleration", 65, None if state is None else float(T.RATE_TREND[state]), words)])
    cagr = e["eps_cagr"]
    slow = None if res("growth_slowing") == "n/a" else 100.0 if res("growth_slowing") == "pass" else scale(e["annual_latest"], T.RATE_SLOWING)
    stab = None if res("stability") == "n/a" else (scale(val("stability"), T.RATE_STABILITY) if val("stability") is not None else 0.0)
    annual = _part("annual", T.RATE_EARNINGS, [
        ("EPS higher in each of the last 3 years", 30, float(T.RATE_YEARS_UP[years_up]) if years_up is not None else 0.0,
         f"{years_up} of 3 years" if years_up is not None else "under four years of EPS on file"),
        ("EPS growth a year over 3 years", 40, scale(cagr, T.RATE_ANNUAL) if cagr is not None else
         (float(T.RATE_ANNUAL_TURNAROUND) if res("annual_growth") == "pass" else 0.0), m("annual_growth")),
        ("Growth against its earlier rate", 15, slow, m("growth_slowing")),
        ("Stability", 15, stab, m("stability"))])
    roe = _part("roe", T.RATE_EARNINGS, [("Return on equity", 100, scale(e["roe"], T.RATE_ROE) if e["roe"] is not None else 0.0, m("roe"))])
    group = _part("group", T.RATE_EARNINGS, [("Other strong companies in the industry", 100,
                                               scale(val("group"), T.RATE_GROUP) if res("group") != "n/a" and val("group") is not None else 0.0, m("group"))])
    parts = [growth, quality, trend, annual, roe, group]
    score = _total(parts)
    stale = res("fresh") == "FAIL"
    if stale and score is not None:
        score *= T.RATE_STALE
    return {"score": score, "grade": grade(score), "parts": parts, "stale": stale}


# ---------------------------------------------------------------- chart

def chart(rec: dict) -> dict | None:
    """The chart rating, from a company's record: the pattern it is listed under, its price trend, its relative
    strength and its volume. None without a price history."""
    if not rec["price_history"]:
        return None
    snap, p = rec["snapshot"], lead(rec)
    # ---- the pattern: how many of its core rules pass, and whether its breakout holds
    if p is None:
        pat = _part("pattern", T.RATE_CHART, [("No pattern in the year", 100, 0.0, "none formed or broke out")])
    else:
        core = [c for c in p["checks"] if c["core"] and c["result"] != "n/a"]
        passed = sum(1 for c in core if c["result"] == "pass")
        base = 100.0 * (passed / len(core)) ** T.RATE_PATTERN_POWER if core else 0.0
        how = f"{p['pattern']}, " + ("forming" if p["stage"] == "forming" else f"breakout {p['breakout_date']}") + (
            ": passes every core rule" if p["qualifies"] else f": passes {passed} of {len(core)} core rules")
        keep = 1.0
        if p["stage"] == "breakout":
            now = p["outcome"]["now_vs_pivot"]
            keep = scale(now, T.RATE_FAILED_BREAKOUT)
            how += f"; the last close {CN.pc(now)} from the pivot" + (" — back under it" if now < 0 else "")
        pat = _part("pattern", T.RATE_CHART, [("The pattern's core rules, and whether its breakout holds", 100, base * keep, how)])
    # ---- the price trend
    t = rec["trend"]
    tr = None if t not in T.RATE_TREND_PRICE else T.RATE_TREND_PRICE[t] + scale(snap["below_high"], T.RATE_NEAR_HIGH)
    trend = _part("trend", T.RATE_CHART, [("Against the 30-week average, and the 52-week high", 100, tr,
                                           f"{t}; {CN.pc(snap['below_high'], False)} below the 52-week high")])
    # ---- relative strength
    rs = _part("rs", T.RATE_CHART, [
        ("The RS line against the Nifty 500 over 26 weeks", 60, scale(rec["rs_26w"], T.RATE_RS_CHANGE), CN.pc(rec["rs_26w"])),
        ("The RS line against its 52-week high", 40, scale(rec.get("rs_below_high"), T.RATE_RS_HIGH),
         "—" if rec.get("rs_below_high") is None else f"{CN.pc(rec['rs_below_high'], False)} below it")])
    # ---- volume
    v, w = rec.get("volume"), rec.get("recent_volume")
    net = None if not v else len(v["up_weeks"]) - len(v["down_weeks"])
    volume = _part("volume", T.RATE_CHART, [
        ("The last 3 weeks against the 10 before", 40, None if not w else float(T.RATE_VOLUME_3W[w["reading"]]),
         "—" if not w else f"{w['vs_before']:.2f}x, the price {CN.pc(w['price'])}: {w['reading']}"),
        ("Volume on up days against down days, 50 sessions", 30, None if not v else scale(v["up_vs_down"], T.RATE_UP_DOWN),
         "—" if not v or v["up_vs_down"] is None else f"{v['up_vs_down']:.2f}x"),
        ("Up weeks against down weeks on big volume, 13 weeks", 30, None if net is None else scale(net, T.RATE_ACCUMULATION),
         "—" if not v else f"{len(v['up_weeks'])} up, {len(v['down_weeks'])} down")])
    parts = [pat, trend, rs, volume]
    score = _total(parts)
    return {"score": score, "grade": grade(score), "parts": parts}


# ---------------------------------------------------------------- overall

def overall(e: dict | None, c: dict | None) -> dict:
    """The average of the earnings rating and the chart rating; with only one of them, there is no overall rating."""
    score = (e["score"] + c["score"]) / 2 if e and c and e["score"] is not None and c["score"] is not None else None
    return {"score": score, "grade": grade(score)}


def rate(rec: dict, e: dict, last3: list[bool], years_up: int | None) -> dict:
    er, cr = earnings(e, last3, years_up), chart(rec)
    return {"earnings": er, "chart": cr, "overall": overall(er, cr)}


# ---------------------------------------------------------------- in words

def short(r: dict | None) -> str:
    """'B+ 71' — a grade and its score."""
    return "—" if not r or r["score"] is None else f"{r['grade']} {r['score']:.0f}"


def cell(rec: dict) -> str:
    """A table cell: the overall rating, then earnings and chart."""
    x = rec.get("rating") or {}
    return f"**{short(x.get('overall'))}** · E {short(x.get('earnings'))} · C {short(x.get('chart'))}"


def line(rec: dict) -> str:
    x = rec.get("rating") or {}
    return (f"**Rating: {short(x.get('overall'))}** — earnings {short(x.get('earnings'))}, chart {short(x.get('chart'))} "
            "(a score out of 100; A+ 85+, A 75+, B+ 65+, B 55+, C 40+, D 25+, E below).")


def table(r: dict | None) -> list[str]:
    """A rating part by part: what was measured and what it scored."""
    if not r:
        return ["Not rated."]
    A = ["| Part (weight) | Measure | What was measured | Score |", "|---|---|---|---:|"]
    for p in r["parts"]:
        for i, it in enumerate(p["items"]):
            head = f"**{p['name']}** ({p['weight']}%) — **{p['score']:.0f}**" if i == 0 and p["score"] is not None else (
                f"**{p['name']}** ({p['weight']}%) — not rated" if i == 0 else "")
            A.append(f"| {head} | {it['name']} | {it['measured'].replace('|', '/')} | {'—' if it['score'] is None else format(it['score'], '.0f')} |")
    return A
