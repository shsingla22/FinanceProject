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
    p = one(b, market(b.dates, 0.10), "forming")
    assert check(p, "breakout_volume").passed is None and p.qualifies()
    assert p.status.startswith("Handle forming") and "pivot ₹" in p.status


def test_a_right_side_that_runs_through_the_peak_is_a_cup_without_a_handle():
    b = path(UPTREND + CUP[:2] + [(30, 160.0)])
    ps = CWH.detect(b, market(b.dates, 0.10), b.dates[0])
    assert any(p.stage == "no_handle" for p in ps) and not any(p.qualifies() for p in ps)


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
    before = one(cut, market(cut.dates, 0.10), "forming")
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


# ================================================================ the other six patterns

import market as MK                                  # noqa: E402
from patterns import PATTERNS                        # noqa: E402
from patterns import ascending_base as ASC           # noqa: E402
from patterns import double_bottom as DB             # noqa: E402
from patterns import flat_base as FB                 # noqa: E402
from patterns import high_tight_flag as HTF          # noqa: E402


def mk_market(dates: list[str], drops: list[tuple[int, int, float]]) -> MK.Market:
    """A Nifty 500 that falls by `fall` between sessions a and b for each (a, b, fall), and stays there."""
    x = np.ones(len(dates))
    for a, b, fall in drops:
        seg = np.linspace(1, 1 - fall, b - a)
        x[a:b] *= seg
        x[b:] *= 1 - fall
    return MK.Market([{"date": d, "index": "Nifty 500", "close": str(10000 * v)} for d, v in zip(dates, x)])


def all_found(b, mkt) -> list:
    ctx = []
    for mod in PATTERNS.values():
        ctx += mod.detect(b, mkt, b.dates[0], list(ctx))
    return ctx


def of(ps, key, stage="breakout"):
    xs = [p for p in ps if p.key == key and p.stage == stage]
    assert xs, f"no {key} at stage {stage}: {[(p.key, p.stage) for p in ps]}"
    return xs[-1]


# ---- saucer with handle: its own pattern, not a long cup

def test_a_long_shallow_base_is_a_saucer_not_a_cup():
    b = path(UPTREND + [(60, 125.0), (50, 126.0), (60, 141.0)] + HANDLE + BREAKOUT, vol=GOOD_VOL)
    m = market(b.dates, 0.08, a=260, b=320)
    ps = all_found(b, m)
    s = of(ps, "saucer_with_handle")
    assert s.name == "Saucer with handle" and check(s, "saucer_length").value > 6.25 and check(s, "saucer_shallow").passed
    assert not any(p.key == "cup_with_handle" and p.hs == s.hs for p in ps)          # not reported as a cup as well
    deep = path(UPTREND + [(60, 100.0), (50, 101.0), (60, 141.0)] + HANDLE + BREAKOUT, vol=GOOD_VOL)
    d = of(all_found(deep, market(deep.dates, 0.20, a=260, b=320)), "saucer_with_handle")
    assert check(d, "saucer_shallow").passed is False and not d.qualifies()


# ---- double bottom

W = UPTREND + [(25, 120.0), (20, 140.0), (20, 119.5), (20, 139.0), (1, 145.0), (10, 150.0)]
W_VOL = [(0, 1.0)] * 5 + [(0, 2.2), (0, 1.0)]


def test_a_w_whose_second_bottom_matches_the_first_qualifies_with_the_middle_as_pivot():
    b = path(W, vol=W_VOL)
    p = of(all_found(b, market(b.dates, 0.10, a=260, b=285)), "double_bottom")
    assert p.qualifies(), [(c.key, c.measured) for c in p.failed_core()]
    assert check(p, "second_bottom").passed and check(p, "middle").passed
    assert abs(p.pivot - b.h[p.extra["middle"]]) < 1e-9 and not p.extra["handle"]


def test_a_second_bottom_well_above_the_first_is_a_faulty_w():
    b = path(UPTREND + [(25, 120.0), (20, 140.0), (20, 125.0), (20, 139.0), (1, 145.0), (10, 150.0)], vol=W_VOL)
    ps = [p for p in all_found(b, market(b.dates, 0.10, a=260, b=285)) if p.key == "double_bottom"]
    assert all(check(p, "second_bottom").passed is False for p in ps)


# ---- flat base

FLAT = [(260, 150.0), (10, 141.0), (10, 147.0), (10, 143.0), (1, 153.0), (5, 156.0)]
FLAT_VOL = [(0, 1.0)] * 4 + [(0, 2.2), (0, 1.0)]


def test_a_sideways_base_within_15_percent_for_six_weeks_is_a_flat_base():
    b = path(FLAT, vol=FLAT_VOL)
    p = of(all_found(b, mk_market(b.dates, [])), "flat_base")
    assert p.qualifies(), [(c.key, c.measured) for c in p.failed_core()]
    assert check(p, "flat_length").value >= 25 and check(p, "flat_depth").value <= 0.15


def test_a_base_deeper_than_15_percent_or_shorter_than_five_weeks_is_not_flat():
    deep = path([(260, 150.0), (10, 126.0), (10, 147.0), (10, 143.0), (1, 153.0), (5, 156.0)], vol=FLAT_VOL)
    assert all(check(p, "flat_depth").passed is False for p in all_found(deep, mk_market(deep.dates, [])) if p.key == "flat_base" and p.stage == "breakout")
    short = path([(260, 150.0), (6, 142.0), (10, 146.0), (1, 153.0), (5, 156.0)], vol=[(0, 1.0)] * 3 + [(0, 2.2), (0, 1.0)])
    fl = [p for p in all_found(short, mk_market(short.dates, [])) if p.key == "flat_base" and p.stage == "breakout"]
    assert fl and all(check(p, "flat_length").passed is False for p in fl)


# ---- high tight flag

HTF_PATH = [(200, 52.0), (30, 110.0), (8, 95.0), (12, 104.0), (1, 113.0), (5, 118.0)]
HTF_VOL = [(0, 1.0), (0, 1.5), (0, 0.5), (0, 0.5), (0, 3.0), (0, 1.0)]


def test_a_doubling_in_six_weeks_then_a_shallow_quiet_flag_is_a_high_tight_flag():
    b = path(HTF_PATH, start=50.0, vol=HTF_VOL)
    p = of(all_found(b, mk_market(b.dates, [])), "high_tight_flag")
    assert p.qualifies(), [(c.key, c.measured) for c in p.failed_core()]
    assert check(p, "pole_gain").value >= 1.0 and 4 <= check(p, "pole_weeks").value <= 8 and check(p, "flag_volume").passed


def test_a_flag_on_heavy_volume_or_a_pole_under_100_percent_fails():
    loud = path(HTF_PATH, start=50.0, vol=[(0, 1.0), (0, 1.5), (0, 1.6), (0, 1.6), (0, 3.0), (0, 1.0)])
    assert check(of(all_found(loud, mk_market(loud.dates, [])), "high_tight_flag"), "flag_volume").passed is False
    weak = path([(200, 52.0), (30, 95.0), (8, 84.0), (12, 90.0), (1, 98.0), (5, 101.0)], start=50.0, vol=HTF_VOL)
    assert not [p for p in all_found(weak, mk_market(weak.dates, [])) if p.key == "high_tight_flag" and p.qualifies()]


# ---- ascending base

ASC_PATH = [(200, 150.0), (10, 132.0), (10, 155.0), (10, 137.0), (10, 160.0), (10, 142.0), (10, 158.0), (1, 166.0), (5, 170.0)]
ASC_VOL = [(0, 1.0)] * 7 + [(0, 2.2), (0, 1.0)]


def test_three_pullbacks_with_higher_lows_in_a_falling_market_are_an_ascending_base():
    b = path(ASC_PATH, start=100.0, vol=ASC_VOL)
    m = mk_market(b.dates, [(200, 210, 0.05), (220, 230, 0.05), (240, 250, 0.05)])
    p = of(all_found(b, m), "ascending_base")
    assert p.qualifies(), [(c.key, c.measured) for c in p.failed_core()]
    assert check(p, "three_pullbacks").passed and check(p, "higher_lows").passed and check(p, "market_pullbacks").passed


def test_pullbacks_while_the_market_rises_are_not_the_ascending_base_of_the_document():
    b = path(ASC_PATH, start=100.0, vol=ASC_VOL)
    p = of(all_found(b, mk_market(b.dates, [])), "ascending_base")
    assert check(p, "market_pullbacks").passed is False and not p.qualifies()
    assert ASC.swings(b)[:2] and all(k in ("H", "L") for _, k in ASC.swings(b))


# ---- base on top of base

BOB = GOOD + [(8, 141.0), (10, 146.0), (7, 144.0), (1, 156.0), (5, 160.0)]
BOB_VOL = GOOD_VOL + [(0, 1.0), (0, 1.0), (0, 1.0), (0, 2.5), (0, 1.0)]


def test_a_second_base_on_the_first_while_the_market_makes_new_lows_is_a_base_on_base():
    b = path(BOB, vol=BOB_VOL)
    m = mk_market(b.dates, [(260, 289, 0.10), (368, 390, 0.08)])
    p = of(all_found(b, m), "base_on_base")
    assert p.qualifies(), [(c.key, c.measured) for c in p.failed_core()]
    assert p.extra["first"].key == "cup_with_handle" and check(p, "market_new_lows").value >= 1 and check(p, "on_top").passed


def test_without_the_market_making_new_lows_it_is_not_the_document_s_base_on_base():
    b = path(BOB, vol=BOB_VOL)
    p = of(all_found(b, mk_market(b.dates, [(260, 289, 0.10)])), "base_on_base")
    assert check(p, "market_new_lows").passed is False and not p.qualifies()


# ---- the market

def test_the_market_phase_new_lows_and_drawdown():
    d = days(400)
    m = mk_market(d, [(250, 300, 0.20)])
    assert m.phase(d[240]) == "uptrend" or m.phase(d[240]) == "mixed"
    assert m.phase(d[320]) == "correction" and m.new_lows(d[250], d[300]) and not m.new_lows(d[0], d[249])
    assert m.drawdown(d[0], d[399]) == pytest.approx(0.20, abs=1e-6) and m.change(d[250], d[300]) == pytest.approx(-0.20, abs=0.01)
    assert MK.segment(40) == "Nifty 100" and MK.segment(180) == "Nifty Midcap 150" and MK.segment(400) == "Nifty Smallcap 250" and MK.segment(700) == "Nifty Microcap 250" and MK.segment(900) == MK.BEYOND and MK.segment_index(MK.BEYOND) == "Nifty Microcap 250"


def test_nested_bases_breaking_out_together_are_listed_once(monkeypatch):
    """Two bases of one kind breaking out on the same day are one breakout: listed once, the base passing more
    core rules before the breakout kept (then the later one); a base of another kind that day is kept too."""
    import scan as S
    from types import SimpleNamespace as NS
    b = path([(60, 100), (40, 140)])
    fail = lambda *keys: (lambda: [NS(key=k) for k in keys])                                  # noqa: E731
    def pat(key, lip, failed, breakout=90):
        return NS(key=key, name=key, stage="breakout", breakout=breakout, end=breakout, hs=lip + 5, lip=lip,
                  failed_core=failed, extra={}, status="Breakout")
    wide, narrow = pat("cup_with_handle", 10, fail()), pat("cup_with_handle", 40, fail("vs_market"))
    later_ok = pat("double_bottom", 50, fail("breakout_volume"))
    earlier_ok = pat("double_bottom", 20, fail("breakout_volume"))
    monkeypatch.setattr(S, "PATTERNS", {"m": NS(detect=lambda *a: [wide, narrow, later_ok, earlier_ok])})
    monkeypatch.setattr(S.OV, "checks", lambda *a: [])                                        # sections 9–11: tested apart
    for p in (wide, narrow, later_ok, earlier_ok):
        p.checks = []
    out = S.detect_all(b, None, b.dates[0])
    assert wide in out and narrow not in out                  # more core rules pass before the breakout
    assert later_ok in out and earlier_ok not in out          # a tie (breakout rules aside): the later base
    assert "another base of the same kind" in wide.status and wide.extra["nested"] == [b.dates[40]]


# ------------------------------------------------------------- sections 9–12 of the document (overlay.py)

import overlay as OV                                 # noqa: E402
from types import SimpleNamespace as _NS             # noqa: E402


def _base(b: D.Bars, lip: int, key: str = "cup_with_handle", **kw):
    """A base from day `lip` (its high) to the last day, as overlay.py reads one."""
    end = len(b) - 1
    low = lip + int(np.argmin(b.l[lip:end + 1]))
    peak, cup_low = float(b.h[lip]), float(b.l[low])
    return _NS(key=key, lip=lip, low=low, hs=None, end=end, peak=peak, cup_low=cup_low,
               depth=1 - cup_low / peak, extra={}, breakout=None, pivot=None, **kw)


def test_wide_and_loose_needs_both_depth_and_time():
    deep_long = path(UPTREND + [(140, 85.0), (20, 120.0)])        # 43% down, ~6.5 months to the low
    deep_quick = path(UPTREND + [(40, 85.0), (20, 120.0)])        # as deep, under 2 months
    assert OV.wide_loose(deep_long, _base(deep_long, 260)).passed is False
    assert OV.wide_loose(deep_quick, _base(deep_quick, 260)).passed is True


def test_consolidation_length_with_its_exceptions():
    b = path(UPTREND + [(12, 125.0), (13, 145.0)])                # five weeks, ~18% deep
    assert OV.consolidation(b, _base(b, 260)).passed is False                         # too short for a cup
    assert OV.consolidation(b, _base(b, 260, key="flat_base")).passed is True         # a flat base may be 5 weeks
    assert OV.consolidation(b, _base(b, 260, key="high_tight_flag")) is None          # high tight flags excepted
    box = path(UPTREND + [(12, 138.0), (13, 147.0)])              # five weeks, ~9% deep: a square box
    assert OV.consolidation(box, _base(box, 260)).passed is True
    long = path(UPTREND + [(20, 125.0), (20, 145.0)])             # eight weeks
    assert OV.consolidation(long, _base(long, 260)).passed is True


def test_three_bottoms_is_a_red_flag_two_are_not():
    W = [(15, 110.0), (15, 140.0)]
    three = path(UPTREND + W * 2 + [(15, 110.0), (15, 145.0)])
    two = path(UPTREND + W + [(15, 110.0), (15, 145.0)])
    assert len(OV.bottoms(three, _base(three, 260))) == 3 and OV.three_bottoms(three, _base(three, 260)).passed is False
    assert len(OV.bottoms(two, _base(two, 260))) == 2 and OV.three_bottoms(two, _base(two, 260)).passed is True


def test_heavy_selling_volume_in_the_base():
    seg = UPTREND + [(10, 140.0), (10, 130.0), (10, 120.0), (10, 128.0), (10, 140.0)]
    heavy = path(seg, vol=[(0, 1.0), (0, 1.0), (0, 3.0), (0, 3.0), (0, 1.0), (0, 1.0)])
    calm = path(seg)
    assert OV.heavy_selling(heavy, _base(heavy, 260)).passed is False
    assert OV.heavy_selling(calm, _base(calm, 260)).passed is True


def test_relative_strength_in_and_before_the_base():
    b = path(UPTREND + [(30, 140.0), (30, 146.0)])                          # a shallow, sideways base
    up = {d: 10000 * (1 + 0.004 * i) for i, d in enumerate(b.dates)}     # the market climbing ~0.4% a session
    down = {d: 10000 * (1 - 0.001 * i) for i, d in enumerate(b.dates)}
    p = _base(b, 260)
    lagging = {c.key: c.passed for c in OV.checks(b, p, up)}
    leading = {c.key: c.passed for c in OV.checks(b, p, down)}
    assert lagging["rs_in_base"] is False and lagging["rs_outperform"] is False and lagging["rs_improving"] is False
    assert leading["rs_in_base"] is True and leading["rs_outperform"] is True and leading["rs_improving"] is True
    blind = {c.key: c.passed for c in OV.checks(b, p, None)}               # no market data: not judged
    assert blind["rs_in_base"] is None and blind["rs_outperform"] is None and blind["rs_recovery"] is None


def test_rs_recovery_must_last_as_long_as_the_decline():
    b = path([(300, 100.0)] + [(60, 140.0)], start=100.0)                 # flat for 60 weeks, then up 40% in 12 weeks
    # the market rises 50% over 30 weeks: the RS line falls ~33%, then recovers only 12 weeks
    x = np.concatenate([np.ones(150), np.linspace(1, 1.5, 150), np.full(60, 1.5)])
    mkt = {d: 10000 * v for d, v in zip(b.dates, x)}
    p = _base(b, len(b) - 30)
    c = OV.rs_recovery(b, p, OV.rs_weekly(b, mkt))
    assert c.passed is False and "fell" in c.measured


def test_extended_from_the_base_with_high_rs_is_the_time_to_sell():
    b = path(UPTREND + [(30, 125.0), (30, 148.0), (20, 190.0)])
    flat = {d: 10000.0 for d in b.dates}
    p = _base(b, 260)
    p.breakout, p.pivot = 320, 150.0
    e = OV.extended(b, p, flat)
    assert e["gain"] > 0.20 and e["rs_at_high"] is True and e["sell"] is True
    p.pivot = 180.0
    assert OV.extended(b, p, flat)["sell"] is False


def test_newer_stocks_by_listing_date(monkeypatch):
    monkeypatch.setattr(OV, "_listings", lambda: {"NEW": "2018-06-01", "MID": "2013-01-01", "OLD": "1995-01-01"})
    assert OV.listing("NEW", "2026-12-08") == {"listed": "2018-06-01", "years": 8.5, "new_issue": True, "young": True}
    assert OV.listing("MID", "2026-12-08")["new_issue"] is True and OV.listing("MID", "2026-12-08")["young"] is False
    assert OV.listing("OLD", "2026-12-08")["new_issue"] is False and OV.listing("NONE", "2026-12-08") is None


def test_newcomers_bouncing_back_from_a_bear_market_low():
    b = path([(200, 100.0), (30, 70.0), (60, 105.0)])             # a 30% fall in a market correction, then back up 50%
    mkt = mk_market(b.dates, [(180, 230, 0.20)])
    got = OV.bounce(b, mkt)
    assert got is not None and got["low_date"] in b.dates[225:232] and got["up"] > 0.40
    # a stock listed at the market's low: its listing-day low is not "a retreat to new lows"
    k = 228
    fresh = D.Bars("NEW", b.dates[k:], b.o[k:], b.h[k:], b.l[k:], b.c[k:], b.v[k:])
    assert OV.bounce(fresh, mkt) is None


# ---------------------------------------------------------------- the last three weeks' volume against the ten before

def weekly(vols: list[float], closes: list[float], last_sessions: int = 5) -> D.Bars:
    """Bars of whole weeks (Monday 1 January 2024 on): each week's volume a day and its close; the last week may be cut short."""
    n = 5 * (len(vols) - 1) + last_sessions
    v = np.array([vols[i // 5] for i in range(n)], dtype=float)
    c = np.array([closes[i // 5] for i in range(n)], dtype=float)
    return D.Bars("TEST", days(n), c, c, c, c, v)


def test_the_last_three_weeks_volume_against_the_ten_before():
    base = [5000.0] * 3 + [1000.0] * 10                     # weeks 0–2 are before the ten that count
    b = weekly(base + [1500.0, 2000.0, 3000.0], [100.0] * 13 + [102.0, 105.0, 110.0], last_sessions=2)
    v = R.recent_volume(b)
    assert [w["sessions"] for w in v["weeks"]] == [5, 5, 2] and v["before_daily"] == 1000.0
    assert [round(w["vs_before"], 6) for w in v["weeks"]] == [1.5, 2.0, 3.0]            # a day of the short week against a day before
    assert v["vs_before"] == pytest.approx((7500 + 10000 + 6000) / 12 / 1000) and v["price"] == pytest.approx(0.10)
    assert [round(w["price"], 6) for w in v["weeks"]] == [0.02, round(105 / 102 - 1, 6), round(110 / 105 - 1, 6)]
    assert (v["path"], v["level"], v["move"], v["reading"]) == ("rising", "heavier", "up", "buying — heavier volume as the price rises")
    assert v["weeks"][-1]["week"] == b.dates[-1]
    words = R.recent_volume_words(v)
    assert "traded 1.96x the average day of the 10 weeks before them — heavier — week by week 1.50x → 2.00x → 3.00x (rising)" in words
    assert "while the price went +10.0%: **buying" in words and R.recent_volume_cell(v) == "1.96x (1.50 → 2.00 → 3.00)"
    sell = R.recent_volume(weekly(base + [3000.0, 2000.0, 1500.0], [100.0] * 13 + [98.0, 95.0, 90.0]))
    assert (sell["path"], sell["level"], sell["move"]) == ("falling", "heavier", "down") and sell["reading"].startswith("selling —")
    dry = R.recent_volume(weekly(base + [700.0, 800.0, 750.0], [100.0] * 13 + [99.0, 98.0, 97.0]))
    assert (dry["path"], dry["level"], dry["move"]) == ("mixed", "lighter", "down") and dry["reading"].startswith("selling drying up")
    assert dry["vs_before"] == pytest.approx(0.75)                                     # 75% is lighter (the dry-up ratio)
    thin = R.recent_volume(weekly(base + [700.0, 700.0, 700.0], [100.0] * 13 + [101.0, 103.0, 104.0]))
    assert thin["reading"] == "rising on lighter volume" and thin["path"] == "mixed"
    same = R.recent_volume(weekly(base + [1240.0, 1240.0, 1240.0], [100.0] * 13 + [101.0, 102.0, 109.0]))
    assert same["level"] == "about the same" and same["reading"] == "volume about the same as before"
    edge = R.recent_volume(weekly(base + [1250.0, 1250.0, 1250.0], [100.0] * 13 + [100.0, 100.0, 101.9]))
    assert edge["level"] == "heavier" and edge["move"] == "flat" and edge["reading"] == "heavier volume with the price flat"   # within 2% is flat
    assert R.recent_volume(weekly(base + [1250.0] * 3, [100.0] * 13 + [100.0, 100.0, 102.1]))["move"] == "up"
    assert R.recent_volume(weekly(base + [700.0] * 3, [100.0] * 13 + [100.0, 100.0, 99.0]))["reading"] == "quiet — lighter volume with the price flat"
    assert R.recent_volume(weekly([1000.0] * 12, [100.0] * 12)) is None and R.recent_volume(weekly([1000.0] * 13, [100.0] * 13)) is not None
    assert R.recent_volume_cell(None) == "—" and "Too little history" in R.recent_volume_words(None)
    assert (K.RECENT_VOL_WEEKS, K.RECENT_VOL_BASE_WEEKS) == (3, 10)


def test_the_page_and_the_report_show_the_three_weeks(tmp_path):
    import scan as S
    b = weekly([1000.0] * 13 + [1500.0, 2000.0, 3000.0], [100.0] * 13 + [102.0, 105.0, 110.0], last_sessions=2)
    v = R.recent_volume(b)
    mk = lambda sym, pat, vol: {"symbol": sym, "company": sym + " Ltd.", "group": D.INDEX_GROUP, "recent_volume": vol, "patterns": [pat] if pat else [],   # noqa: E731
                                "main": 0 if pat else None}
    forming = {"pattern": "Flat base", "stage": "forming", "qualifies": True, "failed_core": [], "to_pivot": 0.03, "breakout_date": ""}
    broke = {"pattern": "Cup with handle", "stage": "breakout", "qualifies": False, "failed_core": ["depth"], "breakout_date": "2024-04-10",
             "outcome": {"sessions_since": 3}}
    loose = {**forming, "failed_core": ["a", "b"], "qualifies": False}
    sold = {**v, "level": "heavier", "move": "down", "reading": "selling — heavier volume as the price falls", "vs_before": 2.5}
    A = S.volume_section([mk("FORM", forming, v), mk("BROKE", broke, v), mk("LOOSE", loose, v), mk("SOLD", None, sold), mk("NEW", None, None)])
    md = "\n".join(A)
    assert A[0] == "## 8. Volume in the last 3 weeks" and "| Heavier | 3 | 0 | 1 | 4 |" in md and "| **All** | 3 | 0 | 1 | 4 |" in md
    part = lambda a, z: [x.split("](")[0].split("[")[1] for x in md.split(a, 1)[1].split(z, 1)[0].splitlines() if x.startswith("| [")]   # noqa: E731
    assert part("**Patterns forming now", "**Breakouts of the last month") == ["FORM"]                 # LOOSE fails two core rules
    assert part("**Breakouts of the last month", "**The heaviest buying") == ["BROKE"]
    assert part("**The heaviest buying", "**The heaviest selling") == ["FORM", "BROKE", "LOOSE"] and part("**The heaviest selling", "\n\n\n") == ["SOLD"]
    assert "| Flat base, forming, pivot 3.0% above | yes | 1.96x | 1.50 → 2.00 → 3.00 | rising | +10.0% | buying — heavier volume as the price rises |" in md
