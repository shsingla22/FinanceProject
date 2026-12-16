"""
rules.py — the document's points, measured for one company, and the rating built from them.

*New*: "It takes something new to produce a startling advance in the price of a stock" — a new product that sells
rapidly, a new management, or new industry conditions; newer companies; new highs off properly formed chart bases;
and a mammoth older company's new product may add too little to its sales to matter.

  product(co)      1a  a new product that sells rapidly (and the mammoth-older-company caution)
  management(co)   1b  a new management
  conditions(co)   1c  new industry conditions (with the breadth across the industry, when given)
  newer(co)        2   a newer company
  high(co)         3   a new high off a properly formed base
  rate(co)         the rating: each part's score (0–100), the score for "something new", the overall score and grade

Each part returns a dict with its "score" and the measures it was built from, so that a page can show them and an
evaluation can build the score again. Nothing is read here: a Co carries what was read.
"""
from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field

import config as K
import seats as S
import text as T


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
    sales_growth: float | None = None       # the latest quarter's sales against a year earlier
    sales_quarter: str = ""
    opm: float | None = None                # operating margin of the latest quarter, percent
    opm_year_ago: float | None = None
    filings: list = field(default_factory=list)     # date, category, headline, ann_id
    read: list = field(default_factory=list)        # documents read: kind, date, id, sentences, a count per topic
    evidence: list = field(default_factory=list)    # the sentences counted: kind, date, id, topic, sentence
    moves: list = field(default_factory=list)       # moves of the top seats: date, move, seat, name, role, succession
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


# ------------------------------------------------------------------ 1a. a new product that sells rapidly

def launches(co: Co) -> list[dict]:
    """The launches the company told the exchange of in the window: a filing under one of NSE's launch subjects, or
    a press release or update whose title tells of one. One a day at most (a launch is often filed twice)."""
    out, days = [], set()
    for f in sorted(co.filings, key=lambda f: (f["date"], f.get("ann_id", ""))):
        if not inside(co, f["date"], K.WINDOW_DAYS) or f["date"] in days:
            continue
        if f["category"] in K.LAUNCH_SUBJECTS or (f["category"] in K.LAUNCH_TITLES and T.launch_title(f["headline"])):
            days.add(f["date"])
            out.append(f)
    return out


def recent_read(co: Co, kind: str) -> list[dict]:
    """The documents of a kind that say what the company says now: those of the last year — for annual reports, the
    latest one of the window (a report covers a year and comes out months after it)."""
    if kind == "report":
        rs = sorted((r for r in co.read if r["kind"] == kind and inside(co, r["date"], K.WINDOW_DAYS)),
                    key=lambda r: r["date"])
        return rs[-1:]
    return [r for r in co.read if r["kind"] == kind and inside(co, r["date"], K.TALK_DAYS)]


def said_in(co: Co) -> tuple[str, list[dict]] | None:
    """(kind, documents): what the company says now is read from one kind of document — its calls of the last year;
    with none, its presentations; with neither, its latest annual report (a call and the presentation made for it say
    the same things: reading both would count them twice). None when the company has none of any kind."""
    for kind in K.TALK_KINDS:
        docs = recent_read(co, kind)
        if docs:
            return kind, docs
    return None


def talk(co: Co, topic: str) -> tuple[str, float, int] | None:
    """(kind, sentences on the topic per document, documents); None with nothing to read."""
    s = said_in(co)
    if s is None:
        return None
    kind, docs = s
    return kind, sum(int(r[topic]) for r in docs) / len(docs), len(docs)


def mammoth_older(co: Co) -> bool:
    y = years_listed(co)
    return co.rank is not None and co.rank <= K.MAMMOTH_RANK and (debut(co)[1] or (y is not None and y > K.OLDER_YEARS))


def product(co: Co) -> dict:
    ls = launches(co)
    filed = scale(len(ls), K.RATE_LAUNCHES)
    tk = talk(co, T.PRODUCT)
    said = None if tk is None else scale(tk[1], K.RATE_TALK[tk[0]])
    evidence = max(filed, said or 0.0)
    sells = K.SELLS_UNKNOWN if co.sales_growth is None else scale(co.sales_growth, K.SELLS)
    big = mammoth_older(co)
    score = evidence * sells * (K.MAMMOTH_FACTOR if big else 1.0)
    return {"score": score, "launches": len(ls), "filed": filed, "talk": tk, "said": said, "evidence": evidence,
            "sells": sells, "sales_growth": co.sales_growth, "mammoth_older": big, "launch_list": ls}


# ------------------------------------------------------------------ 1b. a new management

def plain_md(m: dict) -> bool:
    """The seat is a bare "Managing Director" — not also the chief executive's or the chairman's."""
    return " ".join(m.get("role", "").lower().split()) in ("managing director", "md")


def management(co: Co) -> dict:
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

def says(co: Co, topic: str) -> int | None:
    """How much the company speaks of a condition: of its calls of the last year (else its presentations), how many
    speak of it — CONDITION_SENTENCES sentences or more; with only an annual report to read, the sentences in it."""
    s = said_in(co)
    if s is None:
        return None
    kind, docs = s
    if kind == "report":
        return int(docs[-1][topic])
    return sum(1 for r in docs if int(r[topic]) >= K.CONDITION_SENTENCES)


def level(co: Co, topic: str) -> float | None:
    """The company's own score on a condition, before the margin test."""
    n = says(co, topic)
    if n is None:
        return None
    return scale(n, K.RATE_CONDITION_REPORT if said_in(co)[0] == "report" else K.RATE_CONDITION)


def has_documents(co: Co) -> bool:
    return said_in(co) is not None


def margin_lower(co: Co) -> bool:
    return co.opm is not None and co.opm_year_ago is not None and co.opm < co.opm_year_ago - K.MARGIN_TOLERANCE


def conditions(co: Co, breadth: dict | None = None) -> dict:
    """`breadth` is the industry's: {topic: share of the industry's other companies that say so} (None when the
    industry has too few companies with documents)."""
    counts = {t: says(co, t) for t in K.CONDITIONS} if has_documents(co) else None
    own = which = None
    if counts is not None:
        which = max(K.CONDITIONS, key=lambda t: counts[t])
        own = level(co, which)
        if margin_lower(co):
            own *= K.MARGIN_DROP_FACTOR
    wide = wide_topic = None
    if breadth:
        wide_topic = max(K.CONDITIONS, key=lambda t: breadth[t])
        wide = scale(breadth[wide_topic], K.RATE_BREADTH)
    parts = [(own, K.CONDITION_WEIGHTS[0]), (wide, K.CONDITION_WEIGHTS[1])]
    known = [(v, w) for v, w in parts if v is not None]
    score = sum(v * w for v, w in known) / sum(w for _, w in known) if known else None
    return {"score": score, "counts": counts, "kind": said_in(co)[0] if counts is not None else None, "which": which,
            "own": own, "margin_lower": margin_lower(co), "says_so": {t: says_so(co, t) for t in K.CONDITIONS},
            "breadth": breadth, "wide": wide, "wide_topic": wide_topic}


def says_so(co: Co, topic: str) -> bool:
    """A company "says so" for its industry's breadth."""
    lv = level(co, topic)
    return lv is not None and lv >= K.SAYS_SO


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
    vs = sorted((parts[k]["score"] or 0.0 for k in ("product", "management", "conditions")), reverse=True)
    return sum(v * w for v, w in zip(vs, K.NEW_WEIGHTS))


def rate(co: Co, breadth: dict | None = None) -> dict:
    parts = {"product": product(co), "management": management(co), "conditions": conditions(co, breadth),
             "newer": newer(co), "high": high(co)}
    scores = {"new": something_new(parts), "high": parts["high"]["score"] or 0.0, "newer": parts["newer"]["score"] or 0.0}
    total = sum(scores[k] * w for k, _, w in K.WEIGHTS) / sum(w for _, _, w in K.WEIGHTS)
    return {"parts": parts, "scores": scores, "score": total, "grade": grade(total),
            "read": {kind: len(recent_read(co, kind)) for kind in K.TALK_KINDS}}
