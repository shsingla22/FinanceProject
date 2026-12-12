"""Offline tests of the TechnicalAnalysis skill: the two skills loaded side by side; when a result could first be
traded on; the price's move on it; the earnings as they were known on a day (no later result used); each connection
between a pattern and the earnings; the counting of the studies; the dating of results from NSE's filings; and one run
end to end, checked against the two skills' own verdicts.

  python3 -m pytest -q test_skill.py
"""
from __future__ import annotations

import datetime as dt
import importlib.util
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import connect as CN                                  # noqa: E402
import cycles as CY                                   # noqa: E402
import focus as FO                                    # noqa: E402
import rating as RT                                   # noqa: E402
import results as RS                                  # noqa: E402
import settings as T                                  # noqa: E402
import studies as ST                                  # noqa: E402
from skills import CP, EG, INDIA, load                # noqa: E402

load()


def _module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


with EG:                                              # the EarningsGrowth skill's own test company
    EGT = _module("eg_test_skill", EG.dir / "test_skill.py")
FD = _module("fetch_result_dates", INDIA / "QuarterlyResults" / "fetch_result_dates.py")
QUARTERS = EGT.QUARTERS                               # Sep 2023 … Sep 2026


def company(**kw):
    with EG:
        return EGT.company(**kw)


def sessions(n: int, start=dt.date(2024, 7, 8)) -> list[str]:
    out, d = [], start
    while len(out) < n:
        if d.weekday() < 5:
            out.append(d.isoformat())
        d += dt.timedelta(days=1)
    return out


def bars(closes, vols=None, opens=None):
    c = np.array(closes, dtype=float)
    o = np.array(opens, dtype=float) if opens is not None else np.concatenate([[c[0]], c[:-1]])
    v = np.array(vols, dtype=float) if vols is not None else np.full(len(c), 1000.0)
    with CP:
        return CP.D.Bars("TEST", sessions(len(c)), o, np.maximum(o, c), np.minimum(o, c), c, v)


# ---------------------------------------------------------------- the two skills, side by side

def test_the_two_skills_keep_their_own_modules():
    assert CP.K is not EG.K and CP.D is not EG.D and CP.R is not EG.R
    assert hasattr(CP.K, "ANALYSIS_DAYS") and not hasattr(EG.K, "ANALYSIS_DAYS")
    assert hasattr(EG.K, "EPS_MIN_GROWTH") and not hasattr(CP.K, "EPS_MIN_GROWTH")
    with CP:
        import config
        assert config is CP.K
    with EG:
        import config
        assert config is EG.K
        with CP:                                      # nested: back to the outer skill's on leaving
            assert sys.modules["config"] is CP.K
        assert sys.modules["config"] is EG.K
    assert "config" not in sys.modules or sys.modules["config"] not in (CP.K, EG.K)


def test_a_skill_leaves_this_skills_modules_alone():
    with CP:
        assert sys.modules["settings"] is T and sys.modules["results"] is RS


# ---------------------------------------------------------------- when a result could first be traded on

DAYS = ["2026-11-10", "2026-11-11", "2026-11-12", "2026-11-13", "2026-11-16"]


@pytest.mark.parametrize("when,want", [
    ("2026-11-12T13:26:00", (2, True)),               # before the close: that session
    ("2026-11-12T15:29:59", (2, True)),
    ("2026-11-12T15:30:00", (3, True)),               # at the close or after it: the next
    ("2026-11-12T17:11:00", (3, True)),
    ("2026-11-14T10:00:00", (4, True)),               # a Saturday: the next session
    ("2026-11-12", (3, False)),                       # the day only: the session after it
    ("2026-11-01T10:00:00", (-1, True)),              # before the bars begin
    ("2026-11-16T18:00:00", (None, True)),            # after the last bar
    ("2026-11-17T10:00:00", (None, True)),
    ("", (None, False)),
])
def test_first_session(when, want):
    assert RS.first_session(DAYS, when) == want


def test_reaction_arithmetic():
    c = [90.0] * 40 + [100.0] * 20 + [110.0] * 20 + [121.0] * 61
    v = [1000.0] * 60 + [5000.0] + [1000.0] * 80
    o = [90.0] * 40 + [100.0] * 20 + [104.0] + c[60:-1]
    b = bars(c, v, o)
    idx = RS.Index({d: (100.0 if i < 60 else 101.0 if i < 80 else 102.01) for i, d in enumerate(b.dates)})
    k = RS.reaction(b, 60, idx)
    assert k["date"] == b.dates[60]
    assert k["move"] == pytest.approx(0.10) and k["market"] == pytest.approx(0.01) and k["vs_market"] == pytest.approx(0.09)
    assert k["gap"] == pytest.approx(0.04) and k["volume"] == pytest.approx(5.0)
    assert k["before"] == pytest.approx(100 / 90 - 1)              # sessions 39 → 59: 90 → 100, the market flat
    assert k["after_20"] == pytest.approx(0.09)                    # 110 → 121, the market +1%
    assert k["after_60"] == pytest.approx(0.09)
    assert RS.reaction(b, None, idx) is None and RS.reaction(b, 0, idx) is None and RS.reaction(b, len(b), idx) is None
    late = RS.reaction(b, len(b) - 5, idx)
    assert late["after_20"] is None and late["after_60"] is None   # not enough sessions after it yet
    assert RS.reaction(b, 30, idx)["volume"] is None               # under 50 sessions before it: no normal volume
    assert RS.reaction(b, 60, None)["vs_market"] is None and RS.reaction(b, 60, None)["move"] == pytest.approx(0.10)


def test_index_change_uses_the_last_close_on_or_before():
    idx = RS.Index({"2026-01-05": 100.0, "2026-01-07": 110.0})
    assert idx.at("2026-01-06") == 100.0 and idx.at("2026-01-04") is None
    assert idx.change("2026-01-05", "2026-01-08") == pytest.approx(0.10)
    assert idx.change("2026-01-01", "2026-01-08") is None


# ---------------------------------------------------------------- one company's results, in order

def rows_for(c, skip=(), days=40, clock="T16:00:00", first="Jun 2024"):
    out = {}
    with EG:
        for q in c.quarters[c.quarters.index(first):]:
            if q not in skip:
                out[q] = {"announced": (EG.D.period_end(q) + dt.timedelta(days=days)).isoformat() + clock, "how": "results filing"}
    return out


def test_timeline_places_each_quarter_and_marks_an_estimate():
    c, b = company(), bars([100.0 + i * 0.1 for i in range(630)])
    with EG:
        tl = RS.timeline(c, b, None, rows_for(c, skip=("Mar 2025",)), b.dates[-1])
    assert [r.quarter for r in tl] == QUARTERS
    by = {r.quarter: r for r in tl}
    assert by["Sep 2023"].how == RS.ESTIMATED and by["Sep 2023"].session == -1         # before the bars begin
    r = by["Sep 2025"]                                                                    # 2025-11-09 16:00, a Sunday
    assert r.how == "results filing" and r.timed and b.dates[r.session] == "2025-11-10"
    assert r.eps_growth == pytest.approx(0.40) and r.sales_growth == pytest.approx(0.30) and r.strong is True
    e = by["Mar 2025"]                                                                    # no filing on file
    assert e.how == RS.ESTIMATED and not e.timed and e.reaction is None
    assert e.announced == "2025-05-10"                                                    # the quarter's end + the usual 40 days
    assert by["Sep 2026"].eps_growth == pytest.approx(0.60)
    assert by["Jun 2024"].eps_kind == EG.R.MISSING and by["Jun 2024"].strong is None      # no year-earlier quarter


def test_timeline_without_any_date_uses_the_deadline():
    c, b = company(), bars([100.0] * 630)
    with EG:
        tl = RS.timeline(c, b, None, {}, b.dates[-1])
    by = {r.quarter: r for r in tl}
    assert all(r.how == RS.ESTIMATED for r in tl)
    assert by["Dec 2025"].announced == "2026-02-14"                # 45 days after a quarter
    assert by["Mar 2026"].announced == "2026-05-30"                # 60 after the financial year


def test_a_filing_after_the_day_examined_is_not_used():
    c, b = company(), bars([100.0] * 630)
    rows = rows_for(c)
    with EG:
        tl = RS.timeline(c, b, None, rows, "2026-11-01")           # Sep 2026 was announced on 2026-11-09
    assert tl[-1].quarter == "Sep 2026" and tl[-1].how == RS.ESTIMATED


def test_known_counts_the_run_of_announced_quarters():
    tl = [NS(session=-1), NS(session=30), NS(session=95), NS(session=None), NS(session=40)]
    assert [RS.known(tl, d) for d in (0, 29, 30, 94, 95, 500)] == [1, 1, 2, 2, 3, 3]


def test_view_reads_only_the_quarters_known():
    c = company()
    with EG:
        assert RS.view(c, 0) is None
        assert RS.view(c, 4) == {"latest": "Jun 2024", "judged": False}
        v5, v8, v10, v13 = RS.view(c, 5), RS.view(c, 8), RS.view(c, 10), RS.view(c, 13)
        assert RS.as_known(c, 13) is c and RS.as_known(c, 7).quarters == QUARTERS[:7]
        assert len(c.quarters) == 13                               # the company itself is untouched
    assert v5["latest"] == "Sep 2024" and v5["eps_growth"] == pytest.approx(0.30) and v5["sales_growth"] == pytest.approx(0.25)
    assert v8["latest"] == "Jun 2025" and v8["eps_growth"] == pytest.approx(0.38) and not v8["drastic"]
    assert v10["eps_growth"] == pytest.approx(0.45) and v10["drastic"] and not v10["eps_70"]
    assert v13["latest"] == "Sep 2026" and v13["eps_growth"] == pytest.approx(0.60) and v13["strong"] and v13["eps_25"]
    assert v13["hold"] and v13["accelerating"] is not None and not v13["decel_two"] and not v13["sales_short"]
    assert [q for q, _, _ in v13["recent"]] == ["Mar 2026", "Jun 2026", "Sep 2026"]


def test_view_equals_the_earnings_skill_on_the_whole_company():
    c = company()
    with EG:
        v = RS.view(c, 13)
        full = {x.key: x for x in EG.R.checks(c, EGT.peers(), EGT.AS_OF)}
        g, _ = EG.R.yoy(c, c.eps_q, "Sep 2026")
    assert v["eps_growth"] == g
    assert v["eps_25"] == full["eps_latest"].passed and v["hold"] == full["both_accelerating"].passed
    assert v["decel_two"] == (full["decelerating"].passed is False)


def test_view_deceleration_and_earnings_without_sales():
    c = company(eps_growth=[0.60] * 7 + [0.10, 0.10], sales_growth=[0.30] * 8 + [0.05])
    with EG:
        v11, v12, v13 = RS.view(c, 11), RS.view(c, 12), RS.view(c, 13)
    assert not v11["decel_one"] and not v11["decel_two"]
    assert v12["decel_one"] and not v12["decel_two"]
    assert v13["decel_two"] and not v13["decel_one"]
    assert not v13["strong"] and not v13["sales_short"]            # EPS under 25%: not "earnings without sales"
    c = company(sales_growth=[0.30] * 8 + [0.05])
    with EG:
        v = RS.view(c, 13)
    assert v["eps_25"] and v["sales_short"] and not v["strong"]


def test_view_70_and_turnaround_are_drastic():
    c = company(eps_growth=[0.30] * 8 + [0.75])
    with EG:
        v = RS.view(c, 13)
    assert v["eps_70"] and v["drastic"]


def test_next_due_uses_the_companys_own_gap():
    c, b = company(), bars([100.0] * 630)
    with EG:
        tl = RS.timeline(c, b, None, rows_for(c), b.dates[-1])
        due = RS.next_due(c, tl, b.dates[-1])
        none = RS.next_due(c, RS.timeline(c, b, None, {}, b.dates[-1]), b.dates[-1])
    assert due["quarter"] == "Dec 2026" and due["lag_days"] == 40 and due["expected"] == "2027-02-09" and not due["overdue"]
    assert none["lag_days"] == T.RESULT_LAG_QUARTER and none["from_quarters"] == 0


# ---------------------------------------------------------------- a pattern and the earnings

def fake_views(n, drastic=()):
    return [None] + [{"latest": f"Q{k}", "judged": True, "drastic": k in drastic, "decel_two": False, "decel_one": False,
                      "sales_short": False, "eps_growth": 0.5, "eps_kind": "growth"} for k in range(1, n + 1)]


def fake_tl(sess, how=None):
    return [RS.Result(f"Q{i + 1}", "", "2026-01-01", (how or {}).get(i, "results filing"), s, True, eps_growth=0.3, eps_kind="growth", strong=True)
            for i, s in enumerate(sess)]


def pattern(lip, end, breakout, tight=True):
    return NS(lip=lip, end=end, breakout=breakout, checks=[NS(key="tightness", passed=tight)])


def test_pattern_link_uses_nothing_announced_after_the_breakout():
    tl, views = fake_tl([-1, 30, 95, 160, 200]), fake_views(5, drastic=(4,))
    L = CN.pattern_link(None, pattern(100, 164, 165), tl, views)
    assert L["known_at_start"] == 3 and L["at_start"] is views[3]
    assert L["known_at_end"] == 4 and L["at_end"] is views[4]      # Q5 (session 200) came after: not used
    assert L["inside"] == ["Q4"] and L["result_before"] == "Q4" and L["sessions_since_results"] == 5 and L["on_results"]
    assert L["next_result"]["quarter"] == "Q5" and L["next_result"]["sessions_after"] == 35
    assert L["drastic"] and L["tight"] and L["loose_to_tight"] and not L["estimated"]


def test_on_the_results_is_within_five_sessions():
    tl, views = fake_tl([-1, 30, 95, 160, 200]), fake_views(5)
    assert CN.pattern_link(None, pattern(100, 159, 160), tl, views)["sessions_since_results"] == 0
    assert CN.pattern_link(None, pattern(100, 159, 160), tl, views)["on_results"]
    assert CN.pattern_link(None, pattern(100, 164, 165), tl, views)["on_results"]
    six = CN.pattern_link(None, pattern(100, 165, 166), tl, views)
    assert six["sessions_since_results"] == 6 and not six["on_results"]
    before = CN.pattern_link(None, pattern(100, 158, 159), tl, views)       # the results came the day after the breakout
    assert before["result_before"] == "Q3" and before["sessions_since_results"] == 64 and not before["on_results"]
    assert before["next_result"]["quarter"] == "Q4" and before["next_result"]["sessions_after"] == 1


def test_a_forming_pattern_is_read_on_the_last_day():
    tl, views = fake_tl([-1, 30, 95, 160, None]), fake_views(5, drastic=(4,))
    L = CN.pattern_link(None, pattern(150, 180, None, tight=False), tl, views)
    assert L["drastic"] and not L["loose_to_tight"]                         # drastic earnings, but the base is not tight
    assert L["known_at_end"] == 4 and L["sessions_since_results"] == 20 and not L["on_results"] and L["next_result"] is None
    assert L["inside"] == ["Q4"] and L["tight"] is False and not L["loose_to_tight"]
    near = CN.pattern_link(None, pattern(150, 163, None), tl, views)        # still forming 3 sessions after results: no breakout
    assert near["sessions_since_results"] == 3 and not near["on_results"]


def test_an_estimated_date_marks_the_link():
    tl, views = fake_tl([-1, 30, 95, 160, 200], how={3: RS.ESTIMATED}), fake_views(5)
    assert CN.pattern_link(None, pattern(100, 164, 165), tl, views)["estimated"]
    assert not CN.pattern_link(None, pattern(40, 90, 91), tl, views)["estimated"]


def test_a_pattern_before_any_judged_quarter():
    tl, views = fake_tl([50, 120]), [None, {"latest": "Q1", "judged": False}, None]
    L = CN.pattern_link(None, pattern(10, 39, 40), tl, views)
    assert L["at_end"] is None and L["drastic"] is None and L["sessions_since_results"] is None and not L["on_results"]
    L = CN.pattern_link(None, pattern(10, 59, 60), tl, views)
    assert L["drastic"] is None and L["sessions_since_results"] == 10


def pat(stage="breakout", since=100, qualifies=False, failed=2, best=0.1, worst=-0.02, now=0.05, estimated=False, v=None, on=False,
        nxt=None, drastic=False, tight=True, sell=None, name="Cup with handle", pe=None):
    d = {"pattern": name, "stage": stage, "qualifies": qualifies, "failed_core": [f"r{i}" for i in range(0 if qualifies else failed)],
         "depth": 0.2, "checks": [{"key": "wide_loose", "result": "pass"}], "breakout_date": "2026-01-01" if stage == "breakout" else None,
         "link": {"estimated": estimated, "at_end": v, "on_results": on, "sessions_since_results": 3 if on else 30, "next_result": nxt,
                  "drastic": drastic, "tight": tight, "loose_to_tight": bool(drastic and tight), "pe": pe}}
    if stage == "breakout":
        d["outcome"] = {"sessions_since": since, "best_close_vs_pivot": best, "worst_close_vs_pivot": worst, "now_vs_pivot": now}
    if sell is not None:
        d["extended"] = {"sell": sell}
    return d


def test_chart_state():
    recent = CP.K.RECENT_BREAKOUT_SESSIONS
    assert CN.chart_state([]) == "none"
    assert CN.chart_state([pat(failed=3)]) == "pattern" and CN.chart_state([pat(failed=2)]) == "pattern"
    assert CN.chart_state([pat(failed=3), pat(failed=1)]) == "one_short"
    assert CN.chart_state([pat(failed=1), pat(qualifies=True, since=recent + 1)]) == "qualified_earlier"
    assert CN.chart_state([pat(qualifies=True, since=recent)]) == "qualifies_now"
    assert CN.chart_state([pat(qualifies=True, since=200), pat(stage="forming", qualifies=True)]) == "qualifies_now"
    assert CN.chart_state([pat(stage="forming", failed=1)]) == "one_short"


def test_earnings_state():
    e = {"qualifies": False, "latest": "Sep 2026", "failed_core": ["roe", "annual_growth"], "_strong": True}
    assert CN.earnings_state(e) == "strong_quarter"
    assert CN.earnings_state({**e, "_strong": False}) == "weak"
    assert CN.earnings_state({**e, "failed_core": ["roe"]}) == "one_short"
    assert CN.earnings_state({**e, "qualifies": True, "failed_core": []}) == "qualifies"
    assert CN.earnings_state({**e, "latest": None}) == "none"


def test_price_trend():
    n = T.MA_SESSIONS + T.SLOPE_SESSIONS
    assert CN.price_trend(bars([100.0 + i for i in range(n)])) == "uptrend"
    assert CN.price_trend(bars([500.0 - i for i in range(n)])) == "downtrend"
    assert CN.price_trend(bars([100.0 + i for i in range(n - 1)])) == "too little history"
    up_then_dip = [100.0 + i for i in range(n)]
    up_then_dip[-1] = 150.0                                         # the average still rising, the close under it
    assert CN.price_trend(bars(up_then_dip)) == "sideways"
    down_then_pop = [500.0 - i for i in range(n)]
    down_then_pop[-1] = 480.0
    assert CN.price_trend(bars(down_then_pop)) == "sideways"
    # the average is judged against five weeks (25 sessions) earlier, not one: here it is higher than 25 sessions ago
    # though lower than 5 sessions ago
    assert n == 175
    assert CN.price_trend(bars([50.0] * 20 + [400.0] * 5 + [100.0] * 125 + [120.0] * 20 + [130.0] * 5)) == "uptrend"


def test_alignment():
    assert CN.alignment("uptrend", True) == "both" and CN.alignment("sideways", True) == "earnings_ahead"
    assert CN.alignment("downtrend", True) == "earnings_ahead" and CN.alignment("uptrend", False) == "price_ahead"
    assert CN.alignment("downtrend", False) == "neither" and CN.alignment("uptrend", None) == "unknown"
    assert CN.alignment("too little history", True) == "unknown"


@pytest.mark.parametrize("g,kind,want", [(0.70, "g", "70%+"), (0.6999, "g", "40–70%"), (0.40, "g", "40–70%"), (0.3999, "g", "25–40%"),
                                         (0.25, "g", "25–40%"), (0.2499, "g", "0–25%"), (0.0, "g", "0–25%"), (-0.01, "g", "down"),
                                         (None, "t", "loss to profit"), (None, "l", "a loss")])
def test_earnings_grade(g, kind, want):
    k = {"g": EG.R.GROWTH, "t": EG.R.TURNAROUND, "l": EG.R.LOSS}[kind]
    assert CN.earnings_grade({"judged": True, "eps_growth": g, "eps_kind": k}) == want
    assert CN.earnings_grade(None) == CN.earnings_grade({"judged": False}) == "no year-earlier quarter"


def test_hold_or_sell():
    assert CN.hold_or_sell(pat(), {"hold": True}) is None                                  # no §11 signal
    assert CN.hold_or_sell(pat(sell=False), {"hold": True}) is None
    assert CN.hold_or_sell(pat(sell=True), {"hold": True, "failed_core": []}) == "hold"
    assert CN.hold_or_sell(pat(sell=True), {"hold": False, "failed_core": ["roe"]}) == "sell"
    assert CN.hold_or_sell(pat(sell=True), {"hold": False, "failed_core": ["decelerating"]}) == "sell, earnings decelerating"


# ---------------------------------------------------------------- the studies

V_STRONG = {"judged": True, "eps_kind": "growth", "eps_growth": 0.8, "strong": True, "eps_25": True, "accelerating": True, "decel_two": False}
V_WEAK = {"judged": True, "eps_kind": "growth", "eps_growth": 0.1, "strong": False, "eps_25": False, "accelerating": False, "decel_two": True}


def rec(patterns, **kw):
    return {"symbol": "X", "patterns": patterns, "chart_state": CN.chart_state(patterns), "earnings_state": "weak", "alignment": "both",
            "results": [], "sessions_in_year": 250, "sessions_after_results": 24, **kw}


def test_one_base_is_counted_once():
    same = T.SAME_BREAKOUT_SESSIONS
    a, b, c = pat(since=100, failed=3), pat(since=100 - same, qualifies=True), pat(since=100 - same - 1, failed=1)
    ev = ST.events(rec([a, b, c]))
    assert ev == [b, c]                                    # a and b are one breakout (the qualifying one); c is another
    f1, f2 = pat(stage="forming", failed=4), pat(stage="forming", failed=1)
    assert ST.events(rec([f1, f2, a])) == [f2, a]          # the patterns still forming are one base: the nearest to qualifying
    chain = [pat(since=s, failed=2) for s in (100, 97, 94, 91)]
    assert len(ST.events(rec(chain))) == 2                 # a week from the first of the group, not from the one before


def test_breakout_study_counts_and_leaves_out_estimates():
    recs = [rec([pat(v=V_STRONG, best=0.30, worst=-0.01, now=0.25, since=50)]),
            rec([pat(v=V_STRONG, best=0.10, worst=-0.09, now=-0.05, since=150)]),
            rec([pat(v=V_WEAK, best=0.19, worst=-0.0799, now=0.0, since=20, qualifies=True)]),
            rec([pat(v=V_WEAK, estimated=True)]),
            rec([pat(stage="forming", v=V_STRONG)])]
    s = ST.breakout_study(recs)
    assert s["all"]["n"] == 3 and s["left_out"] == 1 and s["patterns"] == 4
    strong, short, weak = s["by_strength"]
    assert (strong["n"], short["n"], weak["n"]) == (2, 0, 1)
    assert strong["best"] == pytest.approx(0.20) and strong["gain"] == 0.5 and strong["loss"] == 0.5 and strong["above"] == 0.5
    assert weak["gain"] == 0.0 and weak["loss"] == 0.0 and weak["above"] == 0.0 and weak["small"]
    assert [r["label"] for r in s["by_grade"]] == ["70%+", "0–25%"]
    assert [r["n"] for r in s["by_trend"]] == [2, 1]
    q = ST.breakout_study(recs, True)
    assert q["all"]["n"] == 1 and q["left_out"] == 0
    edge = ST._outcome_row("x", [pat(best=T.BREAKOUT_GAIN, worst=T.BREAKOUT_LOSS, now=0.0)])
    assert edge["gain"] == 1.0 and edge["loss"] == 1.0 and edge["above"] == 0.0


def test_next_quarter_study():
    up = {"quarter": "Q", "eps_growth": 0.25, "eps_kind": EG.R.GROWTH, "strong": True}
    flat = {"quarter": "Q", "eps_growth": 0.2499, "eps_kind": EG.R.GROWTH, "strong": False}
    turn = {"quarter": "Q", "eps_growth": None, "eps_kind": EG.R.TURNAROUND, "strong": True}
    recs = [rec([pat(v=V_WEAK, nxt=up)]), rec([pat(v=V_WEAK, nxt=flat)]), rec([pat(v=V_WEAK, nxt=turn)]),
            rec([pat(v=V_WEAK)]), rec([pat(v=V_STRONG, nxt=up)])]
    n = ST.next_quarter(recs)
    assert n["weak_with_next"] == 3 and n["next_25"] == 2 and [r["n"] for r in n["rows"]] == [2, 1]


def test_trigger_study_against_chance():
    recs = [rec([pat(on=True, qualifies=True)]), rec([pat()]), rec([pat(since=10)]), rec([pat(on=True, estimated=True)])]
    t = ST.trigger_study(recs)
    assert t["breakouts"] == 3 and t["on_results"] == 1 and t["share"] == pytest.approx(1 / 3)
    assert t["chance"] == pytest.approx(24 / 250) and t["qualifying"] == 1 and t["qualifying_on"] == 1


def test_reaction_study_groups_by_growth():
    def res(g, strong, move):
        return {"eps_kind": EG.R.GROWTH, "eps_growth": g, "strong": strong, "session": 5, "how": "results filing", "timed": True,
                "reaction": {"vs_market": move, "volume": 2.0, "before": 0.0, "after_20": 0.01, "after_60": None}}
    recs = [rec([], results=[res(0.8, True, 0.05), res(0.9, True, -0.01), res(0.1, False, -0.02),
                             {"eps_kind": "", "eps_growth": None, "strong": None, "reaction": None, "session": 9, "how": RS.ESTIMATED, "timed": False}])]
    rows = {r["label"]: r for r in ST.reaction_study(recs)}
    assert rows["70%+"]["n"] == 2 and rows["70%+"]["move"] == pytest.approx(0.02) and rows["70%+"]["up"] == 0.5
    assert rows["0–25%"]["n"] == 1 and rows["everything else"]["n"] == 1
    assert rows["EPS up 25%+ on sales up 20%+ (strong)"]["n"] == 2 and rows["70%+"]["after_60"] is None
    d = ST.dated(recs)
    assert d["results"] == 4 and d["estimated"] == 1 and d["timed"] == 3


def test_loose_tight_counts_each_base_once():
    recs = [rec([pat(drastic=True, tight=True, qualifies=True), pat(drastic=True, tight=False, since=99, failed=3)]),
            rec([pat(drastic=True, tight=False)]), rec([pat(drastic=False, tight=None)]), rec([pat(drastic=None)])]
    a, b = ST.loose_tight(recs)
    assert a["n"] == 2 and a["tight"] == 0.5 and a["qualify"] == 0.5 and b["n"] == 1 and b["tight"] is None


def test_young_study_bins():
    def co(years, g):
        lst = None if years is None else {"years": years, "young": 5 <= years <= 10, "new_issue": years <= 15}
        return rec([], listing=lst, earnings={"latest": "Sep 2026", "eps_growth": g, "eps_cagr": g, "_strong": g > 0.25, "qualifies": False})
    rows = {r["label"]: r for r in ST.young_study([co(4.9, 0.1), co(7, 0.5), co(9, 0.7), co(12, 0.2), co(30, 0.0), co(None, 0.0)])}
    assert rows["5–10 years (young)"]["n"] == 2 and rows["5–10 years (young)"]["eps"] == pytest.approx(0.6)
    assert rows["under 5 years"]["n"] == rows["10–15 years"]["n"] == rows["over 15 years"]["n"] == rows["listing date not on file"]["n"] == 1


def test_cross_and_alignments():
    recs = [rec([pat(qualifies=True, since=5)], earnings_state="qualifies"), rec([], earnings_state="none", alignment="unknown")]
    x = ST.cross(recs)
    assert len(x[("qualifies_now", "qualifies")]) == 1 and len(x[("none", "none")]) == 1 and sum(len(v) for v in x.values()) == 2
    assert ST.alignments(recs)["both"] == 1 and ST.alignments(recs)["neither"] == 0


# ---------------------------------------------------------------- when results were announced (fetch_result_dates.py)

def filing(at, text, category="Financial Results", n=[0]):
    n[0] += 1
    return {"at": at, "symbol": "X", "feed": "announcement", "category": category, "meeting_date": "", "id": str(n[0]), "text": text}


def meeting(day, text="Financial Results", at=None):
    return {"at": at or day, "symbol": "X", "feed": "board_meeting", "category": "", "meeting_date": day, "id": "m" + day, "text": text}


NAMED = "X has submitted to the Exchange, the financial results for the period ended September 30, 2026"
OUTCOME = "Outcome of Board Meeting"


def one(filings, q="Sep 2026"):
    out = FD.derive(filings, [q])
    return (out[0]["announced"], out[0]["how"]) if out else None


def test_periods_and_feed_times():
    assert FD.period_end("Sep 2026") == dt.date(2026, 9, 30) and FD.period_end("Feb 2024") == dt.date(2024, 2, 29)
    for text in ("for the period ended September 30, 2026", "quarter ended 30-Sep-2026", "ended 30th September, 2026",
                 "ended on Sept 30, 2026", "half year ended September 2026"):
        assert FD.periods_named(text) == ["Sep 2026"], text
    assert FD.periods_named("results to be published in September 2026") == []
    assert FD.period_of("quarter ended June 30, 2025 and the year ended March 31, 2025") == "Jun 2025"
    assert FD.period_of("year ended March 31, 2025 and the quarter ended June 30, 2025") == "Jun 2025"
    assert FD.period_of("no period here") is None
    assert FD.feed_time("12-Nov-2026 23:56:15") == "2026-11-12T23:56:15" and FD.feed_time("12-May-2025") == "2025-05-12"
    assert FD.feed_time("") == "" and FD.feed_time("soon") == ""


def test_dated_from_the_meeting_day_with_a_named_filing():                  # a
    fs = [meeting("2026-11-12"), filing("2026-11-12T17:11:00", NAMED), filing("2026-11-12T16:50:00", "outcome", OUTCOME)]
    assert one(fs) == ("2026-11-12T16:50:00", FD.HOW_OUTCOME)
    fs = [meeting("2026-11-12"), filing("2026-11-12T16:40:00", NAMED), filing("2026-11-12T16:50:00", "outcome", OUTCOME)]
    assert one(fs) == ("2026-11-12T16:40:00", FD.HOW_FILING)


def test_a_later_named_filing_is_a_resubmission():                          # b
    fs = [meeting("2026-11-12"), filing("2026-11-12T16:50:00", "outcome", OUTCOME), filing("2026-11-14T10:00:00", NAMED)]
    assert one(fs) == ("2026-11-12T16:50:00", FD.HOW_OUTCOME)


def test_a_postponed_meeting_is_dated_by_the_later_one():                   # b, postponed
    fs = [meeting("2026-11-10"), filing("2026-11-10T15:00:00", "meeting adjourned", OUTCOME),
          meeting("2026-11-13", "Financial Results — rescheduled"), filing("2026-11-13T16:00:00", "outcome", OUTCOME)]
    assert one(fs) == ("2026-11-13T16:00:00", FD.HOW_OUTCOME)
    fs[2] = meeting("2026-11-13", "Financial Results")                      # two meetings, neither postponed: the first
    assert one(fs) == ("2026-11-10T15:00:00", FD.HOW_OUTCOME)


def test_dated_from_the_earliest_named_filing_or_the_meeting_day():         # c, d
    assert one([filing("2026-11-14T10:00:00", NAMED), filing("2026-11-13T18:00:00", NAMED)]) == ("2026-11-13T18:00:00", FD.HOW_FILING)
    assert one([meeting("2026-11-12")]) == ("2026-11-12", FD.HOW_MEETING)
    assert one([]) is None


def test_filings_that_are_not_the_announcement():
    paper = "newspaper publication of the financial results for the period ended September 30, 2026"
    assert one([filing("2026-11-13T10:00:00", paper, "Copy of Newspaper Publication")]) is None
    other = "X has submitted to the Exchange, the financial results for the period ended June 30, 2026"
    assert one([filing("2026-11-13T10:00:00", other)]) is None                              # another quarter's
    assert one([filing("2027-03-01T10:00:00", NAMED)]) is None                              # over 120 days after the quarter
    assert one([filing("2026-09-30T10:00:00", NAMED)]) is None                              # before the quarter had ended
    assert one([meeting("2026-10-05", "to approve the financial results for the period ended June 30, 2026")]) is None
    assert one([meeting("2027-01-20")]) is None                                             # nearer the next quarter's end


# ---------------------------------------------------------------- one run, end to end

@pytest.fixture(scope="module")
def run(tmp_path_factory):
    import analyse as A
    out = tmp_path_factory.mktemp("ta")
    (out / "companies").mkdir()
    (out / "charts").mkdir()
    with CP:
        as_of = max(CP.MK.Market())
        members = {m["symbol"]: m for m in CP.D.members()}
        since = (dt.date.fromisoformat(as_of) - dt.timedelta(days=CP.K.ANALYSIS_DAYS)).isoformat()
    A.prepare(dt.date.today())
    syms = ["TDPOWERSYS", "APOLLOHOSP", "ABBOTINDIA"]
    recs = {s: A.run_one((members[s], as_of, since, str(out), s == "TDPOWERSYS")) for s in syms}
    return NS(A=A, out=out, as_of=as_of, since=since, recs=recs)


def test_the_patterns_are_the_chart_pattern_skills_own(run):
    for sym, r in run.recs.items():
        with CP:
            b = CP.D.load(sym, run.as_of)
            pats = [p for p in CP.S.detect_all(b, CP.S._MKT, run.since) if p.stage in ("breakout", "forming")]
            want = [CP.S.as_dict(b, p) for p in pats]
            main = pats.index(min(pats, key=lambda p: CP.S.priority(b, p))) if pats else None
        got = [{k: v for k, v in p.items() if k not in ("link", "hold_or_sell")} for p in r["patterns"]]
        assert got == want and r["main"] == main, sym


def test_the_earnings_are_the_earnings_growth_skills_own(run):
    for sym, r in run.recs.items():
        _, e = run.A._EARN[sym]
        assert r["earnings"] == {k: e[k] for k in run.A.E_KEYS}
        t = r["today"]
        assert t["latest"] == e["latest"] and t["eps_growth"] == e["eps_growth"] and t["sales_growth"] == e["sales_growth"]
        assert t["strong"] == e["_strong"] and t["hold"] == bool(e["hold"])


def test_no_pattern_uses_a_result_announced_after_it(run):
    seen = 0
    for sym, r in run.recs.items():
        with CP:
            b = CP.D.load(sym, run.as_of)
        day = {d: i for i, d in enumerate(b.dates)}
        for p in r["patterns"]:
            ref = day[p["breakout_date"]] if p["stage"] == "breakout" else len(b) - 1
            v = p["link"]["at_end"]
            if v:
                q = next(x for x in r["results"] if x["quarter"] == v["latest"])
                assert q["session"] is not None and q["session"] <= ref, (sym, p["pattern"])
                later = [x for x in r["results"] if x["session"] is not None and x["session"] <= ref and x["period_end"] > q["period_end"]]
                assert not later
                seen += 1
    assert seen > 5


def test_estimated_dates_carry_no_reaction(run):
    rs = run.recs["ABBOTINDIA"]["results"]                    # files only with BSE: no NSE filing on file
    assert rs and all(x["how"] == RS.ESTIMATED and x["reaction"] is None and not x["timed"] for x in rs)
    td = [x for x in run.recs["TDPOWERSYS"]["results"] if x["session"] is not None and x["session"] > 0]
    assert all(x["how"] != RS.ESTIMATED and x["reaction"] for x in td)
    sep = next(x for x in td if x["quarter"] == "Sep 2026")
    assert sep["announced"].startswith("2026-11-12T17:") and sep["reaction"]["date"] == "2026-11-13"


def test_the_page_and_the_chart_are_written(run):
    page = (run.out / "companies" / "TDPOWERSYS.md").read_text()
    assert "## The connections" in page and "### Each result and the price" in page
    assert "## The chart — the ChartPattern skill's verdict" in page and "## The earnings — the EarningsGrowth skill's verdict" in page
    assert "../charts/TDPOWERSYS.png" in page
    png = run.out / "charts" / "TDPOWERSYS.png"
    assert png.exists() and png.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n" and png.stat().st_size > 50_000
    assert not (run.out / "charts" / "APOLLOHOSP.png").exists()
    assert "(estimated)" in (run.out / "companies" / "ABBOTINDIA.md").read_text()


def test_the_report_renders_from_the_records(run):
    recs = sorted(run.recs.values(), key=lambda r: r["symbol"])
    md = run.A.render({"meta": {"as_of": run.as_of, "since": run.since, "latest_quarter": "Sep 2026", "window_from": "2024-09-27",
                                "dated": ST.dated(recs)}, "companies": recs})
    for h in ("## 1. Both verdicts, side by side", "## 3. The stocks breaking out — and their earnings", "## 4. The stocks whose earnings qualify — their charts",
              "## 5. Connection: the earnings before the advance", "## 6. Connection: results as the trigger",
              "## 7. Connection: from loose to tight (§9)", "## 8. Connection: hold or sell",
              "## 11. Connection: the market cycle — growth, cyclical and turnaround stocks", "## 12. Connection: the P/E a move begins from",
              "## 13. The price trend and the earnings trend", "## 15. Every company"):
        assert h in md
    assert [x.split()[1] for x in md.splitlines() if x.startswith("## ")] == [f"{i}." for i in range(1, 16)]
    assert all(f"[{s}](companies/{s}.md)" in md for s in run.recs)


# ---------------------------------------------------------------- the evaluation catches what it is there to catch

def test_verify_tradable_day_is_the_same_rule_written_apart():
    import verify as V
    for when in ("2026-11-12T13:26:00", "2026-11-12T15:29:59", "2026-11-12T15:30:00", "2026-11-12T17:11:00", "2026-11-14T10:00:00",
                 "2026-11-12", "2026-11-16T18:00:00", "2026-11-17T10:00:00"):
        i, _ = RS.first_session(DAYS, when)
        assert V.tradable_day(DAYS, when) == (DAYS[i] if i is not None else None), when


def test_verify_catches_a_tampered_run(run):
    import copy
    import verify as V
    with CP:
        index = dict(CP.MK.Market())
    days = sorted(d for d in index if d <= run.as_of)
    good = {s: copy.deepcopy(r) for s, r in run.recs.items()}
    assert V.t5_lookahead(good, days)["bad"] == [] and V.t6_today(good)["bad"] == [] and V.t7_reactions(good, index)["bad"] == []
    assert V.t5_lookahead(good, days)["patterns"] > 5 and V.t7_reactions(good, index)["reactions"] >= 10
    bad = copy.deepcopy(good)
    p = next(p for p in bad["TDPOWERSYS"]["patterns"] if p["stage"] == "breakout" and p["link"]["next_result"])
    p["link"]["known_at_end"] += 1                                  # read against a quarter announced after the breakout
    assert len(V.t5_lookahead(bad, days)["bad"]) == 1
    bad = copy.deepcopy(good)
    p = next(p for p in bad["TDPOWERSYS"]["patterns"] if p["stage"] == "breakout" and p["link"]["next_result"])
    p["link"]["next_result"]["quarter"] = p["link"]["at_end"]["latest"]     # a "next" result that was already out
    assert len(V.t5_lookahead(bad, days)["bad"]) == 1
    bad = copy.deepcopy(good)
    bad["APOLLOHOSP"]["today"]["eps_growth"] += 0.01
    assert len(V.t6_today(bad)["bad"]) == 1
    bad = copy.deepcopy(good)
    x = next(x for x in bad["TDPOWERSYS"]["results"] if x["reaction"] and x["reaction"]["after_20"] is not None)
    x["reaction"]["move"] += 0.001
    assert len(V.t7_reactions(bad, index)["bad"]) == 1
    x["reaction"]["move"] -= 0.001
    x["reaction"]["after_20"] += 0.001
    assert len(V.t7_reactions(bad, index)["bad"]) == 1
    bad = copy.deepcopy(good)
    x = next(x for x in bad["TDPOWERSYS"]["results"] if x["quarter"] == "Sep 2026")
    x["reaction"]["date"] = "2026-11-12"                             # published 17:11, after the close: the 13th is the day
    assert len(V.t7_reactions(bad, index)["bad"]) == 1
    bad = copy.deepcopy(good)
    x = next(x for x in bad["TDPOWERSYS"]["results"] if x["quarter"] == "Sep 2026")
    x["announced"] = "2027-03-01T10:00:00"
    assert len(V._t4_core(bad)["out_of_range"]) == 1 and V._t4_core(good)["out_of_range"] == []


def test_lead_pattern():
    import rows as A
    q_old, q_new, form = pat(qualifies=True, since=200), pat(qualifies=True, since=30), pat(stage="forming", qualifies=True)
    one_old, one_new, bad = pat(failed=1, since=90), pat(failed=1, since=10), pat(failed=5, since=1)
    assert A.lead({"patterns": [q_old, q_new, bad], "main": 2}) is q_new
    assert A.lead({"patterns": [q_old, form, q_new], "main": 0}) is form
    assert A.lead({"patterns": [bad, one_old, one_new], "main": 0}) is one_new
    assert A.lead({"patterns": [bad, pat(failed=3)], "main": 0}) is bad
    assert A.lead({"patterns": [], "main": None}) is None
    assert A.fname("M&M") == "M_M"


# ---------------------------------------------------------------- the two closer looks: breakouts → earnings, earnings → charts

def test_volume_trend_is_the_chart_skills_measures():
    n = 150                                                 # 30 weeks of 5 sessions
    c = [100.0 + (i % 2) for i in range(n)]                 # odd days close up, even days close down
    v = [1000.0] * n
    for i in range(100, n):
        v[i] = 3000.0 if i % 2 else 1000.0                  # the last 50 sessions: up days trade three times the down days
    for i in range(140, n):
        v[i] *= 1.8                                         # the last two weeks: nearly twice as busy (1.5x+ its 10 weeks, under 2x)
    for i in range(75, 80):
        v[i] = 9000.0                                       # week 15: big volume, but before the last 13 weeks
    c[144] = 120.0                                          # week 28 closes up on the week before; week 29 then closes down
    c[120] = c[119]                                         # two days with the close unchanged: neither up days nor down days
    assert sum(1 for i in range(100, n) if c[i] == c[i - 1]) == 2
    b = bars(c, v)
    vt = CN.volume_trend(b)
    normal = sum(v[100:]) / 50
    assert vt["normal"] == int(normal) and vt["breakout_needs"] == round(normal * 1.4)
    assert vt["recent_vs_before"] == pytest.approx((sum(v[140:]) / 10) / (sum(v[90:140]) / 50))
    up = sum(v[i] for i in range(100, n) if c[i] > c[i - 1])
    down = sum(v[i] for i in range(100, n) if c[i] < c[i - 1])
    assert vt["up_vs_down"] == pytest.approx(up / down) and up / down > 2
    wk = [sum(v[k * 5:k * 5 + 5]) for k in range(30)]
    big = [k for k in range(10, 30) if wk[k] >= 1.5 * sum(wk[k - 10:k]) / 10]
    assert big == [15, 28, 29] and 30 - T.VOLUME_WEEKS > 15                # week 15 is big too, but outside the window
    assert [k for k in range(10, 30) if wk[k] >= 2 * sum(wk[k - 10:k]) / 10] == [15]     # … and neither of the last two reaches 2x
    assert vt["up_weeks"] == [b.w_dates[28]] and vt["down_weeks"] == [b.w_dates[29]]
    assert CN.volume_trend(bars(c[:40], v[:40])) is None    # under 50 sessions: no normal volume
    short = CN.volume_trend(bars(c[:55], v[:55]))
    assert short["recent_vs_before"] is None and short["normal"] == int(sum(v[5:55]) / 50)


def frec(patterns, sym="X", qualifies=False, below=0.1, kind="growth", pe=30.0, pe_then=40.0, **kw):
    e = {"kind": kind, "cyclical": kind == "cyclical", "turnaround": "a loss in Mar 2024, a profit in Mar 2026" if kind == "turnaround" else "",
         "young": False, "listed": "2010-01-04", "slowdown_hint": "", "cyclical_slowdown": False, "growth_slowing": False,
         "annual_earlier": 0.3, "annual_latest": 0.3, "pe": pe, "pe_year_ago": pe_then, "pe_band": EG.R.pe_band(pe), "pe_why": "" if pe else "a loss",
         "pe_low_justified": False, "pe_lowest_in_group": False, "pe_group_n": 0, "pe_group_median": None, "profits_rising": False,
         "qualifies": qualifies, "latest": "Sep 2026", "failed_core": [] if qualifies else ["sales_growth", "roe"], "not_judged": [], "_strong": qualifies,
         "eps_growth": 0.3, "eps_kind": "growth", "sales_growth": 0.1, "sales_kind": "growth", "opm": 16.0, "opm_year_ago": 15.0, "eps_cagr": 0.3, "roe": 0.2,
         "strengtheners": 4, "strengtheners_judged": 8, "hold": False, "accelerating": False, "one_quarter_decel": False, "lender": False}
    return {**rec(patterns), "symbol": sym, "company": sym + " Ltd.", "group": "NTM", "industry": "Cement", "earnings": e, "price_history": True,
            "main": 0 if patterns else None,
            "earnings_state": "qualifies" if qualifies else "weak", "trend": "uptrend", "rs_26w": 0.05, "next_results": None, "today": {"recent": []},
            "snapshot": {"close": 100.0, "high_52w": 100.0 / (1 - below), "low_52w": 50.0, "below_high": below, "ma10w": 95.0, "ma30w": 90.0},
            "volume": {"normal": 1200, "breakout_needs": 1680, "recent_vs_before": 0.5, "up_vs_down": 2.0, "up_weeks": ["2026-11-06"], "down_weeks": []},
            "earnings_checks": [{"key": "sales_growth", "core": True, "result": "FAIL", "measured": "sales +10.0%"},
                                {"key": "roe", "core": True, "result": "FAIL", "measured": "12.0%"},
                                {"key": "both_accelerating", "core": False, "result": "FAIL", "measured": "EPS +10% → +20%; sales +5% → +6%"}], **kw}


def test_the_stocks_breaking_out():
    month, week = CP.K.RECENT_BREAKOUT_SESSIONS, T.BREAKING_OUT_SESSIONS
    inside, outside = pat(since=month, failed=3), pat(since=month + 10, qualifies=True)
    assert FO.recent_breakout(frec([inside, outside])) is inside          # the month is the ChartPattern skill's own span
    assert FO.recent_breakout(frec([outside])) is None and FO.recent_breakout(frec([pat(stage="forming")])) is None
    newer, better = pat(since=2, failed=3), pat(since=15, failed=1)
    assert FO.recent_breakout(frec([newer, better])) is better            # two in the month: the one passing most core rules
    same_a, same_b = pat(since=3, failed=2), pat(since=12, failed=2)
    assert FO.recent_breakout(frec([same_b, same_a])) is same_a           # … then the newer
    one_base = [pat(since=4, failed=4), pat(since=3, failed=1)]
    assert FO.recent_breakout(frec(one_base)) is one_base[1]              # one base read as two patterns is one breakout
    assert FO.is_now(pat(since=week)) and not FO.is_now(pat(since=week + 1)) and not FO.is_now(pat(stage="forming"))
    recs = [frec([pat(since=9)], "B"), frec([pat(since=2)], "A"), frec([pat(since=200)], "C"), frec([pat(since=9)], "AA")]
    assert [r["symbol"] for r, _ in FO.breaking_out(recs)] == ["A", "AA", "B"]      # the newest first; C broke out long ago
    assert [FO.short_by(pat(qualifies=True)), FO.short_by(pat(failed=1)), FO.short_by(pat(failed=2)), FO.short_by(pat(failed=7))] == [0, 1, 2, 3]


def test_the_earnings_qualifiers_nearest_a_breakout_first():
    form = lambda tp, failed=1: {**pat(stage="forming", failed=failed), "to_pivot": tp, "pivot": 100 * (1 + tp)}       # noqa: E731
    recs = [frec([], "NONE_FAR", True, below=0.4), frec([], "NONE_NEAR", True, below=0.1), frec([pat(since=15)], "BROKE", True),
            frec([form(0.10)], "BASE_FAR", True), frec([form(0.03)], "BASE_NEAR", True), frec([pat(since=2)], "NOW", True),
            frec([pat(since=1)], "NOT_EARNINGS", False), frec([form(0.01), pat(since=10)], "BASE_AND_BROKE", True)]
    assert [r["symbol"] for r in FO.qualifiers(recs)] == ["NOW", "BASE_AND_BROKE", "BASE_NEAR", "BASE_FAR", "BROKE", "NONE_NEAR", "NONE_FAR"]
    two = frec([{**form(0.2, failed=3), "pattern": "Flat base"}, {**form(0.1, failed=1), "pattern": "Double bottom"}])
    assert FO.forming(two)["pattern"] == "Double bottom"                  # the forming patterns are one base: the nearest to qualifying
    assert [p["outcome"]["sessions_since"] for p in FO.year_breakouts(frec([pat(since=90), pat(since=10), pat(stage="forming")]))] == [10, 90]


def test_what_a_breakout_will_take():
    base = {**pat(stage="forming", failed=0, qualifies=False), "to_pivot": 0.10, "pivot": 110.0}
    base["failed_core"] = []
    s = FO.needs_line(frec([base], qualifies=True), "uptrend")
    assert "A close above the pivot ₹110.00" in s and "10.0% above the last close ₹100.00" in s and "within 5%" not in s
    assert "at least 1,680 shares" in s and "normal volume of 1,200" in s and "3,600+" in s              # 40% above; a major breakout 200% above
    assert "would qualify" in s and "would not" not in s and s.endswith("The Nifty 500 is in an uptrend today.")
    near = {**base, "to_pivot": 0.05, "pivot": 105.0, "failed_core": ["rs_in_base", "depth"]}
    s = FO.needs_line(frec([near], qualifies=True), "correction")
    assert "(within 5% of the pivot)" in s and "would not qualify as it stands: it fails rs in base, depth" in s and "in a correction today" in s
    assert "within 5%" not in FO.needs_line(frec([{**near, "to_pivot": 0.0501}]), None)
    broke = {**pat(since=10, now=0.07), "pivot": 90.0}
    s = FO.needs_line(frec([broke], qualifies=True), "mixed")
    assert "already broken out (2026-01-01)" in s and "+7.0% from the pivot ₹90.00" in s and "a mixed phase" in s
    s = FO.needs_line(frec([{**pat(since=60), "pivot": 90.0}], below=0.2), None)                           # the breakout is not recent: no base to break out of
    assert "Nothing to break out of yet" in s and "₹125.00 is 25.0% above" in s and "Nifty" not in s
    assert "already at or above" in FO.needs_line(frec([{**base, "to_pivot": -0.01}]), None)


def test_the_earnings_in_words():
    weak, good = frec([]), frec([], qualifies=True)
    assert FO.e_verdict(good) == "qualify — every core rule passes" and FO.e_verdict(weak) == "fail 2 core rules"
    one = frec([])
    one["earnings"]["failed_core"] = ["roe"]
    assert FO.e_verdict(one) == "one core rule short"
    nj = frec([])
    nj["earnings"].update(failed_core=[], not_judged=["roe"])
    assert FO.e_verdict(nj).startswith("not judged")
    none = frec([])
    none["earnings"]["latest"] = None
    assert FO.e_verdict(none) == "no results on file" and FO.earnings_lines(none) == ["- **Earnings:** no quarterly results on file."]
    assert FO.e_failed(weak) == "sales growth: sales +10.0%; ROE: 12.0%" and FO.e_failed(weak, False) == "sales growth; ROE"
    lines = FO.earnings_lines(weak)
    assert "Earnings: fail 2 core rules" in lines[0] and "operating margin 16% against 15%" in lines[0] and "4 of the 8" in lines[0]
    assert lines[1] == "- **The last four quarters:** EPS +10% → +20%; sales +5% → +6%." and lines[2].startswith("- **What fails:** sales growth")
    assert len(FO.earnings_lines(good)) == 3 and not any("What fails" in x for x in FO.earnings_lines(good))   # nothing fails: no such line
    for flag, word in (("hold", "both accelerating"), ("one_quarter_decel", "one quarter of major deceleration"), ("accelerating", "(accelerating)")):
        x = frec([])
        x["earnings"][flag] = True
        assert word in FO.quarters_line(x)
    dec = frec([])
    dec["earnings"]["failed_core"] = ["decelerating"]
    assert "two quarters of major earnings deceleration" in FO.quarters_line(dec)
    turn = frec([])
    turn["earnings"]["eps_cagr"] = None
    turn["earnings_checks"].append({"key": "annual_growth", "core": True, "result": "pass", "measured": "a loss, then a profit"})
    assert FO.years_words(turn) == "no 3-year EPS growth rate (a loss, then a profit)" and FO.years_words(weak) == "EPS +30.0% a year over 3 years"


def test_the_two_sections_come_from_the_run(run):
    recs = sorted(run.recs.values(), key=lambda r: r["symbol"])
    for r in recs:
        assert {"key", "core", "result", "measured"} == set(r["earnings_checks"][0]) and len(r["earnings_checks"]) >= 15
        assert r["volume"]["normal"] == r["snapshot"]["avg_volume_50d"]                 # the ChartPattern skill's own normal volume
        assert abs(r["volume"]["breakout_needs"] - r["snapshot"]["avg_volume_50d"] * 1.4) <= 2
    A3, A4 = FO.breakouts_section(recs), FO.qualifiers_section(recs, "uptrend")
    bo, qs = FO.breaking_out(recs), FO.qualifiers(recs)
    assert f"### 3.4 Every stock breaking out, with its earnings — {len(bo)}" in A3
    rows = [x for x in A3[A3.index(f"### 3.4 Every stock breaking out, with its earnings — {len(bo)}"):] if x.startswith("| [")]
    assert len(rows) == len(bo) and all(f"[{r['symbol']}]" in row for (r, _), row in zip(bo, rows))
    assert [x for x in A4 if x.startswith("#### ")] == [f"#### [{r['symbol']}](companies/{r['symbol']}.md) — {r['company']}" for r in qs + FO.qualifiers(recs, "one_short")]
    assert "APOLLOHOSP" in [r["symbol"] for r in qs]                      # its earnings qualify
    block = A4[A4.index(next(x for x in A4 if x.startswith("#### [APOLLOHOSP]"))):]
    for head in ("- **Where the price is.**", "- **The base forming.**", "- **Breakouts.**", "- **Volume.**", "- **What a breakout will take.**"):
        assert any(x.startswith(head) for x in block[:10]), head
    page = (run.out / "companies" / "APOLLOHOSP.md").read_text()
    assert "**What a breakout will take.**" in page and "**Volume.** The last 3 weeks traded" in page and "Normal volume (the average of the last 50 sessions)" in page


def test_volume_in_words():
    r = frec([])
    r["volume"].update(recent_vs_before=1.25, up_vs_down=1.25, up_weeks=["2026-11-06", "2026-11-13"], down_weeks=["2026-10-09"])
    s = FO.volume_line(r)
    assert "1,200 shares a day" in s and "volume is rising" in s and "(more on the way up)" in s
    assert "2 up weeks on 1.5x+ the 10-week average volume (2026-11-06, 2026-11-13) against 1 such down week (2026-10-09) — accumulation." in s
    r["volume"].update(recent_vs_before=0.75, up_vs_down=0.8, up_weeks=[], down_weeks=["2026-10-09"])
    s = FO.volume_line(r)
    assert "volume is drying up" in s and "(more on the way down)" in s and "— distribution." in s
    r["volume"].update(recent_vs_before=1.24, up_vs_down=1.24, up_weeks=[], down_weeks=[])
    s = FO.volume_line(r)
    assert "about the same" in s and "more on the way" not in s and "neither buying nor selling stands out" in s
    r["volume"].update(recent_vs_before=0.76, up_vs_down=0.81)
    assert "about the same" in FO.volume_line(r) and "more on the way" not in FO.volume_line(r)
    base = {**pat(stage="forming"), "checks": [{"key": "dryup_low", "result": "pass", "measured": "QUIET"}, {"key": "accumulation", "result": "n/a", "measured": "NOT"}]}
    s = FO.volume_line(frec([base]))
    assert "Inside the cup with handle (forming) — dry-up near the low: QUIET." in s and "NOT" not in s
    r["volume"] = None
    assert FO.volume_line(r) == "- **Volume.** Too little history to measure."


def bpat(sym_status="Breakout on 2026-01-01 over the pivot", vol=0.55, **kw):
    p = pat(**kw)
    p.update(status=sym_status, pivot=90.0, checks=[{"key": "breakout_volume", "result": "pass" if vol >= 0.4 else "FAIL", "value": vol, "measured": ""}])
    return p


def test_the_breakouts_section_sorts_the_stocks():
    recs = [frec([bpat(since=3, qualifies=True)], "PASS"), frec([bpat(since=10, failed=1)], "ONE"), frec([bpat(since=7, failed=3)], "EARN", qualifies=True),
            frec([bpat(since=8, failed=2)], "REST"), frec([bpat(since=100, qualifies=True)], "OLD", qualifies=True)]
    A = FO.breakouts_section(recs)
    md = "\n".join(A)
    part = lambda a, b: [x.split("](")[0].split("[")[1] for x in md.split(a, 1)[1].split(b, 1)[0].splitlines() if x.startswith(("**[", "| ["))]   # noqa: E731
    assert "**4**, of which **1** broke out in the last 5 sessions" in md
    assert "### 3.2 Breakouts that pass the chart rules, or are one rule short — 2" in A and part("### 3.2", "### 3.3") == ["PASS", "ONE"]
    assert "### 3.3 Other breakouts on earnings that qualify or are one rule short — 1" in A and part("### 3.3", "### 3.4") == ["EARN"]
    assert part("### 3.4", "\n\n## ") == ["PASS", "EARN", "REST", "ONE"]                                    # the newest first
    assert "| Passes every core chart rule | 0 | 0 | 0 | 1 | 0 | 1 |" in A and "| Three or more short | 1 | 0 | 0 | 0 | 0 | 1 |" in A
    assert "| **All** | 1 | 0 | 0 | 3 | 0 | 4 |" in A
    assert "| Earnings qualify | 25.0% | 40.0% |" in A and "| Fail *ROE* — return on equity of 17%+ | 75.0% | 60.0% |" in A
    block = md.split("**[PASS]", 1)[1].split("**[ONE]", 1)[0]
    assert "- **Breaking out now — 3 sessions ago:** Cup with handle — Breakout on 2026-01-01 over the pivot. It passes every core chart rule." in block
    assert "- **Earnings: fail 2 core rules.**" in block and "- **What fails:** sales growth: sales +10.0%; ROE: 12.0%." in block
    assert "- **Reading:** A breakout without a strong quarter behind it (EPS +30.0% on sales +10.0%); the breakout passes every core chart rule." in block
    assert "**Broke out — 10 sessions ago:**" in md and "It fails 1 core chart rule: r0." in md
    row = next(x for x in A if x.startswith("| [EARN]"))
    assert "| 2026-01-01 | +55.0% | +5.0% | 3 | **qualify** |" in row and "| 16% · 15% |" in row
    assert "| 2026-01-01 · **now** |" in next(x for x in A if x.startswith("| [PASS]"))
    assert "| 2: r0, r1 | sales growth, ROE |" in next(x for x in A if x.startswith("| [REST]"))
    r = frec([bpat(since=3, failed=2, on=True, v=dict(V_STRONG, latest="Sep 2026", sales_growth=0.3, sales_kind="growth"))], "ON")
    s = FO.at_breakout(r, r["patterns"][0])
    assert "the latest quarter known that day was Sep 2026 (EPS +80.0%, sales +30.0%); the breakout came 3 sessions after those results — **on the results**." in s
    r["patterns"][0]["link"].update(estimated=True, sessions_since_results=1, on_results=False)
    assert "1 session after those results (the results date is an estimate)" in FO.at_breakout(r, r["patterns"][0])


def test_verify_checks_the_two_sections(run):
    import verify as V
    recs = {s: r for s, r in run.recs.items()}
    meta = {"as_of": run.as_of, "since": run.since, "latest_quarter": "Sep 2026", "window_from": "2024-09-27", "dated": ST.dated(list(recs.values())), "market_phase": "uptrend"}
    md = run.A.render({"meta": meta, "companies": sorted(recs.values(), key=lambda r: r["symbol"])})
    good = V.t9_sections(recs, run.as_of, md)
    assert good["bad"] == [] and good["volumes"] == 3 and good["qualify"] >= 1
    block = "#### [APOLLOHOSP]" + md.split("#### [APOLLOHOSP]", 1)[1].split("\n### 4.3", 1)[0].split("\n#### ", 1)[0]
    assert len(V.t9_sections(recs, run.as_of, md.replace(block, ""), volumes=False)["bad"]) == 1          # a qualifier's chart not written up
    sym = next(s for s in recs if s in V._listed(md, "### 3.4 ", "## 4. "))
    row = next(x for x in md.split("### 3.4 ", 1)[1].splitlines() if x.startswith(f"| [{sym}]"))
    assert len(V.t9_sections(recs, run.as_of, md.replace(row + "\n", ""), volumes=False)["bad"]) == 1    # a breakout left out of the table
    import copy
    bad = copy.deepcopy(recs)
    bad["APOLLOHOSP"]["volume"]["breakout_needs"] += 5
    assert len(V.t9_sections(bad, run.as_of, md)["bad"]) == 1
    bad = copy.deepcopy(recs)
    bad["APOLLOHOSP"]["earnings"]["qualifies"] = False
    assert V.t9_sections(bad, run.as_of, md, volumes=False)["bad"]


# ---------------------------------------------------------------- the document's newer passages beside the price: kinds, cycle, P/E

def test_the_pe_as_it_stood_with_the_quarters_known():
    c = company()
    four = lambda end: sum(c.eps_q[q] for q in QUARTERS[QUARTERS.index(end) - 3:QUARTERS.index(end) + 1])       # noqa: E731
    with EG:
        assert RS.pe_known(c, 13, 1000.0) == pytest.approx(1000 / four("Sep 2026"))
        assert RS.pe_known(c, 9, 500.0) == pytest.approx(500 / four("Sep 2025"))              # nothing of the four quarters announced later
        assert RS.pe_known(c, 4, 100.0) == pytest.approx(100 / four("Jun 2024"))
        assert RS.pe_known(c, 3, 100.0) is None and RS.pe_known(c, 0, 100.0) is None          # under four quarters known
        once = company(exceptional=[0.0] * 8 + [40.0] + [0.0] * 4)                            # ₹40 crore of Sep 2025's profit is a one-off
        assert RS.pe_known(once, 9, 500.0) == pytest.approx(500 / (four("Sep 2025") - 40.0 / EGT.SHARES))
        assert RS.pe_known(once, 13, 500.0) == pytest.approx(500 / four("Sep 2026"))
        loss = company()
        for q in QUARTERS[-4:]:
            loss.eps_q[q] = -1.0
        assert RS.pe_known(loss, 13, 500.0) is None and RS.pe_known(loss, 9, 500.0) is not None
        c.late_action = "2026-11-30"
        assert RS.pe_known(c, 13, 1000.0) is None


def test_the_change_since_the_markets_low():
    days = sessions(13)                                                                       # from Monday 8 July 2024
    b = bars([100.0] * 10 + [50.0, 60.0, 75.0])
    assert CN.since_low(b, {"low": days[10]}) == pytest.approx(0.5)
    assert CN.since_low(b, {"low": "2024-07-13"}) == pytest.approx(-0.25)                     # a Saturday: the Monday after (100 → 75)
    assert CN.since_low(b, {"low": days[0]}) == pytest.approx(-0.25)
    assert CN.since_low(b, {"low": "2024-07-05"}) is None                                     # before the stock's first day on file
    assert CN.since_low(b, None) is None


def test_the_years_breakouts_by_kind_of_stock():
    recs = [frec([pat(best=0.30, qualifies=True)], "G1", kind="growth", since_market_low=0.4),
            frec([pat(best=0.20)], "G2", kind="growth", since_market_low=0.2, trend="downtrend"),
            frec([pat(best=0.19)], "C1", kind="cyclical", since_market_low=0.1, trend="sideways"),
            frec([pat(best=0.22)], "T1", kind="turnaround", since_market_low=None),
            frec([pat(best=0.90, estimated=True)], "O1", kind="other", since_market_low=-0.1)]
    recs[0]["earnings"]["young"] = True
    ks = ST.kind_study(recs)
    rows = {x["label"]: x for x in ks["rows"]}
    assert [rows[k]["n"] for k in ("Growth stocks", "Cyclicals", "Turnarounds", "Other")] == [2, 1, 1, 0]      # the estimated date is left out
    assert rows["Growth stocks"]["gain"] == 1.0 and rows["Cyclicals"]["gain"] == 0.0 and ks["all"]["n"] == 4
    assert ks["winners"] == 3 and ks["of_winners"]["growth"] == pytest.approx(2 / 3) and ks["of_winners"]["turnaround"] == pytest.approx(1 / 3)
    assert ks["of_breakouts"]["growth"] == 0.5 and ks["of_breakouts"]["cyclical"] == 0.25 and ks["of_winners"]["cyclical"] == 0.0
    sl = {x["label"]: x for x in ST.since_low_study(recs)}
    assert sl["Growth stocks"]["n"] == 2 and sl["Growth stocks"]["since"] == pytest.approx(0.3) and sl["Growth stocks"]["uptrend"] == 0.5
    assert sl["Growth stocks"]["pattern"] == 0.5 and sl["Cyclicals"]["since"] == pytest.approx(0.1) and sl["Cyclicals"]["uptrend"] == 0.0
    assert sl["Turnarounds"]["n"] == 1 and sl["Turnarounds"]["priced"] == 0 and sl["Turnarounds"]["since"] is None
    assert sl["Young growth stocks"]["n"] == 1 and sl["Young growth stocks"]["since"] == pytest.approx(0.4)
    assert sl["All companies"]["n"] == 5 and sl["All companies"]["since"] == pytest.approx(0.15)


def test_the_years_breakouts_by_the_pe_they_began_from():
    recs = [frec([pat(pe=30.0, best=0.3, now=0.25, since=200), pat(pe=45.0, best=0.3, now=0.30, since=100)], "A", pe=60.0),
            frec([pat(pe=10.0, best=0.0, now=-0.05)], "B", pe=9.0),
            frec([pat(pe=None, best=0.5, now=0.4)], "C", pe=30.0),                            # no P/E on the day: a loss then
            frec([pat(pe=70.0, best=0.4, now=0.21)], "D", pe=50.0),
            frec([pat(pe=200.0, best=0.9, now=0.5, estimated=True)], "E"),
            frec([pat(pe=25.0, best=0.2, now=0.20)], "F", pe=None),                           # no P/E today
            frec([pat(pe=50.0, best=0.2, now=0.19)], "G", pe=80.0),                           # 19% above the pivot: not yet
            frec([pat(pe=40.0, best=0.2, now=0.20)], "H", pe=44.0)]                           # exactly 20%
    ps = ST.pe_study(recs)
    assert [(x["label"], x["n"]) for x in ps["rows"]] == [("under 25", 1), ("25–50", 5), ("60–115", 1), ("none", 1)]
    assert [(r["symbol"], p["link"]["pe"]) for r, p in ps["advanced"]] == [("A", 30.0), ("D", 70.0), ("H", 40.0)]   # A by its earliest breakout
    assert ps["then"] == 40.0 and ps["now"] == 50.0 and ps["expanded"] == pytest.approx(2 / 3)       # dearer today for A and H, not for D


def test_the_kind_and_the_pe_in_a_line():
    r = frec([])
    assert FO.kind_line(r) == ("- **Kind and P/E (shown, not judged):** a growth stock; P/E 30.0, in the 25–50 at which most of the biggest winners "
                               "began; a year ago 40.0.")
    r["earnings"].update(young=True, listed="2023-05-10", pe=20.0, pe_band="under 25", pe_year_ago=None)
    assert "a growth stock, young (listed 2023-05-10); P/E 20.0, under the 25–50 at which" in FO.kind_line(r) and "a year ago" not in FO.kind_line(r)
    c = frec([], kind="cyclical", pe=70.0)
    assert "a cyclical (Cement), with no hint of an earnings slowdown in the latest quarter; P/E 70.0, in the range the winners' P/Es expanded to" in FO.kind_line(c)
    c["earnings"].update(cyclical_slowdown=True, slowdown_hint="HINT", pe=120.0, pe_band="over 115")
    assert "a cyclical (Cement) — **with the first hint of an earnings slowdown**: HINT; P/E 120.0, above the 60–115" in FO.kind_line(c)
    t = frec([], kind="turnaround", pe=55.0)
    assert "a turnaround (a loss in Mar 2024, a profit in Mar 2026); P/E 55.0, above the 25–50 at which" in FO.kind_line(t)
    o = frec([], kind="other", pe=None)
    assert FO.kind_line(o).endswith("neither a growth stock nor a cyclical or turnaround; no P/E (a loss).")
    r["earnings"].update(pe_lowest_in_group=True, pe_group_n=7, pe_group_median=33.0, pe_low_justified=True)
    assert "**the lowest P/E of its industry** (7 companies, median 33.0) — low for a reason; **a lower P/E that the decelerating earnings explain**" in FO.kind_line(r)
    assert FO.e_rule("growth_slowing") == "growth slowing"


def _names(lines, start, end=None):
    md = "\n".join(lines).split(start, 1)[1]
    md = md.split(end, 1)[0] if end else md
    return [x.split("](")[0].split("[")[1] for x in md.splitlines() if x.startswith("| [")]


CYCLE = {"from": "2020-01-01", "to": "2026-12-08", "history_years": 6.9, "bears": [{"high": "2020-01-17", "low": "2020-03-23", "fall": 0.383}],
         "falls": [{"high": "2020-01-17", "low": "2020-03-23", "fall": 0.383}, {"high": "2024-09-26", "low": "2025-02-28", "fall": 0.188}],
         "in_bear": False, "high": "2024-09-26", "below_high": 0.009, "bull_from": "2020-03-23", "bull_years": 6.7,
         "last_fall": {"high": "2024-09-26", "low": "2025-02-28", "fall": 0.188}, "since_last_low_years": 1.8, "since_last_low": 0.222}


def test_the_market_cycle_section():
    def cyc(sym, pats, slow=True, **kw):
        r = frec(pats, sym, kind="cyclical", **kw)
        r["earnings"].update(cyclical_slowdown=slow, slowdown_hint="HINT" if slow else "")
        return r

    def yg(sym, pats, kind="growth", young=True):
        r = frec(pats, sym, kind=kind, since_market_low=0.5)
        r["earnings"]["young"] = young
        return r
    recs = [cyc("UP", [], below=0.01, since_market_low=0.1), cyc("ABOVE", [pat(now=0.05)], trend="downtrend", below=0.02, since_market_low=0.2),
            cyc("BELOW", [pat(now=-0.01)], trend="downtrend"), cyc("FINE", [], slow=False), cyc("FLAT", [pat(now=0.0)], trend="sideways"),
            yg("YQ", [pat(qualifies=True)]), yg("YONE", [pat(failed=1)]), yg("YBAD", [pat(failed=3)]), yg("OLD", [pat(qualifies=True)], young=False),
            yg("YCYC", [pat(qualifies=True)], kind="cyclical")]
    for r in recs:
        r.setdefault("since_market_low", None)
    A = CY.cycle_section(recs, {"market_cycle": CYCLE}, 11)
    md = "\n".join(A)
    assert A[0] == "## 11. Connection: the market cycle — growth, cyclical and turnaround stocks"
    assert "began at the low of 2020-03-23: 6.7 years ago" in md and "since the market's low of 2025-02-28" in md and "the index itself is up 22.2%" in md
    assert "| Cyclicals † | 6 | +20.0% |" in md and "| Young growth stocks † | 3 | +50.0% |" in md
    assert "growth stocks are up a median +50.0% and cyclicals +20.0%: growth stocks have led" in md
    assert _names(A, "**Cyclicals in a rally", "**Young growth stocks") == ["UP", "ABOVE"]                       # the nearest its high first
    assert "(2): a cyclical in an uptrend" in md and "| HINT | downtrend | 2.0% |" in md
    assert _names(A, "**Young growth stocks with a pattern") == ["YQ", "YONE"] and "one rule short** (2)" in md
    assert CY.rally(recs[0]) and CY.rally(recs[1]) and not CY.rally(recs[2]) and not CY.rally(recs[4])
    none = "\n".join(CY.cycle_section(recs, {}, 11))
    assert "No index history on file" in none and "since the market's low" not in none
    recs[5]["since_market_low"], recs[6]["since_market_low"], recs[7]["since_market_low"], recs[8]["since_market_low"] = 0.05, 0.05, 0.05, 0.05
    assert "cyclicals have led — not what the document says" in "\n".join(CY.cycle_section(recs, {"market_cycle": CYCLE}, 11))


def test_the_pe_section():
    def comp(sym, pats=(), rising=True, strong=True, pe=30.0, then=40.0, failed=("roe",), trend="uptrend", **kw):
        r = frec(list(pats), sym, pe=pe, pe_then=then, trend=trend, **kw)
        r["earnings"].update(profits_rising=rising, _strong=strong, failed_core=list(failed))
        return r
    recs = [comp("TWO", failed=("roe", "group"), pe=10.0), comp("HELD", trend="sideways", pe=36.0), comp("CLEAN", pe=20.0, failed=(), qualifies=True),
            comp("DEARER", pe=41.0), comp("FLATEPS", rising=False), comp("WEAK", strong=False), comp("NOPE", pe=None),
            comp("BASE", [{**pat(stage="forming", failed=1), "to_pivot": 0.04, "pivot": 104.0}], pe=38.0),
            comp("QJUST", [pat(qualifies=True, pe=22.0, now=0.3, best=0.4)], rising=False), comp("QLOW", [pat(qualifies=True, since=5)], rising=False)]
    recs[8]["earnings"].update(pe_low_justified=True)
    recs[9]["earnings"].update(pe_lowest_in_group=True)
    recs[4]["earnings"].update(pe_low_justified=True)                                         # no qualifying pattern: not listed there
    A = CY.pe_section(recs, 12)
    md = "\n".join(A)
    assert A[0] == "## 12. Connection: the P/E a move begins from"
    assert _names(A, "**Earnings rising, the P/E compressed", "**The P/E's two wrong uses") == ["CLEAN", "HELD", "BASE", "TWO"]   # fewest failed rules, then most compressed
    assert "(4): \"companies whose profits" in md and "Not in an uptrend: 1 of the 4." in md
    assert "| 38.0 (40.0) | fails roe | uptrend | 10.0% | Cup with handle | 4.0% | r0 |" in md
    assert "A low P/E that decelerating earnings explain** (\"so low P/E was justified\") — 1: [QJUST](companies/QJUST.md) (30.0)." in md
    assert "— 1: [QLOW](companies/QLOW.md) (30.0; fails roe)." in md
    assert "**P/E expansion.** 1 companies stand 20%+ above the pivot" in md and "median P/E was 22.0 on the day of the breakout and is 30.0 today" in md
    assert "| Under 25 † | 1 |" in md and "| No P/E † | 1 |" in md


def test_the_run_carries_the_kind_and_the_pe(run):
    import verify as V
    for s, r in run.recs.items():
        e = r["earnings"]
        assert e["kind"] in ("growth", "cyclical", "turnaround", "other") and "pe" in e and "growth_slowing" in e and all("pe" in p["link"] for p in r["patterns"])
    assert run.recs["APOLLOHOSP"]["earnings"]["kind"] == "growth" and 20 < run.recs["APOLLOHOSP"]["earnings"]["pe"] < 200
    low = run.A._CYCLE["last_fall"]["low"]
    assert run.recs["APOLLOHOSP"]["since_market_low"] is not None
    good = V.t10_pe(run.recs, run.as_of, low)
    assert good["bad"] == [] and good["patterns"] > 10 and good["since_low"] >= 2
    import copy
    bad = copy.deepcopy(run.recs)
    p = next(p for p in bad["TDPOWERSYS"]["patterns"] if p["link"]["pe"] is not None)
    p["link"]["pe"] *= 1.02
    assert len(V.t10_pe(bad, run.as_of, low)["bad"]) == 1
    bad = copy.deepcopy(run.recs)
    bad["APOLLOHOSP"]["since_market_low"] += 0.01
    assert len(V.t10_pe(bad, run.as_of, low)["bad"]) == 1
    old = next(p for p in run.recs["TDPOWERSYS"]["patterns"] if p["stage"] == "breakout" and p["link"]["next_result"] and p["link"]["pe"])
    with EG:
        c = EG.D.load_prices(EG.D.load("TDPOWERSYS"))
        later = RS.pe_known(c, old["link"]["known_at_end"] + 1, 100.0)
    assert later != RS.pe_known(c, old["link"]["known_at_end"], 100.0)                        # a quarter announced after the breakout changes it
    page = (run.out / "companies" / "APOLLOHOSP.md").read_text()
    assert "### The market cycle, weeding out, and the P/E (§2)" in page and "**A growth stock**" in page and "**P/E " in page


# ---------------------------------------------------------------- ratings

def test_a_score_is_read_off_a_line_and_a_grade_off_the_score():
    pts = ((0.0, 0), (0.25, 60), (0.40, 80), (0.70, 100))
    assert [RT.scale(x, pts) for x in (-1.0, 0.0, 0.25, 0.40, 0.70, 5.0)] == [0.0, 0.0, 60.0, 80.0, 100.0, 100.0]
    assert RT.scale(0.125, pts) == pytest.approx(30.0) and RT.scale(0.55, pts) == pytest.approx(90.0) and RT.scale(None, pts) is None
    assert RT.scale(0.197, T.RATE_SALES) == pytest.approx(68.95) and RT.scale(0.20, T.RATE_SALES) == 70.0      # 19.7% against the 20% rule
    assert RT.scale(0.10, ((0.05, 60), (0.25, 0))) == pytest.approx(45.0)                                      # a falling line
    assert [RT.grade(x) for x in (100, 85, 84.99, 75, 74.99, 65, 64.99, 55, 54.99, 40, 39.99, 25, 24.99, 0, None)] == \
        ["A+", "A+", "A", "A", "B+", "B+", "B", "B", "C", "C", "D", "D", "E", "E", "—"]
    assert sum(w for _, _, w in T.RATE_EARNINGS) == 100 and sum(w for _, _, w in T.RATE_CHART) == 100


def erec(**over):
    """An earnings record that stands exactly on every minimum of the document; `over` changes a rule: key=(result, value)."""
    base = {"fresh": ("pass", 70), "eps_latest": ("pass", 0.25), "excl_one_offs": ("pass", 0.25), "sales_growth": ("pass", 0.20),
            "operations": ("pass", 0.0), "margin_steady": ("pass", 0.0), "pat_vs_sales": ("pass", 0.0), "no_dilution": ("pass", 0.01),
            "decelerating": ("pass", None), "group": ("pass", 1.0), "annual_growth": ("pass", 0.25), "roe": ("pass", 0.17),
            "growth_slowing": ("pass", 0.0), "stability": ("pass", 0.10), "eps_each_year": ("pass", None)}
    flags = {k: over.pop(k) for k in ("hold", "accelerating", "one_quarter_decel", "eps_cagr", "roe", "annual_latest", "latest") if k in over}
    base.update(over)
    e = {"latest": "Sep 2026", "hold": False, "accelerating": False, "one_quarter_decel": False, "eps_cagr": 0.25, "roe": 0.17, "annual_latest": 0.25,
         "checks": [{"key": k, "result": r, "value": v, "measured": k.upper()} for k, (r, v) in base.items()]}
    e.update(flags)
    return e


def test_the_earnings_rating_part_by_part():
    r = RT.earnings(erec(), [True, True, True], 3)
    parts = {p["key"]: p for p in r["parts"]}
    assert [p["key"] for p in r["parts"]] == ["growth", "quality", "trend", "annual", "roe", "group"]
    assert parts["growth"]["score"] == pytest.approx(0.40 * 60 + 0.25 * 60 + 0.35 * 70)                 # 63.5
    assert parts["quality"]["score"] == pytest.approx(0.30 * 60 + 0.30 * 75 + 0.25 * 70 + 0.15 * 100)    # 73
    assert parts["trend"]["score"] == pytest.approx(0.35 * 100 + 0.65 * 65)                            # 77.25
    assert parts["annual"]["score"] == pytest.approx(0.30 * 100 + 0.40 * 65 + 0.15 * 100 + 0.15 * 100)  # 86
    assert parts["roe"]["score"] == 65.0 and parts["group"]["score"] == 75.0
    assert r["score"] == pytest.approx(0.30 * 63.5 + 0.15 * 73 + 0.15 * 77.25 + 0.25 * 86 + 0.10 * 65 + 0.05 * 75) and r["grade"] == "B+" and not r["stale"]
    # the eMudhra case: sales up 19.7% fails the 20% rule and costs a tenth of a point; sales flat costs seven
    near = RT.earnings(erec(sales_growth=("FAIL", 0.197)), [True] * 3, 3)
    assert r["score"] - near["score"] == pytest.approx(0.30 * 0.35 * (70 - 68.95)) and near["grade"] == "B+"
    assert r["score"] - RT.earnings(erec(sales_growth=("FAIL", 0.0)), [True] * 3, 3)["score"] == pytest.approx(0.30 * 0.35 * 70)
    best = RT.earnings(erec(eps_latest=("pass", 0.90), excl_one_offs=("pass", 0.90), sales_growth=("pass", 0.50), operations=("pass", 0.40),
                            margin_steady=("pass", 0.04), pat_vs_sales=("pass", 0.30), group=("pass", 5.0), stability=("pass", 0.02),
                            hold=True, eps_cagr=0.60, roe=0.55), [True] * 3, 3)
    assert best["score"] == pytest.approx(100.0) and best["grade"] == "A+"


def test_the_earnings_rating_on_a_turnaround_a_loss_and_rules_not_judged():
    s = lambda e, last3=(True, True, True), up=3: {p["key"]: p for p in RT.earnings(e, list(last3), up)["parts"]}       # noqa: E731
    it = lambda part, i: part["items"][i]["score"]                                                                   # noqa: E731
    turn = s(erec(eps_latest=("pass", None), excl_one_offs=("pass", None), operations=("pass", None), pat_vs_sales=("pass", None)))
    assert it(turn["growth"], 0) == 80 and it(turn["growth"], 1) == 80 and it(turn["quality"], 0) == 80 and it(turn["quality"], 2) == 85
    loss = s(erec(eps_latest=("FAIL", None), excl_one_offs=("FAIL", None), operations=("FAIL", None), pat_vs_sales=("FAIL", None)))
    assert it(loss["growth"], 0) == 0 and it(loss["growth"], 1) == 0 and it(loss["quality"], 0) == 0 and it(loss["quality"], 2) == 0
    bank = s(erec(margin_steady=("n/a", None), no_dilution=("n/a", None)))                # a lender: no margin; too small a profit: no share count
    assert it(bank["quality"], 1) is None and bank["quality"]["score"] == pytest.approx((0.30 * 60 + 0.25 * 70) / 0.55)
    assert it(s(erec(no_dilution=("FAIL", 0.15)))["quality"], 3) == pytest.approx(30.0)
    assert it(s(erec(margin_steady=("FAIL", -0.03)))["quality"], 1) == pytest.approx(30.0)
    for flags, want in (({}, 65), ({"accelerating": True}, 85), ({"hold": True, "accelerating": True}, 100), ({"one_quarter_decel": True, "accelerating": True}, 35),
                        ({"one_quarter_decel": True, "hold": True}, 35)):
        assert it(s(erec(**flags))["trend"], 1) == want
    assert it(s(erec(decelerating=("FAIL", None), hold=True))["trend"], 1) == 0 and it(s(erec(decelerating=("n/a", None)))["trend"], 1) is None
    assert it(s(erec(), (True, False, True))["trend"], 0) == pytest.approx(200 / 3) and it(s(erec(), ())["trend"], 0) is None
    assert [it(s(erec(), up=k)["annual"], 0) for k in (0, 1, 2, 3, None)] == [0, 25, 55, 100, 0]
    assert it(s(erec(eps_cagr=None))["annual"], 1) == 75 and it(s(erec(eps_cagr=None, annual_growth=("FAIL", None)))["annual"], 1) == 0
    assert it(s(erec(eps_cagr=0.36))["annual"], 1) == 85
    assert it(s(erec(growth_slowing=("FAIL", -0.3), annual_latest=0.10))["annual"], 2) == pytest.approx(24.0)
    assert it(s(erec(growth_slowing=("n/a", None)))["annual"], 2) is None
    assert it(s(erec(stability=("FAIL", 0.25)))["annual"], 3) == pytest.approx(50.0) and it(s(erec(stability=("FAIL", None)))["annual"], 3) == 0
    assert s(erec(roe=None))["roe"]["score"] == 0 and s(erec(roe=0.25))["roe"]["score"] == 85
    assert s(erec(group=("n/a", None)))["group"]["score"] == 0 and s(erec(group=("FAIL", 0.0)))["group"]["score"] == 0 and s(erec(group=("pass", 3.0)))["group"]["score"] == 100
    stale = RT.earnings(erec(fresh=("FAIL", 300)), [True] * 3, 3)
    assert stale["stale"] and stale["score"] == pytest.approx(RT.earnings(erec(), [True] * 3, 3)["score"] / 2)
    assert RT.earnings(erec(latest=None), [], None) is None


def crec(patterns, trend="uptrend", below=0.0, rs=0.25, rs_low=0.0, reading="buying — heavier volume as the price rises", ud=2.0, up=2, down=0, **kw):
    return {"price_history": True, "patterns": patterns, "main": 0 if patterns else None, "trend": trend, "snapshot": {"below_high": below},
            "rs_26w": rs, "rs_below_high": rs_low, "recent_volume": {"reading": reading, "vs_before": 1.5, "price": 0.05},
            "volume": {"up_vs_down": ud, "up_weeks": ["w"] * up, "down_weeks": ["w"] * down}, **kw}


def cpat(passed=14, failed=0, na=1, **kw):
    p = pat(qualifies=failed == 0, failed=failed, **kw)
    p["checks"] = ([{"key": f"p{i}", "core": True, "result": "pass"} for i in range(passed)] + [{"key": f"f{i}", "core": True, "result": "FAIL"} for i in range(failed)]
                   + [{"key": f"n{i}", "core": True, "result": "n/a"} for i in range(na)] + [{"key": "soft", "core": False, "result": "FAIL"}])
    return p


def test_the_chart_rating_part_by_part():
    top = RT.chart(crec([cpat(stage="forming")]))
    assert [p["score"] for p in top["parts"]] == [100.0, 100.0, 100.0, 100.0] and top["score"] == 100.0 and top["grade"] == "A+"
    part = lambda rec, k: next(p for p in RT.chart(rec)["parts"] if p["key"] == k)                                    # noqa: E731
    assert part(crec([cpat(12, 2, stage="forming")]), "pattern")["score"] == pytest.approx(100 * (12 / 14) ** 2)     # the rules not judged do not count
    assert part(crec([cpat(12, 2, now=0.05)]), "pattern")["score"] == pytest.approx(100 * (12 / 14) ** 2)            # a breakout above its pivot keeps it all
    assert part(crec([cpat(14, 0, now=-0.04)]), "pattern")["score"] == pytest.approx(70.0)                           # 4% under the pivot: 70% of it
    assert part(crec([cpat(14, 0, now=-0.20)]), "pattern")["score"] == pytest.approx(40.0)                           # 8%+ under: 40%
    assert "back under it" in part(crec([cpat(14, 0, now=-0.04)]), "pattern")["items"][0]["measured"]
    assert part(crec([]), "pattern")["score"] == 0.0
    assert part(crec([], trend="sideways", below=0.125), "trend")["score"] == pytest.approx(40 + 15) and part(crec([], trend="downtrend", below=0.5), "trend")["score"] == 10
    assert part(crec([], trend="too little history"), "trend")["score"] is None
    weak = part(crec([], rs=-0.031, rs_low=0.305), "rs")
    assert weak["items"][0]["score"] == pytest.approx(50 - 50 * 0.031 / 0.25) and weak["items"][1]["score"] == 0.0
    assert weak["score"] == pytest.approx(0.6 * (50 - 6.2))
    assert part(crec([], rs=None, rs_low=None), "rs")["score"] is None and part(crec([], rs_low=0.02), "rs")["items"][1]["score"] == 100.0
    vol = part(crec([], reading="rising on lighter volume", ud=0.81, up=1, down=1), "volume")
    assert [i["score"] for i in vol["items"]] == [40.0, pytest.approx(31.0), 50.0] and vol["score"] == pytest.approx(0.4 * 40 + 0.3 * 31 + 0.3 * 50)
    assert part(crec([], reading="selling — heavier volume as the price falls", ud=0.4, up=0, down=3), "volume")["score"] == 0.0
    assert set(T.RATE_VOLUME_3W) == {"buying — heavier volume as the price rises", "heavier volume with the price flat",
                                     "selling drying up — lighter volume as the price falls", "quiet — lighter volume with the price flat",
                                     "volume about the same as before", "rising on lighter volume", "selling — heavier volume as the price falls"}
    new = RT.chart(crec([], trend="too little history", rs=None, rs_low=None, recent_volume=None, volume=None))   # a new listing: only the pattern is rated
    assert new["score"] == 0.0 and [p["score"] for p in new["parts"]] == [0.0, None, None, None]
    assert RT.chart({"price_history": False}) is None
    emudhra = RT.chart(crec([cpat(8, 6, 0, now=-0.136)], trend="sideways", below=0.284, rs=-0.031, rs_low=0.305, reading="rising on lighter volume", ud=0.81, up=1, down=1))
    assert emudhra["grade"] == "D" and emudhra["score"] == pytest.approx(0.35 * 100 * (8 / 14) ** 2 * 0.4 + 0.20 * 40 + 0.25 * 0.6 * 43.8 + 0.20 * 40.3)


def test_the_overall_rating_and_its_words():
    e, c = {"score": 75.2, "grade": "A"}, {"score": 27.4, "grade": "D"}
    assert RT.overall(e, c) == {"score": pytest.approx(51.3), "grade": "C"}
    assert RT.overall(e, None) == {"score": None, "grade": "—"} and RT.overall(None, c)["score"] is None
    rec = {"rating": {"overall": RT.overall(e, c), "earnings": e, "chart": c}}
    assert RT.cell(rec) == "**C 51** · E A 75 · C D 27" and RT.cell({}) == "**—** · E — · C —"
    assert RT.line(rec).startswith("**Rating: C 51** — earnings A 75, chart D 27 (a score out of 100; A+ 85+, A 75+, B+ 65+, B 55+, C 40+, D 25+, E below)")
    full = RT.rate(crec([cpat(stage="forming")]), erec(), [True] * 3, 3)
    assert full["overall"]["score"] == pytest.approx((full["earnings"]["score"] + 100.0) / 2) and full["overall"]["grade"] == "A+"
    tb = RT.table(full["earnings"])
    assert tb[2].startswith("| **Latest quarter's growth** (30%) — **64** | EPS on the same quarter a year earlier | EPS_LATEST | 60 |")
    assert tb[3].startswith("|  | … with exceptional items taken out |") and len(tb) == 2 + 3 + 4 + 2 + 4 + 1 + 1 and RT.table(None) == ["Not rated."]


def test_the_run_rates_every_company_and_the_evaluation_adds_the_ratings_up(run):
    import copy
    import verify as V
    for s, r in run.recs.items():
        x = r["rating"]
        assert 0 <= x["overall"]["score"] <= 100 and x["overall"]["grade"] == RT.grade(x["overall"]["score"]), s
        assert x["overall"]["score"] == pytest.approx((x["earnings"]["score"] + x["chart"]["score"]) / 2)
        assert V.rating_faults(r) == [], s
        assert r["recent_volume"] is not None and len(r["recent_volume"]["weeks"]) == 3 and r["rs_below_high"] is not None
    assert run.recs["APOLLOHOSP"]["rating"]["earnings"]["score"] > 70                                    # its earnings qualify
    years = next(i for p in run.recs["APOLLOHOSP"]["rating"]["earnings"]["parts"] for i in p["items"] if i["name"].startswith("EPS higher in each"))
    assert years["score"] == 100 and years["measured"] == "3 of 3 years"                                # EPS up in each of its last 3 years
    page = (run.out / "companies" / "APOLLOHOSP.md").read_text()
    assert "**Rating: " in page and "## The rating, part by part" in page and "### Earnings — " in page and "### Chart — " in page
    recs = sorted(run.recs.values(), key=lambda r: r["symbol"])
    md = run.A.render({"meta": {"as_of": run.as_of, "since": run.since, "latest_quarter": "Sep 2026", "window_from": "2024-09-27",
                                "dated": ST.dated(recs)}, "companies": recs})
    assert "### 1.1 Ratings" in md and "### 1.2 The highest rated — the first 3 of 3" in md and "Rating (overall · earnings · chart)" in md
    assert V.t11_ratings(run.recs, md)["bad"] == [] and V.t11_ratings(run.recs, md)["rated"] == 3
    def resum(x, level):
        """After a change, add the rating up again from the level changed, so that only the check on that level can speak."""
        mean = lambda xs: sum(w * v for w, v in xs) / sum(w for w, _ in xs)                               # noqa: E731
        for k in ("earnings", "chart"):
            if level == "items":
                for p in x[k]["parts"]:
                    p["score"] = mean([(i["weight"], i["score"]) for i in p["items"] if i["score"] is not None])
            if level in ("items", "parts"):
                x[k]["score"] = mean([(p["weight"], p["score"]) for p in x[k]["parts"] if p["score"] is not None])
            x[k]["grade"] = RT.grade(x[k]["score"])
        x["overall"] = RT.overall(x["earnings"], x["chart"])

    def faults(change, level):
        bad = copy.deepcopy(run.recs["APOLLOHOSP"])
        change(bad["rating"])
        if level:
            resum(bad["rating"], level)
        return " | ".join(V.rating_faults(bad))
    E, C = (lambda x, p, i: x["earnings"]["parts"][p]["items"][i]), (lambda x, p, i: x["chart"]["parts"][p]["items"][i])   # noqa: E731
    assert "EPS growth" in faults(lambda x: E(x, 0, 0).update(score=10.0), "items")
    assert "sales growth" in faults(lambda x: E(x, 0, 2).update(score=10.0), "items")
    assert "3-year EPS growth" in faults(lambda x: E(x, 3, 1).update(score=10.0), "items")
    assert "return on equity" in faults(lambda x: E(x, 4, 0).update(score=10.0), "items")
    assert "the pattern scored" in faults(lambda x: C(x, 0, 0).update(score=1.0), "items")
    assert "relative strength" in faults(lambda x: C(x, 2, 0).update(score=99.9), "items")
    assert "the last 3 weeks' volume" in faults(lambda x: C(x, 3, 0).update(score=33.0), "items")
    assert "from its measures" in faults(lambda x: x["earnings"]["parts"][1].update(score=x["earnings"]["parts"][1]["score"] - 5), "parts")
    assert "from its parts" in faults(lambda x: x["chart"].update(score=x["chart"]["score"] - 5), "totals")
    assert "is not the average" in faults(lambda x: x["overall"].update(score=x["overall"]["score"] + 1), None)
    assert "grade E" in faults(lambda x: x["earnings"].update(grade="E"), None)
    assert "outside 0–100" in faults(lambda x: E(x, 0, 0).update(score=130.0), "items")
    wrong = md.replace("### 1.1 Ratings", "### 1.1 Ratings\n\n| A+ | 99 | 0 | 0 | 0 | 0 |", 1)
    assert any("count of grade A+" in x for x in V.t11_ratings(run.recs, wrong)["bad"])


def test_the_rs_line_against_its_own_52_week_high():
    old_high = np.array([3.0] + [1.0] * 60 + [2.0] + [1.5] * 20)            # a higher high more than 52 weeks back does not count
    assert CN.rs_below_high(old_high) == pytest.approx(1 - 1.5 / 2.0)
    assert CN.rs_below_high(np.array([1.0] * 30 + [2.0] + [1.0] * 30 + [1.5])) == pytest.approx(0.25)   # a high 31 weeks back does
    assert CN.rs_below_high(np.array([1.0, 2.0, 3.0])) == 0.0
    assert CN.rs_below_high(None) is None and CN.rs_below_high(np.array([1.0, float("nan")])) is None
