"""Offline tests of the EarningsGrowth skill: a company built to pass every rule of *Earnings growth*, and variants that
break each rule in turn; the growth arithmetic; the restatement of EPS across a split; the lender lines; the reading of
the stored files and of the source's page.

  python3 -m pytest -q test_skill.py
"""
from __future__ import annotations

import datetime as dt
import importlib.util
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as K                                   # noqa: E402
import data as D                                     # noqa: E402
import rules as R                                    # noqa: E402

AS_OF = dt.date(2026, 12, 9)
QUARTERS = ["Sep 2023", "Dec 2023", "Mar 2024", "Jun 2024", "Sep 2024", "Dec 2024", "Mar 2025", "Jun 2025", "Sep 2025",
            "Dec 2025", "Mar 2026", "Jun 2026", "Sep 2026"]
YEARS = ["Mar 2021", "Mar 2022", "Mar 2023", "Mar 2024", "Mar 2025", "Mar 2026"]
SHARES = 10.0                                        # crore shares


def company(eps_growth=None, sales_growth=None, opm=None, exceptional=None, annual_eps=None, equity=None, shares=None,
            symbol="TEST", lender=False) -> D.Company:
    """A company whose EPS and sales grow at the given year-on-year rates (one per quarter from Sep 2024 on; the first
    four quarters are the base), with net profit = EPS × shares; OPM per quarter; exceptional items after tax per quarter."""
    eg = eps_growth or [0.30, 0.32, 0.35, 0.38, 0.40, 0.45, 0.50, 0.55, 0.60]
    sg = sales_growth or [0.25, 0.26, 0.27, 0.28, 0.30, 0.32, 0.34, 0.36, 0.40]
    opm = opm or [15, 15, 15, 15, 16, 16, 16, 17, 17, 18, 18, 19, 20]
    sh = shares or [SHARES] * 13
    eps = {q: v for q, v in zip(QUARTERS[:4], [10.0, 10.5, 11.0, 11.5])}
    sales = {q: v for q, v in zip(QUARTERS[:4], [500.0, 520.0, 540.0, 560.0])}
    for i, q in enumerate(QUARTERS[4:]):
        eps[q] = eps[QUARTERS[i]] * (1 + eg[i])
        sales[q] = sales[QUARTERS[i]] * (1 + sg[i])
    ex = exceptional or [0.0] * 13
    pfe = [eps[q] * s for q, s in zip(QUARTERS, sh)]                 # profit for EPS = EPS × shares
    np_ = [p for p in pfe]
    op = [sales[q] * o / 100 for q, o in zip(QUARTERS, opm)]
    qlines = {"Sales": [sales[q] for q in QUARTERS], "Operating Profit": op, "OPM %": opm, "Other Income": [5.0] * 13,
              "Profit before tax": [n / 0.75 for n in np_], "Net Profit": np_, "EPS in Rs": [eps[q] for q in QUARTERS],
              "Net Profit › Profit for EPS": pfe, "Net Profit › Exceptional items AT": ex}
    ae = annual_eps or [20.0, 26.0, 33.0, 42.0, 55.0, 72.0]
    eqv = equity or [400.0, 480.0, 580.0, 700.0, 860.0, 1060.0]
    alines = {"Sales": [1000.0 * 1.3 ** i for i in range(6)], "Net Profit": [e * SHARES for e in ae], "EPS in Rs": ae,
              "Net Profit › Profit for EPS": [e * SHARES for e in ae]}
    bs = {"Equity Capital": [10.0] * 6, "Reserves": [v - 10.0 for v in eqv]}
    if lender:
        for usual, theirs in D.LENDER.items():
            qlines[theirs] = qlines.pop(usual)
    c = D.Company(symbol, symbol, "NTM", 100, "Widgets", "Industrials")
    c.q = D.lender_lines(D.Series(QUARTERS, qlines))
    c.a = D.Series(YEARS, alines)
    c.bs = D.Series(YEARS, bs)
    c.lender = lender
    c.eps_q = {q: c.q.get("EPS in Rs", q) for q in QUARTERS}
    c.eps_a = {y: c.a.get("EPS in Rs", y) for y in YEARS}
    return c


def peers(n=1):
    return R.group_check(company(), [("PEER", "Peer", 0.5)] * n, "industry", "Widgets")


def by(c, group=None):
    return {x.key: x for x in R.checks(c, group if group is not None else peers(), AS_OF)}


# ---------------------------------------------------------------- arithmetic

def test_growth_on_a_positive_base_a_turnaround_and_a_loss():
    assert R.growth(150, 100) == (pytest.approx(0.5), R.GROWTH)
    assert R.growth(5, -10) == (None, R.TURNAROUND)
    assert R.growth(-5, 10)[1] == R.LOSS and R.growth(-5, -10) == (None, R.LOSS)
    assert R.growth(None, 10) == (None, R.MISSING)


def test_periods_and_the_same_quarter_a_year_earlier():
    assert D.year_before("Sep 2026") == "Sep 2025" and D.period_end("Sep 2026") == dt.date(2026, 9, 30)
    assert D.period_end("Feb 2024") == dt.date(2024, 2, 29) and D.period_end("Dec 2025") == dt.date(2025, 12, 31)


# ---------------------------------------------------------------- the textbook company

def test_a_company_built_to_pass_qualifies():
    c = company()
    cs = R.checks(c, peers(), AS_OF)
    bad = [(x.key, x.measured) for x in cs if x.core and x.passed is not True]
    assert not bad, bad
    assert R.qualifies(cs)
    b = {x.key: x for x in cs}
    assert b["eps_big"].passed and b["eps_recent"].passed and b["accelerating"].passed and b["opm_rising"].passed
    assert b["both_accelerating"].passed and b["roe_superior"].passed and b["stability"].passed


# ---------------------------------------------------------------- each core rule, broken

def test_eps_under_25_percent_fails_and_a_turnaround_passes():
    assert by(company(eps_growth=[0.30] * 8 + [0.20]))["eps_latest"].passed is False
    c = company()
    c.eps_q["Sep 2025"], c.eps_q["Sep 2026"] = -2.0, 3.0
    assert by(c)["eps_latest"].passed is True and "a loss a year ago" in by(c)["eps_latest"].measured


def test_compared_with_the_same_quarter_last_year_not_the_previous_quarter():
    # a seasonal business: every September quarter is weaker than the June before it, yet up 40% on the last September
    c = company()
    c.eps_q["Jun 2026"] = c.eps_q["Sep 2026"] * 1.5
    b = by(c)
    assert b["eps_latest"].passed is True and b["eps_latest"].value == pytest.approx(0.60)


def test_a_one_off_gain_is_taken_out():
    ex = [0.0] * 12 + [0.40 * 10.5 * 1.3 * SHARES * 1.6]               # a large exceptional gain in the latest quarter
    c = company(exceptional=ex)
    b = by(c)
    assert b["eps_latest"].passed is True and b["excl_one_offs"].passed is False


def test_operating_profit_falling_fails():
    opm = [15] * 8 + [30, 18, 18, 19, 12]                               # the latest quarter's OPM well under a year ago
    b = by(company(opm=opm))
    assert b["operations"].passed is False and b["margin_steady"].passed is False and b["opm_rising"].passed is False


def test_a_margin_one_point_lower_is_rounding_two_points_is_deteriorating():
    assert by(company(opm=[15] * 8 + [20, 18, 18, 19, 19]))["margin_steady"].passed is True
    assert by(company(opm=[15] * 8 + [20, 18, 18, 19, 18]))["margin_steady"].passed is False


def test_pat_must_grow_at_least_as_much_as_sales():
    b = by(company(sales_growth=[0.25] * 8 + [0.80]))                  # sales +80%, PAT +60%
    assert b["pat_vs_sales"].passed is False


def test_sales_must_grow_too_waste_management():
    # "earnings accelerated from 25% to 75%, but the sales grew only 5%"
    b = by(company(eps_growth=[0.25, 0.3, 0.35, 0.4, 0.5, 0.55, 0.6, 0.7, 0.75], sales_growth=[0.05] * 9))
    assert b["eps_latest"].passed is True and b["sales_growth"].passed is False


def test_two_quarters_of_major_deceleration_fail_one_waits():
    two = by(company(eps_growth=[0.30, 0.35, 0.45, 0.50, 0.50, 0.50, 0.50, 0.15, 0.30]))   # 50% → 15%, then 30%
    assert two["decelerating"].passed is True and "the earlier quarter" in two["decelerating"].measured
    both = by(company(eps_growth=[0.30, 0.35, 0.45, 0.50, 0.50, 0.50, 0.50, 0.15, 0.10]))
    assert both["decelerating"].passed is False
    one = by(company(eps_growth=[0.30, 0.35, 0.45, 0.50, 0.50, 0.50, 0.50, 0.45, 0.15]))
    assert one["decelerating"].passed is True and "wait for the next" in one["decelerating"].measured
    # 128% → 63% is slower, but not under the 25% minimum: no major deceleration
    fast = by(company(eps_growth=[0.30, 0.35, 0.45, 0.50, 1.28, 0.74, 0.36, 0.67, 0.63]))
    assert "deceleration" not in fast["decelerating"].measured.split(";")[-1]


def test_the_industry_group_needs_another_strong_company():
    assert by(company(), peers(1))["group"].passed is True
    assert by(company(), peers(0))["group"].passed is False
    assert by(company(), R.group_check(company(), None, "industry", "Widgets"))["group"].passed is None


def test_annual_eps_must_rise_each_year_and_compound_25_percent():
    assert by(company(annual_eps=[20, 26, 33, 31, 55, 72]))["eps_each_year"].passed is False
    slow = by(company(annual_eps=[20, 22, 24, 27, 30, 33]))
    assert slow["eps_each_year"].passed is True and slow["annual_growth"].passed is False
    # a loss at the start, then a profit higher each year: a turnaround — no rate, but it counts (as a quarter's does)
    turn = by(company(annual_eps=[20, 26, -3, 10, 20, 30]))
    assert turn["annual_growth"].passed is True and turn["annual_growth"].value is None
    # a loss at the start, but not higher each year: no rate, and no turnaround to count
    assert by(company(annual_eps=[20, 26, -3, 10, 8, 30]))["annual_growth"].passed is None


def test_annual_years_must_be_consecutive():
    """A table that skips years (Mar 2017, then Mar 2024 …) must not be read as four years in a row."""
    c = company()
    c.a = D.Series(["Mar 2017", "Mar 2024", "Mar 2025", "Mar 2026"], {k: v[-4:] for k, v in c.a.lines.items()})
    c.eps_a = {y: c.a.get("EPS in Rs", y) for y in c.a.periods}
    cs = R.checks(c, peers(), AS_OF)
    each = next(x for x in cs if x.key == "eps_each_year")
    assert each.passed is None and "3 consecutive" in each.measured and not R.qualifies(cs)


def test_negative_equity_fails_return_on_equity_and_an_unjudged_rule_blocks_qualifying():
    neg = company(equity=[400.0, 480.0, 580.0, 700.0, -50.0, -40.0])
    b = by(neg)
    assert b["roe"].passed is False and "equity negative" in b["roe"].measured
    nobs = company()
    nobs.bs = D.Series([], {})                                          # no balance sheet: ROE cannot be judged
    cs = R.checks(nobs, peers(), AS_OF)
    assert next(x for x in cs if x.key == "roe").passed is None and not any(x.passed is False for x in cs if x.core)
    assert not R.qualifies(cs)


def test_return_on_equity_17_and_25_percent():
    # Mar 2026 profit 720 on equity averaging (860 + 1060) / 2 = 960: 75%
    assert by(company())["roe"].value == pytest.approx(720 / 960)
    low = by(company(equity=[4000, 4800, 5800, 7000, 8600, 10600]))      # 720 / 9600 = 7.5%
    assert low["roe"].passed is False and low["roe_superior"].passed is False


def test_results_out_of_date_fail():
    c = company()
    assert R.fresh(c, AS_OF).passed is True
    assert R.fresh(c, dt.date(2027, 6, 30)).passed is False


def test_a_company_qualifies_only_with_the_latest_quarter_judged():
    c = company()
    for q in QUARTERS[:9]:                                              # only 4 quarters left: no year-earlier quarter
        c.q.lines["Sales"][QUARTERS.index(q)] = None
        c.q.lines["Net Profit"][QUARTERS.index(q)] = None
    cs = R.checks(c, peers(), AS_OF)
    assert next(x for x in cs if x.key == "eps_latest").passed is None and not R.qualifies(cs)


def test_any_core_failure_blocks_qualifying_a_strengthener_does_not():
    assert R.qualifies(R.checks(company(), peers(), AS_OF))
    # a core rule fails (sales up 5%): not qualified
    assert not R.qualifies(R.checks(company(sales_growth=[0.25] * 8 + [0.05]), peers(), AS_OF))
    # the industry has no other strong company: not qualified
    assert not R.qualifies(R.checks(company(), peers(0), AS_OF))
    # the industry is not known: the group cannot be checked, and the company does not qualify on it
    c = company()
    assert not R.qualifies(R.checks(c, R.group_check(c, None, "industry", ""), AS_OF))
    # only a strengthener fails (EPS +30%, under the 40% of the biggest moves): still qualifies
    cs = R.checks(company(eps_growth=[0.30] * 9, sales_growth=[0.25] * 9), peers(), AS_OF)
    assert next(x for x in cs if x.key == "eps_big").passed is False and R.qualifies(cs)


# ---------------------------------------------------------------- §2 weeding out: growth dropping from its earlier rate

def years(*growth, start=100.0):
    """Six years of EPS whose last growth rates are the ones given (the years before grow 30%)."""
    eps = [start]
    for g in [0.30] * (5 - len(growth)) + list(growth):
        eps.append(eps[-1] * (1 + g))
    return eps


def test_annual_growth_dropping_to_half_its_earlier_rate_is_a_red_flag():
    slow = by(company(annual_eps=years(0.30, 0.30, 0.14)))["growth_slowing"]                 # the document's 30% → 10–15%
    assert slow.passed is False and slow.core and "half the earlier rate or less" in slow.measured
    assert slow.measured.startswith("EPS +30.0% a year from Mar 2023 to Mar 2025, then +14.0% in Mar 2026")
    assert by(company(annual_eps=years(0.30, 0.30, 0.16)))["growth_slowing"].passed is True  # 16% is more than half of 30%
    assert by(company(annual_eps=years(0.60, 0.60, 0.26)))["growth_slowing"].passed is True  # under half, but still a growth stock's 26%
    assert by(company(annual_eps=years(0.60, 0.60, 0.24)))["growth_slowing"].passed is False
    assert by(company(annual_eps=years(0.30, 0.30, -0.10)))["growth_slowing"].passed is False
    was_slow = by(company(annual_eps=years(0.20, 0.20, 0.05)))["growth_slowing"]             # never a growth stock's rate: nothing to drop from
    assert was_slow.passed is True and "under 25%" in was_slow.measured
    assert by(company(annual_eps=years(0.24, 0.24, 0.05)))["growth_slowing"].passed is True and \
        by(company(annual_eps=years(0.26, 0.26, 0.05)))["growth_slowing"].passed is False    # 25% is the growth stock's rate
    mixed = by(company(annual_eps=years(0.10, 0.60, 0.15)))["growth_slowing"]                # the earlier rate is the two years compounded: 32.7%
    assert mixed.passed is False and mixed.value == pytest.approx(0.15 - ((1.1 * 1.6) ** 0.5 - 1))


def test_growth_slowing_blocks_qualifying_and_is_not_judged_without_an_earlier_rate():
    c = company(annual_eps=[20.0, 26.0, 33.0, 50.0, 75.0, 86.0])                             # +50%, +50%, then +14.7%: still 37.6% a year
    b = by(c)
    assert b["annual_growth"].passed is True and b["eps_each_year"].passed is True and b["growth_slowing"].passed is False
    assert not R.qualifies(R.checks(c, peers(), AS_OF))
    loss = company(annual_eps=[20.0, 26.0, -5.0, 10.0, 20.0, 30.0])                          # a loss three years ago: no earlier rate
    assert by(loss)["growth_slowing"].passed is None and "a loss in Mar 2023" in by(loss)["growth_slowing"].measured
    assert R.qualifies(R.checks(loss, peers(), AS_OF))                                        # a rule that is not a gate does not block
    short = company()
    short.a = D.Series(YEARS[-3:], {k: v[-3:] for k, v in short.a.lines.items()})
    short.eps_a = {y: short.a.get("EPS in Rs", y) for y in YEARS[-3:]}
    assert by(short)["growth_slowing"].passed is None


# ---------------------------------------------------------------- §2 the market cycle: growth, cyclical, turnaround

def test_a_company_is_a_growth_stock_a_cyclical_a_turnaround_or_other():
    g = company()
    assert R.kind(g) == R.GROWTH_STOCK and by(g)["growth_stock"].passed is True and by(g)["growth_stock"].core is False
    for broad, industry in (("Ferrous Metals", "Iron & Steel"), ("Chemicals & Petrochemicals", "Specialty Chemicals"),
                            ("Paper, Forest & Jute Products", "Paper & Paper Products"), ("Industrial Products", "Rubber"),
                            ("Auto Components", "Tyres & Rubber Products"), ("Automobiles", "2/3 Wheelers"),
                            ("Industrial Manufacturing", "Industrial Products"), ("Industrial Products", "Iron & Steel Products"),
                            ("Industrial Products", "Compressors, Pumps & Diesel Engines")):
        c = company()
        c.broad_industry, c.industry = broad, industry
        assert R.kind(c) == R.CYCLICAL and by(c)["growth_stock"].passed is False and industry in by(c)["growth_stock"].measured, industry
    for broad, industry in (("Industrial Products", "Cables - Electricals"), ("Pharmaceuticals & Biotechnology", "Pharmaceuticals")):
        c = company()
        c.broad_industry, c.industry = broad, industry
        assert R.kind(c) == R.GROWTH_STOCK
    t = company()
    t.eps_q["Sep 2025"], t.eps_q["Sep 2026"] = -2.0, 3.0                                     # the latest quarter: a loss a year ago
    assert R.kind(t) == R.TURNAROUND_STOCK and R.turnaround(t) == "a loss in Sep 2025, a profit in Sep 2026"
    assert by(t)["growth_stock"].passed is False and "a turnaround" in by(t)["growth_stock"].measured
    ta = company(annual_eps=[20.0, 26.0, 5.0, -4.0, 10.0, 30.0])                             # a loss two years before the latest year
    assert R.kind(ta) == R.TURNAROUND_STOCK and R.turnaround(ta) == "a loss in Mar 2024, a profit in Mar 2026"
    still = company(annual_eps=[20.0, 26.0, 5.0, 4.0, 3.0, -2.0])                            # a loss now is not a turnaround
    assert R.turnaround(still) == "" and R.kind(still) == R.OTHER
    again = company(annual_eps=[20.0, 26.0, 5.0, -4.0, 10.0, -3.0])                          # a loss before and a loss now: not one either
    assert R.turnaround(again) == ""
    ta.broad_industry = "Automobiles"
    assert R.kind(ta) == R.CYCLICAL                                                           # a cyclical first
    o = company(annual_eps=[20.0, 26.0, 33.0, 36.0, 40.0, 44.0])                             # 10% a year: not a growth stock
    assert R.kind(o) == R.OTHER and by(o)["growth_stock"].passed is False and "under the 25%" in by(o)["growth_stock"].measured
    edge = company(annual_eps=[20.0, 26.0, 64.0, 80.0, 100.0, 125.0])                        # exactly 25% a year
    assert R.kind(edge) == R.GROWTH_STOCK
    short = company()
    short.a = D.Series(YEARS[-3:], {k: v[-3:] for k, v in short.a.lines.items()})
    short.eps_a = {y: short.a.get("EPS in Rs", y) for y in YEARS[-3:]}
    assert R.kind(short) == R.OTHER and by(short)["growth_stock"].passed is None
    assert R.qualifies(R.checks(company(), peers(), AS_OF)) and "growth_stock" not in R.GATE


def test_the_first_hint_of_an_earnings_slowdown():
    assert R.slowdown_hint(company()) == ""                                                   # growth higher every quarter
    c = company(eps_growth=[0.30, 0.32, 0.35, 0.38, 0.40, 0.60, 0.50, 0.70, 0.45])           # below the quarter before and the average of 3
    assert R.slowdown_hint(c) == "Sep 2026 EPS growth +45.0%, below +70.0% the quarter before and the +60.0% average of the 3 before"
    assert R.slowdown_hint(company(eps_growth=[0.30] * 5 + [0.20, 0.30, 0.70, 0.45])) == ""  # below the quarter before, above the average (40%)
    assert R.slowdown_hint(company(eps_growth=[0.30] * 5 + [0.60, 0.80, 0.40, 0.45])) == ""  # below the average (60%), above the quarter before
    down = company(eps_growth=[0.30] * 8 + [-0.10])
    assert R.slowdown_hint(down) == "Sep 2026 EPS -10.0% on a year earlier"
    loss = company()
    loss.eps_q["Sep 2026"] = -1.0
    assert "a year earlier" in R.slowdown_hint(loss)
    turn = company()
    turn.eps_q["Sep 2025"], turn.eps_q["Sep 2026"] = -2.0, 3.0
    assert R.slowdown_hint(turn) == ""


def test_a_young_stock_is_listed_within_two_bull_markets():
    c = company()
    assert R.young(c, AS_OF) is None
    c.listed = dt.date(2018, 12, 10)
    assert R.young(c, AS_OF) is True                                                          # 8 years less a day
    c.listed = dt.date(2018, 12, 1)
    assert R.young(c, AS_OF) is False
    assert K.YOUNG_CYCLES * K.BULL_YEARS[1] == 8


def series(points, start=dt.date(2020, 1, 1)):
    """Daily closes through the given (days from the start, close) points, a straight line between them."""
    out = {}
    for (d0, x0), (d1, x1) in zip(points, points[1:]):
        for d in range(d0, d1 + 1):
            out[(start + dt.timedelta(days=d)).isoformat()] = x0 + (x1 - x0) * (d - d0) / (d1 - d0)
    return out


def test_the_market_cycle_dates_bear_markets_and_the_advance():
    day = lambda n: (dt.date(2020, 1, 1) + dt.timedelta(days=n)).isoformat()                  # noqa: E731
    # up to 200; a 25% bear market to 150; up to 300; a 12% fall to 264; up to 310
    cl = series([(0, 100.0), (400, 200.0), (500, 150.0), (1500, 300.0), (1600, 264.0), (2000, 310.0)])
    cy = R.market_cycle(cl, dt.date(2020, 1, 1) + dt.timedelta(days=2000))
    assert [(b["high"], b["low"], round(b["fall"], 4)) for b in cy["bears"]] == [(day(400), day(500), 0.25)]
    assert cy["bears"][0]["bull_years"] is None                                               # the advance before it began before the history
    assert cy["in_bear"] is False and cy["bull_from"] == day(500) and cy["bull_years"] == pytest.approx(1500 / 365.25)
    assert [(f["high"], f["low"], round(f["fall"], 4)) for f in cy["falls"]] == [(day(400), day(500), 0.25), (day(1500), day(1600), 0.12)]
    assert cy["last_fall"]["low"] == day(1600) and cy["since_last_low"] == pytest.approx(310 / 264 - 1)
    assert cy["since_last_low_years"] == pytest.approx(400 / 365.25) and cy["high"] == day(2000) and cy["below_high"] == pytest.approx(0)
    mid = R.market_cycle(cl, dt.date(2020, 1, 1) + dt.timedelta(days=480))                    # 200 → 160: just 20% down
    assert mid["in_bear"] is True and mid["bull_from"] is None and mid["bull_years"] is None and mid["below_high"] == pytest.approx(0.20)
    assert R.market_cycle(cl, dt.date(2020, 1, 1) + dt.timedelta(days=479))["in_bear"] is False   # 19.5% down: not yet
    early = R.market_cycle(cl, dt.date(2020, 1, 1) + dt.timedelta(days=300))                  # no bear market on file yet
    assert early["bears"] == [] and early["bull_from"] is None and early["falls"] == [] and early["history_years"] == pytest.approx(300 / 365.25)
    two = series([(0, 100.0), (100, 70.0), (300, 140.0), (400, 100.0), (700, 150.0)])         # two bear markets, a bull of 200 days between
    cy2 = R.market_cycle(two, dt.date(2020, 1, 1) + dt.timedelta(days=700))
    assert len(cy2["bears"]) == 2 and cy2["bears"][1]["bull_years"] == pytest.approx(200 / 365.25) and cy2["bull_from"] == day(400)
    in2 = R.market_cycle(two, dt.date(2020, 1, 1) + dt.timedelta(days=390))                   # inside the second bear market
    assert in2["in_bear"] is True and in2["bull_from"] is None and in2["bull_years"] is None and len(in2["bears"]) == 2
    assert R.market_cycle({}, AS_OF) is None


def test_the_market_cycle_in_words():
    import scan as S
    lo, hi = K.BULL_YEARS
    base = {"from": "2020-01-01", "to": "2026-12-08", "history_years": 6.9, "bears": [{"high": "2020-01-17", "low": "2020-03-23", "fall": 0.383}],
            "falls": [{"high": "2020-01-17", "low": "2020-03-23", "fall": 0.383}, {"high": "2024-09-26", "low": "2025-02-28", "fall": 0.188}],
            "in_bear": False, "high": "2024-09-26", "below_high": 0.009, "bull_from": "2020-03-23", "bull_years": 6.7,
            "since_last_low_years": 1.8, "since_last_low": 0.222}
    base["last_fall"] = base["falls"][-1]
    w = " ".join(S.cycle_words(base))
    assert "began at the low of 2020-03-23: 6.7 years ago** — longer than the 2–4 years" in w and "down 38.3%" in w
    assert "stopped short of a bear market:** 2024-09-26 → 2025-02-28, down 18.8%." in w and "up 22.2% in 1.8 years" in w
    assert "within the 2–4 years" in " ".join(S.cycle_words({**base, "bull_years": float(hi)})) and \
        "within the 2–4 years" in " ".join(S.cycle_words({**base, "bull_years": float(lo)}))
    assert "its initial phase" in " ".join(S.cycle_words({**base, "bull_years": lo - 0.1}))
    assert "The index is in a bear market**: 21.0% below its high of 2020-01-17" in " ".join(S.cycle_words({**base, "in_bear": True, "below_high": 0.21}))
    assert "at least 6.9 years old" in " ".join(S.cycle_words({**base, "bears": [], "bull_from": None, "bull_years": None}))
    assert "stopped short" not in " ".join(S.cycle_words({**base, "falls": base["falls"][:1], "last_fall": base["falls"][0]}))
    assert S.cycle_words(None) == ["No index history on file to date the market's cycle from."]


# ---------------------------------------------------------------- §2 the P/E: shown, never a rule

def priced(c, now=1000.0, then=500.0):
    c.closes = [("2025-12-07", then * 0.9), ("2025-12-08", then), ("2025-12-09", then * 3), ("2026-12-08", now), ("2026-12-10", now * 3)]
    return c


def test_the_pe_is_the_last_close_over_four_quarters_of_eps():
    c = priced(company())
    four = sum(c.eps_q[q] for q in QUARTERS[-4:])
    x = R.pe(c, AS_OF)                                                                        # 9 December: the close of the 8th
    assert x["price_day"] == "2026-12-08" and x["price"] == 1000.0 and x["eps_4q"] == pytest.approx(four) and x["pe"] == pytest.approx(1000 / four)
    assert x["pe_year_ago"] == pytest.approx(500 / sum(c.eps_q[q] for q in QUARTERS[-8:-4])) and x["why"] == ""
    assert R.eps_4q(c, "Sep 2026")[0] == pytest.approx(four) and R.eps_4q(c, "Mar 2024") == (None, None)   # only two quarters before it
    assert R.pe(company(), AS_OF)["pe"] is None and R.pe(company(), AS_OF)["why"] == "no price on file"
    assert D.close_on(c, dt.date(2026, 12, 8)) == ("2026-12-08", 1000.0) and D.close_on(c, dt.date(2026, 12, 7)) == ("2025-12-09", 1500.0)
    assert D.close_on(c, dt.date(2025, 12, 6)) is None
    assert R.pe(c, dt.date(2026, 12, 9))["pe_year_ago"] == R.pe(c, dt.date(2026, 12, 8))["pe_year_ago"]      # a year before the last close, whatever the day of the run
    c.late_action = "2026-11-30"
    assert R.pe(c, AS_OF)["pe"] is None and R.pe(c, AS_OF)["pe_year_ago"] is None and "2026-11-30" in R.pe(c, AS_OF)["why"]


def test_the_pe_leaves_one_offs_out_and_has_none_on_a_loss_or_a_gap():
    c = priced(company(exceptional=[0.0] * 12 + [40.0]))                                      # ₹40 crore of the latest quarter's profit is a one-off
    reported = sum(c.eps_q[q] for q in QUARTERS[-4:])
    x = R.pe(c, AS_OF)
    assert x["eps_4q_reported"] == pytest.approx(reported) and x["eps_4q"] == pytest.approx(reported - 40.0 / SHARES)
    assert x["pe"] == pytest.approx(1000 / (reported - 4.0))
    assert R.eps_without_one_offs(c, "Jun 2026") == c.eps_q["Jun 2026"]
    loss = priced(company())
    for q in QUARTERS[-4:]:
        loss.eps_q[q] = -1.0
    x = R.pe(loss, AS_OF)
    assert x["pe"] is None and x["why"] == "a loss over the four quarters to Sep 2026 (EPS ₹-4.00)" and x["pe_year_ago"] is not None
    gap = priced(company())
    gap.q = D.Series([q for q in QUARTERS if q != "Mar 2026"], {k: [v for q, v in zip(QUARTERS, vs) if q != "Mar 2026"] for k, vs in gap.q.lines.items()})
    assert R.pe(gap, AS_OF)["pe"] is None and R.pe(gap, AS_OF)["why"] == "under four consecutive quarters of EPS on file"
    lost_then = priced(company())
    for q in QUARTERS[-8:-4]:
        lost_then.eps_q[q] = -1.0
    assert R.pe(lost_then, AS_OF)["pe_year_ago"] is None


def test_the_pe_against_the_documents_ranges():
    assert [R.pe_band(x) for x in (24.99, 25, 50, 50.01, 59.99, 60, 115, 115.01, None)] == \
        ["under 25", "25–50", "25–50", "50–60", "50–60", "60–115", "60–115", "over 115", "none"]
    assert K.PE_BEGIN == (25, 50) and K.PE_EXPANDED == (60, 115)


def test_the_pe_never_decides_and_the_record_marks_its_wrong_uses():
    import scan as S
    dear = priced(company(), now=100000.0)                                                    # thousands of times earnings
    r = S.judge(dear, peers(), AS_OF)
    assert r["qualifies"] and r["pe"] > 1000 and r["pe_band"] == "over 115" and not r["pe_low_justified"]
    assert not any(x["key"].startswith("pe") for x in r["checks"])                           # no rule reads it
    assert r["kind"] == R.GROWTH_STOCK and r["profits_rising"] and not r["cyclical_slowdown"] and r["young"] is None
    slow = S.judge(priced(company(annual_eps=years(0.30, 0.30, 0.14)), now=200.0), peers(), AS_OF)     # cheap, and annual growth slowing
    assert slow["pe"] < 25 and slow["growth_slowing"] and slow["pe_low_justified"]
    assert slow["annual_earlier"] == pytest.approx(0.30) and slow["annual_latest"] == pytest.approx(0.14)
    cheap = S.judge(priced(company(), now=200.0), peers(), AS_OF)                             # cheap, with nothing decelerating
    assert cheap["pe"] < 25 and not cheap["pe_low_justified"]
    lower = S.judge(priced(company(eps_growth=[0.30] * 5 + [0.60, 0.60, 0.10, 0.10]), now=3000.0, then=2900.0), peers(), AS_OF)
    assert lower["pe"] > 25 and lower["pe"] < lower["pe_year_ago"] and "decelerating" in lower["failed_core"] and lower["pe_low_justified"]
    cyc = company(eps_growth=[0.30, 0.32, 0.35, 0.38, 0.40, 0.60, 0.50, 0.70, 0.45])
    cyc.broad_industry = "Automobiles"
    assert S.judge(priced(cyc), peers(), AS_OF)["cyclical_slowdown"] is True
    assert S.judge(priced(company(eps_growth=[0.30, 0.32, 0.35, 0.38, 0.40, 0.60, 0.50, 0.70, 0.45])), peers(), AS_OF)["cyclical_slowdown"] is False
    fall = S.judge(priced(company(eps_growth=[0.30] * 6 + [-0.05, 0.30, 0.30])), peers(), AS_OF)
    assert fall["profits_rising"] is False                                                    # one of the four quarters was down


def test_the_lowest_pe_of_an_industry_group():
    import scan as S
    mk = lambda sym, ind, pe: {"symbol": sym, "industry": ind, "pe": pe, "pe_lowest_in_group": False, "pe_group_n": 0, "pe_group_median": None}   # noqa: E731
    rs = [mk("A", "Cement", 30.0), mk("B", "Cement", 12.0), mk("C", "Cement", 40.0), mk("D", "Cement", None),
          mk("E", "Sugar", 8.0), mk("F", "Sugar", 9.0), mk("G", "", 1.0), mk("H", "Tea", 5.0), mk("I", "Tea", 5.0), mk("J", "Tea", 7.0)]
    S.mark_lowest_pe(rs)
    by_s = {r["symbol"]: r for r in rs}
    assert [s for s, r in by_s.items() if r["pe_lowest_in_group"]] == ["B", "H"]              # Sugar has only two with a P/E; a tie goes by symbol
    assert by_s["A"]["pe_group_n"] == 3 and by_s["A"]["pe_group_median"] == 30.0 and by_s["D"]["pe_group_n"] == 0 and by_s["E"]["pe_group_median"] is None
    assert K.PE_GROUP_MIN == 3


# ---------------------------------------------------------------- strengtheners

def test_dilution_without_a_drastic_eps_rise():
    sh = [SHARES] * 9 + [SHARES * 1.2] * 4                              # 20% more shares from Dec 2025
    b = by(company(eps_growth=[0.30] * 8 + [0.10], shares=sh))
    assert b["no_dilution"].passed is False and b["no_dilution"].value == pytest.approx(0.20)
    assert by(company(shares=sh))["no_dilution"].passed is True           # EPS still +60%: drastic enough


def test_acceleration_and_both_accelerating():
    flat = by(company(eps_growth=[0.40] * 9, sales_growth=[0.30] * 9))
    assert flat["accelerating"].passed is False and flat["both_accelerating"].passed is False
    jump = by(company(eps_growth=[0.15] * 8 + [0.45]))                  # "a company growing at 15% suddenly … 40-50%"
    assert jump["accelerating"].passed is True


def test_stability_of_annual_earnings():
    assert by(company(annual_eps=[20, 26, 33, 42, 55, 72]))["stability"].passed is True
    assert by(company(annual_eps=[20, 26, 20, 60, 61, 120]))["stability"].passed is False


# ---------------------------------------------------------------- the data

def test_eps_is_restated_across_a_split_the_source_missed(monkeypatch):
    c = company()
    # the source gives pre-split EPS for the quarters before a 1:1 bonus of 2025-11-15 (twice the shares after it)
    for i, q in enumerate(QUARTERS):
        if D.period_end(q) < dt.date(2025, 11, 15):
            c.q.lines["EPS in Rs"][i] *= 2
    monkeypatch.setattr(D, "_all_actions", lambda: {"TEST": [{"ex_date": "2025-11-15", "kind": "bonus", "factor": "0.5"}]})
    eps = D.restate_eps(c, c.q, "quarterly")
    assert eps["Sep 2025"] == pytest.approx(c.q.get("EPS in Rs", "Sep 2025") / 2) and eps["Sep 2026"] == c.q.get("EPS in Rs", "Sep 2026")
    assert c.restated and "divided by 2" in c.restated[0]
    # a source that already restated: no change
    c2 = company()
    assert D.restate_eps(c2, c2.q, "quarterly") == {q: c2.q.get("EPS in Rs", q) for q in QUARTERS} and not c2.restated


def test_a_lenders_lines_are_read_as_sales_and_operating_profit():
    c = company(lender=True)
    assert "Revenue" in c.q.lines and c.q.get("Sales", "Sep 2026") == c.q.get("Revenue", "Sep 2026")
    assert R.qualifies(R.checks(c, peers(), AS_OF))


def test_the_stored_wide_files_are_read(tmp_path):
    p = tmp_path / "X.csv"
    p.write_text(",parent_line_item,Jun 2026,Sep 2026\nNet Profit,,10.0,12.0\nEPS in Rs,,1.0,1.2\n"
                 "Exceptional items AT,Net Profit,0.0,2.0\nProfit for EPS,Net Profit,10.0,12.0\n")
    cols, lines = D.read_wide(p)
    assert cols == ["Jun 2026", "Sep 2026"] and lines["Net Profit › Exceptional items AT"] == [0.0, 2.0]
    s = D.Series(cols, lines)
    c = D.Company("X")
    assert c.profit_excl_exceptional(s, "Sep 2026") == 10.0


def _fetcher():
    path = D.INDIA / "QuarterlyResults" / "fetch_financials.py"
    spec = importlib.util.spec_from_file_location("fetch_financials", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


PAGE = """<html><section id="quarters" class="card"><table><thead><tr><th class="text"></th><th>Jun 2026</th><th>Sep 2026</th>
</tr></thead><tbody><tr class="stripe"><td class="text"><button onclick="Company.showSchedule('Sales', 'quarters', this)">
Sales&nbsp;<span>+</span></button></td><td>1,200</td><td>1,350</td></tr><tr><td class="text">OPM %</td><td>14%</td><td>16%</td></tr>
<tr><td class="text">EPS in Rs</td><td>4.20</td><td>-0.50</td></tr></tbody></table></section>
<section id="profit-loss"><table><tr><th></th><th>Mar 2025</th><th>Mar 2026</th><th>TTM</th></tr>
<tr><td class="text">Sales</td><td>4,000</td><td>5,000</td><td>5,400</td></tr></table></section>
<p><a href="/market/IN07/IN0702/" target="_blank" title="Broad Industry">Aerospace &amp; Defense</a>
<a href="/market/IN07/IN0702/IN070201001/" target="_blank" title="Industry">Defence Electronics</a></p></html>"""


def test_the_fetcher_reads_the_page_tables_and_the_industry():
    F = _fetcher()
    cols, data = F.parse_section(PAGE, "quarters")
    assert cols == ["Jun 2026", "Sep 2026"] and data["Sales"] == [1200.0, 1350.0] and data["OPM %"] == [14.0, 16.0]
    assert data["EPS in Rs"] == [4.2, -0.5]
    cols, data = F.parse_section(PAGE, "profit-loss")
    assert cols == ["Mar 2025", "Mar 2026"] and data["Sales"] == [4000.0, 5000.0]          # the TTM column is left out
    assert F.industry(PAGE) == {"broad_industry": "Aerospace & Defense", "broad_industry_code": "IN0702",
                                "industry": "Defence Electronics", "industry_code": "IN070201001"}
    assert F.last_result(F.parse_section(PAGE, "quarters")) == dt.date(2026, 9, 30)


def test_the_fetcher_takes_the_industry_from_the_standalone_page_when_the_consolidated_is_a_stub(monkeypatch, tmp_path):
    F = _fetcher()
    stub = PAGE.replace('title="Broad Industry"', 'title="x"').replace('title="Industry"', 'title="y"')
    for name in ("OUT_Q", "OUT_PL", "OUT_BS"):                          # write nothing into the real store
        monkeypatch.setattr(F, name, tmp_path / name)
    monkeypatch.setattr(F, "get", lambda url, json_endpoint=False: (404, None))       # no network
    monkeypatch.setattr(F, "page_for", lambda sym: {"consolidated": stub, "standalone": PAGE})
    rec = F.one("TEST")
    assert rec["industry"] == "Defence Electronics" and rec["broad_industry"] == "Aerospace & Defense"
    monkeypatch.setattr(F, "page_for", lambda sym: {"consolidated": stub})            # no standalone page read …
    monkeypatch.setattr(F, "get", lambda url, json_endpoint=False: (200, PAGE) if url.endswith("/TEST/") else (404, None))
    assert F.one("TEST")["industry"] == "Defence Electronics"                         # … so it is read for the industry


def test_the_fetcher_prefers_the_view_with_the_newest_results():
    F = _fetcher()
    old = PAGE.replace("Jun 2026", "Dec 2023").replace("Sep 2026", "Mar 2024")
    view, (cols, _) = F.pick({"consolidated": old, "standalone": PAGE}, "quarters")
    assert view == "standalone" and cols[-1] == "Sep 2026"
    view, _ = F.pick({"consolidated": PAGE, "standalone": PAGE}, "quarters")
    assert view == "consolidated"


# ---------------------------------------------------------------- the evaluation's own checks

def _ev():
    import evaluate as EV                                                       # noqa: PLC0415
    return EV


def test_eval_finds_a_margin_row_shifted_by_a_period():
    EV = _ev()
    c = company()
    assert EV.e3_margin(c) == []
    # margins rising 5 points a step, and the OPM row moved one quarter to the left (each under the quarter before)
    c.q.lines["Operating Profit"] = [s * o / 100 for s, o in zip(c.q.row("Sales"), [15, 15, 15, 15, 20, 20, 20, 25, 25, 30, 30, 35, 40])]
    c.q.lines["OPM %"] = [15, 15, 15, 20, 20, 20, 25, 25, 30, 30, 35, 40, None]
    assert EV.e3_margin(c)


def test_eval_checks_each_figure_against_the_sources_own_growth_line():
    EV = _ev()
    c = company()
    np_ = c.q.row("Net Profit")
    yoy = [None] * 4 + [round((np_[i] / np_[i - 4] - 1) * 100) for i in range(4, 13)]
    c.q.lines["Net Profit › YOY Profit Growth %"] = yoy
    n, bad = EV.e4_periods(c)
    assert n == 9 and bad == []
    c.q.lines["Net Profit"] = np_[1:] + [np_[-1] * 1.1]                       # the profits shifted a quarter
    c.q.lines.pop("Net Profit › Profit for PE", None)
    assert EV.e4_periods(c)[1]


def test_eval_finds_a_jump_in_the_share_count(monkeypatch):
    EV = _ev()
    assert EV.e6_shares(company()) == ([], [])
    c = company(shares=[SHARES] * 8 + [SHARES * 2] * 5)
    c.q.lines["EPS in Rs"] = [p / s for p, s in zip(c.q.row("Net Profit › Profit for EPS"), [SHARES] * 8 + [SHARES * 2] * 5)]
    c.eps_q = {q: c.q.get("EPS in Rs", q) for q in QUARTERS}
    monkeypatch.setattr(D, "_listed", lambda: {})
    monkeypatch.setattr(D, "_all_actions", lambda: {})
    hard, issued = EV.e6_shares(c)                           # no split or bonus: shares issued, EPS as reported
    assert not hard and any("Jun 2025 → Sep 2025" in b for b in issued)
    monkeypatch.setattr(D, "_all_actions", lambda: {"TEST": [{"ex_date": "2025-08-01", "kind": "bonus", "factor": "0.5"}]})
    hard, issued = EV.e6_shares(c)                           # a bonus the restatement missed
    assert hard and "split/bonus" in hard[0] and not issued


def test_eps_from_before_the_listing_is_put_on_the_listed_share_count(monkeypatch):
    """A demerged business reports its pre-listing quarters on a shell's few shares: EPS 100x the listed one."""
    shares = [0.1] * 6 + [SHARES] * 7                        # listed in Mar 2025
    c = company()
    eps = [p / s for p, s in zip(c.q.row("Net Profit › Profit for EPS"), shares)]
    c.q.lines["EPS in Rs"] = eps
    monkeypatch.setattr(D, "_all_actions", lambda: {})
    monkeypatch.setattr(D, "_listed", lambda: {"TEST": dt.date(2025, 2, 10)})
    out = D.restate_eps(c, c.q, "quarterly")
    assert out["Dec 2024"] == pytest.approx(eps[5] / 100) and out["Mar 2025"] == pytest.approx(eps[6])
    assert c.restated and "listing on 2025-02-10" in c.restated[0]
    # an IPO's fresh issue (1.4x) is real dilution: left alone
    c2 = company(shares=[SHARES] * 6 + [SHARES * 1.4] * 7)
    c2.q.lines["EPS in Rs"] = [p / s for p, s in zip(c2.q.row("Net Profit › Profit for EPS"), [SHARES] * 6 + [SHARES * 1.4] * 7)]
    before = dict(zip(QUARTERS, c2.q.lines["EPS in Rs"]))
    assert D.restate_eps(c2, c2.q, "quarterly") == before and not c2.restated
    # the first two listed quarters disagree (a slip in the source's profit for EPS): the listed count is not
    # borne out, nothing is restated
    c4 = company()
    c4.q.lines["EPS in Rs"] = list(eps)
    c4.q.lines["EPS in Rs"][6] = eps[6] / 30
    assert D.restate_eps(c4, c4.q, "quarterly")["Dec 2024"] == pytest.approx(eps[5]) and not c4.restated
    monkeypatch.setattr(D, "_listed", lambda: {"TEST": dt.date(2001, 1, 1)})          # listed long ago: nothing to do
    c3 = company()
    c3.q.lines["EPS in Rs"] = eps
    assert D.restate_eps(c3, c3.q, "quarterly")["Dec 2024"] == pytest.approx(eps[5])


def test_eval_re_works_a_qualifier_from_the_raw_lines():
    EV = _ev()
    assert EV.e9_recheck(company()) == []
    weak = company(eps_growth=[0.30, 0.32, 0.35, 0.38, 0.40, 0.45, 0.50, 0.55, 0.10])
    assert any("Sep 2026 EPS" in w for w in EV.e9_recheck(weak))
    flat = company(annual_eps=[20.0, 26.0, 33.0, 32.0, 55.0, 72.0])
    assert any("annual EPS" in w for w in EV.e9_recheck(flat))
    poor = company(equity=[4000.0, 4800.0, 5800.0, 7000.0, 8600.0, 10600.0])
    assert any("return on equity" in w for w in EV.e9_recheck(poor))
    slowed = company(annual_eps=[20.0, 26.0, 33.0, 50.0, 75.0, 86.0])                        # +50%, +50%, then +14.7%
    assert any("growth dropped" in w for w in EV.e9_recheck(slowed)) and not any("growth dropped" in w for w in EV.e9_recheck(company()))


def test_eval_re_works_the_pe_and_the_kind():
    import scan as S
    EV = _ev()
    c = priced(company(exceptional=[0.0] * 12 + [40.0]))
    r = S.judge(c, peers(), AS_OF)
    rows = [{"date": d, "close": str(x)} for d, x in c.closes]
    assert EV.e10_pe(c, r, rows) == []
    assert len(EV.e10_pe(c, {**r, "pe": r["pe"] * 1.01}, rows)) == 1                          # a P/E one percent off
    assert len(EV.e10_pe(c, {**r, "pe": 1000.0 / r["eps_4q_reported"]}, rows)) == 1           # … or worked with the one-off left in
    assert len(EV.e10_pe(c, r, [x for x in rows if x["date"] != "2026-12-08"])) == 1          # … or from another day's close
    assert EV.e10_pe(c, {**r, "pe": None}, rows) == []
    steel = {"broad_industry": "Ferrous Metals", "industry": "Iron & Steel"}
    assert EV.e10_kind(steel, {"kind": "cyclical"}) == [] and len(EV.e10_kind(steel, {"kind": "growth"})) == 1
    assert EV.e10_kind({"broad_industry": "Banks", "industry": "Private Sector Bank"}, {"kind": "other"}) == []
    assert len(EV.e10_kind({"broad_industry": "Banks", "industry": "Private Sector Bank"}, {"kind": "cyclical"})) == 1


def test_eval_adds_four_quarters_to_the_year():
    EV = _ev()
    c = company()
    fy = ["Jun 2025", "Sep 2025", "Dec 2025", "Mar 2026"]
    for line in ("Sales", "Net Profit"):
        c.a.lines[line][-1] = sum(c.q.get(line, q) for q in fy)
    c.a.lines["EPS in Rs"][-1] = sum(c.eps_q[q] for q in fy)
    c.eps_a = {y: c.a.get("EPS in Rs", y) for y in YEARS}
    assert EV.e5_four_quarters(c) == ("Mar 2026", [])
    c.a.lines["Sales"][-1] *= 1.2
    y, bad = EV.e5_four_quarters(c)
    assert y == "Mar 2026" and bad and bad[0].startswith("sales")


def test_the_fetcher_finds_a_renamed_company_by_its_bse_code(monkeypatch):
    F = _fetcher()
    calls = []

    def fake_get(url, json_endpoint=False):
        calls.append(url)
        if "/api/company/search/" in url:
            assert "q=540133" in url
            return 200, '[{"id": 1273517, "name": "ICICI Life Insurance Ltd", "url": "/company/ICICILIFE/"}, {"id": null, "name": "Search everywhere"}]'
        if "/company/ICICILIFE/" in url:
            return 200, PAGE
        return 404, None
    monkeypatch.setattr(F, "get", fake_get)
    monkeypatch.setitem(F.BSE_CODE, "ICICIPRULI", "540133")
    pages = F.page_for("ICICIPRULI")
    assert pages.get("renamed") == "ICICILIFE" and "consolidated" in pages
    monkeypatch.setitem(F.BSE_CODE, "GONE", "")
    assert F.page_for("GONE") == {}                       # no BSE code: no search, no page
