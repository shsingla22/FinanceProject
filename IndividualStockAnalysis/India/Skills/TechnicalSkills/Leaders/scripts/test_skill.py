"""Tests of the Leaders skill: each rule on made-up prices and groups, and the model's verdict held to the table it was given.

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
import md as M                # noqa: E402
import stocks as S            # noqa: E402

import config as K           # noqa: E402
import judge as J            # noqa: E402
import rules as R            # noqa: E402


def days(n: int, start: str = "2025-01-01") -> list[str]:
    d0, out = dt.date.fromisoformat(start), []
    while len(out) < n:
        if d0.weekday() < 5:
            out.append(d0.isoformat())
        d0 += dt.timedelta(days=1)
    return out


def bars(c, start="2025-01-01"):
    c = np.array(c, dtype=float)
    v = np.ones(len(c)) * 1000
    return S.Bars("X", days(len(c), start), c, c * 1.01, c * 0.99, v, v / 10, v)


def test_rs_rating_is_the_share_of_the_universe_beaten():
    everyone = [k / 100 for k in range(-50, 50)]
    assert R.rs_rating(0.49, everyone) == 98 and R.rs_rating(-0.6, everyone) == 1 and R.rs_rating(None, everyone) is None
    assert M.scale(87, K.RATE_RS) == 90 and M.scale(60, K.RATE_RS) == 0 and M.scale(95, K.RATE_RS) == 100 and M.scale(70, K.RATE_RS) == 30


def test_returns_over_52_weeks_or_the_history_there_is():
    b = bars([100.0 + k for k in range(300)])
    x, n = R.returns(b, 299)
    assert n == K.RS_SESSIONS and x == pytest.approx(399 / 149 - 1)
    short = bars([100.0 + k for k in range(150)])
    assert R.returns(short, 149)[1] == 149 and R.returns(bars([100.0] * 100), 99) == (None, 99)


def test_the_rs_line_sinking_for_seven_months_and_a_sharp_fall():
    b = bars([200.0 - 0.3 * k for k in range(300)])
    mkt = {d: 100.0 for d in b.dates}
    ln = R.rs_line(b, mkt, 299)
    assert ln["sinking"] and ln["months_down"] == 7 and ln["change_7m"] < 0
    assert ln["sharp"] == (ln["change_4m"] <= -K.SHARP_FALL)
    up = R.rs_line(bars([100.0 + k for k in range(300)]), {d: 100.0 for d in b.dates}, 299)
    assert not up["sinking"] and not up["sharp"]
    crash = bars([100.0] * 200 + [100.0 - 0.5 * k for k in range(100)])
    assert R.rs_line(crash, {d: 100.0 for d in crash.dates}, 299)["sharp"]


def test_the_group_is_ranked_on_the_documents_measures():
    members = {"A": {"eps_growth": 0.5, "annual_latest": 0.4, "roe": 0.3, "opm": 25, "sales_growth": 0.3, "rs": 0.8},
               "B": {"eps_growth": 0.1, "annual_latest": 0.1, "roe": 0.1, "opm": 10, "sales_growth": 0.1, "rs": 0.1},
               "C": {"eps_growth": 0.3, "annual_latest": None, "roe": 0.2, "opm": 15, "sales_growth": 0.2, "rs": 0.4}}
    rows = R.group_rank(members)
    assert [r["symbol"] for r in rows] == ["A", "C", "B"] and [r["place"] for r in rows] == [1, 2, 3]
    assert rows[0]["composite"] == 1.0 and rows[2]["composite"] == 0.0 and rows[1]["measured"] == 5
    assert R.position_score(1, 10) == 100 and R.position_score(3, 10) == 80 and R.position_score(10, 10) == 10
    assert R.position_score(4, 13) == M.scale(3 / 12, K.RATE_POSITION_REST)


def test_the_fall_in_the_last_correction_against_the_markets_and_the_return():
    c = [100.0] * 70 + [100 - k for k in range(1, 21)] + [80 + k for k in range(1, 31)] + [110.0] * 30
    b = bars(c)
    frm, to = b.dates[69], b.dates[89]          # the market's correction: from its high to its low
    co = R.correction(b, {}, frm, to, 0.10, len(c) - 1)
    assert co["fall"] == pytest.approx(0.20) and co["multiple"] == pytest.approx(2.0) and not co["warning"]
    assert co["decline_score"] == pytest.approx(M.scale(2.0, K.RATE_DECLINE)) and co["back_on"] == b.dates[104]
    assert co["weeks"] == pytest.approx((dt.date.fromisoformat(b.dates[104]) - dt.date.fromisoformat(to)).days / 7)
    assert R.correction(b, {}, frm, to, 0.05, len(c) - 1) is None                       # under 8%: no correction
    late = bars(c, start="2025-06-01")
    assert R.correction(late, {}, "2025-02-01", "2025-03-01", 0.10, len(c) - 1)["judged"] is False
    assert R.correction(b, {}, frm, to, 0.08, len(c) - 1)["warning"] is False and R.correction(b, {}, frm, to, 0.08, len(c) - 1)["multiple"] == pytest.approx(2.5)
    never = bars([100.0] * 70 + [100 - k for k in range(1, 21)] + [80.0] * 60)
    nb = R.correction(never, {}, frm, to, 0.09, len(never) - 1)
    assert nb["back_on"] is None and nb["bounce_score"] == 0 and nb["warning"] == (nb["multiple"] >= 3.5)


def test_weak_days_and_the_bottom():
    b = bars([100.0 + (k % 2) for k in range(100)])
    mkt = {d: (100.0 if k % 2 == 0 else 98.0) for k, d in enumerate(b.dates)}
    wk = R.weak_days(b, mkt, 99)
    assert wk["weak_days"] > 0 and wk["rose"] == wk["weak_days"] and wk["share"] == 1.0 and wk["score"] == 100
    flat = R.weak_days(b, {d: 100.0 for d in b.dates}, 99)
    assert flat["weak_days"] == 0 and flat["score"] is None
    fallen = bars([200.0] * 100 + [200 - k for k in range(1, 121)] + [82.0] * 30)
    bt = R.bottom(fallen, 249)
    assert bt["at_bottom"] and bt["below_high"] > K.BOTTOM_BELOW_HIGH
    assert not R.bottom(bars([100.0 + k for k in range(260)]), 259)["at_bottom"]


def test_the_rating_takes_the_rs_line_and_the_bottom_off():
    r = R.rate({"rs": 100.0, "group": 80.0, "base": None, "correction": 50.0, "weak_days": 0.0}, 15)
    assert r["base"] == pytest.approx((100 * 30 + 80 * 25 + 50 * 20) / 85) and r["score"] == pytest.approx(r["base"] - 15)
    assert R.rate({}, 0)["score"] == 0 and sum(w for _, _, w in K.WEIGHTS) == 100


def test_the_verdict_is_held_to_the_table(tmp_path, monkeypatch):
    monkeypatch.setattr(J, "STORE", tmp_path)
    rows = [{"symbol": s, "company": s + " Ltd", "place": k, **{m: 0.1 for m, _ in K.MEASURES}} for k, s in enumerate(["A", "B", "X"], 1)]
    asked = []
    ans = json.dumps({"same_field": ["A", "ZZZ", "X"], "leader": "A", "verdict": "follower", "why": "A grows faster"})
    got = J.verdict("X", "Widgets", rows, {"A": "makes widgets"}, runner=lambda p: asked.append(p) or {"ok": True, "text": ans, "model": "m"})
    assert got["verdict"] == "follower" and got["same_field"] == ["A"] and got["leader"] == "A" and got["dropped"] == 1
    assert "A | A Ltd | +10.0% | +10.0% | 10.0% | 0.1% | +10.0% | +10.0% | 1" in asked[0] and "A: makes widgets" in asked[0]
    monkeypatch.setattr(J, "VERSION", "x")
    bad = J.verdict("X", "Widgets", rows, {}, runner=lambda p: {"ok": True, "text": json.dumps({"leader": "NOPE", "verdict": "leader"})})
    assert bad["verdict"] is None and "not used" in bad["status"]
