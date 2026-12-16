"""
scan.py — rate every company of the universe on what is new, and write the results.

    python3 scan.py                 # read the documents (extract.py), then rate and write
    python3 scan.py --no-extract    # rate and write from the sentences already kept
    python3 scan.py --only GREAVESCOT,EMUDHRA --no-extract     # print a page; nothing is written

Writes, in Analysis/NiftyTotalMarketAnalysis/NewSkillAnalysis/:
  NEW_REPORT.md        the report: the ratings, each kind of new, what was read, the method, every company
  TOP_50.md            the 50 highest rated
  companies/{SYMBOL}.md   a page for each company, with the sentences and filings its rating rests on
  _new.csv, new_latest.json.gz   the same results as data
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import json
import re

import config as K
import data as D
import extract as X
import rules as R
import seats as S
import text as T

KIND_WORDS = {"transcript": "call transcript", "presentation": "investor presentation", "report": "annual report"}
KIND_PLURAL = {"transcript": "call transcripts", "presentation": "investor presentations", "report": "annual reports"}
TOPIC_WORDS = {"shortage": "a supply shortage", "price": "rising selling prices", "technology": "a new technology"}
STATE_WORDS = {
    "breakout": "a breakout from a properly formed base", "breakout_flawed": "a breakout from a base that fails a core rule",
    "forming": "a properly formed base, still forming", "forming_flawed": "a base still forming that fails a core rule",
    "extended": "above an older breakout, at a new high", "high_no_base": "at a new high with no base under it",
    "none": "no new high and no base within reach", None: "no price history to judge"}
SEAT_WORDS = {"chief": "a new chief executive", "chief_unconfirmed": "an appointment to the chief executive's seat (nobody seen leaving it)",
              "owner": "an open offer for the company's shares", "chairman": "a new chairman", "cfo": "a new chief financial officer"}


# ------------------------------------------------------------------ small helpers

def pct(x: float | None, sign: bool = True) -> str:
    return "—" if x is None else f"{x * 100:{'+' if sign else ''}.1f}%"


def num(x: float | None, places: int = 0) -> str:
    return "—" if x is None else f"{x:.{places}f}"


def cell(s) -> str:
    return re.sub(r"\s+", " ", str(s if s is not None else "")).replace("|", "/").strip()


def clip(s: str, n: int = 420) -> str:
    s = cell(s)
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + " …"


def table(head: list[str], rows: list[list], align: str = "") -> list[str]:
    al = [("---:" if a == "r" else "---") for a in (align or "l" * len(head)).ljust(len(head), "l")]
    return ["| " + " | ".join(head) + " |", "|" + "|".join(al) + "|"] + ["| " + " | ".join(cell(c) for c in r) + " |" for r in rows]


def link(rec: dict) -> str:
    return f"[{cell(rec['company'])}](companies/{rec['symbol']}.md)"


def long_date(s) -> str:
    d = R.day(s)
    return "—" if d is None else f"{d.day} {d:%b %Y}"


# ------------------------------------------------------------------ the companies

def build(only: list[str] | None = None) -> tuple[list[R.Co], dict]:
    """Every company with what was read for it, and the run's facts (the day judged on, what the stores hold)."""
    charts, chart_meta = D.scan_of(D.CHARTS)
    earnings, _ = D.scan_of(D.EARNINGS)
    as_of = R.day(chart_meta["meta"]["as_of"])
    listed, filings, traded = D.listings(), D.filings(), D.first_traded()
    history_from = min(traded.values(), default=None)
    read, evidence, moves = D.by_symbol(D.rows(D.READ)), D.by_symbol(D.rows(D.EVIDENCE)), D.by_symbol(D.rows(D.MOVES))
    cos = []
    for u in D.universe():
        sym = u["symbol"]
        e, c = earnings.get(sym, {}), charts.get(sym)
        when = listed.get(sym) or R.day(((c or {}).get("listing") or {}).get("listed"))
        cos.append(R.Co(symbol=sym, company=u["company"], as_of=as_of, industry=e.get("industry") or "",
                        rank=(c or {}).get("rank") or e.get("rank"), listed=when,
                        first_traded=traded.get(sym), history_from=history_from,
                        sales_growth=e.get("sales_growth"), sales_quarter=e.get("latest") or "",
                        opm=e.get("opm"), opm_year_ago=e.get("opm_year_ago"),
                        filings=filings.get(sym, []), read=read.get(sym, []), evidence=evidence.get(sym, []),
                        moves=[dict(m, succession=m["succession"] == "1") for m in moves.get(sym, [])], chart=c))
    docs = D.documents()
    meta = {"as_of": as_of.isoformat(), "run_at": dt.datetime.now().isoformat(timespec="seconds"),
            "companies": len(cos), "filings": sum(len(v) for v in filings.values()),
            "filings_from": min((f["date"] for v in filings.values() for f in v), default=""),
            "filings_to": max((f["date"] for v in filings.values() for f in v), default=""),
            "documents": {k: sum(1 for d in docs if d["kind"] == k and d["status"] == "read") for k in ("transcript", "presentation", "report", "filing")},
            "documents_unreadable": {k: sum(1 for d in docs if d["kind"] == k and d["status"] != "read") for k in ("transcript", "presentation", "report", "filing")},
            "sentences": sum(len(v) for v in evidence.values())}
    if only:
        return [c for c in cos if c.symbol in only], dict(meta, all=cos)
    return cos, meta


def breadths(cos: list[R.Co]) -> dict[str, dict | None]:
    """{symbol: {topic: share of the industry's other companies that say so}}; None for an industry with fewer than
    INDUSTRY_MIN other companies with documents, and for a company with no industry on file."""
    by: dict[str, list] = {}
    for c in cos:
        if c.industry and R.has_documents(c):
            by.setdefault(c.industry, []).append((c.symbol, {t: R.says_so(c, t) for t in K.CONDITIONS}))
    out = {}
    for c in cos:
        peers = [flags for sym, flags in by.get(c.industry, []) if sym != c.symbol]
        out[c.symbol] = None if len(peers) < K.INDUSTRY_MIN else \
            dict({t: sum(f[t] for f in peers) / len(peers) for t in K.CONDITIONS}, peers=len(peers))
    return out


def record(co: R.Co, rating: dict) -> dict:
    """The company's results as plain data."""
    p = rating["parts"]
    pr, mg, cn, nw, hi = p["product"], p["management"], p["conditions"], p["newer"], p["high"]
    pat = hi["pattern"] or {}
    best_new = max(("product", "management", "conditions"), key=lambda k: p[k]["score"] or 0.0)
    return {
        "symbol": co.symbol, "company": co.company, "industry": co.industry, "rank": co.rank,
        "listed": co.listed.isoformat() if co.listed else None, "years_listed": nw["years"],
        "first_traded": nw["first_traded"].isoformat() if nw["first_traded"] else None, "long_traded": nw["long_traded"],
        "score": rating["score"], "grade": rating["grade"],
        "new": rating["scores"]["new"], "product": pr["score"], "management": mg["score"], "conditions": cn["score"],
        "newer": nw["score"], "high": hi["score"],
        "best_new": best_new if (p[best_new]["score"] or 0) > 0 else None,
        "launches": pr["launches"], "filed": pr["filed"], "talk_kind": pr["talk"][0] if pr["talk"] else None,
        "talk": pr["talk"][1] if pr["talk"] else None, "talk_documents": pr["talk"][2] if pr["talk"] else 0,
        "said": pr["said"], "evidence": pr["evidence"], "sells": pr["sells"], "sales_growth": pr["sales_growth"],
        "sales_quarter": co.sales_quarter, "mammoth_older": pr["mammoth_older"],
        "management_kind": mg["kind"],
        "management_found": {k: {"date": v["date"], "name": v.get("name", ""), "role": v.get("role", ""),
                                 "after": v.get("after", ""), "succession": bool(v.get("succession"))}
                             for k, v in mg["found"].items()},
        "condition_counts": cn["counts"], "condition_kind": cn["kind"], "says_so": cn["says_so"], "condition": cn["which"],
        "own": cn["own"], "margin_lower": cn["margin_lower"],
        "opm": co.opm, "opm_year_ago": co.opm_year_ago, "breadth": cn["breadth"], "wide": cn["wide"],
        "wide_topic": cn["wide_topic"],
        "high_state": hi["state"], "at_high": hi["at_high"], "below_high": hi["below_high"],
        "pattern": pat.get("pattern"), "pattern_qualifies": pat.get("qualifies"), "pattern_score": pat.get("score"),
        "pattern_stage": pat.get("stage"), "pivot": pat.get("pivot"), "breakout_date": pat.get("breakout_date"),
        "sessions_since": (pat.get("outcome") or {}).get("sessions_since"),
        "now_vs_pivot": (pat.get("outcome") or {}).get("now_vs_pivot"),
        "close": ((co.chart or {}).get("snapshot") or {}).get("close"),
        "read": rating["read"], "filings": sum(1 for f in co.filings if R.inside(co, f["date"], K.WINDOW_DAYS)),
    }


def scan(cos: list[R.Co], everyone: list[R.Co] | None = None) -> list[tuple[R.Co, dict, dict]]:
    wide = breadths(everyone or cos)
    out = []
    for co in cos:
        rating = R.rate(co, wide.get(co.symbol))
        out.append((co, rating, record(co, rating)))
    return out


# ------------------------------------------------------------------ a company's page

def new_words(rec: dict) -> str:
    """What is new about the company, in a few words."""
    bits = []
    if (rec["product"] or 0) >= 40:
        bits.append("a new product selling" if (rec["sales_growth"] or 0) >= 0.10 else "a new product")
    if rec["management_kind"]:
        bits.append(SEAT_WORDS[rec["management_kind"]].split(" (")[0])
    if (rec["conditions"] or 0) >= 40 and rec["condition"]:
        bits.append(TOPIC_WORDS[rec["condition"]])
    return "; ".join(bits) if bits else "nothing new found"


def quotes(co: R.Co, topic: str, days: int, n: int) -> list[str]:
    """The newest sentences on a topic, one line each; calls before presentations before reports on a day."""
    order = {"transcript": 0, "presentation": 1, "report": 2}
    ev = [e for e in co.evidence if e["topic"] == topic and (R.inside(co, e["date"], days) or e["kind"] == "report")]
    ev.sort(key=lambda e: (e["date"], -order.get(e["kind"], 9)), reverse=True)
    seen, out = set(), []
    for e in ev:
        key = e["sentence"][:80].lower()
        if key in seen:
            continue
        seen.add(key)
        out.append(f"- *{KIND_WORDS[e['kind']]}, {long_date(e['date'])}* — “{clip(e['sentence'])}”")
        if len(out) >= n:
            break
    return out


def read_line(co: R.Co, rec: dict) -> str:
    counts = {k: sum(1 for r in co.read if r["kind"] == k and R.inside(co, r["date"], K.WINDOW_DAYS)) for k in K.TALK_KINDS}
    parts = [f"{counts[k]} {KIND_PLURAL[k] if counts[k] != 1 else KIND_WORDS[k]}" for k in K.TALK_KINDS if counts[k]]
    what = ", ".join(parts) if parts else "no call transcript, presentation or annual report (none was filed with NSE as a readable PDF)"
    return (f"**Read for this page:** {rec['filings']:,} filings with NSE from {long_date(co.as_of - dt.timedelta(days=K.WINDOW_DAYS))} "
            f"to {long_date(co.as_of)}; {what}.")


def product_lines(co: R.Co, r: dict, rec: dict) -> list[str]:
    pr = r["parts"]["product"]
    L = [f"## 1. A new product that sells rapidly — {num(pr['score'])} of 100", ""]
    rows = [[long_date(f["date"]), f["category"], clip(re.sub(r"^.*?has informed the Exchange (?:regarding|about)\s*", "", f["headline"], flags=re.I), 230)]
            for f in pr["launch_list"][-12:]]
    L.append(f"**Launches told to the exchange in the two years: {pr['launches']}** (score {num(pr['filed'])}).")
    if rows:
        L += [""] + table(["Day", "NSE's subject", "What was filed"], rows)
        if pr["launches"] > len(rows):
            L.append(f"\n*The latest {len(rows)} of {pr['launches']} are shown.*")
    L.append("")
    if pr["talk"]:
        kind, avg, n = pr["talk"]
        L.append(f"**What the company says:** its {n} {KIND_PLURAL[kind] if n != 1 else KIND_WORDS[kind]} of the last year "
                 f"speak of new products in {avg:.1f} sentences each on average (score {num(pr['said'])}).")
        q = quotes(co, T.PRODUCT, K.TALK_DAYS, K.QUOTES)
        if q:
            L += ["", "The newest of those sentences:", ""] + q
    else:
        L.append("**What the company says:** no call transcript, presentation or annual report to read, so this rests on the filings alone.")
    sh = quotes(co, T.SHARE, K.WINDOW_DAYS, K.SHARE_SHOWN)
    if sh:
        L += ["", "**What new products add to sales** (sentences that put a figure on it — shown, not scored):", ""] + sh
    L.append("")
    if pr["sales_growth"] is None:
        L.append(f"**Does it sell?** No year-on-year sales figure is on file; the evidence counts {pr['sells'] * 100:.0f}%.")
    else:
        L.append(f"**Does it sell?** Sales of the latest quarter ({co.sales_quarter}) were {pct(pr['sales_growth'])} on a year earlier — "
                 f"the evidence ({num(pr['evidence'])}) counts {pr['sells'] * 100:.0f}%.")
    if pr["mammoth_older"]:
        age = "listed before the price history on file begins" if R.debut(co)[1] else f"listed {R.years_listed(co):.0f} years"
        L.append(f"\n**A mammoth older company:** rank {co.rank} by market value and {age} — "
                 f"\"the new product's contribution to the overall sales might be less\", so the score is halved.")
    return L


def management_lines(co: R.Co, r: dict) -> list[str]:
    mg = r["parts"]["management"]
    L = [f"## 2. A new management — {num(mg['score'])} of 100", ""]
    if not mg["found"]:
        L.append("No appointment to the seat of the chief executive, the chairman or the chief financial officer, and no open offer, "
                 "was found in the two years' filings.")
    rows = []
    for kind in ("chief", "chief_unconfirmed", "owner", "chairman", "cfo"):
        m = mg["found"].get(kind)
        if not m:
            continue
        if kind == "owner":
            rows.append([SEAT_WORDS[kind], "—", "—", long_date(m["date"]), clip(m["quote"], 200), K.RATE_MANAGEMENT[kind]])
            continue
        note = (f"after {m['after']}" if m.get("after") else "the letter speaks of a succession" if m.get("succession") else
                "nobody is seen leaving the seat: a new post, or the same person under a new title" if kind == "chief_unconfirmed" else "")
        rows.append([SEAT_WORDS[kind].split(" (")[0], m["name"], m["role"], long_date(m["date"]), note, K.RATE_MANAGEMENT[kind]])
    if rows:
        L += table(["What", "Who", "Seat", "Filed", "Note", "Score"], rows, "lllllr")
    if mg["left"]:
        L += ["", "Seen leaving the chief executive's seat: " + "; ".join(f"{o['name']} ({long_date(o['date'])})" for o in mg["left"][:4]) + "."]
    for kind in ("chief", "chief_unconfirmed"):
        m = mg["found"].get(kind)
        if m and m.get("quote"):
            L += ["", f"From the filing of {long_date(m['date'])}: “{clip(m['quote'], 330)}”"]
    return L


def conditions_lines(co: R.Co, r: dict) -> list[str]:
    cn = r["parts"]["conditions"]
    L = [f"## 3. New industry conditions — {num(cn['score'])} of 100", ""]
    if cn["counts"] is None:
        L.append("**The company's own words:** nothing to read (no call transcript, presentation or annual report).")
    else:
        kind, docs = R.said_in(co)
        if kind == "report":
            L.append("**The company's own words** — its latest annual report (it has no call transcript or presentation on file) has "
                     + "; ".join(f"{cn['counts'][t]} sentence{'s' if cn['counts'][t] != 1 else ''} on {TOPIC_WORDS[t]}" for t in K.CONDITIONS)
                     + f" (score {num(cn['own'])}).")
        else:
            L.append(f"**The company's own words** — of its {len(docs)} {KIND_PLURAL[kind] if len(docs) != 1 else KIND_WORDS[kind]} of the "
                     f"last year, those that speak of ({K.CONDITION_SENTENCES} or more sentences): "
                     + "; ".join(f"{TOPIC_WORDS[t]} {cn['counts'][t]}" for t in K.CONDITIONS) + f" (score {num(cn['own'])}).")
        if cn["margin_lower"]:
            L.append(f"\nIts operating margin is lower than a year ago ({num(co.opm)}% against {num(co.opm_year_ago)}%): whatever the "
                     "conditions are, they are not lifting this company's prices over its costs, so its own statements count half.")
        elif co.opm is not None and co.opm_year_ago is not None:
            L.append(f"\nIts operating margin is {num(co.opm)}% against {num(co.opm_year_ago)}% a year ago.")
        for t in K.CONDITIONS:
            q = quotes(co, t, K.TALK_DAYS, 3)
            if q:
                L += ["", f"On {TOPIC_WORDS[t]}:", ""] + q
    L.append("")
    if cn["breadth"]:
        b = cn["breadth"]
        L.append(f"**Across the industry** ({co.industry}; {b['peers']} other companies with documents) — the share whose documents "
                 "speak of it in 2 or more of their calls (or 4 sentences of an annual report): " + "; ".join(f"{TOPIC_WORDS[t]} {b[t] * 100:.0f}%" for t in K.CONDITIONS)
                 + f" (score {num(cn['wide'])}).")
    else:
        L.append(f"**Across the industry** ({co.industry or 'no industry on file'}): fewer than {K.INDUSTRY_MIN} other companies with "
                 "documents, so no breadth is read.")
    return L


def newer_lines(co: R.Co, r: dict) -> list[str]:
    nw = r["parts"]["newer"]
    L = [f"## 4. A newer company — {num(nw['score'])} of 100", ""]
    if nw["long_traded"]:
        L.append(f"Listed on NSE on {long_date(nw['listed'])} — but its shares were already trading (on BSE, or on NSE without a listing) when "
                 f"the price history on file begins, in {co.history_from:%B %Y}. An older listing, of a date not on file: not counted as newer.")
    elif nw["years"] is None:
        L.append("No listing date is on file.")
    elif nw["first_traded"] != nw["listed"]:
        L.append(f"Listed on NSE on {long_date(nw['listed'])}; its shares first traded on {long_date(nw['first_traded'])} (prices are on file "
                 f"from then): {nw['years']:.1f} years ago.")
    else:
        L.append(f"Listed on NSE on {long_date(nw['listed'])}: {nw['years']:.1f} years ago.")
    return L


def high_lines(co: R.Co, r: dict) -> list[str]:
    hi = r["parts"]["high"]
    L = [f"## 5. A new high off a properly formed base — {num(hi['score'])} of 100", ""]
    snap = (co.chart or {}).get("snapshot") or {}
    if not snap:
        return L + ["No price history is on file."]
    L.append(f"**{STATE_WORDS[hi['state']].capitalize()}.** Last close ₹{snap['close']:,.2f} on {long_date(snap.get('date'))}, "
             f"{pct(hi['below_high'], False)} below the 52-week high of ₹{snap['high_52w']:,.2f}"
             f"{' — at a new high' if hi['at_high'] else ''}.")
    p = hi["pattern"]
    if p:
        out = p.get("outcome") or {}
        L.append("")
        L.append(f"The base: **{p['pattern']}** — {cell(p.get('status'))}"
                 + (" It passes every core rule of the ChartPattern skill." if p.get("qualifies") else
                    f" It fails {len(p.get('failed_core') or [])} core rule(s) of the ChartPattern skill "
                    f"({', '.join(p.get('failed_core') or [])}); it passes {(p.get('score') or 0) * 100:.0f}% of its rules."))
        if out.get("sessions_since") is not None:
            L.append(f"\nThe breakout was {out['sessions_since']} sessions ago; the close is {pct(out.get('now_vs_pivot'))} from the pivot.")
    L.append(f"\nThe chart, with every base found: [chart-pattern page](../../ChartPatternAnalysis/companies/{co.symbol}.md).")
    return L


def rating_table(r: dict) -> list[str]:
    p, s = r["parts"], r["scores"]
    rows = [["1a. A new product that sells rapidly", num(p["product"]["score"]), "the best of the three counts 60%, the second 25%, the third 15%"],
            ["1b. A new management", num(p["management"]["score"]), ""],
            ["1c. New industry conditions", num(p["conditions"]["score"]), ""],
            ["**1. Something new**", f"**{num(s['new'])}**", f"{K.WEIGHTS[0][2]}% of the rating"],
            ["**3. New high off a proper base**", f"**{num(s['high'])}**", f"{K.WEIGHTS[1][2]}% of the rating"],
            ["**2. Newer company**", f"**{num(s['newer'])}**", f"{K.WEIGHTS[2][2]}% of the rating"],
            ["**Rating**", f"**{num(r['score'])} — {r['grade']}**", ""]]
    return table(["Part", "Score", "How it counts"], rows, "lrl")


def page(co: R.Co, r: dict, rec: dict) -> str:
    L = [f"# {co.company} ({co.symbol}) — what is new", "",
         f"**Rating: {r['grade']} {num(r['score'])}** — something new {num(r['scores']['new'])} · new high off a proper base "
         f"{num(r['scores']['high'])} · newer company {num(r['scores']['newer'])}. **{new_words(rec).capitalize()}.**", "",
         f"Industry: {co.industry or '—'} · rank {co.rank or '—'} by market value · judged on {long_date(co.as_of)}.", "",
         read_line(co, rec), ""]
    L += rating_table(r) + [""]
    for part in (product_lines(co, r, rec), management_lines(co, r), conditions_lines(co, r), newer_lines(co, r), high_lines(co, r)):
        L += part + [""]
    L += ["---", "*Sentences and filings are found by patterns over words (text.py, seats.py): they are counted, not understood. "
          "Read the quoted lines before relying on a score. See the method in [the report](../NEW_REPORT.md).*"]
    return "\n".join(L) + "\n"


# ------------------------------------------------------------------ the report

def top_rows(recs: list[dict], n: int) -> list[list]:
    rows = []
    for i, r in enumerate(recs[:n], 1):
        rows.append([i, link(r), r["symbol"], f"{r['grade']} {num(r['score'])}", num(r["new"]), num(r["product"]), num(r["management"]),
                     num(r["conditions"]), num(r["high"]), num(r["newer"]), new_words(r), STATE_WORDS[r["high_state"]],
                     "—" if r["years_listed"] is None else f"{r['years_listed']:.1f}", pct(r["sales_growth"])])
    return rows


TOP_HEAD = ["#", "Company", "Symbol", "Rating", "Something new", "Product", "Management", "Conditions", "New high", "Newer",
            "What is new", "The chart", "Years listed", "Sales growth"]
TOP_ALIGN = "rllrrrrrrrllrr"


def by_score(recs: list[dict]) -> list[dict]:
    return sorted(recs, key=lambda r: (-r["score"], r["symbol"]))


def top50(recs: list[dict], meta: dict) -> str:
    ranked = by_score(recs)
    L = [f"# The {K.TOP} companies that rate best on what is new", "",
         f"Judged on {long_date(meta['as_of'])} (the last day of prices); filings and documents of the two years to then. "
         f"{len(recs):,} companies rated — the Nifty Total Market and the 1,250 largest by market value. "
         "The rating is this skill's reading of *New*; the method and every setting are in [the report](NEW_REPORT.md).", ""]
    L += table(TOP_HEAD, top_rows(ranked, K.TOP), TOP_ALIGN)
    L += ["", "**Columns.** *Something new* is built from the three kinds of new the document names — a new product that sells "
          "rapidly, a new management, new industry conditions — the best of the three counting 60%. *New high* is a new high off a "
          "properly formed base (the ChartPattern skill's bases and rules). *Newer* is by years since listing. The rating is "
          f"{K.WEIGHTS[0][2]}% something new, {K.WEIGHTS[1][2]}% new high, {K.WEIGHTS[2][2]}% newer company.", "",
          "**Read the company's page before relying on a row**: the sentences and filings a score rests on are printed there, and they "
          "were found by patterns over words, not by understanding."]
    return "\n".join(L) + "\n"


def grade_counts(recs: list[dict]) -> list[list]:
    return [[g, sum(1 for r in recs if r["grade"] == g)] for _, g in K.GRADES]


def report(recs: list[dict], meta: dict) -> str:
    ranked = by_score(recs)
    n = len(recs)
    docs, bad = meta["documents"], meta["documents_unreadable"]
    with_docs = sum(1 for r in recs if sum(r["read"].values()) > 0)
    L = ["# What is new — every company rated", "",
         f"**{n:,} companies** (the Nifty Total Market and the 1,250 largest by market value), judged on **{long_date(meta['as_of'])}**, "
         f"the last day of prices. Built from *New*: \"It takes something new to produce a startling advance in the price of a stock.\"", "",
         "## 1. What was looked for, and what was found", "",
         "The document names three kinds of new — any one of them is \"something new\" — and two more things in its title:", ""]
    def count(f):
        return sum(1 for r in recs if f(r))
    L += table(["The document's point", "How it is measured here", "Companies"], [
        ["A new product that sells rapidly", "launches told to the exchange; how much the company speaks of new products; scaled by the latest quarter's sales growth",
         f"{count(lambda r: (r['product'] or 0) >= 40):,} score 40 or more"],
        ["A new management", "an appointment to the chief executive's seat after someone else left it; an open offer; a new chairman or CFO",
         f"{count(lambda r: r['management_kind'] == 'chief'):,} with a new chief executive; {count(lambda r: r['management_kind'] == 'chief_unconfirmed'):,} more with an appointment and nobody seen leaving"],
        ["New industry conditions: shortages, price increases, a revolutionary technology",
         "the company's documents that speak of them, halved when its margin is lower; the share of its industry that says so",
         f"{count(lambda r: (r['conditions'] or 0) >= 40):,} score 40 or more"],
        ["Newer companies", "years since the shares were listed", f"{count(lambda r: r['years_listed'] is not None and r['years_listed'] <= 8):,} listed within 8 years"],
        ["New highs off properly formed chart bases", "the ChartPattern skill's bases: a recent breakout holding at a new high, or a base forming",
         f"{count(lambda r: r['high_state'] == 'breakout'):,} with a recent breakout from a proper base; {count(lambda r: r['high_state'] == 'forming'):,} with one forming"],
        ["A mammoth older company's new product may add little", f"among the {K.MAMMOTH_RANK} largest and listed over {K.OLDER_YEARS} years: the product score is halved",
         f"{count(lambda r: r['mammoth_older']):,}"]])
    L += ["", "### 1.1 Ratings", ""]
    L += table(["Grade", "Score", "Companies"], [[g, f"{f}+" if f else "under 25", c] for (f, g), (_, c) in zip(K.GRADES, grade_counts(recs))], "lrr")
    L += ["", f"## 2. The {K.TOP} highest rated", "", "Also in [TOP_50.md](TOP_50.md).", ""]
    L += table(TOP_HEAD, top_rows(ranked, K.TOP), TOP_ALIGN)

    L += ["", "## 3. New products that sell", "", "The 40 highest on the product score: the evidence of a new product, scaled by sales growth.", ""]
    best = sorted(recs, key=lambda r: (-(r["product"] or 0), r["symbol"]))[:40]
    L += table(["Company", "Symbol", "Product score", "Launches filed", "Speaks of new products", "Sales growth", "Mammoth older", "Rating"],
               [[link(r), r["symbol"], num(r["product"]), r["launches"],
                 "—" if r["talk"] is None else f"{r['talk']:.1f} sentences a {KIND_WORDS[r['talk_kind']]}", pct(r["sales_growth"]),
                 "yes — halved" if r["mammoth_older"] else "", f"{r['grade']} {num(r['score'])}"] for r in best], "llrrlrlr")

    L += ["", "## 4. New management", "",
          "Every company where an appointment to the chief executive's seat follows someone else's leaving it (or the letter says it is a succession), newest first.", ""]
    chiefs = sorted((r for r in recs if r["management_kind"] == "chief"), key=lambda r: r["management_found"]["chief"]["date"], reverse=True)
    L += table(["Company", "Symbol", "New chief executive", "Seat", "Filed", "After", "Rating"],
               [[link(r), r["symbol"], r["management_found"]["chief"]["name"], r["management_found"]["chief"]["role"],
                 long_date(r["management_found"]["chief"]["date"]), r["management_found"]["chief"]["after"] or "(a succession, by the letter)",
                 f"{r['grade']} {num(r['score'])}"] for r in chiefs], "llllllr")
    unc = sorted((r for r in recs if r["management_kind"] == "chief_unconfirmed"), key=lambda r: r["symbol"])
    own = sorted((r for r in recs if "owner" in r["management_found"]), key=lambda r: r["symbol"])
    L += ["", f"**An appointment to the seat with nobody seen leaving it** ({len(unc)} companies — a new post, or the same person under a new title; "
          "each counts half): " + ", ".join(f"[{r['symbol']}](companies/{r['symbol']}.md)" for r in unc) + ".", "",
          f"**An open offer for the company's shares** ({len(own)}): " + (", ".join(f"[{r['symbol']}](companies/{r['symbol']}.md)" for r in own) or "none") + "."]

    L += ["", "## 5. New industry conditions", "", "### 5.1 By industry", "",
          "The share of an industry's companies that speak of it in 2 or more of their calls of the last year (or 4 sentences of an annual report) "
          f"(industries with {K.INDUSTRY_MIN + 1} or more companies with documents; the 25 widest).", ""]
    ind: dict[str, list] = {}
    for r in recs:
        if r["industry"] and sum(r["read"].values()) > 0 and r["condition_counts"] is not None:
            ind.setdefault(r["industry"], []).append(r)
    rows = []
    for name, rs in ind.items():
        if len(rs) < K.INDUSTRY_MIN + 1:
            continue
        sh = {t: sum(1 for r in rs if r["says_so"][t]) / len(rs) for t in K.CONDITIONS}
        rows.append((max(sh.values()), name, len(rs), sh))
    rows.sort(key=lambda x: (-x[0], x[1]))
    L += table(["Industry", "Companies with documents", "A supply shortage", "Rising selling prices", "A new technology"],
               [[name, k, f"{sh['shortage'] * 100:.0f}%", f"{sh['price'] * 100:.0f}%", f"{sh['technology'] * 100:.0f}%"] for _, name, k, sh in rows[:25]], "lrrrr")
    L += ["", "### 5.2 By company", "", "The 30 highest on the conditions score.", ""]
    best = sorted(recs, key=lambda r: (-(r["conditions"] or 0), r["symbol"]))[:30]
    L += table(["Company", "Symbol", "Industry", "Conditions score", "Calls that speak of a shortage / prices / technology", "Margin now / a year ago", "Rating"],
               [[link(r), r["symbol"], r["industry"], num(r["conditions"]),
                 "—" if not r["condition_counts"] else " / ".join(str(r["condition_counts"][t]) for t in K.CONDITIONS) + (" (sentences of the annual report)" if r["condition_kind"] == "report" else f" of {r['read'][r['condition_kind']]}"),
                 f"{num(r['opm'])}% / {num(r['opm_year_ago'])}%" if r["opm"] is not None and r["opm_year_ago"] is not None else "—",
                 f"{r['grade']} {num(r['score'])}"] for r in best], "lllrllr")

    L += ["", "## 6. Newer companies with something new", "", "Listed within 8 years, something-new score 40 or more; by rating.", ""]
    young = [r for r in ranked if r["years_listed"] is not None and r["years_listed"] <= 8 and r["new"] >= 40][:40]
    L += table(["Company", "Symbol", "Years listed", "Something new", "What is new", "The chart", "Rating"],
               [[link(r), r["symbol"], f"{r['years_listed']:.1f}", num(r["new"]), new_words(r), STATE_WORDS[r["high_state"]], f"{r['grade']} {num(r['score'])}"] for r in young], "llrrllr")

    L += ["", "## 7. New highs off properly formed bases", "", "A recent breakout from a base that passes every core rule, or such a base still forming; by rating.", ""]
    hs = [r for r in ranked if r["high_state"] in ("breakout", "forming")]
    L += table(["Company", "Symbol", "The base", "State", "Pivot", "Close against the pivot", "Below the 52-week high", "Something new", "Rating"],
               [[link(r), r["symbol"], r["pattern"], STATE_WORDS[r["high_state"]], f"₹{r['pivot']:,.2f}" if r["pivot"] else "—",
                 pct(r["now_vs_pivot"]) if r["now_vs_pivot"] is not None else (pct(r["close"] / r["pivot"] - 1) if r["pivot"] and r["close"] else "—"),
                 pct(r["below_high"], False), num(r["new"]), f"{r['grade']} {num(r['score'])}"] for r in hs], "llllrrrrr")

    L += ["", "## 8. Mammoth older companies", "",
          f"Among the {K.MAMMOTH_RANK} largest by market value and listed more than {K.OLDER_YEARS} years: \"it might not help the stock as the new "
          "product's contribution to the overall sales might be less\". Their product score is halved. Those with the most evidence of new products:", ""]
    big = sorted((r for r in recs if r["mammoth_older"]), key=lambda r: (-(r["evidence"] or 0), r["symbol"]))[:20]
    L += table(["Company", "Symbol", "Rank", "Years listed", "Launches filed", "Evidence", "Sales growth", "Product score"],
               [[link(r), r["symbol"], r["rank"], "—" if r["years_listed"] is None else f"{r['years_listed']:.0f}", r["launches"], num(r["evidence"]), pct(r["sales_growth"]), num(r["product"])] for r in big], "llrrrrrr")

    L += ["", "## 9. What was read", "",
          f"- **{meta['filings']:,} filings** with NSE by these companies, {long_date(meta['filings_from'])} to {long_date(meta['filings_to'])} — every one, with NSE's subject for it.",
          f"- **{docs['transcript']:,} call transcripts**, **{docs['presentation']:,} investor presentations** (the latest {4} of a company) and "
          f"**{docs['report']:,} annual reports** (the latest 2), as filed with NSE; and the first pages of **{docs['filing']:,} filings** on launches, new lines of business and who runs the company.",
          f"- Could not be read (a scanned PDF with no text, too large, or not found): {bad['transcript']:,} transcripts, {bad['presentation']:,} presentations, {bad['report']:,} annual reports, {bad['filing']:,} filings.",
          f"- **{meta['sentences']:,} sentences** kept as evidence. {with_docs:,} of the {n:,} companies have at least one document of the last year to read; "
          f"the other {n - with_docs:,} are rated on their filings, their listing and their chart alone.",
          "- Sales growth and margins are the EarningsGrowth skill's; bases, pivots and highs are the ChartPattern skill's; both were run on the same day's data.", "",
          "## 10. Method", "",
          "Every number is in `config.py`. The document gives none: it says what to look for. So the numbers below are this skill's reading, set out to be changed.", ""]
    L += table(["Part", "Measure", "Score"], [
        ["1a. New product", "launches told to the exchange in two years: NSE's subjects *Product launch* and *Adoption of new line(s) of business*, and press releases and updates whose title tells of a launch (not of a store, plant, project, issue of shares …); one a day",
         " · ".join(f"{a} → {b}" for a, b in K.RATE_LAUNCHES)],
        ["", "sentences on new products in a document, averaged over the last year's call transcripts (else presentations, else the latest annual report)",
         "calls: " + " · ".join(f"{a} → {b}" for a, b in K.RATE_TALK["transcript"]) + "; presentations: " + " · ".join(f"{a} → {b}" for a, b in K.RATE_TALK["presentation"])
         + "; reports: " + " · ".join(f"{a} → {b}" for a, b in K.RATE_TALK["report"])],
        ["", "the better of the two is the evidence; it is scaled by the latest quarter's sales growth on a year earlier (\"sells rapidly\")",
         " · ".join(f"{a * 100:.0f}% → ×{b:.2f}" for a, b in K.SELLS) + f"; no figure → ×{K.SELLS_UNKNOWN:.2f}"],
        ["", f"a mammoth older company (rank ≤ {K.MAMMOTH_RANK}, listed > {K.OLDER_YEARS} years)", f"×{K.MAMMOTH_FACTOR:.2f}"],
        ["1b. New management", f"the best of: a new chief executive after someone else left the seat within a year either side (or a succession by the letter); an open offer; an appointment with nobody seen leaving; a new chairman; a new CFO. Where {K.SEVERAL_MDS}+ people moved through a plain 'Managing Director' seat, those are not the chief's (LIC, SBI)",
         " · ".join(f"{SEAT_WORDS[k].split(' (')[0]} {v}" for k, v in K.RATE_MANAGEMENT.items())],
        ["1c. New industry conditions", f"of the last year's calls (else presentations), how many speak of a shortage, of rising selling prices, of a new technology ({K.CONDITION_SENTENCES}+ sentences each) — the most-spoken of the three; with only an annual report, its sentences on it",
         " · ".join(f"{a} → {b}" for a, b in K.RATE_CONDITION) + "; report: " + " · ".join(f"{a} → {b}" for a, b in K.RATE_CONDITION_REPORT) + f"; ×{K.MARGIN_DROP_FACTOR:.2f} when the operating margin is more than {K.MARGIN_TOLERANCE:.0f} point lower than a year ago"],
        ["", f"the share of the industry's other companies whose own score on it is {K.SAYS_SO}+ (industries with {K.INDUSTRY_MIN}+ others)",
         " · ".join(f"{a * 100:.0f}% → {b}" for a, b in K.RATE_BREADTH) + f"; own words {K.CONDITION_WEIGHTS[0] * 100:.0f}%, breadth {K.CONDITION_WEIGHTS[1] * 100:.0f}%"],
        ["1. Something new", "the three parts, best first", " · ".join(f"{w * 100:.0f}%" for w in K.NEW_WEIGHTS)],
        ["2. Newer company", "years since the shares first traded: NSE's listing date, or the first day of prices on file where that is earlier (a company long on BSE that came to NSE later); shares already trading when the price history begins (January 2020) are an older listing",
         " · ".join(f"{a} years → {b}" for a, b in K.RATE_NEWER) + "; an older listing → 0"],
        ["3. New high off a proper base", f"a breakout of the last {K.BREAKOUT_SESSIONS} sessions holding above its pivot; a base forming within {K.PIVOT_REACH * 100:.0f}% of its pivot; an older breakout at a new high; a new high (within {K.NEAR_HIGH * 100:.0f}% of the 52-week high) with no base",
         " · ".join(f"{STATE_WORDS[k]} {v}" for k, v in K.RATE_HIGH.items()) + f"; a flawed base × (share of rules passed)²; a breakout not at a new high ×{K.NOT_AT_HIGH:.2f}"],
        ["Rating", "the weighted sum", " · ".join(f"{name} {w}%" for _, name, w in K.WEIGHTS) + "; grades " + " · ".join(f"{g} {f}+" for f, g in K.GRADES[:-1]) + " · E below"]])
    L += ["", "**What the method cannot do.** Sentences are found by patterns over words and are counted, not understood: a sentence about a "
          "competitor's new product, or about a shortage of something the company buys, is counted like any other (the margin test is there for "
          "the second). A company that files no transcript and no presentation with NSE has less to be read and tends to score lower. A new "
          "chief executive is read from filings: an appointment filed without the outgoing chief being named anywhere counts half. \"New vigor, "
          "ideas\" is not measured at all — only that the management is new. The evaluation (`NEW_EVAL.md`) measures how often the patterns are right.", "",
          "## 11. Every company", ""]
    L += table(["Company", "Symbol", "Rating", "Something new", "Product", "Management", "Conditions", "New high", "Newer", "What is new", "Documents read"],
               [[link(r), r["symbol"], f"{r['grade']} {num(r['score'])}", num(r["new"]), num(r["product"]), num(r["management"]), num(r["conditions"]),
                 num(r["high"]), num(r["newer"]), new_words(r), sum(r["read"].values())] for r in sorted(recs, key=lambda r: r["symbol"])], "llrrrrrrrlr")
    return "\n".join(L) + "\n"


CSV_FIELDS = ["symbol", "company", "industry", "rank", "listed", "years_listed", "grade", "score", "new", "product", "management",
              "conditions", "newer", "high", "best_new", "launches", "talk_kind", "talk", "sales_growth", "sales_quarter", "mammoth_older",
              "management_kind", "condition", "margin_lower", "high_state", "pattern", "pattern_qualifies", "pivot", "breakout_date",
              "below_high", "close", "filings"]


def write(results: list[tuple[R.Co, dict, dict]], meta: dict) -> None:
    out = D.OUT
    (out / "companies").mkdir(parents=True, exist_ok=True)
    keep = {co.symbol for co, _, _ in results}
    for old in (out / "companies").glob("*.md"):
        if old.stem not in keep:
            old.unlink()
    for co, r, rec in results:
        (out / "companies" / f"{co.symbol}.md").write_text(page(co, r, rec), encoding="utf-8")
    recs = [rec for _, _, rec in results]
    (out / "NEW_REPORT.md").write_text(report(recs, meta), encoding="utf-8")
    (out / "TOP_50.md").write_text(top50(recs, meta), encoding="utf-8")
    with open(out / "_new.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CSV_FIELDS, extrasaction="ignore")
        w.writeheader()
        for rec in by_score(recs):
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in rec.items()})
    with gzip.open(out / "new_latest.json.gz", "wt", encoding="utf-8") as f:
        json.dump({"meta": meta, "companies": recs}, f, ensure_ascii=False)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-extract", action="store_true")
    ap.add_argument("--only", default="")
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    if not a.no_extract:
        X.run(a.workers)
    only = [s for s in a.only.split(",") if s]
    cos, meta = build(only)
    everyone = meta.pop("all", None)
    results = scan(cos, everyone)
    if only:
        for co, r, rec in results:
            print(page(co, r, rec))
        return
    write(results, meta)
    recs = [rec for _, _, rec in results]
    print(f"[new] {len(recs)} companies rated as of {meta['as_of']}: " + ", ".join(f"{g} {c}" for g, c in grade_counts(recs)))
    print(f"[new] wrote {D.OUT / 'NEW_REPORT.md'}")


if __name__ == "__main__":
    main()
