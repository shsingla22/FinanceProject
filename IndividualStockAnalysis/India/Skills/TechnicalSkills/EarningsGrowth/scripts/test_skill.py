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
