"""
rules.py — the Leaders skill's rules, each a plain function of the data.

    returns(b, i)              the 52-week price change (on what history there is)
    rs_rating(x, all)          the share of the universe the stock beat, as 1–99
    rs_line(b, mkt, i)         the stock against the Nifty 500: sinking for 7 months? a sharp 4-month fall?
    group_rank(sym, group)     its place in its industry on the document's five measures and price action
    correction(b, mkt, …)      its fall in the market's last correction against the market's, and how soon it came back
    weak_days(b, mkt, i)       how often it rose on the market's weak days
    bottom(b, i)               at the bottom: near its 52-week low and far under its high
    rate(parts, penalty)       the rating
"""
from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
import md as M                # noqa: E402

import config as K           # noqa: E402


def returns(b, i: int) -> tuple[float | None, int]:
    """The price change over the last RS_SESSIONS sessions (or since the first, with RS_MIN_SESSIONS or more)."""
    n = min(K.RS_SESSIONS, i)
    if n < K.RS_MIN_SESSIONS:
        return None, n
    return float(b.c[i] / b.c[i - n] - 1), n


def rs_rating(x: float | None, everyone: list[float]) -> int | None:
    """1–99: the share of the universe's 52-week changes below this one."""
    if x is None or not everyone:
        return None
    below = sum(1 for y in everyone if y < x)
    return max(1, min(99, int(round(99 * below / len(everyone)))))


def aligned(b, mkt: dict[str, float], i: int) -> tuple[list[str], np.ndarray]:
    """The stock's closes over the market's on the days both have, to session i."""
    days = [d for d in b.dates[: i + 1] if d in mkt]
    idx = {d: k for k, d in enumerate(b.dates)}
    return days, np.array([b.c[idx[d]] / mkt[d] for d in days])


def rs_line(b, mkt: dict[str, float], i: int) -> dict:
    days, line = aligned(b, mkt, i)
    out = {"sinking": False, "sharp": False, "months_down": None, "change_7m": None, "change_4m": None}
    n7, n4 = K.SINK_MONTHS * K.MONTH, K.SHARP_MONTHS * K.MONTH
    if len(line) > n7:
        monthly = line[-1 - n7::K.MONTH]
        down = int(sum(1 for a, z in zip(monthly, monthly[1:]) if z < a))
        out["months_down"] = down
        out["change_7m"] = float(line[-1] / line[-1 - n7] - 1)
        out["sinking"] = bool(line[-1] < line[-1 - n7] and down >= K.SINK_DOWN_MONTHS)
    if len(line) > n4:
        out["change_4m"] = float(line[-1] / line[-1 - n4] - 1)
        out["sharp"] = bool(out["change_4m"] <= -K.SHARP_FALL)
    return out


def percentile_ranks(values: dict[str, float | None]) -> dict[str, float]:
    """{symbol: share of the others it beats} over those with a value (1 = the best)."""
    have = {s: v for s, v in values.items() if v is not None}
    n = len(have)
    return {s: (sum(1 for w in have.values() if w < v) / (n - 1) if n > 1 else 1.0) for s, v in have.items()}


def group_rank(members: dict[str, dict]) -> list[dict]:
    """The group's companies ordered by the mean of their ranks on the measures (each measure ranked over the members
    that have it); each with its measures, ranks and place."""
    ranks = {k: percentile_ranks({s: m.get(k) for s, m in members.items()}) for k, _ in K.MEASURES}
    rows = []
    for s, m in members.items():
        rs = [ranks[k][s] for k, _ in K.MEASURES if s in ranks[k]]
        rows.append({"symbol": s, **{k: m.get(k) for k, _ in K.MEASURES}, "composite": float(np.mean(rs)) if rs else None, "measured": len(rs)})
    rows.sort(key=lambda r: (-(r["composite"] if r["composite"] is not None else -1), r["symbol"]))
    for k, r in enumerate(rows, 1):
        r["place"] = k
    return rows


def position_score(place: int, n: int) -> float:
    if place in K.RATE_POSITION:
        return float(K.RATE_POSITION[place])
    return M.scale((place - 1) / max(1, n - 1), K.RATE_POSITION_REST)


def correction(b, mkt: dict[str, float], frm: str, to: str, market_fall: float, i: int) -> dict | None:
    """The stock's deepest fall within the market's correction [frm, to] against the market's fall; and the weeks
    after the market's low until it closed within NEAR_HIGH of its high before the low."""
    if market_fall is None or market_fall < K.MIN_CORRECTION:
        return None
    sel = [k for k, d in enumerate(b.dates[: i + 1]) if frm <= d <= to]
    if len(sel) < 10 or b.dates[0] > frm:
        return {"judged": False, "why": "not trading through the whole correction"}
    seg = b.c[sel[0]: sel[-1] + 1]
    peak, worst = seg[0], 0.0
    for x in seg:
        peak = max(peak, x)
        worst = max(worst, 1 - x / peak)
    worst = float(worst)
    ratio = worst / market_fall
    high = float(seg.max())
    back = next((k for k in range(sel[-1] + 1, i + 1) if b.c[k] >= high * (1 - K.NEAR_HIGH)), None)
    weeks = (dt.date.fromisoformat(b.dates[back]) - dt.date.fromisoformat(to)).days / 7 if back is not None else None
    d_score = M.scale(ratio, K.RATE_DECLINE)
    b_score = M.scale(weeks, K.RATE_BOUNCE) if weeks is not None else 0.0
    return {"judged": True, "from": frm, "to": to, "market_fall": market_fall, "fall": float(worst), "multiple": float(ratio),
            "warning": bool(ratio >= K.WARNING_MULTIPLE), "back_on": b.dates[back] if back is not None else None, "weeks": weeks,
            "decline_score": d_score, "bounce_score": b_score, "score": (d_score + b_score) / 2}


def weak_days(b, mkt: dict[str, float], i: int) -> dict:
    days = sorted(d for d in mkt if d <= b.dates[i])[-K.WEAK_SESSIONS - 1:]
    idx = {d: k for k, d in enumerate(b.dates)}
    weak = up = 0
    for a, z in zip(days, days[1:]):
        if mkt[z] / mkt[a] - 1 <= K.WEAK_DAY and z in idx and a in idx:
            weak += 1
            up += int(b.c[idx[z]] > b.c[idx[a]])
    share = up / weak if weak else None
    # weak weeks: the market's Friday-to-Friday change
    wk: dict[tuple, str] = {}
    for d in days:
        wk[dt.date.fromisoformat(d).isocalendar()[:2]] = d
    ends = sorted(wk.values())
    ww = wu = 0
    for a, z in zip(ends, ends[1:]):
        if mkt[z] / mkt[a] - 1 <= K.WEAK_WEEK and z in idx and a in idx:
            ww += 1
            wu += int(b.c[idx[z]] > b.c[idx[a]])
    return {"weak_days": weak, "rose": up, "share": share, "score": M.scale(share, K.RATE_WEAK) if share is not None else None,
            "weak_weeks": ww, "rose_weeks": wu}


def bottom(b, i: int) -> dict:
    lo = max(0, i - K.RS_SESSIONS + 1)
    hi_, lo_ = float(b.h[lo:i + 1].max()), float(b.l[lo:i + 1].min())
    c = float(b.c[i])
    near_low = c / lo_ - 1 if lo_ else None
    below_high = 1 - c / hi_ if hi_ else None
    at = bool(near_low is not None and near_low <= K.BOTTOM_NEAR_LOW and below_high >= K.BOTTOM_BELOW_HIGH)
    return {"high_52w": hi_, "low_52w": lo_, "above_low": near_low, "below_high": below_high, "at_bottom": at}


def rate(parts: dict[str, float | None], penalty: int) -> dict:
    known = [(parts[k], w) for k, _, w in K.WEIGHTS if parts.get(k) is not None]
    base = sum(v * w for v, w in known) / sum(w for _, w in known) if known else 0.0
    score = max(0.0, min(100.0, base - penalty))
    return {"base": base, "score": score, "grade": M.grade(score, K.GRADES), "penalty": penalty,
            "judged": [k for k, _, _ in K.WEIGHTS if parts.get(k) is not None]}
