"""
results.py — each quarter's results placed on the price chart's time axis: the day (and time) they were announced,
the first session that could trade on them, what they showed (the EarningsGrowth skill's own growth figures), how the
price moved — and the earnings as they were known on any given day.

The announcement dates come from `QuarterlyResults/NiftyTotalMarket/_result_dates.csv` (NSE's filings, collected by
`QuarterlyResults/fetch_result_dates.py`). The figures are the EarningsGrowth skill's (its data.py and rules.py).
"""
from __future__ import annotations

import bisect
import csv
import datetime as dt
import statistics
from dataclasses import asdict, dataclass, replace
from functools import lru_cache

import numpy as np

import settings as T
from skills import EG, INDIA

DATES = INDIA / "QuarterlyResults" / "NiftyTotalMarket" / "_result_dates.csv"
ESTIMATED = "estimated"


@dataclass
class Result:
    quarter: str                 # 'Sep 2026'
    period_end: str
    announced: str               # '2026-11-12T17:54:17' · '2026-11-12' (the day, no time) · an estimated day
    how: str                     # results filing · board meeting outcome · board meeting date · estimated
    session: int | None          # the first session that could trade on the results (an index into the bars);
                                 # -1: before the bars begin; None: after they end
    timed: bool                  # the day and time are known: the price's reaction is measured
    eps: float | None = None
    eps_growth: float | None = None
    eps_kind: str = ""           # the EarningsGrowth skill's kinds: growth · a loss a year ago, a profit now · a loss now · no figure
    sales_growth: float | None = None
    sales_kind: str = ""
    strong: bool | None = None   # EPS up 25%+ (or a loss turned to profit) on sales up 20%+ — that skill's "strong"
    reaction: dict | None = None

    def as_dict(self) -> dict:
        return asdict(self)


# ---------------------------------------------------------------- when

@lru_cache(maxsize=1)
def announced() -> dict[str, dict[str, dict]]:
    """{symbol: {quarter: the row of _result_dates.csv}}."""
    out: dict[str, dict[str, dict]] = {}
    if DATES.exists():
        with open(DATES, newline="", encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                out.setdefault(r["symbol"], {})[r["quarter"]] = r
    return out


def first_session(days: list[str], when: str) -> tuple[int | None, bool]:
    """(the first session that could trade on an announcement, whether its time of day is known).

    Published before the close of a trading day: that day. After the close, or on a day with no trading: the next
    session. A day with no time on file: the session after it — the first on which the results were certainly known."""
    if not when:
        return None, False
    day, clock = when[:10], when[11:]
    if not days or day > days[-1]:
        return None, bool(clock)
    if day < days[0]:
        return -1, bool(clock)
    i = bisect.bisect_left(days, day)
    if days[i] == day and (not clock or clock >= T.MARKET_CLOSE):
        i += 1
    return (i if i < len(days) else None), bool(clock)


# ---------------------------------------------------------------- the market, for moves against it

class Index:
    """The Nifty 500's closes by day: its change between two days (the last close on or before each)."""

    def __init__(self, closes: dict[str, float]):
        self.days = sorted(closes)
        self.close = np.array([closes[d] for d in self.days], dtype=float)

    def at(self, day: str) -> float | None:
        i = bisect.bisect_right(self.days, day) - 1
        return float(self.close[i]) if i >= 0 else None

    def change(self, a: str, z: str) -> float | None:
        x, y = self.at(a), self.at(z)
        return None if not x or y is None else y / x - 1


def reaction(b, i: int | None, index: Index | None) -> dict | None:
    """How the price took the results, session i being the first that could trade on them: that session's move from
    the close before (and against the Nifty 500), its opening gap, its volume against the 50-session average, the
    month before and the month and quarter after (each less the Nifty 500's move)."""
    n = len(b)
    if i is None or i < 1 or i >= n:
        return None

    def rel(a: int, z: int) -> float | None:
        if a < 0 or z >= n or not b.c[a]:
            return None
        own = float(b.c[z] / b.c[a] - 1)
        mk = index.change(b.dates[a], b.dates[z]) if index is not None else None
        return None if mk is None else own - mk
    prev = float(b.c[i - 1])
    move = float(b.c[i] / prev - 1)
    mk = index.change(b.dates[i - 1], b.dates[i]) if index is not None else None
    avg = float(b.v[i - T.NORMAL_VOL_SESSIONS:i].mean()) if i >= T.NORMAL_VOL_SESSIONS else 0.0
    out = {"date": b.dates[i], "move": move, "market": mk, "vs_market": None if mk is None else move - mk,
           "gap": float(b.o[i] / prev - 1), "volume": float(b.v[i] / avg) if avg else None,
           "before": rel(i - 1 - T.BEFORE_SESSIONS, i - 1)}
    for k in T.AFTER_SESSIONS:
        out[f"after_{k}"] = rel(i, i + k)
    return out


# ---------------------------------------------------------------- one company's results, in order

def _lags(c, rows: dict[str, dict]) -> list[int]:
    out = []
    for p in c.quarters:
        r = rows.get(p)
        if r and r.get("announced"):
            out.append((dt.date.fromisoformat(r["announced"][:10]) - EG.D.period_end(p)).days)
    return out


def _year_end_month(c) -> str:
    return c.a.periods[-1].split()[0] if c.a.periods else "Mar"


def _default_lag(c, quarter: str) -> int:
    return T.RESULT_LAG_YEAR if quarter.split()[0] == _year_end_month(c) else T.RESULT_LAG_QUARTER


def timeline(c, b, index: Index | None, rows: dict[str, dict] | None, as_of: str) -> list[Result]:
    """The company's quarters with results, oldest first. A quarter with no announcement on file (or one dated after
    `as_of`) is placed by the company's own usual lag after a quarter's end — the regulations' deadline when it has no
    dated quarter — and marked *estimated*; its reaction is not measured."""
    R, K = EG.R, EG.K
    rows = {q: r for q, r in (rows or {}).items() if r.get("announced") and r["announced"][:10] <= as_of}
    lags = _lags(c, rows)
    usual = round(statistics.median(lags)) if lags else None
    sales = {p: c.q.get("Sales", p) for p in c.q.periods}
    days = b.dates if b is not None else []
    out = []
    for p in c.quarters:
        end = EG.D.period_end(p)
        row = rows.get(p)
        if row:
            when, how = row["announced"], row["how"]
        else:
            d = end + dt.timedelta(days=usual if usual is not None else _default_lag(c, p))
            when, how = min(d, dt.date.fromisoformat(as_of)).isoformat(), ESTIMATED
        session, timed = first_session(days, when)
        timed = timed and how != ESTIMATED
        g, k = R.yoy(c, c.eps_q, p)
        gs, ks = R.growth(sales.get(p), sales.get(EG.D.year_before(p)))
        strong = None if k == R.MISSING else bool(((k == R.GROWTH and g >= K.GROUP_STRONG_GROWTH) or k == R.TURNAROUND)
                                                  and ks == R.GROWTH and gs >= K.SALES_MIN_GROWTH)
        out.append(Result(p, end.isoformat(), when, how, session, timed, c.eps_q.get(p), g, k, gs, ks, strong,
                          reaction(b, session, index) if timed and b is not None else None))
    return out


def known(tl: list[Result], day: int) -> int:
    """How many quarters' results were known at the close of session `day`: the run of quarters, from the first, whose
    first tradable session is on or before it."""
    k = 0
    for r in tl:
        if r.session is None or r.session > day:
            break
        k += 1
    return k


# ---------------------------------------------------------------- the earnings as they were known on a day

def as_known(c, k: int):
    """The company with only its first k quarters of results — what was on record when the k-th had been announced
    (on the figures as the source gives them today: later restatements are in them)."""
    qs = c.quarters
    if k >= len(qs):
        return c
    cut = c.q.periods.index(qs[k - 1]) + 1 if k > 0 else 0
    return replace(c, q=EG.D.Series(c.q.periods[:cut], {n: v[:cut] for n, v in c.q.lines.items()}))


def view(c, k: int) -> dict | None:
    """The EarningsGrowth skill's quarterly rules (§1), read on the first k quarters: its own functions, on the
    company as it was known then. None before any result; `judged` False while no quarter has a year-earlier quarter."""
    if k <= 0:
        return None
    R, K = EG.R, EG.K
    tc = as_known(c, k)
    p = R.latest(tc)
    if p is None:
        return {"latest": tc.quarters[-1], "judged": False}
    g, kind = R.yoy(tc, tc.eps_q, p)
    s = R.q_line(tc, "Sales")
    gs, ks = R.growth(s.get(p), s.get(EG.D.year_before(p)))
    strong, _ = R.strong_now(tc)
    dec = R.decelerating(tc)
    big = getattr(K, T.DRASTIC_EPS)
    return {"latest": p, "judged": True, "eps_growth": g, "eps_kind": kind, "sales_growth": gs, "sales_kind": ks,
            "strong": bool(strong), "eps_25": bool(R.eps_latest(tc).passed),
            "drastic": bool((kind == R.GROWTH and g >= big) or kind == R.TURNAROUND),
            "eps_70": bool(kind == R.GROWTH and g >= K.EPS_WINNER_GROWTH),
            "three_quarters": R.eps_recent(tc).passed, "accelerating": R.accelerating(tc).passed,
            "hold": R.both_accelerating(tc).passed, "decel_two": dec.passed is False,
            "decel_one": "one quarter of major deceleration" in dec.measured,
            "sales_short": bool(R.eps_latest(tc).passed) and not (ks == R.GROWTH and gs >= K.SALES_MIN_GROWTH),
            "recent": [(q, x, kk) for q, x, kk in R.eps_growths(tc)[-K.RECENT_QUARTERS:]]}


def pe_known(c, k: int, close: float) -> float | None:
    """The P/E as it stood with the first k quarters known: a close ÷ the EPS of the last four of them, one-offs taken
    out (the EarningsGrowth skill's own four-quarter EPS, on the company as it was known then). None on a loss, with
    under four quarters known, or where that skill gives no P/E because of a split after the latest quarter."""
    if k <= 0 or c.late_action:
        return None
    tc = as_known(c, k)
    qs = tc.quarters
    e = EG.R.eps_4q(tc, qs[-1])[0] if qs else None
    return float(close / e) if e is not None and e > 0 else None


def next_due(c, tl: list[Result], as_of: str) -> dict | None:
    """The next quarter's results: when to expect them, from the company's own lag after a quarter's end."""
    if not c.quarters:
        return None
    end = EG.D.period_end(c.quarters[-1])
    y, m = end.year + (end.month + 3 > 12), (end.month + 3 - 1) % 12 + 1
    nxt = f"{dt.date(y, m, 1):%b %Y}"
    # the company's own gap after quarters of the same kind (a year-end quarter is allowed longer), from 2+ of them; else
    # after any quarter, from 3+; else the regulations' deadline
    ye = _year_end_month(c)
    dated = [r for r in tl if r.how != ESTIMATED]
    same = [r for r in dated if (r.quarter.split()[0] == ye) == (nxt.split()[0] == ye)]
    use = same if len(same) >= 2 else dated if len(dated) >= 3 else []
    lags = [(dt.date.fromisoformat(r.announced[:10]) - dt.date.fromisoformat(r.period_end)).days for r in use]
    lag = round(statistics.median(lags)) if lags else _default_lag(c, nxt)
    exp = EG.D.period_end(nxt) + dt.timedelta(days=lag)
    return {"quarter": nxt, "expected": exp.isoformat(), "lag_days": lag, "from_quarters": len(lags),
            "overdue": exp.isoformat() < as_of}
