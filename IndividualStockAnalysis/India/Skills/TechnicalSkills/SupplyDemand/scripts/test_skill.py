"""Tests of the SupplyDemand skill: each rule on made-up prices and shareholdings, and the model's answers held to what
it was given.

    python3 -m pytest -q test_skill.py
"""
from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "common"))
sys.path.insert(0, str(HERE))
import llm as L               # noqa: E402
import md as M                # noqa: E402
import stocks as S            # noqa: E402
import verify as V            # noqa: E402

import config as K           # noqa: E402
import judge as J            # noqa: E402
import rules as R            # noqa: E402


def days(n: int, start: str = "2026-01-01") -> list[str]:
    d0, out = dt.date.fromisoformat(start), []
    while len(out) < n:
        if d0.weekday() < 5:
            out.append(d0.isoformat())
        d0 += dt.timedelta(days=1)
    return out


def bars(c, v, trades=None):
    c, v = np.array(c, dtype=float), np.array(v, dtype=float)
    t = np.array(trades if trades is not None else [100.0] * len(c))
    return S.Bars("X", days(len(c)), c, c * 1.01, c * 0.99, v, t, v.copy())


def shp(quarters: dict[str, dict], holders: dict | None = None) -> dict:
    cats = {q: {k: {"shares": s, "pct": p, "holders": None} for k, (s, p) in v.items()} for q, v in quarters.items()}
    return {"categories": cats, "holders": holders or {}, "quarters": sorted(cats, reverse=True)}


# ------------------------------------------------------------------ the daily volume

def test_daily_volume_is_set_against_the_three_months_before():
    b = bars([100 + k for k in range(80)], [1000.0] * 79 + [2000.0])
    d = R.daily(b, 79)
    assert len(d) == K.DAILY_SHOWN and d[-1]["date"] == b.dates[79] and d[-1]["vs_average"] == pytest.approx(1.0)
    assert d[-2]["vs_average"] == pytest.approx(0.0) and d[-1]["move"] == pytest.approx(179 / 178 - 1)
    assert R.avg_before(b, 62) is None and R.avg_before(b, 63) == 1000.0


def test_up_days_on_heavier_volume_than_down_days():
    c, v = [100.0], [1000.0]
    for k in range(1, 120):
        up = k % 2 == 0
        c.append(c[-1] * (1.01 if up else 0.99))
        v.append(2000.0 if up else 1000.0)
    ud = R.updown(bars(c, v), 119)
    assert ud["ratio"] == pytest.approx(2.0, rel=0.05) and ud["ratio_score"] == 100
    flat = R.updown(bars([100.0] * 120, [1000.0] * 120), 119)
    assert flat["ratio"] is None and flat["rally"] is None and flat["up_days"] == 0
    assert M.scale(1.0, K.RATE_UPDOWN) == 50 and M.scale(0.6, K.RATE_UPDOWN) == 0


def test_a_pullback_on_drying_volume():
    c = [100.0 + k for k in range(100)] + [199 - 2 * k for k in range(1, 6)] + [190.0] * 5
    v = [1000.0] * 100 + [500.0] * 5 + [1000.0] * 5
    pb = R.pullback(bars(c, v), len(c) - 1)
    assert pb["from"] == days(110)[99] and pb["sessions"] == 5 and pb["fall"] == pytest.approx(10 / 199)
    assert pb["volume_vs_average"] == pytest.approx(0.5) and pb["score"] == 100
    heavy = R.pullback(bars(c, [1000.0] * 100 + [2000.0] * 5 + [1000.0] * 5), len(c) - 1)
    assert heavy["volume_vs_average"] == pytest.approx(2.0) and heavy["score"] == 0
    assert R.pullback(bars([100.0 + k for k in range(110)], [1000.0] * 110), 109) is None   # no fall: no pullback
    small = [100.0 + k for k in range(100)] + [198.0, 197.5, 197.0] + [197.0] * 7   # under 3%
    assert R.pullback(bars(small, [1000.0] * 110), 109) is None


def test_breakout_volume_is_the_chart_skills_breakout_against_normal():
    b = bars([100.0] * 100, [1000.0] * 90 + [1450.0] + [1000.0] * 9)
    chart = {"main": 0, "patterns": [{"pattern": "Flat base", "breakout_date": b.dates[90], "pivot": 99.0, "qualifies": True}]}
    bo = R.breakout_volume(b, chart, 99)
    assert bo["volume_vs_average"] == pytest.approx(1.45) and 80 < bo["score"] < 100
    assert R.breakout_volume(b, chart, 90 + K.BREAKOUT_SESSIONS + 1) is None         # too long ago
    assert R.breakout_volume(b, {"main": None}, 99) is None and R.breakout_volume(b, None, 99) is None
    assert M.scale(1.5, K.RATE_BREAKOUT) == 100 and M.scale(1.4, K.RATE_BREAKOUT) == 80 and M.scale(1.0, K.RATE_BREAKOUT) == 0


def test_volume_score_is_the_mean_of_what_was_judged():
    ud = {"ratio_score": 100.0, "rally_score": 50.0}
    assert R.volume_score(ud, None, None) == 75 and R.volume_score(ud, {"score": 0.0}, {"score": 50.0}) == 50
    assert R.volume_score({"ratio_score": None, "rally_score": None}, None, None) is None


# ------------------------------------------------------------------ supply, stake, splits, buybacks

def test_fewer_shares_score_higher():
    everyone = [1e6, 1e7, 1e8, 1e9, 1e10]
    assert R.supply(1e6, everyone)["score"] == 80 and R.supply(1e10, everyone)["score"] == 0
    assert R.supply(None, everyone)["score"] is None and R.supply(1e6, [])["score"] is None


def test_the_managements_stake_and_its_trend():
    q = {"2026-09-30": {R.PROMOTER: (60, 0.60), "DirectorsAndDirectorsRelatives": (2, 0.02), R.TOTAL: (100, 1.0), R.PUBLIC: (40, 0.40)},
         "2025-09-30": {R.PROMOTER: (65, 0.65), R.TOTAL: (100, 1.0)}}
    st = R.stake(shp(q))
    assert st["promoter"] == 0.60 and st["managers"] == 0.02 and st["change"] == pytest.approx(-0.05) and st["fell"]
    assert st["score"] == pytest.approx(M.scale(0.62, K.RATE_STAKE) - K.STAKE_FALL_POINTS) and st["since"] == "2025-09-30"
    steady = R.stake(shp({"2026-09-30": q["2026-09-30"]}))
    assert steady["change"] is None and not steady["fell"] and steady["score"] == pytest.approx(M.scale(0.62, K.RATE_STAKE))
    assert R.stake(None)["score"] is None


def test_oversized_splits_and_splits_after_a_long_run():
    b = bars([50.0 + k * 0.5 for k in range(400)], [1000.0] * 400)
    acts = [{"kind": "split", "ex_date": b.dates[300], "factor": "0.1", "purpose": "10 to 1"},
            {"kind": "bonus", "ex_date": b.dates[350], "factor": "0.5", "purpose": "1:1 bonus"},
            {"kind": "demerger", "ex_date": b.dates[360], "factor": "0.7", "purpose": "demerger"},
            {"kind": "split", "ex_date": "2020-01-01", "factor": "0.1", "purpose": "old"}]
    sp = R.splits(acts, b, b.dates[399])
    assert [(s["kind"], s["multiplies"], s["oversized"]) for s in sp] == [("split", 10.0, True), ("bonus", 2.0, False)]
    assert sp[0]["run_before"] == pytest.approx(b.c[299] / b.c[50] - 1) and sp[0]["late"] == (sp[0]["run_before"] >= K.LATE_RUN)
    assert R.split_points(sp) == K.OVERSIZED_POINTS + (K.LATE_RUN_POINTS if sp[0]["late"] else 0) + (K.LATE_RUN_POINTS if sp[1]["late"] else 0)


def test_buyback_points_need_a_growth_company_for_the_most():
    assert R.buyback_points([{"pct_of_equity": 12, "status": "completed"}], True) == (10, "big_growth")
    assert R.buyback_points([{"pct_of_equity": 3, "status": "approved"}], True) == (6, "growth")
    assert R.buyback_points([{"pct_of_equity": 12, "status": "completed"}], False) == (2, "not_growth")
    assert R.buyback_points([{"pct_of_equity": 12, "status": "withdrawn"}], True) == (0, None) and R.buyback_points([], True) == (0, None)
    assert R.growth_company({"eps_cagr": 0.16}) and R.growth_company({"annual_latest": 0.25}) and not R.growth_company({"eps_cagr": 0.1})


def test_the_rating_weighs_what_was_judged():
    r = R.rate({"volume": 100.0, "stake": 50.0, "management": None, "supply": 50.0}, 6, 10)
    assert r["base"] == pytest.approx((100 * 40 + 50 * 20 + 50 * 20) / 80) and r["score"] == pytest.approx(r["base"] - 4)
    assert r["judged"] == ["volume", "stake", "supply"] and r["grade"] == M.grade(r["score"], K.GRADES)
    assert R.rate({"volume": 100.0, "stake": 100.0, "management": 100.0, "supply": 100.0}, 10, 0)["score"] == 100
    assert R.rate({}, 0, 50)["score"] == 0


# ------------------------------------------------------------------ the model, held to what it was given

def test_the_management_answer_is_held_to_its_sources(tmp_path, monkeypatch):
    monkeypatch.setattr(J, "STORE", tmp_path)
    q = {"2026-09-30": {R.PROMOTER: (60, 0.60), R.TOTAL: (100, 1.0)}}
    f = {"symbol": "X", "company": "X Ltd", "shp": shp(q, {"2026-09-30": [{"category": "IndividualsOrHUF", "name": "Asha Founder", "shares": 50, "pct": 0.5}]}),
         "seats": [], "business_today": "X makes pumps.", "summary": "", "call": "Good morning, I am Asha Founder, founder and managing director of X."}
    good = json.dumps({"chief": {"name": "Asha Founder", "role": "MD", "founder_or_promoter": True}, "kind": "founder_led", "why": "w",
                       "evidence": [{"source": "T", "quote": "I am Asha Founder, founder and managing director"}, {"source": "T", "quote": "a quote that is not there at all"}]})
    asked = []
    got = J.management(f, runner=lambda p: asked.append(p) or {"ok": True, "text": good, "model": "m"})
    assert got["kind"] == "founder_led" and len(got["evidence"]) == 1 and got["dropped"] == 1 and not got["fallback"]
    assert "promoter-group holder: Asha Founder (IndividualsOrHUF): 50.00%" in asked[0] and "SOURCE T" in asked[0]
    assert J.management(f, runner=lambda p: asked.append(p))["status"] == "cached" and len(asked) == 1     # asked once
    monkeypatch.setattr(J, "VERSION", "test-b")
    bad = json.dumps({"kind": "founder_led", "evidence": [{"source": "T", "quote": "nothing like this in the call"}]})
    fb = J.management(f, runner=lambda p: {"ok": True, "text": bad, "model": "m"})
    assert fb["fallback"] and fb["kind"] == "promoter_family_led" and "60.0%" in fb["why"]          # no quote found: the shareholding alone
    wrong = json.dumps({"kind": "visionary", "evidence": [{"source": "T", "quote": "I am Asha Founder, founder and managing director"}]})
    monkeypatch.setattr(J, "VERSION", "test-c")
    assert J.management(f, runner=lambda p: {"ok": True, "text": wrong})["fallback"]


def test_fallback_management_from_the_shareholding():
    q = {"2026-09-30": {R.PROMOTER: (10, 0.10)}}
    assert J.fallback_management(shp(q))["kind"] == "professional_caretaker"
    assert J.fallback_management(None)["kind"] is None


def test_buybacks_must_name_a_filing_given_and_quote_it(tmp_path, monkeypatch):
    monkeypatch.setattr(J, "STORE", tmp_path)
    rows = [{"date": "2026-05-01", "category": "Buyback", "headline": "Board approves buyback", "ann_id": "1"},
            {"date": "2026-05-02", "category": "Dividend", "headline": "Dividend", "ann_id": "2"},
            {"date": "2020-05-02", "category": "Buyback", "headline": "old", "ann_id": "3"}]
    text = {"1": "The Board approved the buyback of 50,00,000 equity shares being 10.5% of the paid up equity at Rs 400 per share by tender offer."}
    ans = json.dumps({"buybacks": [{"announced": "2026-05-01", "shares": 5000000, "pct_of_equity": 10.5, "amount_cr": 200, "price": 400, "method": "tender",
                                    "status": "approved", "doc": "F1", "quote": "buyback of 50,00,000 equity shares being 10.5% of the paid up equity"},
                                   {"announced": "2026-05-01", "doc": "F9", "quote": "buyback of 50,00,000 equity shares being 10.5%"}]})
    got = J.buybacks("X", rows, "2026-12-15", text_of=lambda s, i: text.get(i, ""), runner=lambda p: {"ok": True, "text": ans})
    assert got["filings"] == 1 and len(got["buybacks"]) == 1 and got["dropped"] == 1 and got["buybacks"][0]["pct_of_equity"] == 10.5
    assert J.buybacks("X", rows[1:2], "2026-12-15")["status"] == "no buyback filing"


def test_quotes_are_found_word_for_word_or_nearly():
    t = "The company was founded in 1998 by Mr. Rao, who remains the Managing Director and holds 45% of the shares."
    assert V.found("founded in 1998 by Mr Rao", t) and V.found("who remains the managing director and holds 45%", t)
    assert not V.found("founded in 2005 by Mrs Iyer who sold", t) and not V.found("Mr Rao", t)          # too short to count
    assert V.same_name("ASHISH KACHOLIA", "Ashish Kacholia") and V.same_name("Stallion Asset Pvt. Ltd.", "STALLION ASSET PRIVATE LIMITED")


def test_the_model_waits_when_busy_and_stops_at_the_limit(tmp_path):
    waits, answers = [], [{"ok": False, "error": "overloaded"}, {"ok": True, "text": '{"kind": "x", "evidence": []}'}]
    got = L.ask(tmp_path, "k", "p", ("kind",), runner=lambda p: answers.pop(0), sleep=waits.append)
    assert got["answer"]["kind"] == "x" and waits == [L.BUSY_WAITS[0]]
    with pytest.raises(L.LimitReached):
        L.ask(tmp_path, "k2", "p", ("kind",), runner=lambda p: {"ok": False, "error": "You've hit your Opus limit"})
    assert L.MODEL == "claude-opus-5-5" or L.MODEL == __import__("os").environ.get("SKILL_LLM_MODEL")


def test_split_factors_bring_earlier_quarters_to_the_latest_shares():
    acts = [{"kind": "split", "ex_date": "2026-07-03", "factor": "0.2"}, {"kind": "demerger", "ex_date": "2026-08-01", "factor": "0.5"}]
    f = S.split_factors(acts, ["2026-09-30", "2026-06-30", "2026-03-31"])
    assert f == {"2026-09-30": 1.0, "2026-06-30": 5.0, "2026-03-31": 5.0}
