"""
rules.py — the SupplyDemand skill's rules, each a plain function of the data (no file is read here).

    daily(b, i)               the last sessions: close, move, volume and volume against the 3-month average
    updown(b, i)              volume on up days ÷ volume on down days, and an up day's volume against the average
    pullback(b, i)            the latest pullback and whether its volume dried up
    breakout_volume(b, chart) the volume on the day of the ChartPattern skill's latest breakout, against normal
    supply(shares, all)       shares outstanding, ranked among the universe (fewer is better)
    stake(shp)                the promoters' and the managers' own stake, its trend over four quarters
    splits(actions, b, as_of) splits and bonus issues of the last two years: oversized, or after a long run
    buyback_points(…)         a buyback's points: its size and whether the company is a growth company
    rate(parts)               the rating
"""
from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
import md as M                # noqa: E402

import config as K           # noqa: E402

PROMOTER = "ShareholdingOfPromoterAndPromoterGroup"
TOTAL = "ShareholdingPattern"
PUBLIC = "PublicShareholding"
MANAGERS = ("DirectorsAndDirectorsRelatives", "KeyManagerialPersonnel")


def avg_before(b, i: int, n: int = K.AVG_SESSIONS) -> float | None:
    """The average daily volume of the n sessions before session i."""
    if i < n:
        return None
    a = float(b.v[i - n:i].mean())
    return a or None


def move(b, i: int) -> float | None:
    return float(b.c[i] / b.c[i - 1] - 1) if i > 0 and b.c[i - 1] else None


def daily(b, i: int, n: int = K.DAILY_SHOWN) -> list[dict]:
    out = []
    for j in range(max(1, i - n + 1), i + 1):
        a = avg_before(b, j)
        out.append({"date": b.dates[j], "close": float(b.c[j]), "move": move(b, j), "volume": float(b.v[j]),
                    "vs_average": float(b.v[j] / a - 1) if a else None})
    return out


def updown(b, i: int) -> dict:
    """Over the last LOOKBACK sessions: the volume of the up days against that of the down days, and an up day's
    volume against the 3-month average before it."""
    up = down = 0.0
    rally = []
    for j in range(max(1, i - K.LOOKBACK + 1), i + 1):
        m = move(b, j)
        if m is None:
            continue
        if m >= K.MOVE:
            up += b.v[j]
            a = avg_before(b, j)
            if a:
                rally.append(b.v[j] / a)
        elif m <= -K.MOVE:
            down += b.v[j]
    ratio = float(up / down) if down else (None if not up else 9.99)
    r = float(np.mean(rally)) if rally else None
    return {"ratio": ratio, "ratio_score": M.scale(ratio, K.RATE_UPDOWN), "rally": r, "rally_score": M.scale(r, K.RATE_RALLY),
            "up_days": len(rally)}


def pullback(b, i: int) -> dict | None:
    """The latest pullback in the last PULLBACK_WINDOW sessions: from the highest close to the lowest close after it,
    a fall of PULLBACK_MIN or more over PULLBACK_SESSIONS or more sessions. Its volume against the 3-month average
    before it began: below the average is selling drying up."""
    lo = max(0, i - K.PULLBACK_WINDOW + 1)
    seg = b.c[lo:i + 1]
    best = None
    for p in range(len(seg) - 1):                    # each closing high, then the lowest close after it
        t = p + 1 + int(np.argmin(seg[p + 1:]))
        fall = 1 - seg[t] / seg[p]
        if fall >= K.PULLBACK_MIN and t - p >= K.PULLBACK_SESSIONS and seg[p] >= seg[:p + 1].max():
            best = (p, t, fall)                       # the latest that qualifies wins
    if best is None:
        return None
    p, t, fall = best
    a = avg_before(b, lo + p)
    vol = float(b.v[lo + p + 1: lo + t + 1].mean())
    ratio = vol / a if a else None
    return {"from": b.dates[lo + p], "to": b.dates[lo + t], "fall": float(fall), "sessions": t - p, "volume_vs_average": ratio,
            "score": M.scale(ratio, K.RATE_DRYUP)}


def breakout_volume(b, chart: dict | None, i: int) -> dict | None:
    """The volume on the day of the ChartPattern skill's main breakout, if it was within BREAKOUT_SESSIONS."""
    if not chart or chart.get("main") is None:
        return None
    p = (chart.get("patterns") or [])[chart["main"]]
    if not p.get("breakout_date"):
        return None
    j = b.index_on(p["breakout_date"])
    if j is None or b.dates[j] != p["breakout_date"] or i - j > K.BREAKOUT_SESSIONS:
        return None
    a = avg_before(b, j)
    ratio = float(b.v[j] / a) if a else None
    return {"date": p["breakout_date"], "pattern": p["pattern"], "pivot": p.get("pivot"), "qualifies": p.get("qualifies"),
            "volume_vs_average": ratio, "score": M.scale(ratio, K.RATE_BREAKOUT)}


def volume_score(ud: dict, pb: dict | None, bo: dict | None) -> float | None:
    parts = [x for x in (ud["ratio_score"], ud["rally_score"], (pb or {}).get("score"), (bo or {}).get("score")) if x is not None]
    return float(np.mean(parts)) if parts else None


def supply(shares: float | None, everyone: list[float]) -> dict:
    """Shares outstanding ranked among the universe: the share of companies with more shares (100 = the fewest)."""
    if not shares or not everyone:
        return {"shares": shares, "score": None, "more": None}
    more = sum(1 for x in everyone if x > shares) / len(everyone)
    return {"shares": shares, "score": round(100 * more, 1), "more": more}


def holding(cats: dict, name: str) -> float | None:
    return (cats.get(name) or {}).get("pct")


def stake(shp: dict | None) -> dict:
    """The promoter group's stake, the directors' and key managers' own, the public's (the float), and the change in
    the promoters' stake over the last four quarters."""
    if not shp or not shp.get("quarters"):
        return {"score": None}
    q = shp["quarters"]
    cats = shp["categories"][q[0]]
    promoter = holding(cats, PROMOTER) or 0.0
    managers = sum(holding(cats, k) or 0.0 for k in MANAGERS)
    old = next((shp["categories"][x] for x in q[1:5][::-1] if x in shp["categories"]), None) if len(q) > 1 else None
    then = q[min(4, len(q) - 1)] if len(q) > 1 else None
    change = promoter - (holding(old, PROMOTER) or 0.0) if old is not None else None
    s = M.scale(promoter + managers, K.RATE_STAKE)
    fell = change is not None and change <= K.STAKE_FALL
    return {"quarter": q[0], "promoter": promoter, "managers": managers, "public": holding(cats, PUBLIC),
            "total_shares": (cats.get(TOTAL) or {}).get("shares"), "public_shares": (cats.get(PUBLIC) or {}).get("shares"),
            "change": change, "since": then, "fell": fell, "score": max(0.0, s - (K.STAKE_FALL_POINTS if fell else 0))}


def splits(actions: list[dict], b, as_of: str) -> list[dict]:
    """Splits and bonus issues of the last SPLIT_YEARS years: how many times they multiplied the shares, whether that
    is oversized, and whether the price had run up a long way in the year before."""
    first = (dt.date.fromisoformat(as_of) - dt.timedelta(days=365 * K.SPLIT_YEARS)).isoformat()
    out = []
    for a in actions or []:
        if a.get("kind") not in ("split", "bonus") or not (first <= a["ex_date"] <= as_of):
            continue
        f = float(a["factor"]) if a.get("factor") else None
        mult = 1 / f if f else None
        run = None
        if b is not None:
            j = b.index_on(a["ex_date"])
            if j is not None and j >= 250:
                run = float(b.c[j - 1] / b.c[j - 250] - 1)          # adjusted closes: the run before the split
        out.append({"date": a["ex_date"], "kind": a["kind"], "purpose": a.get("purpose", ""), "multiplies": mult,
                    "oversized": bool(mult and mult >= K.OVERSIZED), "run_before": run, "late": bool(run is not None and run >= K.LATE_RUN)})
    return out


def split_points(sp: list[dict]) -> int:
    return sum((K.OVERSIZED_POINTS if s["oversized"] else 0) + (K.LATE_RUN_POINTS if s["late"] else 0) for s in sp)


def growth_company(e: dict | None) -> bool:
    e = e or {}
    return bool((e.get("eps_cagr") or 0) >= K.GROWTH_EPS_CAGR or (e.get("annual_latest") or 0) >= K.GROWTH_EPS_LATEST)


def buyback_points(buybacks: list[dict], growth: bool) -> tuple[int, str | None]:
    live = [x for x in buybacks if x.get("status") != "withdrawn"]
    if not live:
        return 0, None
    big = any((x.get("pct_of_equity") or 0) >= K.BIG_BUYBACK * 100 for x in live)
    kind = ("big_growth" if big else "growth") if growth else "not_growth"
    return K.BUYBACK_POINTS[kind], kind


def rate(parts: dict[str, float | None], bonus: int, penalty: int) -> dict:
    """The weighted parts that could be judged, plus a buyback's points, less a split's; 0 to 100."""
    known = [(parts[k], w) for k, _, w in K.WEIGHTS if parts.get(k) is not None]
    base = sum(v * w for v, w in known) / sum(w for _, w in known) if known else 0.0
    score = max(0.0, min(100.0, base + bonus - penalty))
    return {"base": base, "score": score, "grade": M.grade(score, K.GRADES), "bonus": bonus, "penalty": penalty,
            "judged": [k for k, _, _ in K.WEIGHTS if parts.get(k) is not None]}
