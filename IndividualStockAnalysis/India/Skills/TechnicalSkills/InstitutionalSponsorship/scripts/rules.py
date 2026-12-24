"""
rules.py — the InstitutionalSponsorship skill's rules, each a plain function of the data.

    series(shp)                 the institutions' holdings quarter by quarter (foreign, domestic, mutual funds, insurance …)
    trend(rows)                 twelve months of change: rising, up, flat or down
    latest(rows)                the latest quarter against the one before, in shares held
    named_changes(shp)          the named shareholders (above 1%) now against the quarter before: new, up, down, gone
    investor_status(…)          a growth investor's holding over the quarters, and its deals
    large_lots(b, deals, i)     days of unusually large trades, and the bulk or block deals on them
    net_buying(deals, kinds)    funds' and growth investors' buying less selling in the deals of the year
    over_owned(pct, all)        institutions' share against the universe
    rate(parts, penalty)        the rating
"""
from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
import md as M                # noqa: E402
import stocks as S            # noqa: E402
import verify as V            # noqa: E402

import config as K           # noqa: E402

LINES = (("InstitutionsForeign", "Foreign institutions (FII/FPI)"), ("InstitutionsDomestic", "Domestic institutions (DII)"),
         ("MutualFundsOrUTI", "  of which mutual funds"), ("InsuranceCompanies", "  of which insurance"),
         ("AlternativeInvestmentFunds", "  of which alternative investment funds"), ("ProvidentFundsOrPensionFunds", "  of which pension funds"),
         ("ShareholdingOfPromoterAndPromoterGroup", "Promoter group"), ("ShareholdingPattern", "All shares"))
FUND_CATEGORIES = ("MutualFundsOrUTI", "InsuranceCompanies", "DetailsOfSharesHeldByInstitutionsForeignPortfolioInvestorOne", "AlternativeInvestmentFunds",
                   "ProvidentFundsOrPensionFunds", "DetailsOfSharesHeldByOtherInstitutionsForeign", "Banks")


PASSIVE = __import__("re").compile(r"\b(index fund|etf|exchange traded|nifty|sensex|bse \d+|msci|ftse|vanguard total|ishares)\b", __import__("re").I)


def passive(name: str) -> bool:
    """An index fund or an exchange-traded fund: it buys because the stock is in an index, not on a view."""
    return bool(PASSIVE.search(name or ""))


def series(shp: dict | None, n: int = K.TREND_QUARTERS) -> list[dict]:
    """The last n quarters, oldest first: each line's shares and share of all shares, and the institutions' total."""
    if not shp:
        return []
    out = []
    for q in sorted(shp["quarters"][:n]):
        cats = shp["categories"][q]
        row = {"quarter": q}
        for k, _ in LINES:
            row[k] = cats.get(k) or {"shares": None, "pct": None, "holders": None}
        fii, dii = row["InstitutionsForeign"], row["InstitutionsDomestic"]
        row["institutions_pct"] = (fii["pct"] or 0) + (dii["pct"] or 0)
        row["institutions_shares"] = (fii["shares"] or 0) + (dii["shares"] or 0)
        out.append(row)
    return out


def trend(rows: list[dict]) -> dict:
    if len(rows) < 2:
        return {"kind": None, "score": None}
    xs = [r["institutions_pct"] for r in rows]
    change = xs[-1] - xs[0]
    steps = sum(1 for a, z in zip(xs, xs[1:]) if z > a)
    kind = ("rising" if steps >= len(xs) - 2 else "up") if change > K.FLAT else ("down" if change < -K.FLAT else "flat")
    return {"kind": kind, "change": change, "steps_up": steps, "steps": len(xs) - 1, "from": rows[0]["quarter"], "to": rows[-1]["quarter"],
            "score": K.RATE_TREND[kind]}


def rel(a: float | None, z: float | None) -> float | None:
    return (z / a - 1) if a else (None if not z else 9.99)


def latest(rows: list[dict]) -> dict:
    """The latest quarter against the one before, in shares held: foreign, domestic and both."""
    if len(rows) < 2:
        return {"score": None}
    a, z = rows[-2], rows[-1]
    fii = rel(a["InstitutionsForeign"]["shares"], z["InstitutionsForeign"]["shares"])
    dii = rel(a["InstitutionsDomestic"]["shares"], z["InstitutionsDomestic"]["shares"])
    both = rel(a["institutions_shares"], z["institutions_shares"])
    return {"from": a["quarter"], "to": z["quarter"], "fii": fii, "dii": dii, "both": both,
            "fii_material": bool(fii is not None and fii >= K.MATERIAL), "dii_material": bool(dii is not None and dii >= K.MATERIAL),
            "material": bool(both is not None and both >= K.MATERIAL), "score": M.scale(both, K.RATE_LATEST)}


def public_holders(shp: dict, q: str) -> list[dict]:
    return [h for h in shp["holders"].get(q, []) if h["category"] not in S.PROMOTER_HOLDERS]


def named_changes(shp: dict | None) -> dict:
    """The named public shareholders (those over 1%) of the latest quarter against the quarter before."""
    if not shp or len(shp["quarters"]) < 2:
        return {"new": [], "up": [], "down": [], "gone": [], "same": [], "quarters": None}
    q1, q0 = shp["quarters"][0], shp["quarters"][1]
    now, before = public_holders(shp, q1), public_holders(shp, q0)
    out = {"new": [], "up": [], "down": [], "gone": [], "same": [], "quarters": (q0, q1)}
    for h in now:
        was = next((x for x in before if V.same_name(x["name"], h["name"])), None)
        if was is None:
            out["new"].append(h)
        else:
            ch = rel(was["shares"], h["shares"])
            item = dict(h, before=was["shares"], change=ch)
            (out["up"] if ch is not None and ch >= K.MATERIAL else out["down"] if ch is not None and ch <= -0.05 else out["same"]).append(item)
    out["gone"] = [x for x in before if not any(V.same_name(x["name"], h["name"]) for h in now)]
    return out


def holding_by_quarter(shp: dict | None, names: list[str]) -> list[dict]:
    """The shares held under any of the names, quarter by quarter, oldest first (0 where none is named: under 1%)."""
    if not shp:
        return []
    out = []
    for q in sorted(shp["quarters"][: K.TREND_QUARTERS]):
        hs = [h for h in shp["holders"].get(q, []) if any(V.same_name(h["name"], n) for n in names)]
        out.append({"quarter": q, "shares": sum(h["shares"] or 0 for h in hs), "pct": sum(h["pct"] or 0 for h in hs)})
    return out


def investor_status(quarters: list[dict], deals: list[dict]) -> str | None:
    """new, increased (30%+), held, reduced or exited, from the last two quarters; a purchase in the deals with no
    quarter showing it counts as new."""
    if len(quarters) >= 2:
        a, z = quarters[-2]["shares"], quarters[-1]["shares"]
        if a == 0 and z > 0:
            return "new"
        if a > 0 and z == 0:
            return "exited"
        if a > 0:
            ch = z / a - 1
            return "increased" if ch >= K.MATERIAL else "reduced" if ch <= -0.05 else "held"
    if quarters and quarters[-1]["shares"] > 0:
        return "held"
    buys = sum(d["quantity"] or 0 for d in deals if d["side"] == "BUY")
    sells = sum(d["quantity"] or 0 for d in deals if d["side"] == "SELL")
    return "new" if buys > sells else ("exited" if sells > 0 else None)


def investors_score(statuses: list[str]) -> float | None:
    s = [x for x in statuses if x]
    if not s:
        return 0.0
    best = max(K.RATE_INVESTOR[x] for x in s)
    more = sum(1 for x in s if x in ("new", "increased")) - 1
    return float(min(100, best + K.MORE_INVESTORS * max(0, more)))


def average_trade(b, i: int) -> float | None:
    return float(b.v_nse[i] / b.trades[i]) if b.trades[i] else None


def large_lots(b, deals: list[dict], i: int, days: int = K.DEALS_DAYS) -> list[dict]:
    """Days in the last `days` whose average trade was LARGE_LOT× its usual size (the median of the LOT_BASE sessions
    before) on LARGE_VOLUME× the usual volume, with the deals of that day."""
    first = (dt.date.fromisoformat(b.dates[i]) - dt.timedelta(days=days)).isoformat()
    by_day: dict[str, list[dict]] = {}
    for d in deals:
        by_day.setdefault(d["date"], []).append(d)
    sizes = np.array([b.v_nse[j] / b.trades[j] if b.trades[j] else np.nan for j in range(len(b))])
    out = []
    for j in range(K.LOT_BASE, i + 1):
        if b.dates[j] < first or np.isnan(sizes[j]):
            continue
        base = np.nanmedian(sizes[j - K.LOT_BASE:j])
        vol = float(b.v[j - K.LOT_BASE:j].mean())
        if base and vol and sizes[j] >= K.LARGE_LOT * base and b.v[j] >= K.LARGE_VOLUME * vol:
            out.append({"date": b.dates[j], "trade_size": float(sizes[j]), "usual": float(base), "volume_vs": float(b.v[j] / vol),
                        "move": float(b.c[j] / b.c[j - 1] - 1), "deals": by_day.get(b.dates[j], [])})
    return out


def net_buying(deals: list[dict], kinds: dict[str, str], since: str) -> dict:
    """Buying less selling by funds and growth investors in the deals since `since`, as a share of both."""
    buy = sell = 0.0
    for d in deals:
        if d["date"] >= since and kinds.get(d["client"]) in ("fund", "growth_investor"):
            if d["side"] == "BUY":
                buy += d["quantity"] or 0
            elif d["side"] == "SELL":
                sell += d["quantity"] or 0
    if not buy and not sell:
        return {"bought": 0, "sold": 0, "net": None, "score": None}
    net = (buy - sell) / (buy + sell)
    return {"bought": buy, "sold": sell, "net": net, "score": M.scale(net, K.RATE_BUYING)}


def over_owned(pct: float | None, everyone: list[float]) -> dict:
    if pct is None or not everyone:
        return {"pct": pct, "rank": None, "kind": None, "points": 0}
    rank = sum(1 for x in everyone if x < pct) / len(everyone)
    kind = "over-owned" if rank >= K.OVER_PCT or pct >= K.OVER_SHARE else "crowded" if rank >= K.CROWDED_PCT else None
    return {"pct": pct, "rank": rank, "kind": kind, "points": K.OVER_POINTS if kind == "over-owned" else K.CROWDED_POINTS if kind == "crowded" else 0}


def rate(parts: dict[str, float | None], penalty: int) -> dict:
    known = [(parts[k], w) for k, _, w in K.WEIGHTS if parts.get(k) is not None]
    base = sum(v * w for v, w in known) / sum(w for _, w in known) if known else 0.0
    score = max(0.0, min(100.0, base - penalty))
    return {"base": base, "score": score, "grade": M.grade(score, K.GRADES), "penalty": penalty,
            "judged": [k for k, _, _ in K.WEIGHTS if parts.get(k) is not None]}
