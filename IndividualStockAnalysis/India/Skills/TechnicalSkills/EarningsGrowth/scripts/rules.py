"""The rules of *Earnings growth*, one function each. Every function returns a Check: the document's rule in its own
words, what was measured, and whether it passed (None: it cannot be judged from the data on file).

Growth is always against the same quarter (or year) a year earlier — "Donot compare earnings per share to the previous
quarter, compare it with the same quarter of the last year to avoid cyclicity".
"""
from __future__ import annotations

import datetime as dt
import math
from dataclasses import dataclass

import config as K
from data import Company, close_on, period_end, year_before

G1, G2 = "Quarterly (§1)", "Annual (§2)"
G3, G4 = "Market cycle (§2)", "Weeding out (§2)"


@dataclass
class Check:
    key: str
    group: str
    rule: str                # the document's words
    measured: str            # what was measured
    passed: bool | None      # None: cannot be judged
    core: bool               # core rules must all pass for a company to qualify; the others strengthen it
    value: float | None = None

    def __post_init__(self):
        if self.passed is not None:
            self.passed = bool(self.passed)
        if self.value is not None and not (isinstance(self.value, float) and math.isnan(self.value)):
            self.value = float(self.value)

    def mark(self) -> str:
        return "n/a" if self.passed is None else ("pass" if self.passed else "FAIL")


def pct(x: float | None, signed: bool = True) -> str:
    if x is None:
        return "—"
    return f"{x * 100:+.1f}%" if signed else f"{x * 100:.1f}%"


def money(x: float | None) -> str:
    return "—" if x is None else f"₹{x:,.2f}"


def crore(x: float | None) -> str:
    return "—" if x is None else f"₹{x:,.0f} cr"


# ---------------------------------------------------------------- growth, against the same period a year earlier

TURNAROUND, LOSS, MISSING, GROWTH = "a loss a year ago, a profit now", "a loss now", "no figure", "growth"


def growth(now: float | None, then: float | None) -> tuple[float | None, str]:
    """(growth, kind). A growth rate is only defined on a positive base: a loss turned into a profit is a turnaround
    (no rate); a loss now is a loss."""
    if now is None or then is None:
        return None, MISSING
    if then > 0:
        return now / then - 1, (GROWTH if now > 0 else LOSS)
    return (None, TURNAROUND) if now > 0 else (None, LOSS)


def describe(g: float | None, kind: str) -> str:
    return pct(g) if kind == GROWTH or (kind == LOSS and g is not None) else kind


def yoy(c: Company, values: dict[str, float | None], p: str) -> tuple[float | None, str]:
    return growth(values.get(p), values.get(year_before(p)))


def q_line(c: Company, name: str) -> dict[str, float | None]:
    return {p: c.q.get(name, p) for p in c.q.periods}


def eps_growths(c: Company) -> list[tuple[str, float | None, str]]:
    """[(quarter, EPS growth, kind)] for each quarter with results and a same quarter a year earlier, oldest first."""
    out = []
    for p in c.quarters:
        if year_before(p) in c.q.periods:
            g, k = yoy(c, c.eps_q, p)
            if k != MISSING:
                out.append((p, g, k))
    return out


def sales_growths(c: Company) -> list[tuple[str, float | None, str]]:
    s = q_line(c, "Sales")
    out = []
    for p in c.quarters:
        if year_before(p) in c.q.periods:
            g, k = growth(s.get(p), s.get(year_before(p)))
            if k != MISSING:
                out.append((p, g, k))
    return out


def latest(c: Company) -> str | None:
    """The latest quarter with results whose same quarter a year earlier is on file."""
    qs = [p for p in c.quarters if year_before(p) in c.quarters]
    return qs[-1] if qs else None


def _na(key, group, rule, why, core=True) -> Check:
    return Check(key, group, rule, why, None, core)


# ---------------------------------------------------------------- the data itself

def fresh(c: Company, as_of) -> Check:
    rule = "The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter)."
    p = latest(c)
    if p is None:
        return Check("fresh", "Data", rule, "no quarterly results on file", False, True)
    from data import period_end                              # noqa: PLC0415
    age = (as_of - period_end(p)).days
    return Check("fresh", "Data", rule, f"the latest quarter on file is {p}, ended {age} days before {as_of}"
                 + (" — out of date" if age > K.STALE_QUARTER_DAYS else ""), age <= K.STALE_QUARTER_DAYS, True, age)


# ---------------------------------------------------------------- §1 quarterly earnings per share and sales

R_EPS = ("Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last "
         "year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%.")


def eps_latest(c: Company) -> Check:
    p = latest(c)
    if p is None:
        return _na("eps_latest", G1, R_EPS, "no quarter with the same quarter a year earlier on file")
    g, k = yoy(c, c.eps_q, p)
    ok = (k == GROWTH and g >= K.EPS_MIN_GROWTH) or k == TURNAROUND
    return Check("eps_latest", G1, R_EPS, f"{p}: EPS {money(c.eps_q[p])} against {money(c.eps_q.get(year_before(p)))} in "
                 f"{year_before(p)} — {describe(g, k)}", ok, True, g)


def eps_big(c: Company) -> Check:
    rule = ("40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 "
            "showed more than 70% in the latest quarter before they took off).")
    p = latest(c)
    if p is None:
        return _na("eps_big", G1, rule, "no quarter to compare", False)
    g, k = yoy(c, c.eps_q, p)
    tag = " — over 70%, like three of four of the best performers" if (k == GROWTH and g >= K.EPS_WINNER_GROWTH) else ""
    return Check("eps_big", G1, rule, f"{p}: {describe(g, k)}{tag}", k == GROWTH and g >= K.EPS_BIG_GROWTH, False, g)


def eps_recent(c: Company) -> Check:
    rule = "The increase each winner reported in the latest quarter or the 2 before its major price advance."
    gs = eps_growths(c)[-K.RECENT_QUARTERS:]
    if len(gs) < K.RECENT_QUARTERS:
        return _na("eps_recent", G1, rule, f"only {len(gs)} quarter(s) with a year-earlier quarter", False)
    ok = all((k == GROWTH and g >= K.EPS_MIN_GROWTH) or k == TURNAROUND for _, g, k in gs)
    return Check("eps_recent", G1, rule + " (All three at the 25% minimum.)",
                 "; ".join(f"{p} {describe(g, k)}" for p, g, k in gs), ok, False)


def excl_one_offs(c: Company) -> Check:
    rule = ("Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations "
            "earnings as well).")
    p = latest(c)
    if p is None:
        return _na("excl_one_offs", G1, rule, "no quarter to compare")
    py = year_before(p)
    now, then = c.profit_excl_exceptional(c.q, p), c.profit_excl_exceptional(c.q, py)
    ex_now, ex_then = c.q.get("Net Profit › Exceptional items AT", p), c.q.get("Net Profit › Exceptional items AT", py)
    g, k = growth(now, then)
    # per share: the same share count as the reported EPS
    sh = lambda q: (c.profit_for_eps(c.q, q) / c.eps_q[q]) if c.eps_q.get(q) and c.profit_for_eps(c.q, q) else None  # noqa: E731
    sn, st = sh(p), sh(py)
    if sn and st and sn > 0 and st > 0 and now is not None and then is not None:
        g, k = growth(now / sn, then / st)
    ok = (k == GROWTH and g >= K.EPS_MIN_GROWTH) or k == TURNAROUND
    ex = ("no exceptional items in either quarter" if not (ex_now or ex_then) else
          f"exceptional items after tax {crore(ex_now)} in {p}, {crore(ex_then)} in {py}")
    return Check("excl_one_offs", G1, rule, f"profit without exceptional items {crore(now)} against {crore(then)}, per share "
                 f"{describe(g, k)} ({ex})", ok if k != MISSING else None, True, g)


def operations(c: Company) -> Check:
    rule = "Eliminate one-offs: look at the operations earnings as well (operating profit, before other income)."
    p = latest(c)
    if p is None:
        return _na("operations", G1, rule, "no quarter to compare")
    op = q_line(c, "Operating Profit")
    g, k = growth(op.get(p), op.get(year_before(p)))
    oi, pbt = c.q.get("Other Income", p), c.q.get("Profit before tax", p)
    share = f"; other income {crore(oi)} of a profit before tax of {crore(pbt)}" if oi is not None and pbt else ""
    ok = (k == GROWTH and g > 0) or k == TURNAROUND
    return Check("operations", G1, rule + " (Core: operating profit higher than a year ago.)",
                 f"{p}: operating profit {crore(op.get(p))} against {crore(op.get(year_before(p)))} — {describe(g, k)}{share}",
                 ok if k != MISSING else None, True, g)


def opm_rising(c: Company) -> Check:
    rule = "The operating profit margin should keep increasing."
    p = latest(c)
    if p is None:
        return _na("opm_rising", G1, rule, "no quarter to compare", False)
    now, then = c.q.get("OPM %", p), c.q.get("OPM %", year_before(p))
    if now is None or then is None:
        return _na("opm_rising", G1, rule, "no operating margin given (a bank or finance company's results)", False)
    return Check("opm_rising", G1, rule, f"{p}: {now:.0f}% against {then:.0f}% a year earlier", now > then, False, (now - then) / 100)


def margin_steady(c: Company) -> Check:
    rule = "Deteriorating profit margin is a red flag and should be avoided (operating profit margin)."
    p = latest(c)
    if p is None:
        return _na("margin_steady", G1, rule, "no quarter to compare")
    now, then = c.q.get("OPM %", p), c.q.get("OPM %", year_before(p))
    if now is None or then is None:
        return _na("margin_steady", G1, rule, "no operating margin given (a bank or finance company's results)")
    drop = (then - now) / 100
    return Check("margin_steady", G1, rule, f"{p}: operating margin {now:.0f}% against {then:.0f}% a year earlier"
                 + (" — deteriorating" if drop > K.MARGIN_DROP else ""), drop <= K.MARGIN_DROP, True, -drop)


def pat_vs_sales(c: Company) -> Check:
    rule = "The PAT should at least increase as much as the sales (the PAT margin should not fall)."
    p = latest(c)
    if p is None:
        return _na("pat_vs_sales", G1, rule, "no quarter to compare")
    py = year_before(p)
    s, n = q_line(c, "Sales"), q_line(c, "Net Profit")
    gs, ks = growth(s.get(p), s.get(py))
    gn, kn = growth(n.get(p), n.get(py))
    if ks != GROWTH:
        return _na("pat_vs_sales", G1, rule, f"{p}: sales {describe(gs, ks)}")
    if kn == TURNAROUND:
        return Check("pat_vs_sales", G1, rule, f"{p}: sales {pct(gs)}; PAT {kn}", True, True)
    if kn != GROWTH and gn is None:
        return Check("pat_vs_sales", G1, rule, f"{p}: sales {pct(gs)}; PAT {describe(gn, kn)}", False, True)
    pm_now = n[p] / s[p] if s.get(p) else None
    pm_then = n[py] / s[py] if s.get(py) else None
    return Check("pat_vs_sales", G1, rule, f"{p}: PAT {pct(gn)} against sales {pct(gs)} (PAT margin {pct(pm_now, False)} "
                 f"against {pct(pm_then, False)})", gn >= gs, True, gn - gs)


def no_dilution(c: Company) -> Check:
    rule = ("Earnings per share should increase and not just total earnings: diluting shareholders without a drastic "
            "rise in EPS is not good.")
    p = latest(c)
    if p is None:
        return _na("no_dilution", G1, rule, "no quarter to compare", False)
    py = year_before(p)

    def shares(q):
        pr, e = c.profit_for_eps(c.q, q), c.eps_q.get(q)
        if pr is None or not e or abs(pr) < K.DILUTION_MIN_PROFIT or (pr > 0) != (e > 0):
            return None
        return pr / e * 1e7                                  # crore → shares
    sn, st = shares(p), shares(py)
    if not sn or not st:
        return _na("no_dilution", G1, rule, "the share count cannot be read closely enough (a quarterly profit under ₹20 crore, or a loss)", False)
    ch = sn / st - 1
    ge, ke = yoy(c, c.eps_q, p)
    ok = ch <= K.DILUTION or (ke == GROWTH and ge >= K.EPS_MIN_GROWTH)
    return Check("no_dilution", G1, rule, f"shares (profit ÷ EPS) {sn / 1e7:,.1f} crore against {st / 1e7:,.1f} crore a year "
                 f"earlier: {pct(ch)}; EPS {describe(ge, ke)}", ok, False, ch)


def accelerating(c: Company) -> Check:
    rule = ("Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth "
            "(a company growing at 15% suddenly growing at 40–50%).")
    gs = eps_growths(c)
    if len(gs) < 4:
        return _na("accelerating", G1, rule, f"only {len(gs)} quarter(s) of growth on file", False)
    (p, g, k), prior = gs[-1], gs[-4:-1]
    if k != GROWTH or any(kk != GROWTH for _, _, kk in prior):
        return _na("accelerating", G1, rule, "a loss in one of the quarters compared: no growth rate to compare", False)
    avg = sum(x for _, x, _ in prior) / 3
    return Check("accelerating", G1, rule, f"{p} {pct(g)} against an average of {pct(avg)} over the 3 quarters before "
                 f"({', '.join(pct(x) for _, x, _ in prior)})", g - avg > K.ACCEL_MIN_STEP, False, g - avg)


def sales_growth(c: Company) -> Check:
    rule = ("Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock "
            "fell 50% months later).")
    p = latest(c)
    if p is None:
        return _na("sales_growth", G1, rule, "no quarter to compare")
    s = q_line(c, "Sales")
    g, k = growth(s.get(p), s.get(year_before(p)))
    if k == MISSING:
        return _na("sales_growth", G1, rule, "no sales figure")
    return Check("sales_growth", G1, rule + " (Skill: 20%+.)",
                 f"{p}: sales {crore(s.get(p))} against {crore(s.get(year_before(p)))} — {describe(g, k)}",
                 k == GROWTH and g >= K.SALES_MIN_GROWTH, True, g)


def both_accelerating(c: Company) -> Check:
    rule = ("If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and "
            "sell, hold on.")
    e, s = eps_growths(c), sales_growths(c)
    if len(e) < 4 or len(s) < 4:
        return _na("both_accelerating", G1, rule, "under 4 quarters of growth on file", False)
    e4, s4 = e[-4:], s[-4:]
    if any(k != GROWTH for _, _, k in e4 + s4):
        return _na("both_accelerating", G1, rule, "a loss in a quarter compared: no growth rate", False)
    up = lambda xs: all(xs[i + 1][1] > xs[i][1] for i in range(3))     # noqa: E731
    return Check("both_accelerating", G1, rule, "EPS " + " → ".join(pct(g) for _, g, _ in e4) + "; sales "
                 + " → ".join(pct(g) for _, g, _ in s4), up(e4) and up(s4), False)


def decelerating(c: Company) -> Check:
    rule = ("2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 "
            "quarters before turning negative; 1 quarter can go bad for anyone.")
    gs = eps_growths(c)
    if len(gs) < 3:
        return _na("decelerating", G1, rule, f"only {len(gs)} quarter(s) of growth on file")
    last2, before = gs[-2:], [x for x in gs[-6:-2] if x[2] == GROWTH]
    if not before:
        return Check("decelerating", G1, rule, "no earlier growth rate to fall from", True, True)
    ref = max(g for _, g, _ in before)

    def major(g, k):
        if ref < K.DECEL_FROM:
            return False
        if k == TURNAROUND:
            return False
        rate = g if g is not None else -1.0                  # a loss now: the deepest fall
        # "growing at 50% and suddenly reports 15%": under half the earlier rate, 20+ points lower, and under the
        # document's 25% minimum
        return rate < ref * K.DECEL_TO_SHARE and ref - rate >= K.DECEL_MIN_DROP and rate < K.EPS_MIN_GROWTH
    flags = [major(g, k) for _, g, k in last2]
    both = all(flags) and len(flags) == K.DECEL_QUARTERS
    note = (" — two quarters of major deceleration" if both else
            " — one quarter of major deceleration (the latest): wait for the next" if flags[-1] else
            " — the earlier quarter decelerated, the latest did not" if flags[0] else "")
    return Check("decelerating", G1, rule, f"best growth of the 4 quarters before: {pct(ref)}; the last two: "
                 + ", ".join(f"{p} {describe(g, k)}" for p, g, k in last2) + note, not both, True)


def strong_now(c: Company) -> tuple[bool | None, float | None]:
    """For the group check: EPS up 25%+ (or a turnaround) on sales up 20%+ in the latest quarter."""
    p = latest(c)
    if p is None:
        return None, None
    g, k = yoy(c, c.eps_q, p)
    s = q_line(c, "Sales")
    gs, ks = growth(s.get(p), s.get(year_before(p)))
    return ((k == GROWTH and g >= K.GROUP_STRONG_GROWTH) or k == TURNAROUND) and ks == GROWTH and gs >= K.SALES_MIN_GROWTH, g


def group_check(c: Company, peers: list[tuple[str, str, float | None]], level: str, name: str) -> Check:
    """peers: [(symbol, company, latest EPS growth)] of the OTHER companies of the industry that are strong now."""
    rule = ("Check the earnings of other companies in the industry group: if you can't find at least one other "
            "impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock.")
    if not name:
        return _na("group", G1, rule, "no industry on file")
    if peers is None:
        return _na("group", G1, rule, f"no other company of {name} among the companies analysed")
    shown = ", ".join(f"{s} ({pct(g) if g is not None else 'turnaround'})" for s, _, g in peers[:5])
    return Check("group", G1, rule + " (Strong: EPS up 25%+ on sales up 20%+.)",
                 f"{level} {name}: {len(peers)} other compan{'y' if len(peers) == 1 else 'ies'} strong now"
                 + (f" — {shown}" if peers else ""), len(peers) >= K.GROUP_MIN_OTHERS, True, len(peers))


# ---------------------------------------------------------------- §2 annual earnings

def annual_eps(c: Company) -> list[tuple[str, float]]:
    """[(year, EPS)] of the last ANNUAL_YEARS + 1 years with an EPS, oldest first — consecutive years only: where the
    source has a gap, the years before it are not used (a company's table can skip years it did not report)."""
    from data import period_end                              # noqa: PLC0415
    ys = [(p, c.eps_a.get(p)) for p in c.a.periods if c.eps_a.get(p) is not None]
    out: list[tuple[str, float]] = []
    for p, e in reversed(ys):
        if out and not 300 <= (period_end(out[0][0]) - period_end(p)).days <= 460:   # 15-month years happen
            break
        out.insert(0, (p, e))
        if len(out) == K.ANNUAL_YEARS + 1:
            break
    return out


def eps_each_year(c: Company) -> Check:
    rule = "Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan)."
    ys = annual_eps(c)
    if len(ys) < K.ANNUAL_YEARS + 1:
        return _na("eps_each_year", G2, rule, f"only {len(ys)} consecutive year(s) of EPS on file")
    ok = all(ys[i + 1][1] > ys[i][1] for i in range(K.ANNUAL_YEARS))
    return Check("eps_each_year", G2, rule, " → ".join(f"{p} {money(e)}" for p, e in ys), ok, True)


def eps_cagr(c: Company) -> tuple[float | None, str]:
    ys = annual_eps(c)
    if len(ys) < K.ANNUAL_YEARS + 1:
        return None, "under 4 years of EPS"
    a, z = ys[0][1], ys[-1][1]
    if a <= 0:
        return None, f"a loss in {ys[0][0]}: no growth rate"
    if z <= 0:
        return None, f"a loss in {ys[-1][0]}"
    return (z / a) ** (1 / K.ANNUAL_YEARS) - 1, f"{ys[0][0]} {money(a)} → {ys[-1][0]} {money(z)}"


def annual_growth(c: Company) -> Check:
    rule = ("Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their "
            "early emerging stage: about 36%).")
    g, how = eps_cagr(c)
    ys = annual_eps(c)
    if g is None:
        z = ys[-1][1] if ys else None
        if ys and len(ys) == K.ANNUAL_YEARS + 1 and z is not None and z <= 0:
            return Check("annual_growth", G2, rule, how, False, True)
        if len(ys) == K.ANNUAL_YEARS + 1 and ys[0][1] <= 0 < z and all(ys[i + 1][1] > ys[i][1] for i in range(K.ANNUAL_YEARS)):
            # a loss turned into a profit, higher every year: no rate, but more than any — as a quarter's turnaround
            return Check("annual_growth", G2, rule, f"{how}, then a profit, higher each year (a turnaround: no rate)", True, True)
        return _na("annual_growth", G2, rule, how)
    return Check("annual_growth", G2, rule, f"EPS compounded {pct(g)} a year over 3 years ({how})", g >= K.ANNUAL_MIN_GROWTH, True, g)


def roe(c: Company) -> tuple[float | None, str, str]:
    """(ROE, year, how): the latest year's profit for shareholders ÷ the average of its opening and closing equity
    (Equity Capital + Reserves)."""
    years = [p for p in c.a.periods if c.profit_for_eps(c.a, p) is not None]
    if not years:
        return None, "", "no annual profit"
    y = years[-1]
    eq = lambda p: (c.bs.get("Equity Capital", p) or 0) + (c.bs.get("Reserves", p) or 0) if c.bs.get("Reserves", p) is not None else None  # noqa: E731
    close, open_ = eq(y), eq(year_before(y))
    base = [x for x in (open_, close) if x is not None]
    if not base:
        return None, y, "no balance sheet for the year"
    if sum(base) / len(base) <= 0:
        return None, y, f"{y}: equity negative ({crore(sum(base) / len(base))} on average) — no return on equity to speak of"
    avg = sum(base) / len(base)
    pr = c.profit_for_eps(c.a, y)
    return pr / avg, y, f"{y}: profit {crore(pr)} on average equity {crore(avg)}"


def roe_check(c: Company) -> Check:
    rule = "Look for big return on equity: all the really great stocks had ROE of at least 17%."
    r, y, how = roe(c)
    if r is None:
        if "equity negative" in how:
            return Check("roe", G2, rule, how, False, True)
        return _na("roe", G2, rule, how)
    return Check("roe", G2, rule, f"{pct(r, False)} ({how})", r >= K.ROE_MIN, True, r)


def roe_superior(c: Company) -> Check:
    rule = "The really superior situations had ROE of 25–50%."
    r, y, how = roe(c)
    if r is None:
        return _na("roe_superior", G2, rule, how, False)
    return Check("roe_superior", G2, rule, f"{pct(r, False)}", r >= K.ROE_SUPERIOR, False, r)


def stability(c: Company) -> Check:
    rule = "Stability of the past 3 years' earnings is also an important factor in choosing the big winners."
    ys = annual_eps(c)
    if len(ys) < K.ANNUAL_YEARS + 1:
        return _na("stability", G2, rule, f"only {len(ys)} year(s) of EPS", False)
    if any(e <= 0 for _, e in ys):
        return Check("stability", G2, rule, "a loss in one of the 4 years", False, False)
    xs = list(range(len(ys)))
    ls = [math.log(e) for _, e in ys]
    mx, ml = sum(xs) / len(xs), sum(ls) / len(ls)
    slope = sum((x - mx) * (y - ml) for x, y in zip(xs, ls)) / sum((x - mx) ** 2 for x in xs)
    mad = sum(abs(y - (ml + slope * (x - mx))) for x, y in zip(xs, ls)) / len(xs)
    return Check("stability", G2, rule + " (Skill: EPS within about ±10% of its 4-year trend.)",
                 f"log EPS deviates {mad:.3f} on average from its trend (trend {pct(math.exp(slope) - 1)} a year)",
                 mad <= K.STABILITY_MAX, False, mad)


# ---------------------------------------------------------------- §2 weeding out the losers

def annual_rates(c: Company) -> tuple[float | None, float | None, str]:
    """(the earlier rate, the latest year's growth, how): the earlier rate is EPS compounded over the two years before
    the latest year; None where a loss leaves no rate."""
    ys = annual_eps(c)
    if len(ys) < K.ANNUAL_YEARS + 1:
        return None, None, f"only {len(ys)} consecutive year(s) of EPS on file"
    (y0, e0), (y2, e2), (y3, e3) = ys[0], ys[-2], ys[-1]
    if e0 <= 0 or e2 <= 0:
        return None, None, f"a loss in {y0 if e0 <= 0 else y2}: no earlier growth rate to drop from"
    earlier = (e2 / e0) ** (1 / (len(ys) - 2)) - 1
    latest = e3 / e2 - 1
    return earlier, latest, f"EPS {pct(earlier)} a year from {y0} to {y2}, then {pct(latest)} in {y3}"


def growth_slowing(c: Company) -> Check:
    rule = ("A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop "
            "from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%).")
    earlier, latest, how = annual_rates(c)
    if earlier is None:
        return _na("growth_slowing", G4, rule, how)
    if earlier < K.SLOW_FROM:
        return Check("growth_slowing", G4, rule, f"{how} — the earlier rate was under 25%: no growth stock's rate to drop from",
                     True, True, latest - earlier)
    red = latest < K.ANNUAL_MIN_GROWTH and latest <= earlier * K.SLOW_TO_SHARE
    return Check("growth_slowing", G4, rule, how + (" — half the earlier rate or less, and under 25%" if red else ""),
                 not red, True, latest - earlier)


# ---------------------------------------------------------------- §2 the market cycle: growth, cyclical and turnaround stocks

GROWTH_STOCK, CYCLICAL, TURNAROUND_STOCK, OTHER = "growth", "cyclical", "turnaround", "other"


def is_cyclical(c: Company) -> bool:
    """One of the industries the document names as cyclical (steel, chemicals, paper, rubber, autos, machinery)."""
    return c.broad_industry in K.CYCLICAL_BROAD or c.industry in K.CYCLICAL_INDUSTRIES


def turnaround(c: Company) -> str:
    """Where the company's earnings turned from a loss to a profit ('' when they did not): the latest quarter against
    the same quarter a year earlier, or a loss in one of the three years before the latest year's profit."""
    p = latest(c)
    if p and yoy(c, c.eps_q, p)[1] == TURNAROUND:
        return f"a loss in {year_before(p)}, a profit in {p}"
    ys = annual_eps(c)
    losses = [y for y, e in ys[:-1] if e <= 0]
    if losses and ys[-1][1] > 0:
        return f"a loss in {losses[-1]}, a profit in {ys[-1][0]}"
    return ""


def kind(c: Company) -> str:
    """Growth, cyclical, turnaround or other: a cyclical by its industry; else a turnaround by a loss turned to profit;
    else a growth stock when its EPS has compounded 25%+ a year over 3 years; else other."""
    if is_cyclical(c):
        return CYCLICAL
    if turnaround(c):
        return TURNAROUND_STOCK
    g, _ = eps_cagr(c)
    return GROWTH_STOCK if g is not None and g >= K.ANNUAL_MIN_GROWTH else OTHER


def growth_stock(c: Company) -> Check:
    rule = ("Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in "
            "cyclical stocks tend to be more short-lived).")
    k = kind(c)
    if k == CYCLICAL:
        return Check("growth_stock", G3, rule, f"a cyclical: {c.industry or c.broad_industry}", False, False)
    if k == TURNAROUND_STOCK:
        return Check("growth_stock", G3, rule, f"a turnaround: {turnaround(c)}", False, False)
    g, how = eps_cagr(c)
    if g is None:
        return _na("growth_stock", G3, rule, how, False)
    return Check("growth_stock", G3, rule, f"EPS compounded {pct(g)} a year over 3 years"
                 + ("" if k == GROWTH_STOCK else " — under the 25% of a growth stock"), k == GROWTH_STOCK, False, g)


def slowdown_hint(c: Company) -> str:
    """The first hint of an earnings slowdown ('' when there is none): the latest quarter's EPS lower than a year
    earlier, or its growth below both the quarter before's and the average of the three before."""
    gs = eps_growths(c)
    if not gs:
        return ""
    p, g, k = gs[-1]
    if k == LOSS or (k == GROWTH and g < 0):
        return f"{p} EPS {describe(g, k)} on a year earlier"
    prior = [x for _, x, kk in gs[-4:-1] if kk == GROWTH]
    if k != GROWTH or len(gs) < 2 or gs[-2][2] != GROWTH or not prior:
        return ""
    avg = sum(prior) / len(prior)
    if g < gs[-2][1] and g < avg:
        return (f"{p} EPS growth {pct(g)}, below {pct(gs[-2][1])} the quarter before"
                + (f" and the {pct(avg)} average of the {len(prior)} before" if len(prior) > 1 else ""))
    return ""


def young(c: Company, as_of: dt.date) -> bool | None:
    """Listed on NSE within two of the longest usual bull markets (2 × 4 years); None without a listing date."""
    if c.listed is None:
        return None
    return (as_of - c.listed).days <= K.YOUNG_CYCLES * K.BULL_YEARS[1] * 365.25


def market_cycle(closes: dict[str, float], as_of: dt.date) -> dict | None:
    """Where the market index stands in its cycle, from its closes to a day: its bear markets (falls of 20%+ from a
    high), whether it is in one now, the low the present advance began from and its age in years, and every fall of
    10%+ — so that a fall just short of a bear market is seen."""
    days = [d for d in sorted(closes) if d <= as_of.isoformat()]
    if len(days) < 2:
        return None
    age = lambda d: (as_of - dt.date.fromisoformat(d)).days / 365.25                  # noqa: E731
    bears, falls = [], []
    in_bear, hi, hi_d, lo, lo_d = False, closes[days[0]], days[0], closes[days[0]], days[0]
    bull_from: str | None = None                       # None: the advance was under way when the history begins
    peak, peak_d, worst, worst_d = hi, hi_d, 0.0, None
    for d in days:
        x = closes[d]
        # falls of 10%+ from each high to the low before the next high
        if x > peak:
            if worst >= K.CORRECTION_FALL:
                falls.append({"high": peak_d, "low": worst_d, "fall": worst})
            peak, peak_d, worst, worst_d = x, d, 0.0, None
        elif 1 - x / peak > worst:
            worst, worst_d = 1 - x / peak, d
        # bear markets
        if not in_bear:
            if x > hi:
                hi, hi_d = x, d
            if x <= hi * (1 - K.BEAR_MARKET_FALL):
                in_bear, lo, lo_d = True, x, d
                bears.append({"high": hi_d, "low": d, "fall": 1 - x / hi, "bull_years": None if bull_from is None else
                              (dt.date.fromisoformat(hi_d) - dt.date.fromisoformat(bull_from)).days / 365.25})
        else:
            if x < lo:
                lo, lo_d = x, d
                bears[-1].update(low=d, fall=1 - x / hi)
            if x >= lo * (1 + K.BEAR_MARKET_FALL):
                in_bear, bull_from, hi, hi_d = False, lo_d, x, d
    if worst >= K.CORRECTION_FALL:
        falls.append({"high": peak_d, "low": worst_d, "fall": worst})
    last = closes[days[-1]]
    out = {"from": days[0], "to": days[-1], "bears": bears, "falls": falls, "in_bear": in_bear, "high": hi_d,
           "below_high": 1 - last / (hi if not in_bear else closes[bears[-1]["high"]]),
           "bull_from": None if in_bear else bull_from, "bull_years": None if in_bear or bull_from is None else age(bull_from),
           "history_years": age(days[0])}
    recent = falls[-1] if falls else None
    out["last_fall"] = recent
    out["since_last_low_years"] = age(recent["low"]) if recent else None
    out["since_last_low"] = last / closes[recent["low"]] - 1 if recent else None
    return out


# ---------------------------------------------------------------- §2 P/E — shown, never a rule

def eps_without_one_offs(c: Company, q: str) -> float | None:
    """A quarter's EPS with exceptional items (after tax) taken out — "eliminate any one offs from the earnings" — on
    the same share count as the reported EPS; the reported EPS where the source gives no exceptional items."""
    e, pr, ex = c.eps_q.get(q), c.profit_for_eps(c.q, q), c.q.get("Net Profit › Exceptional items AT", q)
    if e is None or not ex or pr is None or abs(pr) < K.MIN_PROFIT_FOR_SHARES or (pr > 0) != (e > 0):
        return e
    return e * (pr - ex) / pr


def eps_4q(c: Company, end: str) -> tuple[float | None, float | None]:
    """(without one-offs, as reported): the EPS of the four quarters ending with a quarter; None unless all four are
    on file and a year apart."""
    qs = c.quarters
    if end not in qs:
        return None, None
    four = qs[max(0, qs.index(end) - K.PE_QUARTERS + 1):qs.index(end) + 1]
    if len(four) < K.PE_QUARTERS or not 250 <= (period_end(four[-1]) - period_end(four[0])).days <= 290:
        return None, None
    if any(c.eps_q.get(q) is None for q in four):
        return None, None
    return sum(eps_without_one_offs(c, q) for q in four), sum(c.eps_q[q] for q in four)


def pe(c: Company, as_of: dt.date) -> dict:
    """The P/E — the last close ÷ the EPS of the last four quarters, one-offs taken out — today and a year ago (the
    close a year before the last close ÷ the four quarters ending a year before the latest), with why where there is
    none."""
    out = {"pe": None, "pe_year_ago": None, "eps_4q": None, "eps_4q_reported": None, "price": None, "price_day": None, "why": ""}
    p = latest(c)
    now = close_on(c, as_of)
    if p is None or now is None:
        out["why"] = "no quarter to judge" if p is None else "no price on file"
        return out
    out["price_day"], out["price"] = now
    e, reported = eps_4q(c, p)
    out["eps_4q"], out["eps_4q_reported"] = e, reported
    if c.late_action:
        out["why"] = f"a split or bonus on {c.late_action}, after the latest quarter: its EPS may not be on today's shares"
    elif e is None:
        out["why"] = "under four consecutive quarters of EPS on file"
    elif e <= 0:
        out["why"] = f"a loss over the four quarters to {p} (EPS {money(e)})"
    else:
        out["pe"] = now[1] / e
    # a year before the day of the last close, not before the run: the figure does not move with the day it is run on
    then, e_then = close_on(c, dt.date.fromisoformat(now[0]) - dt.timedelta(days=365)), eps_4q(c, year_before(p))[0]
    if not c.late_action and then is not None and e_then is not None and e_then > 0:
        out["pe_year_ago"] = then[1] / e_then
    return out


def pe_band(x: float | None) -> str:
    """Where a P/E sits against the document's figures."""
    if x is None:
        return "none"
    (b0, b1), (x0, x1) = K.PE_BEGIN, K.PE_EXPANDED
    return (f"under {b0}" if x < b0 else f"{b0}–{b1}" if x <= b1 else f"{b1}–{x0}" if x < x0 else f"{x0}–{x1}" if x <= x1 else f"over {x1}")


# ---------------------------------------------------------------- every rule, on one company

def checks(c: Company, group: Check | None = None, as_of=None) -> list[Check]:
    out = ([fresh(c, as_of)] if as_of is not None else []) + [eps_latest(c), eps_big(c), eps_recent(c), excl_one_offs(c), operations(c), opm_rising(c), margin_steady(c),
           pat_vs_sales(c), no_dilution(c), accelerating(c), sales_growth(c), both_accelerating(c), decelerating(c)]
    if group is not None:
        out.append(group)
    out += [eps_each_year(c), annual_growth(c), roe_check(c), roe_superior(c), stability(c), growth_slowing(c), growth_stock(c)]
    return out


GATE = ("eps_latest", "eps_each_year", "annual_growth", "roe", "group")   # must be judged, not n/a, to qualify


def qualifies(cs: list[Check]) -> bool:
    """Every core rule passes, and the latest quarter's EPS growth, the 3 years of EPS, their growth rate, the return on
    equity and the industry group are judged (not n/a): a company does not qualify on rules that could not be measured."""
    by = {c.key: c for c in cs}
    if any(by[k].passed is None for k in GATE if k in by):
        return False
    return all(c.passed is not False for c in cs if c.core)


METHOD = [
    ("The latest results", "Core: the latest quarter on file ended within 200 days of the run (Skill)"),
    ("§1 Large % EPS increase in the latest quarter vs the same quarter last year; minimum 25–50%",
     "Core: the latest quarter's EPS (₹, profit after tax per share) vs the same quarter a year earlier ≥ 25%. A loss a year "
     "ago turned into a profit counts as an increase (no rate)"),
    ("§1 40% to 400% or more in the biggest moves; three of four of the best 600 showed more than 70%",
     "Strengthens: ≥ 40%; 70%+ is marked in the report"),
    ("§1 … in the latest quarter or the 2 before", "Strengthens: each of the last 3 quarters ≥ 25%"),
    ("§1 Focus on profit after tax per share; eliminate one-offs",
     "Core: the owners' profit less exceptional items after tax, per share (the same share count as EPS), ≥ 25% up"),
    ("§1 … look at the operations earnings as well", "Core: operating profit (before other income) higher than a year earlier"),
    ("§1 The operating profit margin should keep increasing", "Strengthens: OPM above the same quarter's a year earlier"),
    ("§1 Deteriorating profit margin is a red flag", "Core: OPM no more than 1 point below a year earlier (Skill: 1 point)"),
    ("§1 The PAT should at least increase as much as the sales", "Core: net profit growth ≥ sales growth (the PAT margin holds)"),
    ("§1 EPS should increase, not just total earnings (dilution)",
     "Strengthens: shares (profit for shareholders ÷ EPS) up no more than 5%, unless EPS still grew 25%+"),
    ("§1 Do not compare with the previous quarter; compare with the same quarter of the last year",
     "Every growth figure is year on year"),
    ("§1 Accelerating quarterly earnings growth (15% → 40–50%)",
     "Strengthens: the latest quarter's EPS growth above the average of the 3 quarters before"),
    ("§1 Insist on sales growth and also earnings growth", "Core: sales up 20%+ on the same quarter (Skill: 20%)"),
    ("§1 Both sales and earnings growth accelerated for the last 3 quarters: hold on",
     "Strengthens (and marked 'hold'): EPS growth and sales growth each higher in each of the last 3 quarters than the one before"),
    ("§1 2 quarters of major earnings deceleration can be trouble; wait for 2 quarters",
     "Core: fails when both of the last 2 quarters grew under half the best rate of the 4 quarters before (when that was "
     "40%+), 20+ points lower and under 25%; one such quarter is reported, not failed"),
    ("§1 Check other stocks in the group",
     "Core: at least one other company of the same industry (the source's industry; its broad industry when the company "
     "is alone in it) with EPS up 25%+ on sales up 20%+ in its latest quarter"),
    ("§1 Look ahead 2–3 quarters", "Not measured: the data holds reported results, not estimates"),
    ("§1 Avoid big companies with maintainer managements", "Not measured (management); the market-value rank is shown"),
    ("§2 EPS increased in each of the last 3 years", "Core: the last 4 consecutive years' EPS each higher than the year before"),
    ("§2 25–50% and higher annual earnings growth rate (median of winners about 36%)",
     "Core: EPS compounded 25%+ a year over the last 3 years (a loss turned into a profit, higher each year, counts)"),
    ("§2 ROE of at least 17%", "Core: the latest year's profit for shareholders ÷ average equity (capital + reserves) ≥ 17% "
     "(negative equity fails)"),
    ("§2 Superior situations: ROE of 25–50%", "Strengthens: ≥ 25%"),
    ("§2 Stability of the past 3 years' earnings",
     "Strengthens: log EPS of the last 4 years within 0.10 on average of its straight-line trend (Skill)"),
    ("§2 Most bull markets last 2–4 years and are followed by a bear market",
     "Shown: the Nifty 500's bear markets (closes down 20%+ from a high — Skill) and falls of 10%+ since 2020, and the age "
     "of the present advance"),
    ("§2 Growth companies lead the initial phase of a bull market; three of the 4 big winners were growth stocks, one in "
     "four a cyclical or turnaround",
     "Strengthens: a growth stock — not in a cyclical industry, no loss turned to profit, EPS compounding 25%+ a year. "
     "Every company is marked growth, cyclical, turnaround or other"),
    ("§2 Cyclical stocks like steel, chemicals, paper, rubber, autos and machinery",
     "Marked by the source's industry: Ferrous Metals, Iron & Steel Products; Chemicals & Petrochemicals; Paper, Forest & "
     "Jute Products; Rubber; Automobiles, Auto Components, Agricultural, Commercial & Construction Vehicles; Industrial "
     "Manufacturing, Compressors, Pumps & Diesel Engines (Skill: the mapping)"),
    ("§2 Rallies in cyclical stocks falter on the first hint of recession or earnings slowdown",
     "Marked on a cyclical: the latest quarter's EPS lower than a year earlier, or its growth below both the quarter "
     "before's and the average of the three before (Skill). The price is not read here"),
    ("§2 Young growth stocks dominate for at least 2 bull market cycles",
     "Marked: a growth stock listed on NSE within 8 years (2 cycles of up to 4 years; the listing date stands in for age)"),
    ("§2 Insisting on 3 years of earnings growth will weed out 80% of the stocks",
     "The rule above (EPS up in each of the last 3 years); the share it weeds out here is shown beside the document's 80%"),
    ("§2 If the growth rates drop from the earlier rates that is a red flag (30% dropping to 10–15%)",
     "Core: fails when EPS compounded 25%+ a year over the two years before the latest and the latest year's growth is "
     "half that rate or less and under 25% (Skill: half, from the example)"),
    ("§2 Beginning P/Es of most of the biggest winners ranged from 25–50; P/E expansion to 60–115",
     "Shown: P/E = the last close ÷ the EPS of the last four quarters, today and a year ago, and which of the document's "
     "ranges it is in"),
    ("§2 Primary consideration should be given to earnings growth and not P/E; not buying at 25–50 times earnings "
     "eliminates the biggest winners", "The P/E is never a rule: no company passes or fails on it. The qualifiers a P/E "
     "limit of 25 would drop are counted"),
    ("§2 A low P/E with a material deceleration of earnings is justified (Gillette, Coca-Cola in 1998)",
     "Marked: a P/E under 25, or lower than a year ago, on a company with a major deceleration (one or two quarters) or "
     "annual growth slowing"),
    ("§2 Buying the stock with the lowest P/E in an industry group is a wrong use: the difference is for a reason",
     "Marked: the lowest P/E of an industry with 3+ companies that have one; the report sets each beside the core rules it fails"),
    ("§2 Cyclical stocks usually have lower P/E; high P/Es signal a bull market",
     "Shown: the median P/E of cyclical, growth and all companies, today and a year ago"),
]
