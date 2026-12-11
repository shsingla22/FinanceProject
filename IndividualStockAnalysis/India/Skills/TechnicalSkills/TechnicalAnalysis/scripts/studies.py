"""
studies.py — the connections counted over every company: what the run's records (analyse.py) show when the chart
patterns and the earnings are laid side by side. Each function takes the list of company records and returns rows of
plain numbers; analyse.py prints them.

Nothing here is a forecast or a backtest: each table counts what happened in the one window on file.
"""
from __future__ import annotations

import statistics
from collections import Counter

import settings as T
from connect import ALIGNMENTS, CHART_STATES, EARNINGS_STATES, GRADES, earnings_grade
from results import ESTIMATED


def med(xs: list[float]) -> float | None:
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else None


def share(flags: list[bool]) -> float | None:
    return sum(1 for f in flags if f) / len(flags) if flags else None


# ---------------------------------------------------------------- the two verdicts side by side

def cross(recs: list[dict]) -> dict[tuple[str, str], list[dict]]:
    out = {(c, e): [] for c in CHART_STATES for e in EARNINGS_STATES}
    for r in recs:
        out[(r["chart_state"], r["earnings_state"])].append(r)
    return out


def alignments(recs: list[dict]) -> Counter:
    c = Counter(r["alignment"] for r in recs)
    return Counter({k: c.get(k, 0) for k in ALIGNMENTS})


# ---------------------------------------------------------------- 1. earnings before the advance

def _best(ps: list[dict]) -> dict:
    return min(ps, key=lambda p: (not p["qualifies"], len(p["failed_core"])))


def events(r: dict) -> list[dict]:
    """A company's patterns of the year with each base counted once. The ChartPattern skill can read the same weeks as
    several patterns (a cup and a double bottom breaking out the same day): breakouts within a week of each other are
    one breakout, and the patterns still forming are one base. Each is represented by the pattern that passes most
    core rules (a qualifying one, if there is one)."""
    out, forming = [], [p for p in r["patterns"] if p["stage"] == "forming"]
    if forming:
        out.append(_best(forming))
    group: list[dict] = []
    for p in sorted([p for p in r["patterns"] if p["stage"] == "breakout"], key=lambda p: -p["outcome"]["sessions_since"]):
        if group and group[0]["outcome"]["sessions_since"] - p["outcome"]["sessions_since"] > T.SAME_BREAKOUT_SESSIONS:
            out.append(_best(group))
            group = []
        group.append(p)
    if group:
        out.append(_best(group))
    return out


def breakouts(recs: list[dict], qualifying: bool = False, estimated: bool = False) -> list[tuple[dict, dict]]:
    """(company, pattern) of every breakout of the year, each counted once (events), whose results dates are all on
    file — or, with `estimated`, those left out because a date is estimated."""
    return [(r, p) for r in recs for p in events(r)
            if p["stage"] == "breakout" and p["link"]["estimated"] is estimated and (p["qualifies"] or not qualifying)]


def _outcome_row(label: str, ps: list[dict]) -> dict:
    o = [p["outcome"] for p in ps]
    return {"label": label, "n": len(ps), "best": med([x["best_close_vs_pivot"] for x in o]), "now": med([x["now_vs_pivot"] for x in o]),
            "gain": share([x["best_close_vs_pivot"] >= T.BREAKOUT_GAIN for x in o]),
            "loss": share([x["worst_close_vs_pivot"] <= T.BREAKOUT_LOSS for x in o]),
            "above": share([x["now_vs_pivot"] > 0 for x in o]), "sessions": med([x["sessions_since"] for x in o]),
            "small": len(ps) < T.SMALL_SAMPLE}


def breakout_study(recs: list[dict], qualifying: bool = False) -> dict:
    """What followed the year's breakouts, by the earnings that were known when each broke out."""
    bs = [p for _, p in breakouts(recs, qualifying)]
    v = lambda p: p["link"]["at_end"] or {}                                         # noqa: E731
    judged = [p for p in bs if v(p).get("judged")]
    by_grade = [_outcome_row(g, [p for p in bs if earnings_grade(v(p)) == g]) for g in GRADES]
    by_strength = [
        _outcome_row("EPS up 25%+ on sales up 20%+ (strong)", [p for p in judged if v(p)["strong"]]),
        _outcome_row("EPS up 25%+, sales under 20%", [p for p in judged if v(p)["eps_25"] and not v(p)["strong"]]),
        _outcome_row("EPS under 25% (or a loss)", [p for p in judged if not v(p)["eps_25"]]),
    ]
    by_trend = [
        _outcome_row("EPS growth accelerating", [p for p in judged if v(p)["accelerating"]]),
        _outcome_row("Two quarters of major deceleration", [p for p in judged if v(p)["decel_two"]]),
    ]
    return {"all": _outcome_row("All breakouts", bs), "by_grade": [r for r in by_grade if r["n"]], "by_strength": by_strength,
            "by_trend": by_trend, "left_out": len(breakouts(recs, qualifying, True)),
            "patterns": sum(1 for r in recs for p in r["patterns"] if p["stage"] == "breakout")}


def next_quarter(recs: list[dict]) -> dict:
    """*Earnings growth*: "those that did not show the earnings increase did so in the very next quarter" — the
    breakouts with EPS under 25% known, and the next result after each."""
    weak = [p for _, p in breakouts(recs) if (p["link"]["at_end"] or {}).get("judged") and not p["link"]["at_end"]["eps_25"]
            and p["link"]["next_result"]]
    came = [p for p in weak if p["link"]["next_result"]["strong"] is not None]
    up = [p for p in came if _up25(p["link"]["next_result"])]
    return {"weak_with_next": len(came), "next_25": len(up),
            "rows": [_outcome_row("EPS 25%+ in the next quarter", up), _outcome_row("still under 25%", [p for p in came if p not in up])]}


def _up25(n: dict) -> bool:
    from skills import EG                                                            # noqa: PLC0415
    return (n["eps_kind"] == EG.R.GROWTH and n["eps_growth"] >= EG.K.EPS_MIN_GROWTH) or n["eps_kind"] == EG.R.TURNAROUND


# ---------------------------------------------------------------- 2. results as the trigger

def trigger_study(recs: list[dict]) -> dict:
    """How many breakouts came within a week of results, against the share of all sessions that lie within a week of
    results (what chance alone would give)."""
    bs = [p for _, p in breakouts(recs)]
    dated = [p for p in bs if p["link"]["sessions_since_results"] is not None]
    on = [p for p in dated if p["link"]["on_results"]]
    sessions = sum(r["sessions_in_year"] for r in recs)
    near = sum(r["sessions_after_results"] for r in recs)
    q = [p for p in dated if p["qualifies"]]
    return {"breakouts": len(dated), "on_results": len(on), "share": share([p["link"]["on_results"] for p in dated]),
            "chance": near / sessions if sessions else None,
            "qualifying": len(q), "qualifying_on": sum(1 for p in q if p["link"]["on_results"]),
            "rows": [_outcome_row(f"Within {T.ON_RESULTS_SESSIONS} sessions of results", on),
                     _outcome_row("Later than that", [p for p in dated if not p["link"]["on_results"]])]}


def reaction_study(recs: list[dict]) -> list[dict]:
    """The price's move on each dated result, by the EPS growth it showed."""
    rs = [x for r in recs for x in r["results"] if x["reaction"] and x["eps_kind"]]
    rows = []
    for g in GRADES[:-1]:
        xs = [x for x in rs if earnings_grade({"judged": True, "eps_kind": x["eps_kind"], "eps_growth": x["eps_growth"]}) == g]
        rows.append(_reaction_row(g, xs))
    rows.append(_reaction_row("EPS up 25%+ on sales up 20%+ (strong)", [x for x in rs if x["strong"]]))
    rows.append(_reaction_row("everything else", [x for x in rs if x["strong"] is False]))
    return rows


def _reaction_row(label: str, xs: list[dict]) -> dict:
    k = [x["reaction"] for x in xs]
    return {"label": label, "n": len(xs), "move": med([x["vs_market"] for x in k]), "up": share([x["vs_market"] > 0 for x in k if x["vs_market"] is not None]),
            "volume": med([x["volume"] for x in k]), "before": med([x["before"] for x in k]),
            **{f"after_{a}": med([x[f"after_{a}"] for x in k]) for a in T.AFTER_SESSIONS}, "small": len(xs) < T.SMALL_SAMPLE}


def dated(recs: list[dict]) -> dict:
    """How the results inside the price history are dated."""
    rs = [x for r in recs for x in r["results"] if x["session"] is not None and x["session"] >= 0]
    return {"results": len(rs), "how": Counter(x["how"] for x in rs), "estimated": sum(1 for x in rs if x["how"] == ESTIMATED),
            "timed": sum(1 for x in rs if x["timed"])}


# ---------------------------------------------------------------- 3. from loose to tight

def loose_tight(recs: list[dict]) -> list[dict]:
    """§9: the patterns whose base ended on a drastic increase in earnings, against the rest — how many are tight, how
    many pass every core rule of the ChartPattern skill, how many are wide and loose."""
    ps = [p for r in recs for p in events(r) if p["link"]["drastic"] is not None]
    rows = []
    for label, pick in (("A drastic increase in earnings (EPS 40%+, or a loss turned to profit)", True), ("No drastic increase", False)):
        xs = [p for p in ps if p["link"]["drastic"] is pick]
        tight = [p["link"]["tight"] for p in xs if p["link"]["tight"] is not None]
        loose = [_result(p, "wide_loose") for p in xs]
        rows.append({"label": label, "n": len(xs), "judged_tight": len(tight), "tight": share(tight), "qualify": share([p["qualifies"] for p in xs]),
                     "wide_loose": share([x == "FAIL" for x in loose if x in ("pass", "FAIL")]),
                     "depth": med([p["depth"] for p in xs]), "small": len(xs) < T.SMALL_SAMPLE})
    return rows


def _result(p: dict, key: str) -> str | None:
    return next((c["result"] for c in p["checks"] if c["key"] == key), None)


# ---------------------------------------------------------------- 6. newer stocks

def young_study(recs: list[dict]) -> list[dict]:
    """§12: "young growth stocks tend to enjoy fastest earnings between 5-10 years" — by years since the NSE listing."""
    def age(r):
        lst = r.get("listing")
        if not lst:
            return "listing date not on file"
        y = lst["years"]
        return "under 5 years" if y < 5 else "5–10 years (young)" if lst["young"] else "10–15 years" if lst["new_issue"] else "over 15 years"
    rows = []
    for label in ("under 5 years", "5–10 years (young)", "10–15 years", "over 15 years", "listing date not on file"):
        xs = [r for r in recs if age(r) == label]
        e = [r["earnings"] for r in xs if r["earnings"]["latest"]]
        rows.append({"label": label, "n": len(xs), "eps": med([x["eps_growth"] for x in e]), "cagr": med([x["eps_cagr"] for x in e]),
                     "strong": share([bool(x["_strong"]) for x in e]), "qualify": share([x["qualifies"] for x in e]),
                     "pattern": share([r["chart_state"] in ("qualifies_now", "qualified_earlier") for r in xs]),
                     "small": len(xs) < T.SMALL_SAMPLE})
    return [r for r in rows if r["n"]]


# ---------------------------------------------------------------- the market cycle: growth, cyclical and turnaround stocks

KINDS = (("growth", "Growth stocks"), ("cyclical", "Cyclicals"), ("turnaround", "Turnarounds"), ("other", "Other"))


def kind_study(recs: list[dict]) -> dict:
    """The year's breakouts by the kind of stock, and — "three of the 4 big market winners were growth stocks" — each
    kind's share of the breakouts that rose 20%+ above the pivot beside its share of all breakouts."""
    bs = breakouts(recs)
    won = [(r, p) for r, p in bs if p["outcome"]["best_close_vs_pivot"] >= T.BREAKOUT_GAIN]
    rows = [_outcome_row(label, [p for r, p in bs if r["earnings"]["kind"] == k]) for k, label in KINDS]
    return {"rows": rows, "all": _outcome_row("All breakouts", [p for _, p in bs]), "winners": len(won),
            "of_winners": {k: share([r["earnings"]["kind"] == k for r, _ in won]) for k, _ in KINDS},
            "of_breakouts": {k: share([r["earnings"]["kind"] == k for r, _ in bs]) for k, _ in KINDS}}


def since_low_study(recs: list[dict]) -> list[dict]:
    """Each kind of stock since the market's last low: "growth companies lead the initial phase of bull market …
    cyclical stocks … usually [lag] in initial bull market"."""
    def row(label, xs):
        have = [r for r in xs if r.get("since_market_low") is not None]
        return {"label": label, "n": len(xs), "priced": len(have), "since": med([r["since_market_low"] for r in have]),
                "beat": None, "uptrend": share([r["trend"] == "uptrend" for r in xs if r["price_history"]]),
                "pattern": share([r["chart_state"] in ("qualifies_now", "qualified_earlier") for r in xs]), "small": len(have) < T.SMALL_SAMPLE}
    rows = [row(label, [r for r in recs if r["earnings"]["kind"] == k]) for k, label in KINDS]
    rows.append(row("Young growth stocks", [r for r in recs if r["earnings"]["kind"] == "growth" and r["earnings"]["young"]]))
    rows.append(row("All companies", recs))
    return rows


def pe_study(recs: list[dict]) -> dict:
    """The year's breakouts by the P/E on the day of the breakout ("beginning P/Es of most biggest winners ranged from
    25-50"), and the P/E since ("P/E expansion varied from 60-115"): for each company whose price stands 20%+ above a
    breakout's pivot, the P/E at its earliest such breakout beside the P/E today."""
    from skills import EG                                                            # noqa: PLC0415
    bs = breakouts(recs)
    band = lambda p: EG.R.pe_band(p["link"].get("pe"))                              # noqa: E731
    order = [EG.R.pe_band(x) for x in (1, EG.K.PE_BEGIN[0], EG.K.PE_BEGIN[1] + 1, EG.K.PE_EXPANDED[0], EG.K.PE_EXPANDED[1] + 1, None)]
    rows = [_outcome_row(b, [p for _, p in bs if band(p) == b]) for b in order]
    up: dict[str, tuple[dict, dict]] = {}
    for r, p in bs:                                                                 # breakouts() gives each company's oldest first
        if p["outcome"]["now_vs_pivot"] >= T.BREAKOUT_GAIN and p["link"].get("pe") and r["earnings"]["pe"] and r["symbol"] not in up:
            up[r["symbol"]] = (r, p)
    grew = list(up.values())
    return {"rows": [x for x in rows if x["n"]], "advanced": grew, "then": med([p["link"]["pe"] for _, p in grew]),
            "now": med([r["earnings"]["pe"] for r, _ in grew]),
            "expanded": share([r["earnings"]["pe"] > p["link"]["pe"] for r, p in grew])}
