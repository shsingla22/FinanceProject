"""
Offline tests of the chart-pattern skill: synthetic price paths built to
pass the document's rules, or to break exactly one of them, and the data
layer (weekly bars, adjustments, the collector's corporate actions).

  python3 -m pytest -q test_skill.py
"""

from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

import config as K                                   # noqa: E402
import data as D                                     # noqa: E402
import rules as R                                    # noqa: E402
from patterns import cup_with_handle as CWH          # noqa: E402

FP = D.FP


def days(n: int, start=dt.date(2024, 1, 1)) -> list[str]:
    out, d = [], start
    while len(out) < n:
        if d.weekday() < 5:
            out.append(d.isoformat())
        d += dt.timedelta(days=1)
    return out


def path(segments: list[tuple[int, float]], start: float = 100.0, vol: list[tuple[int, float]] | None = None, sym="TEST") -> D.Bars:
    """Bars along a piecewise-straight close: [(sessions, end price), …]; a
    1% range either side; volume 1,000,000, or as `vol` says per segment."""
    closes, p = [], start
    for n, end in segments:
        closes += list(np.linspace(p, end, n + 1)[1:])
        p = end
    c = np.array(closes)
    rng = np.random.default_rng(7)
    c = c * (1 + rng.normal(0, 0.002, len(c)))
    v = np.full(len(c), 1_000_000.0)
    if vol:
        i = 0
        for (n, _), (vn, m) in zip(segments, vol):
            v[i:i + n] *= m
            i += n
    return D.Bars(sym, days(len(c)), c * 0.998, c * 1.01, c * 0.99, c, v)


def market(dates: list[str], fall: float, a: int = 260, b: int = 289) -> dict[str, float]:
    """A market that falls by `fall` over the cup's decline (sessions a to b) and stays there."""
    n = len(dates)
    x = np.ones(n)
    x[a:b] = np.linspace(1, 1 - fall, b - a)
    x[b:] = 1 - fall
    return {d: 10000 * v for d, v in zip(dates, x)}


# the textbook cup with handle: a 50% advance, a 20% cup with a rounded month-long bottom,
# a right side back to 6% under the peak, a 3.5% handle on drying volume, a breakout on double volume
UPTREND = [(260, 150.0)]
CUP = [(30, 120.0), (25, 121.0), (30, 141.0)]
HANDLE = [(3, 139.0), (7, 137.5)]
BREAKOUT = [(1, 143.0), (10, 150.0)]
GOOD = UPTREND + CUP + HANDLE + BREAKOUT
GOOD_VOL = [(0, 1.0)] * 4 + [(0, 0.6), (0, 0.5)] + [(0, 2.2), (0, 1.0)]


def one(b: D.Bars, mkt: dict, stage: str | None = None) -> CWH.Pattern:
    ps = CWH.detect(b, mkt, b.dates[0])
    ps = [p for p in ps if stage is None or p.stage == stage]
    assert ps, "no pattern found"
    return max(ps, key=lambda p: p.peak)


def check(p: CWH.Pattern, key: str) -> R.Check:
    return next(c for c in p.checks if c.key == key)


# ---------------------------------------------------------------- the pattern

def test_the_textbook_cup_with_handle_qualifies():
    b = path(GOOD, vol=GOOD_VOL)
    p = one(b, market(b.dates, 0.10), "breakout")
    assert p.qualifies(), [(c.key, c.measured) for c in p.failed_core()]
    assert 0.19 < p.depth < 0.23 and abs(p.pivot - 141 * 1.01) < 1.5            # the peak's and the low's 1% daily range included
    assert check(p, "prior_uptrend").passed and check(p, "clear_uptrend").passed and check(p, "rounded").passed and check(p, "base_length").passed
    assert check(p, "upper_half").passed and check(p, "above_10wk").passed and check(p, "no_wedge").passed and check(p, "shakeout").passed
    assert check(p, "breakout_volume").value > 1.0 and check(p, "handle_dryup").passed
    assert "Breakout on" in p.status


def test_a_narrow_v_is_not_a_cup():
    b = path(UPTREND + [(30, 120.0), (30, 141.0)] + HANDLE + BREAKOUT)
    p = one(b, market(b.dates, 0.10), "breakout")
    assert check(p, "rounded").passed is False and not p.qualifies()


def test_a_50_percent_cut_does_not_work():
    b = path(UPTREND + [(30, 70.0), (25, 71.0), (40, 141.0)] + HANDLE + BREAKOUT)
    p = one(b, market(b.dates, 0.25), "breakout")
    assert p.depth > 0.5 and check(p, "depth").passed is False and not p.qualifies()


def test_a_cup_more_than_2_5_times_the_market_decline_is_too_loose():
    b = path(GOOD, vol=GOOD_VOL)
    p = one(b, market(b.dates, 0.05), "breakout")             # 20% against 5%: 4x
    assert check(p, "vs_market").passed is False and not p.qualifies()
    assert one(b, market(b.dates, 0.09), "breakout").qualifies()   # 20% against 9%: 2.2x


def test_a_handle_in_the_lower_half_is_weak():
    b = path(UPTREND + CUP + [(3, 139.0), (7, 128.0)] + BREAKOUT)
    p = one(b, market(b.dates, 0.10), "breakout")
    assert check(p, "upper_half").passed is False and not p.qualifies()


def test_an_upward_wedging_handle_is_error_prone():
    b = path(UPTREND + CUP + [(2, 136.0), (8, 140.0)] + BREAKOUT)
    p = one(b, market(b.dates, 0.10), "breakout")
    assert check(p, "no_wedge").passed is False and not p.qualifies()


def test_a_breakout_needs_volume_40_percent_above_normal():
    b = path(GOOD, vol=[(0, 1.0)] * 6 + [(0, 1.2), (0, 1.0)])
    p = one(b, market(b.dates, 0.10), "breakout")
    assert check(p, "breakout_volume").passed is False and not p.qualifies()


def test_a_handle_that_drops_more_than_12_percent_fails():
    b = path(UPTREND + [(30, 105.0), (25, 106.0), (40, 141.0), (3, 138.0), (7, 122.0)] + BREAKOUT)
    p = one(b, market(b.dates, 0.20), "breakout")
    assert check(p, "handle_drop").passed is False


def test_a_handle_still_forming_qualifies_so_far_and_the_pivot_is_the_price_to_watch():
    b = path(UPTREND + CUP + HANDLE, vol=GOOD_VOL[:6])
    p = one(b, market(b.dates, 0.10), "handle_forming")
    assert check(p, "breakout_volume").passed is None and p.qualifies()
    assert p.status.startswith("Handle forming") and "pivot ₹" in p.status


def test_a_right_side_that_runs_through_the_peak_is_a_cup_without_a_handle():
    b = path(UPTREND + CUP[:2] + [(30, 160.0)])
    ps = CWH.detect(b, market(b.dates, 0.10), b.dates[0])
    assert any(p.stage == "cup_without_handle" for p in ps) and not any(p.qualifies() for p in ps)


def test_no_prior_uptrend_means_no_pattern_worth_buying():
    b = path([(260, 102.0)] + [(30, 82.0), (25, 82.5), (30, 96.0)] + [(3, 95.0), (7, 92.5)] + [(1, 97.5), (10, 100.0)], vol=GOOD_VOL)
    p = one(b, market(b.dates, 0.10), "breakout")
    assert check(p, "prior_uptrend").passed is False and not p.qualifies()


def test_nothing_after_the_day_examined_is_used():
    """Cut the bars the day before the breakout: the same cup is found, its
    handle still forming, with the same pivot — the breakout did not shape it."""
    b = path(GOOD, vol=GOOD_VOL)
    full = one(b, market(b.dates, 0.10), "breakout")
    cut = b.upto(full.breakout - 1)
    before = one(cut, market(cut.dates, 0.10), "handle_forming")
    assert before.pivot == full.pivot and before.lip == full.lip and before.low == full.low


def test_a_base_under_an_earlier_top_is_not_after_a_clear_uptrend():
    """Rise 80% to 180, fall to 140, rally to a lower high at 150, then a cup from there."""
    b = path([(150, 180.0), (60, 140.0), (50, 150.0)] + CUP + HANDLE + BREAKOUT, start=100.0, vol=[(0, 1.0)] * 6 + GOOD_VOL[4:])
    p = one(b, market(b.dates, 0.10), "breakout")
    assert check(p, "prior_uptrend").passed and check(p, "clear_uptrend").passed is False and not p.qualifies()
    assert "lower high" in check(p, "clear_uptrend").measured


def test_too_little_history_before_the_peak_cannot_be_judged():
    b = path([(40, 150.0)] + CUP + HANDLE + BREAKOUT)
    assert R.prior_uptrend(b, 40).passed is None and R.clear_uptrend(b, 40).passed is None


# ---------------------------------------------------------------- the data

def test_weekly_bars_and_averages_use_nothing_later():
    b = path([(60, 120.0)])
    assert len(b.w_c) == 12 and b.w_h[0] == b.h[:5].max() and b.w_v[0] == b.v[:5].sum()
    i = 57                                                     # the twelfth week: nine weeks completed before it
    ma = b.week_ma(i, 10)
    k = b.wk[i]
    assert ma == pytest.approx((b.w_c[k - 9:k].sum() + b.c[i]) / 10)
    assert b.avg_volume(10, 5) == pytest.approx(b.v[5:10].mean())


def test_a_split_does_not_look_like_a_fall():
    rows = [{"date": "2026-10-20", "open": "3000", "high": "3010", "low": "2990", "close": "3000", "volume_total": "100", "adj_factor": "1"},
            {"date": "2026-10-21", "open": "3000", "high": "3000", "low": "2980", "close": "2990", "volume_total": "100", "adj_factor": "1"},
            {"date": "2026-10-22", "open": "300", "high": "305", "low": "295", "close": "302", "volume_total": "1000", "adj_factor": "0.1"}]
    a = FP.adjusted(rows)
    assert a[0]["close"] == pytest.approx(300.0) and a[1]["close"] == pytest.approx(299.0) and a[2]["close"] == 302.0
    assert a[0]["volume_total"] == pytest.approx(1000.0) and a[2]["volume_total"] == 1000.0


def test_market_decline_is_the_deepest_fall_from_a_high():
    m = {"2026-01-01": 100, "2026-01-02": 110, "2026-01-03": 99, "2026-01-04": 105, "2026-01-05": 95}
    assert D.market_decline(m, "2026-01-01", "2026-01-05") == pytest.approx(1 - 95 / 110)


# ---------------------------------------------------------------- the collector's corporate actions

def test_nse_purposes_become_factors():
    f = FP.action_factor
    assert f("BONUS 1:1") == ("bonus", 0.5) and f("BONUS 4:1") == ("bonus", 0.2)
    assert f("FV SPLT FRM RS10 TO RE1") == ("split", 0.1) and f("FVSPLT FRM RS 5 TO RS 2") == ("split", 0.4)
    assert f("CNSLDATNRE1 TO RS10") == ("consolidation", 10.0) and f("DEMERGER") == ("demerger", None)
    assert f("INTERIM DIVIDEND - RS 5 PER SHARE") == ("", None) and f("RIGHTS 1:4 @ PRM RS 90") == ("", None)


def _rows(spec):
    return [{"symbol": "X", "date": d, "open": str(o), "close": str(c), "close_bse": str(cb)} for d, o, c, cb in spec]


def test_a_stated_action_the_price_ignores_is_not_applied_and_the_revised_date_is():
    """Power Mech, 2024: NSE listed a 1:1 bonus for 27 September, then moved it to 8 October."""
    rows = _rows([("2024-09-26", 6676, 6631, 6630), ("2024-09-27", 6654, 6700, 6701), ("2024-10-07", 6337, 6236, 6235), ("2024-10-08", 3139, 3126, 3125)])
    acts = [{"symbol": "X", "ex_date": "2024-09-27", "purpose": "BONUS 1:1"}, {"symbol": "X", "ex_date": "2024-10-08", "purpose": "BONUS 1:1"}]
    out, ev = FP.with_factors(rows, acts)
    assert [r["adj_factor"] for r in out] == ["1", "1", "1", "0.5"]
    assert ev[0]["factor_from"].startswith("NOT APPLIED") and ev[1]["factor"] == 0.5


def test_an_action_on_a_day_without_trading_applies_on_the_next_trade():
    """CC Avenue, 2026: consolidated 10 into 1 while suspended; its first trade after is the ex-date in effect."""
    rows = _rows([("2026-10-09", 13.9, 13.83, 13.81), ("2026-10-19", 135.65, 130.05, 130.03)])
    out, ev = FP.with_factors(rows, [{"symbol": "X", "ex_date": "2026-10-13", "purpose": "CNSLDATNRE1 TO RS10"}])
    assert out[1]["adj_factor"] == "10" and "first trade after it" in ev[0]["purpose"]


def test_a_split_missing_from_nses_file_is_read_from_the_price_only_when_bse_agrees():
    """Shriram Finance, January 2025: a 5-for-1 split NSE's file never listed."""
    rows = _rows([("2025-01-09", 2903, 2809.85, 2812.8), ("2025-01-10", 566, 532.0, 531.9)])
    out, ev = FP.with_factors(rows, [])
    assert out[1]["adj_factor"] == "0.2" and ev[0]["factor_from"].startswith("inferred")
    # a real 50% crash on NSE that BSE does not show the same way is left alone
    rows = _rows([("2025-01-09", 200, 200, 200), ("2025-01-10", 101, 100, 150)])
    out, ev = FP.with_factors(rows, [])
    assert out[1]["adj_factor"] == "1" and ev == []
