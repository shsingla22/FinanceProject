"""
scan.py — set out what is new at every company, and rate it.

    python3 scan.py                  # check every reading against its documents, rate, write
    python3 scan.py --only SONACOMS  # print one company's page; nothing is written
    python3 scan.py --no-themes      # leave the themes across companies as they were last drawn

The readings are made first, by read.py (one question per company to the reading model). Here each reading's quotes
are found again in the documents (check.py), unsupported items are dropped, sizes are set against the company's sales
and order book, the ManagementChange skill's findings are brought in, and the rating is worked out by the tables in
config.py.

Writes, in Analysis/NiftyTotalMarketAnalysis/NewSkillAnalysis/:
  NEW_REPORT.md           what is new across the companies: the largest new things, early entries into new businesses,
                          themes across companies, orders against sales, partnerships, industry conditions, management,
                          then the ratings; what was read and how far to trust it; the method; every company
  TOP_50.md               the 50 highest rated, with the new thing each rests on
  TOP_50_NEW_BUSINESS.md  the 50 that score highest on new business and products (part 1a), by its own order
  TOP_50_NEW_MANAGEMENT.md  the 50 that score highest on a new management (part 1b), by its own order
  TOP_50_PAGES.md, TOP_50_NEW_BUSINESS_PAGES.md, TOP_50_NEW_MANAGEMENT_PAGES.md   the full company pages of each list, in its order
  companies/{SYMBOL}.md   a page for each company: what is new and how big it can be, with the documents' own words
  _new.csv, _new_things.csv, _orders.csv, _partnerships.csv, new_latest.json.gz   the same as data
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import csv
import datetime as dt
import gzip
import json
import re

import check as C
import config as K
import data as D
import pack as P
import reader as RD
import rules as R

KIND_WORDS = {"business_line": "new business line", "product": "new product", "geography": "new geography",
              "customer_class": "new kind of customer", "order": "order win", "partnership": "partnership",
              "acquisition": "acquisition", "capacity": "new capacity", "technology": "new technology"}
NEWNESS_WORDS = {"new_to_company": "new to the company", "adjacent": "next to what it does", "more_of_the_same": "more of the same"}
STAGE_WORDS = {"announced": "announced", "developing": "being built", "first_orders": "first orders", "launched": "launched, still small",
               "scaling": "growing fast", "significant": "already significant"}
BAND_WORDS = {"under_2": "under 2% of sales", "2_to_5": "2–5% of sales", "5_to_10": "5–10% of sales", "10_to_25": "10–25% of sales",
              "over_25": "over 25% of sales", "unclear": "cannot be sized from the documents"}
PARTNER_WORDS = {"joint_venture": "joint venture", "partnership": "partnership", "technology_tie_up": "technology tie-up",
                 "licence": "licence", "mou": "MoU", "acquisition": "acquisition"}
CONDITION_WORDS = {"shortage": "supply shortage", "price_increase": "price increases", "new_technology": "new technology",
                   "regulation": "regulation", "demand_shift": "shift in demand", "other": "other"}
STATE_WORDS = {
    "breakout": "a breakout from a properly formed base", "breakout_flawed": "a breakout from a base that fails a core rule",
    "forming": "a properly formed base, still forming", "forming_flawed": "a base still forming that fails a core rule",
    "extended": "above an older breakout, at a new high", "high_no_base": "at a new high with no base under it",
    "none": "no new high and no base within reach", None: "no price history to judge"}
MGMT_WORDS = {"control": "a new controlling owner", "chief_outside": "a new chief executive from outside", "chief_inside": "a new chief executive from inside",
              "co_promoter": "a new co-promoter", "family": "a hand-over in the promoter family", "promoter_exit": "a promoter's exit",
              "cfo": "a new chief financial officer", "chief": "a new chief executive", "owner": "an open offer for the company's shares",
              "chief_unconfirmed": "an appointment to the chief executive's seat (nobody seen leaving it)", "chairman": "a new chairman"}
OWNERSHIP_KIND = {"change_of_control": "control", "new_co_promoter": "co_promoter", "within_promoter_family": "family", "promoter_exit": "promoter_exit"}


# ------------------------------------------------------------------ small helpers

def pct(x: float | None, sign: bool = True, places: int = 1) -> str:
    return "—" if x is None else f"{x * 100:{'+' if sign else ''}.{places}f}%"


def num(x: float | None, places: int = 0) -> str:
    return "—" if x is None else f"{x:.{places}f}"


def crore(x) -> str:
    return "—" if not isinstance(x, (int, float)) or isinstance(x, bool) else f"₹{x:,.0f} cr"


def cell(s) -> str:
    return re.sub(r"\s+", " ", str(s if s is not None else "")).replace("|", "/").strip()


def clip(s, n: int = 420) -> str:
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


def is_number(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool)


# ------------------------------------------------------------------ the readings, held to the documents

def held(symbol: str, company: str, docs: list[dict], stored: dict) -> tuple[dict, dict]:
    """A stored reading held to its documents: (the answer with unsupported items dropped, what it was given and
    what was found)."""
    given = stored.get("given") or {"as_of": "2000-01-01"}
    pk = P.restore(symbol, company, given, docs)
    answer, tally = C.verify(stored["answer"], pk)
    meta = {"read_at": stored.get("read_at"), "model": stored.get("model"), "tally": tally,
            "sections": {s.id: {"kind": s.kind, "date": s.date, "title": s.title} for s in pk.sections},
            "given": {k: sum(1 for s in pk.sections if s.kind == k) for k in ("transcript", "presentation", "report", "filing")},
            "letters_opened": sum(1 for s in given.get("sections", []) if s["kind"] == "filing" and s.get("opened")),
            "left_out": given.get("left_out", []), "stamp": stored.get("stamp"), "usage": stored.get("usage", {})}
    return answer, meta


def was_read(symbol: str) -> bool:
    """A reading is on file for the company, and it was made from at least one document (a company with nothing
    filed with NSE as text has nothing to be read: an empty answer about it is not a finding)."""
    path = RD.path_of(symbol)
    if not path.exists():
        return False
    return bool((json.loads(path.read_text(encoding="utf-8")).get("given") or {}).get("sections"))


def _held_one(job: tuple) -> tuple:
    symbol, company, docs = job
    stored = json.loads(RD.path_of(symbol).read_text(encoding="utf-8"))
    return (symbol, *held(symbol, company, docs, stored))


def load_readings(universe: list[dict], workers: int = 6) -> dict[str, tuple]:
    """{symbol: (the reading held to its documents, its meta)} for every company that was read."""
    docs = D.by_symbol(D.documents())
    jobs = [(u["symbol"], u["company"], docs.get(u["symbol"], [])) for u in universe if was_read(u["symbol"])]
    if not jobs:
        return {}
    if len(jobs) < 4:
        return {s: (a, m) for s, a, m in map(_held_one, jobs)}
    with cf.ProcessPoolExecutor(max_workers=workers) as ex:
        return {s: (a, m) for s, a, m in ex.map(_held_one, jobs, chunksize=8)}


# ------------------------------------------------------------------ the companies

def build(only: list[str] | None = None, workers: int = 6) -> tuple[list[R.Co], dict]:
    charts, chart_meta = D.scan_of(D.CHARTS)
    earnings, _ = D.scan_of(D.EARNINGS)
    as_of = R.day(chart_meta["meta"]["as_of"])
    listed, filings, traded = D.listings(), D.filings(), D.first_traded()
    history_from = min(traded.values(), default=None)
    moves, skill = D.by_symbol(D.rows(D.MOVES)), D.management_skill()
    universe = D.universe()
    readings = load_readings([u for u in universe if not only or u["symbol"] in only], workers)
    cos = []
    for u in universe:
        sym = u["symbol"]
        e, c = earnings.get(sym, {}), charts.get(sym)
        reading, meta = readings.get(sym, (None, {}))
        mgmt = {"seats": skill["seats"].get(sym, []), "ownership": skill["ownership"].get(sym, []), "run": skill["meta"]} if sym in skill["covered"] else None
        cos.append(R.Co(symbol=sym, company=u["company"], as_of=as_of, industry=e.get("industry") or "",
                        rank=(c or {}).get("rank") or e.get("rank"),
                        listed=listed.get(sym) or R.day(((c or {}).get("listing") or {}).get("listed")),
                        first_traded=traded.get(sym), history_from=history_from,
                        sales_ttm=P.facts(sym, e)["sales_ttm_cr"], sales_growth=e.get("sales_growth"), sales_quarter=e.get("latest") or "",
                        reading=reading, reading_meta=meta, mgmt=mgmt, filings=filings.get(sym, []),
                        moves=[dict(m, succession=m["succession"] == "1") for m in moves.get(sym, [])], chart=c))
    read = [c for c in cos if c.reading is not None]
    tally: dict = {}
    for c in read:
        for k, v in c.reading_meta["tally"].items():
            if isinstance(v, dict):
                for kk, vv in v.items():
                    tally[f"{k}_{kk}"] = tally.get(f"{k}_{kk}", 0) + vv
            else:
                tally[k] = tally.get(k, 0) + v
    meta = {"as_of": as_of.isoformat(), "run_at": dt.datetime.now().isoformat(timespec="seconds"), "companies": len(cos),
            "read": len(read), "model": RD.MODEL, "prompt_version": RD.PROMPT_VERSION, "tally": tally,
            "models": {m: sum(1 for c in read if c.reading_meta.get("model") == m) for m in sorted({c.reading_meta.get("model") or "" for c in read})},
            "given": {k: sum(c.reading_meta["given"][k] for c in read) for k in ("transcript", "presentation", "report", "filing")},
            "letters_opened": sum(c.reading_meta["letters_opened"] for c in read),
            "management_skill": skill["meta"], "management_covered": sum(1 for c in cos if c.mgmt is not None)}
    if only:
        return [c for c in cos if c.symbol in only], dict(meta, all=cos)
    return cos, meta


def breadths(cos: list[R.Co]) -> dict[str, dict | None]:
    """{symbol: {"share": the share of its industry's other read companies with a tailwind, "peers": how many}};
    None for an industry with fewer than INDUSTRY_MIN others read, and for a company with no industry on file."""
    by: dict[str, list] = {}
    for c in cos:
        if c.industry and c.reading is not None:
            by.setdefault(c.industry, []).append((c.symbol, R.has_tailwind(c)))
    out = {}
    for c in cos:
        peers = [flag for sym, flag in by.get(c.industry, []) if sym != c.symbol]
        out[c.symbol] = None if len(peers) < K.INDUSTRY_MIN else {"share": sum(peers) / len(peers), "peers": len(peers)}
    return out


def slim(item: dict) -> dict:
    """A new thing as the results file keeps it."""
    n = item.get("numbers") or {}
    return {"name": item.get("name"), "kind": item.get("kind"), "newness": item.get("newness"), "stage": item.get("stage"),
            "potential": item.get("potential_share_of_sales"), "points": item.get("points"), "since": item.get("since"),
            "what": item.get("what"), "basis": item.get("potential_basis"), "earnings_effect": item.get("earnings_effect"),
            "watch": item.get("watch"), "revenue_cr": n.get("revenue_cr"), "revenue_period": n.get("revenue_period"),
            "share_of_sales_pct": n.get("share_of_sales_pct"), "growth_pct": n.get("growth_pct"), "order_book_cr": n.get("order_book_cr"),
            "order_value_cr": n.get("order_value_cr"), "capex_cr": n.get("capex_cr"), "target": n.get("target"), "market": n.get("market"),
            "numbers_note": item.get("numbers_note"),
            "evidence": [{"doc": e.get("doc"), "quote": e.get("quote"), "found": e.get("found")} for e in item.get("evidence") or []]}


def record(co: R.Co, rating: dict) -> dict:
    p = rating["parts"]
    bz, mg, cn, nw, hi, od = p["business"], p["management"], p["conditions"], p["newer"], p["high"], rating["orders"]
    pat = hi["pattern"] or {}
    r = co.reading or {}
    found = {}
    for kind, m in mg["found"].items():
        found[kind] = {"date": m.get("announced_on") or m.get("date"), "name": m.get("incoming") or m.get("incoming_owner") or m.get("name", ""),
                       "role": m.get("designation") or m.get("role") or m.get("verdict", ""), "from": m.get("incoming_from", ""),
                       "after": m.get("outgoing") or m.get("outgoing_owner") or m.get("after", ""), "what": m.get("what_happened", ""),
                       "quote": m.get("quote", ""), "status": m.get("status", ""), "succession": bool(m.get("succession"))}
    return {
        "symbol": co.symbol, "company": co.company, "industry": co.industry, "rank": co.rank, "sales_ttm_cr": co.sales_ttm,
        "sales_growth": co.sales_growth, "sales_quarter": co.sales_quarter,
        "read": co.reading is not None, "read_at": co.reading_meta.get("read_at"), "given": co.reading_meta.get("given"),
        "summary": r.get("summary"), "business_today": r.get("business_today"), "nothing_new_because": r.get("nothing_new_because"),
        "new_things": [slim(it) for it in bz["items"]],
        "orders": [{k: o.get(k) for k in ("date", "what", "customer", "value_cr", "unmatched_cr", "new_segment", "doc", "quote", "found", "figure_found", "of_sales", "of_book", "large")} for o in od["orders"]],
        "orders_total_cr": od["total_cr"], "orders_total_of_sales": od["total_of_sales"],
        "order_book_cr": od["book_cr"], "order_book_of_sales": od["book_of_sales"], "order_book": od["book"],
        "partnerships": [{k: q.get(k) for k in ("date", "kind", "with", "what", "opens", "value_cr", "doc", "quote", "found")} for q in r.get("partnerships") or []],
        "industry_conditions": [{k: q.get(k) for k in ("condition", "kind", "effect", "strength", "doc", "quote", "found")} for q in r.get("industry") or []],
        "score": rating["score"], "grade": rating["grade"], "new": rating["scores"]["new"],
        "business": bz["score"], "management": mg["score"], "conditions": cn["score"], "newer": nw["score"], "high": hi["score"],
        "management_kind": mg["kind"], "management_source": mg["source"], "management_found": found,
        "own": cn["own"], "wide": cn["wide"], "breadth": cn["breadth"],
        "tailwind": (cn["best"] or {}).get("condition"), "tailwind_strength": (cn["best"] or {}).get("strength"),
        "headwind": (cn["against"] or {}).get("condition"), "headwind_strength": (cn["against"] or {}).get("strength"),
        "listed": co.listed.isoformat() if co.listed else None, "years_listed": nw["years"],
        "first_traded": nw["first_traded"].isoformat() if nw["first_traded"] else None, "long_traded": nw["long_traded"],
        "high_state": hi["state"], "at_high": hi["at_high"], "below_high": hi["below_high"],
        "pattern": pat.get("pattern"), "pattern_qualifies": pat.get("qualifies"), "pattern_score": pat.get("score"),
        "pattern_stage": pat.get("stage"), "pivot": pat.get("pivot"), "breakout_date": pat.get("breakout_date"),
        "sessions_since": (pat.get("outcome") or {}).get("sessions_since"), "now_vs_pivot": (pat.get("outcome") or {}).get("now_vs_pivot"),
        "close": ((co.chart or {}).get("snapshot") or {}).get("close"),
        "dropped": (co.reading_meta.get("tally") or {}).get("dropped", {}),
    }


def scan(cos: list[R.Co], everyone: list[R.Co] | None = None) -> list[tuple[R.Co, dict, dict]]:
    wide = breadths(everyone or cos)
    out = []
    for co in cos:
        rating = R.rate(co, wide.get(co.symbol))
        out.append((co, rating, record(co, rating)))
    return out


# ------------------------------------------------------------------ a company's page

def doc_words(co: R.Co, ident: str) -> str:
    s = (co.reading_meta.get("sections") or {}).get(ident)
    if not s:
        return ident or "the documents"
    return {"transcript": "call of ", "presentation": "presentation of ", "filing": "filing of "}.get(s["kind"], "annual report, year to ") + long_date(s["date"])


def quote_line(co: R.Co, e: dict) -> str:
    mark = {C.CLOSE: " *(found with small differences)*", C.ELSEWHERE: " *(found in another of its documents)*"}.get(e.get("found"), "")
    return f"- *{doc_words(co, e.get('doc'))}* — “{clip(e.get('quote'), 520)}”{mark}"


def size_today(it: dict) -> str:
    n = it.get("numbers") or it
    bits = []
    if is_number(n.get("revenue_cr")):
        bits.append(crore(n["revenue_cr"]) + (f" ({cell(n.get('revenue_period'))})" if n.get("revenue_period") else ""))
    if is_number(n.get("share_of_sales_pct")):
        bits.append(f"{n['share_of_sales_pct']:g}% of sales")
    if is_number(n.get("order_book_cr")):
        bits.append(f"order book {crore(n['order_book_cr'])}")
    elif is_number(n.get("order_value_cr")):
        bits.append(f"orders {crore(n['order_value_cr'])}")
    return "; ".join(bits) or "no figure given"


def new_words(rec: dict) -> str:
    """What is new about the company, in a few words."""
    bits = [f"{t['name']} ({STAGE_WORDS[t['stage']]})" for t in rec["new_things"][:2] if t["points"] >= 20]
    if rec["management_kind"] and rec["management_kind"] != "cfo":
        bits.append(MGMT_WORDS[rec["management_kind"]].split(" (")[0])
    if rec["tailwind"] and rec["tailwind_strength"] == "strong":
        bits.append("industry: " + clip(rec["tailwind"], 70))
    return "; ".join(bits) if bits else ("not read" if not rec["read"] else "nothing new found")


def read_line(co: R.Co) -> str:
    m = co.reading_meta
    if co.reading is None:
        why = ("Nothing of this company is on file as text from NSE — no call transcript, presentation, annual report or filing (its filings may go to "
               "BSE alone, which could not be read)." if not co.filings else "")
        return ("**Not read by the reading model.** " + why + " This page has only the management, listing and chart parts; nothing is said "
                "here about new products, orders or partnerships.").replace("  ", " ")
    g = m["given"]
    what = [f"{g['transcript']} call transcript{'s' if g['transcript'] != 1 else ''}" if g["transcript"] else "",
            f"{g['presentation']} investor presentation{'s' if g['presentation'] != 1 else ''}" if g["presentation"] else "",
            "the opening of its latest annual report" if g["report"] else "",
            f"{g['filing']} filings of the year ({m['letters_opened']} letters opened)"]
    line = f"**Read by {m.get('model') or 'the reading model'} on {long_date(m.get('read_at'))}:** " + ", ".join(w for w in what if w) + "."
    if m.get("left_out"):
        line += " Left out for length: " + "; ".join(m["left_out"]) + "."
    dropped = sum((m["tally"].get("dropped") or {}).values())
    if dropped:
        line += (f" {dropped} item{'s' if dropped != 1 else ''} of the reading had no quote that could be found in the documents and "
                 f"{'were' if dropped != 1 else 'was'} dropped.")
    return line


def new_lines(co: R.Co, r: dict) -> list[str]:
    bz = r["parts"]["business"]
    L = ["## What is new", ""]
    if co.reading is None:
        return L + ["Not read."]
    if not bz["items"]:
        return L + ["**Nothing new was found in the documents.** " + cell(co.reading.get("nothing_new_because") or "")]
    L += table(["#", "What", "Kind", "How new", "Stage", "Size today", "Can become, in about three years"],
               [[i, it["name"], KIND_WORDS[it["kind"]], NEWNESS_WORDS[it["newness"]], STAGE_WORDS[it["stage"]], size_today(it),
                 BAND_WORDS[it["potential_share_of_sales"]]] for i, it in enumerate(bz["items"], 1)], "rllllll")
    for i, it in enumerate(bz["items"][:K.ITEMS_SHOWN], 1):
        n = it.get("numbers") or {}
        L += ["", f"### {i}. {cell(it['name'])}", "", cell(it.get("what")), ""]
        if it.get("since"):
            L.append(f"- **Since:** {cell(it['since'])}")
        figs = [f"revenue {crore(n['revenue_cr'])}" + (f" ({cell(n.get('revenue_period'))})" if n.get("revenue_period") else "") if is_number(n.get("revenue_cr")) else "",
                f"{n['share_of_sales_pct']:g}% of the company's sales" if is_number(n.get("share_of_sales_pct")) else "",
                f"growing {n['growth_pct']:g}%" if is_number(n.get("growth_pct")) else "",
                f"order book {crore(n['order_book_cr'])}" if is_number(n.get("order_book_cr")) else "",
                f"orders won {crore(n['order_value_cr'])}" if is_number(n.get("order_value_cr")) else "",
                f"capital spending {crore(n['capex_cr'])}" if is_number(n.get("capex_cr")) else ""]
        figs = [f for f in figs if f]
        L.append("- **Figures the documents give:** " + ("; ".join(figs) + "." if figs else "none.")
                 + (f" {cell(it['numbers_note'])}" if it.get("numbers_note") else ""))
        if n.get("target"):
            L.append(f"- **Management's target:** {cell(n['target'])}")
        if n.get("market"):
            L.append(f"- **The market, as stated:** {cell(n['market'])}")
        L.append(f"- **How big it can become:** {BAND_WORDS[it['potential_share_of_sales']]}"
                 + (f" (sales of the last four quarters: {crore(co.sales_ttm)})" if co.sales_ttm else "") + f". {cell(it.get('potential_basis'))}")
        L.append(f"- **What it does to earnings:** {cell(it.get('earnings_effect') or 'not stated')}")
        L.append(f"- **Not yet proven:** {cell(it.get('watch') or 'not stated')}")
        L += ["", "From the documents:", ""] + [quote_line(co, e) for e in it.get("evidence") or [] if e.get("found") != C.MISSING]
    if len(bz["items"]) > K.ITEMS_SHOWN:
        L += ["", f"*The {K.ITEMS_SHOWN} largest are set out; the table lists all {len(bz['items'])}.*"]
    return L


def orders_lines(co: R.Co, r: dict) -> list[str]:
    od = r["orders"]
    L = ["## Orders", ""]
    if co.reading is None:
        return L + ["Not read."]
    if od["book_cr"]:
        b = od["book"]
        L.append(f"**Order book: {crore(od['book_cr'])}**" + (f" as of {cell(b.get('as_of'))}" if b.get("as_of") else "")
                 + (f" — {od['book_of_sales']:.1f} times the sales of the last four quarters ({crore(co.sales_ttm)})." if od["book_of_sales"] else "."))
        if b.get("quote"):
            L += ["", quote_line(co, b)]
        if b.get("figure_found") is False:
            L += ["", "*The figure could not be matched to a figure in the document; read the quote.*"]
    else:
        L.append("The documents state no order book.")
    if od["orders"]:
        L += ["", "The year's larger orders, as the documents give them:", ""]
        L += table(["When", "What", "Customer", "Value", "Of a year's sales", "Of the order book", "A new segment?"],
                   [[long_date(o.get("date")) if o.get("date") else "—", clip(o.get("what"), 200), o.get("customer") or "—",
                     crore(o["value_cr"]) if o["value_cr"] is not None else (crore(o["unmatched_cr"]) + "*" if o.get("unmatched_cr") is not None else "—"),
                     (pct(o["of_sales"], False) + (" — large" if o["large"] else "")) if o["of_sales"] is not None else "—",
                     pct(o["of_book"], False) if o["of_book"] is not None else "—", "yes" if o.get("new_segment") else ""] for o in od["orders"]], "llllrrl")
        if any(o.get("unmatched_cr") is not None for o in od["orders"]):
            L += ["", "\\* The reading's figure, which could not be matched to a figure written out in the document (a number in a table or a chart): "
                  "shown, and left out of the shares and the sum."]
        if od["total_of_sales"]:
            L += ["", f"Those with a stated value add up to {crore(od['total_cr'])}: {pct(od['total_of_sales'], False, 0)} of the sales of the last four quarters."]
        L += ["", "From the documents:", ""] + [quote_line(co, o) for o in od["orders"][:6]]
    elif od["book_cr"] is None:
        L += ["", "No order win large enough to name was found in the year's calls and filings."]
    return L


def partner_lines(co: R.Co) -> list[str]:
    L = ["## Joint ventures, partnerships and acquisitions", ""]
    if co.reading is None:
        return L + ["Not read."]
    ps = co.reading.get("partnerships") or []
    if not ps:
        return L + ["None was found in the year's documents."]
    L += table(["When", "Kind", "With", "What", "What it opens", "Value"],
               [[long_date(q.get("date")) if q.get("date") else "—", PARTNER_WORDS.get(q.get("kind"), cell(q.get("kind"))), q.get("with"), clip(q.get("what"), 220),
                 clip(q.get("opens"), 220), crore(q.get("value_cr"))] for q in ps], "llllll")
    return L + ["", "From the documents:", ""] + [quote_line(co, q) for q in ps[:6]]


def conditions_lines(co: R.Co, r: dict) -> list[str]:
    cn = r["parts"]["conditions"]
    L = ["## Industry conditions", ""]
    cs = (co.reading or {}).get("industry") or []
    if co.reading is None:
        L.append("Not read.")
    elif not cs:
        L.append("The documents speak of no condition in the industry that changes the company's prices, demand or supply.")
    else:
        L += table(["Condition", "Kind", "For or against the company", "Strength"],
                   [[clip(c.get("condition"), 300), CONDITION_WORDS.get(c.get("kind"), "other"), "for" if c["effect"] == "tailwind" else "against", c["strength"]] for c in cs], "llll")
        L += ["", "From the documents:", ""] + [quote_line(co, c) for c in cs]
    if cn["breadth"]:
        L += ["", f"**Across the industry** ({co.industry}): of the {cn['breadth']['peers']} other companies read, {cn['breadth']['share'] * 100:.0f}% have a "
              "condition working for them that is at least moderate."]
    return L


def management_lines(co: R.Co, r: dict) -> list[str]:
    mg = r["parts"]["management"]
    L = ["## Management", ""]
    if mg["source"] == "ManagementChange skill":
        run = co.mgmt.get("run") or {}
        L.append(f"*From the ManagementChange skill (its run of {long_date(run.get('run_date'))}, covering {long_date(run.get('window_from'))} to "
                 f"{long_date(run.get('window_to'))}): each change was read from the filings and its quote checked there.*")
        rows = []
        for c in co.mgmt["ownership"]:
            kind = OWNERSHIP_KIND.get(c["verdict"])
            rows.append([long_date(c["announced_on"]), "ownership: " + c["verdict"].replace("_", " "), clip(c["what_happened"], 380),
                         K.RATE_MANAGEMENT[kind] if kind else "not counted"])
        for c in co.mgmt["seats"]:
            who = (f"{c['incoming']} takes over" if c["incoming"] else "no successor named") + (f" from {c['outgoing']}" if c["outgoing"] else "")
            frm = f" ({c['incoming_from']})" if c["incoming_from"] else ""
            kind = "cfo" if c["group"] == "CFO" else ("chief_outside" if c["incoming_from"] in K.OUTSIDE else "chief_inside")
            rows.append([long_date(c["announced_on"]), f"{c['seat']}: {c['status']}", clip(f"{who}{frm}; {c['designation']}. {c['outgoing_reason']}".strip(), 380),
                         K.RATE_MANAGEMENT[kind] if c["incoming"] else "not counted"])
        if not rows:
            return L + ["", "No change of owner, chief executive or chief financial officer in that window."]
        L += [""] + table(["Announced", "What", "The change", "Counts"], rows, "lllr")
        q = next((c["quote"] for c in co.mgmt["ownership"] + co.mgmt["seats"] if c.get("quote")), "")
        return L + (["", f"From the filings: “{clip(q, 420)}”"] if q else [])
    L.append("*This company is outside the ManagementChange skill's universe; what follows is read from its filings' own words by patterns, and is less sure.*")
    if not mg["found"]:
        return L + ["", "No appointment to the seat of the chief executive, the chairman or the chief financial officer, and no open offer, was found in two years' filings."]
    rows = []
    for kind in ("chief", "chief_unconfirmed", "owner", "chairman", "cfo"):
        m = mg["found"].get(kind)
        if m:
            note = f"after {m['after']}" if m.get("after") else "the letter speaks of a succession" if m.get("succession") else ""
            rows.append([MGMT_WORDS[kind].split(" (")[0], m.get("name") or "—", m.get("role") or "—", long_date(m["date"]), note, K.RATE_MANAGEMENT[kind]])
    return L + [""] + table(["What", "Who", "Seat", "Filed", "Note", "Counts"], rows, "lllllr")


def newer_lines(co: R.Co, r: dict) -> list[str]:
    nw = r["parts"]["newer"]
    L = ["## A newer company", ""]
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
    L = ["## The chart: a new high off a properly formed base?", ""]
    snap = (co.chart or {}).get("snapshot") or {}
    if not snap:
        return L + ["No price history is on file."]
    L.append(f"**{STATE_WORDS[hi['state']].capitalize()}.** Last close ₹{snap['close']:,.2f} on {long_date(snap.get('date'))}, "
             f"{pct(hi['below_high'], False)} below the 52-week high of ₹{snap['high_52w']:,.2f}{' — at a new high' if hi['at_high'] else ''}.")
    p = hi["pattern"]
    if p:
        out = p.get("outcome") or {}
        L += ["", f"The base: **{p['pattern']}** — {cell(p.get('status'))}"
              + (" It passes every core rule of the ChartPattern skill." if p.get("qualifies") else
                 f" It fails {len(p.get('failed_core') or [])} core rule(s) of the ChartPattern skill ({', '.join(p.get('failed_core') or [])}); "
                 f"it passes {(p.get('score') or 0) * 100:.0f}% of its rules.")]
        if out.get("sessions_since") is not None:
            L.append(f"\nThe breakout was {out['sessions_since']} sessions ago; the close is {pct(out.get('now_vs_pivot'))} from the pivot.")
    L.append(f"\nThe chart, with every base found: [chart-pattern page](../../ChartPatternAnalysis/companies/{co.symbol}.md).")
    return L


def rating_lines(co: R.Co, r: dict) -> list[str]:
    p, s = r["parts"], r["scores"]
    bz = p["business"]
    how = "not read" if not bz["read"] else "nothing new found" if not bz["items"] else " + ".join(
        f"{w:g} × {it['points']:.0f}" for it, w in zip(bz["items"], K.ITEM_WEIGHTS)) + " (each: the size it can reach × its stage × how new it is)"
    rows = [["1a. New business and products", num(bz["score"]), how],
            ["1b. A new management", num(p["management"]["score"]), MGMT_WORDS[p["management"]["kind"]].split(" (")[0] if p["management"]["kind"] else "none found"],
            ["1c. New industry conditions", num(p["conditions"]["score"]), "its strongest tailwind, and the breadth across its industry"],
            ["**1. Something new**", f"**{num(s['new'])}**", f"the best of the three counts 60%, the second 25%, the third 15%; {K.WEIGHTS[0][2]}% of the rating"],
            ["**2. Newer company**", f"**{num(s['newer'])}**", f"{K.WEIGHTS[2][2]}% of the rating"],
            ["**3. New high off a proper base**", f"**{num(s['high'])}**", f"{K.WEIGHTS[1][2]}% of the rating"],
            ["**Rating**", f"**{num(r['score'])} — {r['grade']}**", ""]]
    return ["## The rating", "", "The rating comes after the findings and is built from them by fixed tables; the reading model gives no score.", ""] + \
        table(["Part", "Score", "How"], rows, "lrl")


def page(co: R.Co, r: dict, rec: dict) -> str:
    L = [f"# {co.company} ({co.symbol}) — what is new", ""]
    if co.reading is not None:
        L += [f"**In short.** {cell(co.reading.get('summary'))}", ""]
    L += [f"Industry: {co.industry or '—'} · rank {co.rank or '—'} by market value · sales of the last four quarters {crore(co.sales_ttm)}"
          + (f" (latest quarter {pct(co.sales_growth)} on a year earlier)" if co.sales_growth is not None else "") + f" · judged on {long_date(co.as_of)}.", "",
          read_line(co), ""]
    if co.reading is not None:
        L += ["## What the company does today", "", cell(co.reading.get("business_today")), ""]
    for part in (new_lines(co, r), orders_lines(co, r), partner_lines(co), conditions_lines(co, r), management_lines(co, r),
                 newer_lines(co, r), high_lines(co, r), rating_lines(co, r)):
        L += part + [""]
    L += ["---", "*What is new was read from the company's own documents by a reading model. Every quote above was found again in the document it is "
          "said to come from; the judgements of size and stage are the model's, from those documents alone. Method: [the report](../NEW_REPORT.md).*"]
    return "\n".join(L) + "\n"


# ------------------------------------------------------------------ the report

def models_words(meta: dict) -> str:
    """Which model read how many companies: "claude-fable-5-2 (289) and claude-opus-5-5 (961)"."""
    ms = [(m, n) for m, n in (meta.get("models") or {}).items() if m and n]
    if not ms:
        return meta.get("model") or "the reading model"
    words = [f"{m} ({n:,})" for m, n in sorted(ms, key=lambda x: -x[1])]
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + " and " + words[-1]


def by_score(recs: list[dict]) -> list[dict]:
    return sorted(recs, key=lambda r: (-r["score"], r["symbol"]))


def best_thing(rec: dict) -> str:
    t = rec["new_things"][0] if rec["new_things"] else None
    return "—" if t is None else f"{t['name']} — {STAGE_WORDS[t['stage']]}; can become {BAND_WORDS[t['potential']]}"


TOP_HEAD = ["#", "Company", "Symbol", "Rating", "The biggest new thing", "Management", "Industry", "The chart", "New business", "Mgmt", "Conditions",
            "New high", "Newer"]
TOP_ALIGN = "rlllllllrrrrr"


def top_rows(recs: list[dict], n: int) -> list[list]:
    return [[i, link(r), r["symbol"], f"{r['grade']} {num(r['score'])}", clip(best_thing(r), 200),
             MGMT_WORDS[r["management_kind"]].split(" (")[0] if r["management_kind"] else "—",
             (clip(r["tailwind"], 90) + f" ({r['tailwind_strength']})") if r["tailwind"] else "—", STATE_WORDS[r["high_state"]],
             num(r["business"]), num(r["management"]), num(r["conditions"]), num(r["high"]), num(r["newer"])] for i, r in enumerate(recs[:n], 1)]


def top50(recs: list[dict], meta: dict) -> str:
    L = [f"# The {K.TOP} companies that rate best on what is new", "",
         f"Judged on {long_date(meta['as_of'])}. {meta['read']:,} of {len(recs):,} companies were read by {models_words(meta)}: the year's calls, presentations and "
         "filings of each. The rating comes after the findings — each company's page sets out what is new and how big it can be. "
         "Method: [the report](NEW_REPORT.md).", ""]
    L += table(TOP_HEAD, top_rows(by_score(recs), K.TOP), TOP_ALIGN)
    L += ["", f"**The rating** is {K.WEIGHTS[0][2]}% something new (new business and products, a new management, new industry conditions — the best of the three "
          f"counting 60%), {K.WEIGHTS[1][2]}% a new high off a properly formed chart base, {K.WEIGHTS[2][2]}% a newer company. A new thing scores by how large it can "
          "become against the company's own sales, how far along it is, and how new it is to the company."]
    return "\n".join(L) + "\n"


# ------------------------------------------------------------------ the top 50 by each part

def uncapped(rec: dict) -> float:
    """New business and products before the cap of 100: the best new thing in full, the second and third in part."""
    return sum((t.get("points") or 0.0) * w for t, w in zip(rec["new_things"], K.ITEM_WEIGHTS))


def proven(rec: dict) -> float:
    """The largest share of today's sales that one of its new things already has (0 when none is given)."""
    return max((t["share_of_sales_pct"] for t in rec["new_things"] if is_number(t.get("share_of_sales_pct"))), default=0.0)


def by_business(recs: list[dict]) -> list[dict]:
    """The companies read, by new business and products: the score; then, among those at the cap, the score before
    it (more than one large new thing); then the share of today's sales a new thing already has (proven, not only
    promised); then the rating."""
    return sorted((r for r in recs if r["read"] and r["business"]),
                  key=lambda r: (-r["business"], -uncapped(r), -proven(r), -r["score"], r["symbol"]))


KIND_ORDER = list(K.RATE_MANAGEMENT)


def by_management(recs: list[dict]) -> list[dict]:
    """The companies with a new management, by its score; then a change the ManagementChange skill confirmed before one
    this skill read from filings by patterns; then the kind (a new controlling owner before a new chief from outside);
    then what is new in the business (new management with new plans); then the rating."""
    return sorted((r for r in recs if r["management"]),
                  key=lambda r: (-r["management"], r["management_source"] != "ManagementChange skill", KIND_ORDER.index(r["management_kind"]),
                                 -(r["business"] or 0.0), -r["score"], r["symbol"]))


def change_words(rec: dict) -> tuple[str, str, str]:
    """(who, from where, when) of the change a company's management score rests on."""
    m = (rec.get("management_found") or {}).get(rec["management_kind"]) or {}
    role = "" if m.get("role") in OWNERSHIP_KIND else m.get("role")         # an ownership change's role is only its verdict
    who = " — ".join(x for x in (m.get("name"), role) if x) or "—"
    frm = m.get("from") or (f"after {m['after']}" if m.get("after") else "")
    return clip(who, 140), clip(frm, 60) or "—", long_date(m.get("date")) if m.get("date") else "—"


def top_business(recs: list[dict], meta: dict) -> str:
    ranked = by_business(recs)[:K.TOP]
    L = [f"# The {K.TOP} companies with the most new business and products", "",
         f"Judged on {long_date(meta['as_of'])}, from the readings of {meta['read']:,} companies' year of calls, presentations and filings. Ranked by part 1a of the "
         "rating alone — new business and products — whatever the rest of the rating. Each new thing scores by the share of the company's sales it can reach "
         "in about three years × how far along it is × how new it is to the company; the best counts in full, the second 30%, the third 15%, capped at 100. "
         "Many companies reach the cap, so among them the order is: the score before the cap (more than one large new thing), then the share of today's "
         "sales a new thing already has (proven, not only promised), then the rating. Full pages: [TOP_50_NEW_BUSINESS_PAGES.md](TOP_50_NEW_BUSINESS_PAGES.md).", ""]
    rows = []
    for i, r in enumerate(ranked, 1):
        ts = r["new_things"]
        rows.append([i, link(r), r["symbol"], num(r["business"]), num(uncapped(r)), clip(best_thing(r), 170), size_today(ts[0]) if ts else "—",
                     clip(f"{ts[1]['name']} — can become {BAND_WORDS[ts[1]['potential']]}", 120) if len(ts) > 1 else "—",
                     crore(r["sales_ttm_cr"]) if r["sales_ttm_cr"] else "—", f"{r['grade']} {num(r['score'])}"])
    L += table(["#", "Company", "Symbol", "New business", "Before the cap", "The biggest new thing", "Its size today", "The second", "Sales, last 4 quarters",
                "Rating"], rows, "rllrrlllrl")
    return "\n".join(L) + "\n"


def top_management(recs: list[dict], meta: dict) -> str:
    ranked = by_management(recs)[:K.TOP]
    run = meta.get("management_skill") or {}
    L = [f"# The {K.TOP} companies with the strongest new management", "",
         f"Judged on {long_date(meta['as_of'])}. Ranked by part 1b of the rating alone — a new management — whatever the rest of the rating. For the "
         f"{meta.get('management_covered', 0):,} companies the ManagementChange skill follows, its findings (its run of {long_date(run.get('run_date'))}); "
         f"changes of the last {K.WINDOW_DAYS // 365} years count; for the others, this skill's own reading of their filings, "
         "which is less sure. A new controlling owner or a new chief executive from outside scores 100, a new chief from inside 80, a new co-promoter 70, "
         "a hand-over in the promoter family 60, a promoter's exit 50, a new chief financial officer 25. Among equal scores the order is: a change the "
         "ManagementChange skill confirmed before one read by patterns, then a new owner before a new chief, then what is new in the business, then the "
         "rating. Full pages: [TOP_50_NEW_MANAGEMENT_PAGES.md](TOP_50_NEW_MANAGEMENT_PAGES.md).", ""]
    rows = []
    for i, r in enumerate(ranked, 1):
        who, frm, when = change_words(r)
        rows.append([i, link(r), r["symbol"], num(r["management"]), MGMT_WORDS[r["management_kind"]], who, frm, when,
                     "ManagementChange skill" if r["management_source"] == "ManagementChange skill" else "filings (patterns)",
                     num(r["business"]), clip(best_thing(r), 140), f"{r['grade']} {num(r['score'])}"])
    L += table(["#", "Company", "Symbol", "New management", "The change", "Who", "From", "When", "Found by", "New business", "The biggest new thing",
                "Rating"], rows, "rllrlllllrll")
    return "\n".join(L) + "\n"


def pages_of(title: str, intro: str, ranked: list[dict], pages: dict[str, str]) -> str:
    """The full pages of a list's companies in its order, in one file beside the lists (links set for that folder)."""
    L = [f"# {title}", "", intro, ""] + [f"{i}. [{r['company']}](#{i}) — {r['symbol']}" for i, r in enumerate(ranked, 1)]
    for i, r in enumerate(ranked, 1):
        body = pages[r["symbol"]].replace("](../../", "](\x00").replace("](../", "](").replace("](\x00", "](../")
        L += ["", "---", "", f'<a id="{i}"></a>', "", f"**{i} of {len(ranked)}**", "", body.rstrip()]
    return "\n".join(L) + "\n"


def things(recs: list[dict]) -> list[tuple[dict, dict]]:
    return [(r, t) for r in recs for t in r["new_things"]]


def report(recs: list[dict], meta: dict, themes: list[dict] | None = None) -> str:
    n, read = len(recs), [r for r in recs if r["read"]]
    all_things = things(recs)
    t = meta["tally"]
    quotes = sum(t.get(k, 0) for k in (C.EXACT, C.CLOSE, C.ELSEWHERE, C.MISSING))
    L = ["# What is new — company by company", "",
         f"**{n:,} companies** (the Nifty Total Market and the 1,250 largest by market value), judged on **{long_date(meta['as_of'])}**. "
         f"**{len(read):,} were read by {models_words(meta)}**: every call transcript of the last year, the two latest presentations and the year's filings of each — "
         "to find what is genuinely new and how much it can add to the business. Built from *New*: \"It takes something new to produce a startling advance in "
         "the price of a stock.\"", "",
         "The findings come first; the rating is at the end and is built from them.", "",
         "## 1. What was found", ""]
    kinds: dict = {}
    for _, th in all_things:
        kinds[th["kind"]] = kinds.get(th["kind"], 0) + 1
    L += table(["", "Count"], [
        ["Companies read", f"{len(read):,}"],
        ["… with at least one new thing", f"{sum(1 for r in read if r['new_things']):,}"],
        ["… with a new thing that can reach 10% or more of sales", f"{sum(1 for r in read if any(x['potential'] in ('10_to_25', 'over_25') for x in r['new_things'])):,}"],
        ["… entering a business new to the company", f"{sum(1 for r in read if any(x['newness'] == 'new_to_company' for x in r['new_things'])):,}"],
        ["New things in all", f"{len(all_things):,} — " + ", ".join(f"{KIND_WORDS[k]} {v}" for k, v in sorted(kinds.items(), key=lambda kv: -kv[1]))],
        ["Companies with a stated order book", f"{sum(1 for r in read if r['order_book_cr']):,}"],
        ["Orders named; and those 5% or more of a year's sales", f"{sum(len(r['orders']) for r in read):,}; {sum(1 for r in read for o in r['orders'] if o['large']):,}"],
        ["Joint ventures, partnerships, tie-ups and acquisitions", f"{sum(len(r['partnerships']) for r in read):,}"],
        ["Companies with a strong condition working for them", f"{sum(1 for r in read if r['tailwind_strength'] == 'strong'):,}"]], "lr")

    L += ["", "## 2. The largest new things", "",
          "New things already selling or with orders in hand, that can reach 10% or more of the company's sales; the highest points first "
          "(points: the size it can reach × how far along × how new to the company).", ""]
    big = sorted(((r, x) for r, x in all_things if x["potential"] in ("10_to_25", "over_25") and x["stage"] in ("first_orders", "launched", "scaling", "significant")
                  and x["newness"] != "more_of_the_same"),
                 key=lambda p: (-p[1]["points"], -(p[1]["share_of_sales_pct"] if is_number(p[1]["share_of_sales_pct"]) else 0), p[0]["symbol"]))
    L += table(["Company", "Symbol", "What is new", "Kind", "Stage", "Size today", "Can become", "Why"],
               [[link(r), r["symbol"], x["name"], KIND_WORDS[x["kind"]], STAGE_WORDS[x["stage"]], size_today(x), BAND_WORDS[x["potential"]], clip(x["basis"], 260)]
                for r, x in big[:80]], "llllllll")
    if len(big) > 80:
        L += ["", f"*The first 80 of {len(big)}; all are in `_new_things.csv`.*"]

    L += ["", "## 3. Entering something new — early", "",
          "Businesses, markets and technologies new to the company that are announced, being built, or at first orders: small today, and the place where a "
          "company's shape changes.", ""]
    early = sorted(((r, x) for r, x in all_things if x["newness"] == "new_to_company" and x["stage"] in ("announced", "developing", "first_orders")),
                   key=lambda p: (-p[1]["points"], -(p[1]["order_book_cr"] or p[1]["order_value_cr"] or 0), p[0]["symbol"]))
    L += table(["Company", "Symbol", "What it is entering", "Stage", "Figures given", "Can become", "Not yet proven"],
               [[link(r), r["symbol"], x["name"], STAGE_WORDS[x["stage"]], size_today(x), BAND_WORDS[x["potential"]], clip(x["watch"], 200)] for r, x in early[:80]], "lllllll")
    if len(early) > 80:
        L += ["", f"*The first 80 of {len(early)}; all are in `_new_things.csv`.*"]

    L += ["", "## 4. Themes across companies", ""]
    if themes:
        L += ["The same new thing turning up at several companies. The themes were drawn by the reading model from the list of every new thing found; each "
              "company named has that new thing on its own page.", ""]
        by = {r["symbol"]: r for r in recs}
        for th in themes:
            L += [f"### {cell(th['theme'])} — {len({m['symbol'] for m in th['members']})} companies", "", cell(th.get("what")), ""]
            L += table(["Company", "Symbol", "Its new thing", "Stage", "Can become"],
                       [[link(by[m["symbol"]]), m["symbol"], m["name"], STAGE_WORDS.get(m.get("stage"), "—"), BAND_WORDS.get(m.get("potential"), "—")] for m in th["members"]], "lllll")
            L.append("")
    else:
        L += ["Not drawn in this run."]

    L += ["", "## 5. Orders against the size of the company", "", "### 5.1 Orders that are large for the company", "",
          f"Orders of the last year worth {K.BIG_ORDER * 100:.0f}% or more of the company's sales of the last four quarters; the largest against sales first.", ""]
    orders = sorted(((r, o) for r in read for o in r["orders"] if o["large"]), key=lambda p: -p[1]["of_sales"])
    L += table(["Company", "Symbol", "Order", "Customer", "Value", "Of a year's sales", "Of the order book", "A new segment?"],
               [[link(r), r["symbol"], clip(o["what"], 180), o.get("customer") or "—", crore(o["value_cr"]), pct(o["of_sales"], False, 0),
                 pct(o["of_book"], False, 0) if o["of_book"] is not None else "—", "yes" if o.get("new_segment") else ""] for r, o in orders[:80]], "lllllrrl")
    L += ["", "### 5.2 Order books against sales", "", "The stated order book as a multiple of the last four quarters' sales; the 40 largest multiples.", ""]
    books = sorted((r for r in read if r["order_book_of_sales"]), key=lambda r: -r["order_book_of_sales"])
    L += table(["Company", "Symbol", "Order book", "As of", "Times a year's sales"],
               [[link(r), r["symbol"], crore(r["order_book_cr"]), cell((r["order_book"] or {}).get("as_of") or "—"), f"{r['order_book_of_sales']:.1f}"] for r in books[:40]], "llllr")

    L += ["", "## 6. Joint ventures, partnerships and acquisitions", "",
          "Those of the last year that open something the company did not have; the newest first (the first 80).", ""]
    ps = sorted(((r, q) for r in read for q in r["partnerships"]), key=lambda p: (p[1].get("date") or ""), reverse=True)
    L += table(["Company", "Symbol", "When", "Kind", "With", "What it opens"],
               [[link(r), r["symbol"], long_date(q.get("date")) if q.get("date") else "—", PARTNER_WORDS.get(q.get("kind"), cell(q.get("kind"))), q.get("with"), clip(q.get("opens"), 220)]
                for r, q in ps[:80]], "llllll")

    L += ["", "## 7. Industry conditions", "",
          f"By industry: of the companies read, the share with a condition working for them that is at least moderate (industries with {K.INDUSTRY_MIN + 1} or more read; the 30 widest), "
          "and the strong conditions they name.", ""]
    ind: dict[str, list] = {}
    for r in read:
        if r["industry"]:
            ind.setdefault(r["industry"], []).append(r)
    rows = []
    for name, rs in ind.items():
        if len(rs) < K.INDUSTRY_MIN + 1:
            continue
        withs = [r for r in rs if r["tailwind_strength"] in K.BREADTH_STRENGTHS]
        strong = [clip(r["tailwind"], 110) + f" ({r['symbol']})" for r in rs if r["tailwind_strength"] == "strong"][:3]
        rows.append((len(withs) / len(rs), name, len(rs), "; ".join(strong) or "—"))
    rows.sort(key=lambda x: (-x[0], x[1]))
    L += table(["Industry", "Companies read", "With a tailwind", "What they say (the strong ones)"], [[nm, k, f"{sh * 100:.0f}%", w] for sh, nm, k, w in rows[:30]], "lrrl")

    ms = meta["management_skill"]
    L += ["", "## 8. New management", "",
          f"From the ManagementChange skill (its run of {long_date(ms.get('run_date'))}, the year to {long_date(ms.get('window_to'))}; "
          f"it follows {meta['management_covered']:,} of these companies). New owners and new chief executives:", ""]
    top_kinds = ("control", "chief_outside", "chief_inside", "co_promoter", "family", "promoter_exit")
    mg = sorted((r for r in recs if r["management_source"] == "ManagementChange skill" and r["management_kind"] in top_kinds), key=lambda r: (-r["management"], r["symbol"]))
    rows = []
    for r in mg:
        f = r["management_found"][r["management_kind"]]
        rows.append([link(r), r["symbol"], MGMT_WORDS[r["management_kind"]], clip(f["name"], 80) + (f" ({f['from']})" if f["from"] else ""), clip(f["after"], 80) or "—", long_date(f["date"])])
    L += table(["Company", "Symbol", "What", "Who", "After", "Announced"], rows, "llllll")
    others = sorted((r for r in recs if r["management_source"] == "filings" and r["management_kind"] in ("chief", "owner")), key=lambda r: r["symbol"])
    L += ["", f"For the {n - meta['management_covered']:,} companies that skill does not follow, this skill's own reading of filings finds a new chief executive or an open offer at "
          f"{len(others)}: " + (", ".join(f"[{r['symbol']}](companies/{r['symbol']}.md)" for r in others) or "none") + "."]

    ranked = by_score(recs)
    L += ["", "## 9. The ratings", "", "### 9.1 How many at each grade", ""]
    L += table(["Grade", "Score", "Companies"], [[g, f"{f}+" if f else "under 25", sum(1 for r in recs if r["grade"] == g)] for f, g in K.GRADES], "lrr")
    L += ["", f"### 9.2 The {K.TOP} highest rated", "", "Also in [TOP_50.md](TOP_50.md). The 50 with the most new business and products, by that part alone: "
          "[TOP_50_NEW_BUSINESS.md](TOP_50_NEW_BUSINESS.md); the 50 with the strongest new management: [TOP_50_NEW_MANAGEMENT.md](TOP_50_NEW_MANAGEMENT.md).", ""]
    L += table(TOP_HEAD, top_rows(ranked, K.TOP), TOP_ALIGN)
    L += ["", "### 9.3 New highs off properly formed bases", "",
          "A recent breakout from a base that passes every core rule, or such a base still forming; by rating.", ""]
    hs = [r for r in ranked if r["high_state"] in ("breakout", "forming")]
    L += table(["Company", "Symbol", "The base", "State", "Something new", "The biggest new thing", "Rating"],
               [[link(r), r["symbol"], r["pattern"], STATE_WORDS[r["high_state"]], num(r["new"]), clip(best_thing(r), 160), f"{r['grade']} {num(r['score'])}"] for r in hs], "lllllll")

    dropped = {k[8:]: v for k, v in sorted(t.items()) if k.startswith("dropped_")}
    L += ["", "## 10. What was read, and how far to trust it", "",
          f"- **{meta['read']:,} companies read** by {models_words(meta)} (prompt version {meta['prompt_version']}): {meta['given']['transcript']:,} call transcripts, "
          f"{meta['given']['presentation']:,} presentations, {meta['given']['report']:,} annual reports (their openings, for companies with no call or presentation on file) and "
          f"{meta['given']['filing']:,} filings of the year, {meta['letters_opened']:,} of them with the letter opened. {n - meta['read']:,} companies were not read.",
          f"- **Every quote was looked for again in its document.** Of {quotes:,} quotes: {t.get(C.EXACT, 0):,} found word for word, {t.get(C.CLOSE, 0):,} found with small differences, "
          f"{t.get(C.ELSEWHERE, 0):,} found in another of the company's documents, **{t.get(C.MISSING, 0):,} not found**. An item with no quote found is dropped: "
          f"{sum(dropped.values()):,} items were" + (f" ({', '.join(f'{k} {v}' for k, v in dropped.items())})." if dropped else "."),
          "- **The facts are the documents'; the judgements are the model's.** That a business exists, what was said of it and the figures given are checked against "
          "the documents. How large it *can become*, how far along it is and how new it is are the model's reading of those documents — reasoned from stated revenue, order books, "
          "capacity and targets, with the reasoning printed beside each — and can be wrong. Management's own targets are management's.",
          "- **Only what the company filed with NSE as text.** A call held but not filed, a scanned PDF, or news that reached the press but not the exchange is not here. "
          "Nothing from outside the documents is used.",
          "- Sales are the reported results of the last four quarters; bases, pivots and highs are the ChartPattern skill's; management changes are the ManagementChange skill's.", "",
          "## 11. Method", "",
          "Every number is in `config.py`. The document gives none: it says what to look for.", ""]
    L += table(["Part", "How it is found", "How it is scored"], [
        ["1a. New business and products", "the reading model reads the year's calls, presentations and filings and sets out each new thing with quotes; it grades how large the thing can become "
         "against the company's own sales, how far along it is, and how new it is to the company",
         "size: " + " · ".join(f"{BAND_WORDS[k].replace(' of sales', '')} {v}" for k, v in K.POTENTIAL.items()) + "; × stage: " + " · ".join(f"{STAGE_WORDS[k]} {v:g}" for k, v in K.STAGE.items())
         + "; × " + " · ".join(f"{NEWNESS_WORDS[k]} {v:g}" for k, v in K.NEWNESS.items()) + f". The best thing in full, the next two at {K.ITEM_WEIGHTS[1]:g} and {K.ITEM_WEIGHTS[2]:g}; capped at 100"],
        ["Orders", "the year's large orders and the order book as the documents state them, set against the last four quarters' sales",
         f"shown, not scored; an order is marked large at {K.BIG_ORDER * 100:.0f}% of sales. An order that opens a new segment is among the new things"],
        ["1b. New management", "the ManagementChange skill's findings for the companies it follows; this skill's own reading of filings for the rest",
         " · ".join(f"{MGMT_WORDS[k].split(' (')[0]} {v}" for k, v in K.RATE_MANAGEMENT.items())],
        ["1c. New industry conditions", "the conditions the reading finds, for or against the company, with their strength; and the share of the industry's other companies with a tailwind",
         "strongest tailwind: " + " · ".join(f"{k} {v}" for k, v in K.TAILWIND.items()) + f"; × {K.HEADWIND_FACTOR:g} when a headwind is at least as strong; breadth: "
         + " · ".join(f"{a * 100:.0f}% → {b}" for a, b in K.RATE_BREADTH) + f"; own {K.CONDITION_WEIGHTS[0] * 100:.0f}%, breadth {K.CONDITION_WEIGHTS[1] * 100:.0f}%"],
        ["1. Something new", "the three parts, best first", " · ".join(f"{w * 100:.0f}%" for w in K.NEW_WEIGHTS)],
        ["2. Newer company", "years since the shares first traded", " · ".join(f"{a} years → {b}" for a, b in K.RATE_NEWER) + "; an older listing → 0"],
        ["3. New high off a proper base", "the ChartPattern skill's bases", " · ".join(f"{STATE_WORDS[k]} {v}" for k, v in K.RATE_HIGH.items())],
        ["Rating", "the weighted sum", " · ".join(f"{name} {w}%" for _, name, w in K.WEIGHTS) + "; grades " + " · ".join(f"{g} {f}+" for f, g in K.GRADES[:-1]) + " · E below"]])
    L += ["", "## 12. Every company", ""]
    L += table(["Company", "Symbol", "Rating", "New business", "Mgmt", "Conditions", "New high", "Newer", "What is new"],
               [[link(r), r["symbol"], f"{r['grade']} {num(r['score'])}", num(r["business"]), num(r["management"]), num(r["conditions"]), num(r["high"]), num(r["newer"]),
                 clip(new_words(r), 200)] for r in sorted(recs, key=lambda r: r["symbol"])], "llrrrrrrl")
    return "\n".join(L) + "\n"


CSV_FIELDS = ["symbol", "company", "industry", "rank", "sales_ttm_cr", "sales_growth", "read", "grade", "score", "new", "business", "management",
              "conditions", "newer", "high", "management_kind", "management_source", "tailwind", "tailwind_strength", "order_book_cr",
              "order_book_of_sales", "orders_total_cr", "orders_total_of_sales", "years_listed", "long_traded", "high_state", "pattern", "pivot", "close"]
THING_FIELDS = ["symbol", "company", "name", "kind", "newness", "stage", "potential", "points", "since", "revenue_cr", "revenue_period",
                "share_of_sales_pct", "growth_pct", "order_book_cr", "order_value_cr", "capex_cr", "target", "market", "basis", "earnings_effect", "watch", "what"]


def write_csv(path, rows: list[dict], fields: list[str]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})


def write(results: list[tuple[R.Co, dict, dict]], meta: dict, themes: list[dict] | None) -> None:
    out = D.OUT
    (out / "companies").mkdir(parents=True, exist_ok=True)
    keep = {co.symbol for co, _, _ in results}
    for old in (out / "companies").glob("*.md"):
        if old.stem not in keep:
            old.unlink()
    pages = {}
    for co, r, rec in results:
        pages[co.symbol] = page(co, r, rec)
        (out / "companies" / f"{co.symbol}.md").write_text(pages[co.symbol], encoding="utf-8")
    recs = [rec for _, _, rec in results]
    (out / "NEW_REPORT.md").write_text(report(recs, meta, themes), encoding="utf-8")
    (out / "TOP_50.md").write_text(top50(recs, meta), encoding="utf-8")
    (out / "TOP_50_NEW_BUSINESS.md").write_text(top_business(recs, meta), encoding="utf-8")
    (out / "TOP_50_NEW_MANAGEMENT.md").write_text(top_management(recs, meta), encoding="utf-8")
    for name, title, ranked, lst in (("TOP_50_PAGES.md", f"The {K.TOP} highest rated — their full pages", by_score(recs), "TOP_50.md"),
                                     ("TOP_50_NEW_BUSINESS_PAGES.md", f"The {K.TOP} with the most new business and products — their full pages", by_business(recs), "TOP_50_NEW_BUSINESS.md"),
                                     ("TOP_50_NEW_MANAGEMENT_PAGES.md", f"The {K.TOP} with the strongest new management — their full pages", by_management(recs), "TOP_50_NEW_MANAGEMENT.md")):
        (out / name).write_text(pages_of(title, f"Each company's page as in `companies/`, in the order of [{lst}]({lst}).", ranked[:K.TOP], pages), encoding="utf-8")
    write_csv(out / "_new.csv", by_score(recs), CSV_FIELDS)
    write_csv(out / "_new_things.csv", [dict(t, symbol=r["symbol"], company=r["company"]) for r in by_score(recs) for t in r["new_things"]], THING_FIELDS)
    write_csv(out / "_orders.csv", [dict(o, symbol=r["symbol"], company=r["company"]) for r in recs for o in r["orders"]],
              ["symbol", "company", "date", "what", "customer", "value_cr", "of_sales", "of_book", "large", "new_segment", "doc", "quote", "found"])
    write_csv(out / "_partnerships.csv", [dict(q, symbol=r["symbol"], company=r["company"]) for r in recs for q in r["partnerships"]],
              ["symbol", "company", "date", "kind", "with", "what", "opens", "value_cr", "doc", "quote", "found"])
    with gzip.open(out / "new_latest.json.gz", "wt", encoding="utf-8") as f:
        json.dump({"meta": meta, "themes": themes or [], "companies": recs}, f, ensure_ascii=False)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--no-themes", action="store_true")
    a = ap.parse_args()
    only = [s for s in a.only.split(",") if s]
    cos, meta = build(only, a.workers)
    everyone = meta.pop("all", None)
    results = scan(cos, everyone)
    if only:
        for co, r, rec in results:
            print(page(co, r, rec))
        return
    recs = [rec for _, _, rec in results]
    import themes as TH                                                        # noqa: PLC0415
    themes = TH.saved() if a.no_themes else TH.draw(recs)
    write(results, meta, themes)
    print(f"[new] {len(recs)} companies as of {meta['as_of']}; {meta['read']} read: " + ", ".join(f"{g} {sum(1 for r in recs if r['grade'] == g)}" for _, g in K.GRADES))
    print(f"[new] wrote {D.OUT / 'NEW_REPORT.md'}")


if __name__ == "__main__":
    main()
