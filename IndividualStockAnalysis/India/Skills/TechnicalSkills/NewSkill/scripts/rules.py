"""
rules.py — the document's points, measured for one company, and the rating built from them.

*New*: "It takes something new to produce a startling advance in the price of a stock" — a new product that sells
rapidly, a new management, or new industry conditions; newer companies; new highs off properly formed chart bases;
and a mammoth older company's new product may add too little to its sales to matter.

What is new is found by the reading model (reader.py) and held to the documents (check.py). Here its findings are
graded by fixed tables and added up; nothing is read here, and the model gives no score.

  new_business(co)  1a  new business lines, products, orders and partnerships, each sized against the company's sales
  management(co)    1b  a new management — the ManagementChange skill's findings (else the filings' own words)
  conditions(co)    1c  new industry conditions, with the breadth across the industry
  newer(co)         2   a newer company
  high(co)          3   a new high off a properly formed base
  orders(co)        the year's large orders against the company's sales and its order book (shown, not scored)
  rate(co)          the rating: each part's score (0–100), the score for "something new", the overall score and grade
"""
from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field

import config as K
import seats as S


@dataclass
class Co:
    symbol: str
    company: str
    as_of: dt.date
    industry: str = ""
    rank: int | None = None                 # by market value in the universe (1 = the largest)
    listed: dt.date | None = None           # NSE's listing date
    first_traded: dt.date | None = None     # the first day of prices on file (either exchange)
    history_from: dt.date | None = None     # the day the price history on file begins, for any company
    sales_ttm: float | None = None          # sales of the last four quarters, ₹ crore
    sales_growth: float | None = None       # the latest quarter's sales against a year earlier
    sales_quarter: str = ""
    reading: dict | None = None             # the reading model's answer, held to the documents (check.verify); None: not read
    reading_meta: dict = field(default_factory=dict)   # when it was read, what it was given, what was dropped
    mgmt: dict | None = None                # the ManagementChange skill's findings for the company; None: it does not follow it
    filings: list = field(default_factory=list)     # date, category, headline, ann_id
    moves: list = field(default_factory=list)       # moves of the top seats read from filings (the fall-back for 1b)
    chart: dict | None = None                       # the ChartPattern skill's record


def scale(x: float | None, pts: tuple) -> float | None:
    """The score at x on the line through the points (value, score); flat beyond the first and the last."""
    if x is None:
        return None
    if x <= pts[0][0]:
        return float(pts[0][1])
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x <= x1:
            return float(y0 + (y1 - y0) * (x - x0) / (x1 - x0))
    return float(pts[-1][1])


def grade(score: float | None) -> str:
    if score is None:
        return "—"
    return next(g for floor, g in K.GRADES if score >= floor)


def day(s) -> dt.date | None:
    if isinstance(s, dt.date):
        return s
    try:
        return dt.date.fromisoformat(str(s)[:10])
    except ValueError:
        return None


def inside(co: Co, when, days: int) -> bool:
    """`when` is in the `days` up to the day the company is judged on."""
    d = day(when)
    return d is not None and co.as_of - dt.timedelta(days=days) <= d <= co.as_of


def debut(co: Co) -> tuple[dt.date | None, bool]:
    """(the day the shares first traded, whether they were trading before the price history on file begins).
    NSE's listing date, unless prices are on file from before it — a company long listed on BSE that came to NSE
    later. Then the first day of prices; and when that is the very start of the history, an older day nobody can
    name from these files: (None, True)."""
    if co.listed is None:
        return None, False
    if co.first_traded is not None and co.first_traded < co.listed:
        if co.history_from is not None and (co.first_traded - co.history_from).days <= K.HISTORY_EDGE_DAYS:
            return None, True
        return co.first_traded, False
    return co.listed, False


def years_listed(co: Co) -> float | None:
    d, _ = debut(co)
    return None if d is None else (co.as_of - d).days / 365.25


# ------------------------------------------------------------------ 1a. new business and products

def item_points(item: dict) -> float:
    """One new thing's points: how large it can become against the company's sales × how far along it is × how new
    it is to the company."""
    return K.POTENTIAL[item["potential_share_of_sales"]] * K.STAGE[item["stage"]] * K.NEWNESS[item["newness"]]


def new_business(co: Co) -> dict:
    """The company's new things, the best first, and their score: the best in full, the second and third in part.
    None when the company was not read."""
    if co.reading is None:
        return {"score": None, "items": [], "read": False}
    items = sorted(({**it, "points": item_points(it)} for it in co.reading.get("new") or []),
                   key=lambda it: -it["points"])
    score = min(100.0, sum(it["points"] * w for it, w in zip(items, K.ITEM_WEIGHTS)))
    return {"score": score, "items": items, "read": True}


def orders(co: Co) -> dict:
    """The year's orders the reading found, each set against the company's sales and its order book; and the order
    book against sales. Shown beside the findings; not scored (an order in a new segment is among the new things)."""
    r = co.reading or {}
    book = (r.get("order_book") or {}).get("value_cr")
    rows, total = [], 0.0
    for o in r.get("orders") or []:
        v = o.get("value_cr")
        v = float(v) if isinstance(v, (int, float)) and o.get("figure_found", True) else None
        total += v or 0.0
        rows.append({**o, "value_cr": v, "unmatched_cr": o.get("value_cr") if v is None and isinstance(o.get("value_cr"), (int, float)) else None,
                     "of_sales": v / co.sales_ttm if v is not None and co.sales_ttm else None,
                     "of_book": v / book if v is not None and book else None,
                     "large": bool(v is not None and co.sales_ttm and v / co.sales_ttm >= K.BIG_ORDER)})
    return {"orders": rows, "total_cr": total if rows else None,
            "total_of_sales": total / co.sales_ttm if rows and co.sales_ttm and total else None,
            "book_cr": book, "book_of_sales": book / co.sales_ttm if book and co.sales_ttm else None,
            "book": r.get("order_book") or {}}


# ------------------------------------------------------------------ 1b. a new management

def plain_md(m: dict) -> bool:
    """The seat is a bare "Managing Director" — not also the chief executive's or the chairman's."""
    return " ".join(m.get("role", "").lower().split()) in ("managing director", "md")


def management(co: Co) -> dict:
    """A new management. For a company the ManagementChange skill follows, that skill's findings: a new controlling
    owner, a new chief executive (from outside or inside), a new co-promoter, a hand-over in the promoter family, a
    promoter's exit, a new CFO — the best found counts. For the others, this skill's own reading of the filings."""
    if co.mgmt is None:
        return dict(management_from_filings(co), source="filings")
    found = {}
    for c in co.mgmt.get("ownership", []):
        kind = {"change_of_control": "control", "new_co_promoter": "co_promoter", "within_promoter_family": "family",
                "promoter_exit": "promoter_exit"}.get(c.get("verdict"))
        if kind and inside(co, c.get("announced_on"), K.WINDOW_DAYS) and (kind not in found or found[kind]["announced_on"] < c["announced_on"]):
            found[kind] = c
    for c in co.mgmt.get("seats", []):
        if not c.get("incoming") or not inside(co, c.get("announced_on"), K.WINDOW_DAYS):
            continue
        kind = "cfo" if c.get("group") == "CFO" else ("chief_outside" if c.get("incoming_from") in K.OUTSIDE else "chief_inside")
        if kind not in found or found[kind]["announced_on"] < c["announced_on"]:
            found[kind] = c
    best = max(found, key=lambda k: K.RATE_MANAGEMENT[k], default=None)
    return {"score": float(K.RATE_MANAGEMENT[best]) if best else 0.0, "kind": best, "found": found, "left": [],
            "source": "ManagementChange skill", "shown": co.mgmt}


def management_from_filings(co: Co) -> dict:
    """The newest holder of each top seat in the window, and whether the chief's is someone new: an appointment to
    the chief's seat counts in full when someone else is seen leaving it within a year either side, or the letter
    itself says it is a succession; otherwise it is an appointment with nobody seen leaving."""
    ms = sorted((m for m in co.moves if inside(co, m["date"], K.WINDOW_DAYS)), key=lambda m: m["date"])
    plain = [m for m in ms if m["seat"] == S.CHIEF and plain_md(m)]
    people = []
    for m in plain:
        if not any(S.same_person(m["name"], p) for p in people):
            people.append(m["name"])
    if len(people) >= K.SEVERAL_MDS:           # several managing directors under someone else: not the chief's seat
        ms = [m for m in ms if m not in plain]
    ins = [m for m in ms if m["move"] == "in"]
    outs = [m for m in ms if m["move"] == "out"]
    found = {}
    for m in ins:
        # someone appointed and then seen leaving the same seat is not its holder now
        if any(o["seat"] == m["seat"] and o["date"] > m["date"] and S.same_person(o["name"], m["name"]) for o in outs):
            continue
        kind = m["seat"]
        if kind == S.CHIEF:
            d = day(m["date"])
            left = [o for o in outs if o["seat"] == S.CHIEF and not S.same_person(o["name"], m["name"])
                    and abs((day(o["date"]) - d).days) <= K.SUCCESSION_DAYS]
            if not (left or m.get("succession")):
                kind = "chief_unconfirmed"
            m = dict(m, after=left[0]["name"] if left else "")
        if kind not in found or (kind.startswith("chief") and found[kind]["date"] <= m["date"]):
            found[kind] = m
    if "chief" in found:
        found.pop("chief_unconfirmed", None)
    offers = [f for f in co.filings if f["category"] in K.OFFER_SUBJECTS and inside(co, f["date"], K.WINDOW_DAYS)]
    if offers:
        found["owner"] = {"date": offers[-1]["date"], "name": "", "role": "open offer", "quote": offers[-1]["headline"],
                          "filings": len(offers)}
    best = max(found, key=lambda k: K.RATE_MANAGEMENT[k], default=None)
    return {"score": float(K.RATE_MANAGEMENT[best]) if best else 0.0, "kind": best, "found": found,
            "left": [o for o in outs if o["seat"] == S.CHIEF]}


# ------------------------------------------------------------------ 1c. new industry conditions

_ORDER = {"strong": 3, "moderate": 2, "weak": 1}


def tailwind(co: Co) -> dict | None:
    """The strongest condition working for the company, as the reading found it; None when there is none."""
    ts = [c for c in (co.reading or {}).get("industry") or [] if c.get("effect") == "tailwind"]
    return max(ts, key=lambda c: _ORDER[c["strength"]], default=None)


def has_tailwind(co: Co) -> bool:
    """For its industry's breadth: one of the company's conditions works for it and is at least moderate."""
    t = tailwind(co)
    return t is not None and t["strength"] in K.BREADTH_STRENGTHS


def conditions(co: Co, breadth: dict | None = None) -> dict:
    """The company's own conditions — its strongest tailwind, marked down when a headwind at least as strong stands
    against it — and the breadth across its industry: `breadth` is {"share": the share of the industry's other
    companies with a tailwind, "peers": how many were read} (None when too few were read)."""
    own = best = against = None
    if co.reading is not None:
        best = tailwind(co)
        heads = [c for c in co.reading.get("industry") or [] if c.get("effect") == "headwind"]
        against = max(heads, key=lambda c: _ORDER[c["strength"]], default=None)
        own = float(K.TAILWIND[best["strength"]]) if best else 0.0
        if best and against and _ORDER[against["strength"]] >= _ORDER[best["strength"]]:
            own *= K.HEADWIND_FACTOR
    wide = scale(breadth["share"], K.RATE_BREADTH) if breadth else None
    known = [(v, w) for v, w in ((own, K.CONDITION_WEIGHTS[0]), (wide, K.CONDITION_WEIGHTS[1])) if v is not None]
    score = sum(v * w for v, w in known) / sum(w for _, w in known) if known else None
    return {"score": score, "own": own, "best": best, "against": against, "breadth": breadth, "wide": wide}


# ------------------------------------------------------------------ 2. a newer company

def newer(co: Co) -> dict:
    y = years_listed(co)
    first, older = debut(co)
    return {"score": 0.0 if older else scale(y, K.RATE_NEWER), "years": y, "listed": co.listed, "first_traded": first,
            "long_traded": older}


# ------------------------------------------------------------------ 3. a new high off a properly formed base

def high(co: Co) -> dict:
    """The best of: a recent breakout from a base (holding above its pivot), a base still forming within reach of its
    pivot, an older breakout still holding at a new high, a new high with no base. A base that fails a core rule
    counts by the square of the share of its rules it passes; a breakout that is not at a new high counts less."""
    c = co.chart
    if not c or not c.get("snapshot"):
        return {"score": None, "state": None, "pattern": None, "at_high": None, "below_high": None}
    snap = c["snapshot"]
    below, close = snap.get("below_high"), snap.get("close")
    at_high = below is not None and below <= K.NEAR_HIGH
    best = (float(K.RATE_HIGH["high_no_base"]) if at_high else 0.0, "high_no_base" if at_high else "none", None)
    for p in c.get("patterns") or []:
        quality = 1.0 if p.get("qualifies") else (p.get("score") or 0.0) ** K.FLAWED_POWER
        out = p.get("outcome") or {}
        now, since = out.get("now_vs_pivot"), out.get("sessions_since")
        if p.get("stage") == "breakout" and now is not None and now >= 0:
            if since is not None and since <= K.BREAKOUT_SESSIONS:
                state = "breakout" if p.get("qualifies") else "breakout_flawed"
                v = K.RATE_HIGH[state] * quality * (1.0 if at_high else K.NOT_AT_HIGH)
            elif at_high:
                state, v = "extended", K.RATE_HIGH["extended"] * quality
            else:
                continue
        elif p.get("stage") == "forming" and p.get("pivot") and close and close >= p["pivot"] * (1 - K.PIVOT_REACH):
            state = "forming" if p.get("qualifies") else "forming_flawed"
            v = K.RATE_HIGH[state] * quality
        else:
            continue
        if v > best[0]:
            best = (float(v), state, p)
    return {"score": best[0], "state": best[1], "pattern": best[2], "at_high": at_high, "below_high": below}


# ------------------------------------------------------------------ the rating

def something_new(parts: dict) -> float:
    """The three kinds of new, the best counting most: one is enough to have something new."""
    vs = sorted((parts[k]["score"] or 0.0 for k in ("business", "management", "conditions")), reverse=True)
    return sum(v * w for v, w in zip(vs, K.NEW_WEIGHTS))


def rate(co: Co, breadth: dict | None = None) -> dict:
    parts = {"business": new_business(co), "management": management(co), "conditions": conditions(co, breadth),
             "newer": newer(co), "high": high(co)}
    scores = {"new": something_new(parts), "high": parts["high"]["score"] or 0.0, "newer": parts["newer"]["score"] or 0.0}
    total = sum(scores[k] * w for k, _, w in K.WEIGHTS) / sum(w for _, _, w in K.WEIGHTS)
    return {"parts": parts, "scores": scores, "score": total, "grade": grade(total), "orders": orders(co)}
