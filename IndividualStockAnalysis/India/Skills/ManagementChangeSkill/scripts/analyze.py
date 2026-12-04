"""
analyze.py — the ManagementChangeSkill run.

  candidates  the mechanical read (mgmt.py) over every filing's TEXT, the
              exchange's shareholding register, Reg 29 disclosures, bulk and
              block deals and the stored calls → the companies worth reading
  judge       one forced-choice question per candidate company and kind,
              over its COMPLETE documents: did the chief executive or the CFO
              change? did the ownership change? who, when, why, from where
  check       every name and quote the judge gives must be in the documents
  analysis    for each company with a change: three years of financials,
              the track record of the outgoing and the incoming management,
              what was said on the calls, the share price since
  report      MANAGEMENT_CHANGE_REPORT.md (the lists, then each company),
              companies/<SYMBOL>.md, CSVs, the run's JSON

Usage:
  python3 analyze.py run                       # last 365 days, judge on
  python3 analyze.py run --quick               # mechanical only
  python3 analyze.py run --only RBLBANK,TCS --workers 6
  python3 analyze.py render                    # re-render the saved run
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import csv
import datetime as dt
import gzip
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import mgmt as M            # noqa: E402
import judge as J           # noqa: E402
import track as T           # noqa: E402

INDIA = M.INDIA
OUT_DIR = INDIA / "Analysis" / "NiftyTotalMarketAnalysis" / "ManagementChangeAnalysis"
REPORT = OUT_DIR / "MANAGEMENT_CHANGE_REPORT.md"
LATEST = OUT_DIR / "management_change_latest.json"
CHANGES_CSV = OUT_DIR / "_seat_changes.csv"
OWNERSHIP_CSV = OUT_DIR / "_ownership_changes.csv"
CANDIDATES_CSV = OUT_DIR / "_candidates.csv"
TIMELINE_CSV = OUT_DIR / "_ownership_timelines.csv"
SCAN_CACHE = M.DATA / "_scan_cache.json.gz"

KMP_PROMPT_VERSION = "seat-v2"
OWN_PROMPT_VERSION = "own-v5"
KEY_SUFFIX = ""             # set per window by the multi-year run, so each window's readings keep their own place in the cache
LINKS = True                # the one-year report links each company's own file; the multi-year report has none
DOC_CHARS = 240_000
DOC_HEAD = 5_000
FUTURE_DAYS = 200           # an announced change may take effect after the run date
LEAD_DAYS = 120             # a change that takes effect in the window is often announced months before it opens
                            # (Delhivery's CFO: announced 5 Nov 2025, in the seat from 1 Jan 2026), so the filings
                            # of the lead-in are read too; the EVENT date still decides what falls in the window


# What the REPORT lists. Everything else the run reads is still in the CSVs.
#   ownership: only a change in WHO the promoters are — a new controlling owner, a new co-promoter
#              beside one who stays, or a promoter leaving — completed or in progress. A promoter
#              selling a block while keeping control, shares moving inside the promoter family, and
#              the same owner moving its holding between its own vehicles are not listed;
#   the seat:  only the chief executive (CEO / MD / MD & CEO / CMD) — not the CFO, not other directors.
REPORT_OWNERSHIP = ("change_of_control", "new_co_promoter", "promoter_exit")
REPORT_SEAT_GROUPS = ("CEO/MD",)
BUYER_PROMPT_VERSION = "buyer-v2"
STRUCTURE_PROMPT_VERSION = "structure-v2"


NOT_STAYING_LISTED = ("delisted", "delisting announced or under way")


def left_out(c: dict) -> str:
    """Why a company is left out of the report although it has a change: it
    is no longer listed and trading. '' when it stays in. Two tests, both on
    THIS company's own shares: the exchange's daily price files show no
    trade in the last sessions (delisted, suspended, absorbed); or the
    ownership documents say the change takes the company off the exchange
    (a delisting offer, a scheme, a resolution plan). No price files on
    hand is 'unknown', never a reason."""
    ls = c.get("listing") or {}
    if ls.get("known") and not ls.get("trading"):
        return (f"not trading on NSE: no trade in the {ls.get('sessions', 5)} sessions to {ls.get('as_of', '')}"
                + (f" (last traded {ls['last_traded']})" if ls.get("last_traded") else ""))
    o = c.get("ownership") or {}
    if o.get("verdict") in REPORT_OWNERSHIP and o.get("listing_after") in NOT_STAYING_LISTED:
        return f"{o['listing_after']}" + (f": {o['listing_note']}" if o.get("listing_note") else "")
    return ""


def current_symbols() -> dict[str, str]:
    """{universe symbol: the symbol the same ISIN trades under today}, from
    the constituents' ISINs and NSE's equity list — a company whose symbol
    was changed (ICICIPRULI → ICICILIFE) has not stopped trading."""
    by_isin = {}
    for r in M.MF.read_csv(INDIA / "Announcements" / "NiftyTotalMarket" / "_nse_equity_list.csv"):
        if r.get("isin") and r.get("symbol"):
            by_isin[r["isin"].strip()] = r["symbol"].strip()
    out = {}
    for r in M.MF.read_csv(INDIA / "NiftyTotalMarket" / "niftytotalmarket_constituents.csv"):
        sym, isin = (r.get("nse_symbol") or "").strip(), (r.get("isin") or "").strip()
        if sym and by_isin.get(isin) and by_isin[isin] != sym:
            out[sym] = by_isin[isin]
    return out


def listing_of(symbol: str, ts: dict, renamed: dict[str, str] | None = None) -> dict:
    """One company's trading status from the exchange's price files, under
    its own symbol or the one its ISIN now carries. {'known': False} when
    there are no price files to read."""
    if not ts:
        return {"known": False}
    base = {"known": True, "as_of": ts["as_of"], "sessions": len(ts["days"])}
    s = (ts.get("symbols") or {}).get(symbol)
    if s and s.get("trading"):
        return {**base, **s}
    alias = (renamed or {}).get(symbol)
    a = (ts.get("symbols") or {}).get(alias) if alias else None
    if a and a.get("trading"):
        return {**base, **a, "traded_as": alias}
    return {**base, **(s or {"trading": False, "last_traded": "", "close": None})}


def own_in_scope(c: dict) -> dict | None:
    o = c.get("ownership") or {}
    return o if o.get("verdict") in REPORT_OWNERSHIP and not left_out(c) else None


def seats_in_scope(c: dict) -> list[dict]:
    if left_out(c):
        return []
    return [ch for ch in c.get("seat_changes", []) if not ch.get("dropped") and ch.get("group") in REPORT_SEAT_GROUPS]


def set_out_dir(path: Path) -> None:
    global OUT_DIR, REPORT, LATEST, CHANGES_CSV, OWNERSHIP_CSV, CANDIDATES_CSV, TIMELINE_CSV
    OUT_DIR = Path(path)
    REPORT, LATEST = OUT_DIR / "MANAGEMENT_CHANGE_REPORT.md", OUT_DIR / "management_change_latest.json"
    CHANGES_CSV, OWNERSHIP_CSV = OUT_DIR / "_seat_changes.csv", OUT_DIR / "_ownership_changes.csv"
    CANDIDATES_CSV = OUT_DIR / "_candidates.csv"
    TIMELINE_CSV = OUT_DIR / "_ownership_timelines.csv"


def log(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


# ------------------------------------------------------------ candidates

def _scan_job(row: dict) -> tuple[str, dict]:
    s = M.scan_filing(row)
    # keep only what the run needs: the flags and a few evidence lines
    return row["ann_id"], {"kmp_flags": s["kmp_flags"], "own_flags": s["own_flags"], "chars": s["chars"],
                           "summary_rule": s.get("summary_rule", False), "allot": s.get("allot", 0),
                           "kmp": [{k: h[k] for k in ("seat", "event", "person", "lower", "unit", "snippet")} for h in s["kmp"][:6]],
                           "own": [{k: h[k] for k in ("rule", "snippet")} for h in s["own"][:6]]}


def scan_all(filings: list[dict], workers: int = 6) -> dict[str, dict]:
    """The mechanical read of every filing, cached by filing id (the text of
    a filing never changes once read)."""
    cache = {}
    if SCAN_CACHE.exists():
        try:
            with gzip.open(SCAN_CACHE, "rt") as fh:
                cache = json.load(fh)
        except (OSError, json.JSONDecodeError):
            cache = {}
    version = f"{M.ROLE_RX.pattern}{M.APPOINT_RX.pattern}{M.CEASE_RX.pattern}{sorted(M.OWN_RULES)}{M.KMP_OPENING_CHARS}"
    vkey = J.stamp_of(version, *[r.pattern for r in M.OWN_RULES.values()], M.BOILER_RX.pattern, M.TARGET_RX.pattern)
    if cache.get("_version") != vkey:
        cache = {"_version": vkey}
    todo = [r for r in filings if r["ann_id"] not in cache or (M.is_summary(r) and "summary_rule" not in cache[r["ann_id"]])
            or ("allot" not in cache[r["ann_id"]] and re.search(r"preferential|allot", f"{r['category']} {r['headline']}", re.I))]
    if todo:
        log(f"[scan] {len(todo)} filings to read mechanically ({len(filings) - len(todo)} cached)")
        with cf.ProcessPoolExecutor(max_workers=workers) as ex:
            for i, (aid, res) in enumerate(ex.map(_scan_job, todo, chunksize=64), 1):
                cache[aid] = res
                if i % 5000 == 0:
                    log(f"[scan] {i}/{len(todo)}")
        SCAN_CACHE.parent.mkdir(parents=True, exist_ok=True)
        with gzip.open(SCAN_CACHE, "wt") as fh:
            json.dump(cache, fh)
    return cache


def _warm_call(sym: str) -> int:
    return len(M.call_text(sym))


def warm_calls(symbols: list[str], workers: int = 6) -> None:
    todo = [s for s in symbols if (M.CONCALLS / f"{s}.pdf").exists()
            and not ((M.CALL_CACHE / f"{s.replace('&', '_')}.txt").exists()
                     and (M.CALL_CACHE / f"{s.replace('&', '_')}.txt").stat().st_mtime >= (M.CONCALLS / f"{s}.pdf").stat().st_mtime)]
    if not todo:
        return
    log(f"[calls] extracting the text of {len(todo)} transcripts")
    with cf.ProcessPoolExecutor(max_workers=workers) as ex:
        list(ex.map(_warm_call, todo, chunksize=4))


OPEN_OFFER_CATEGORIES = {"Public Announcement-Open Offer", "Open Offer"}
ROSTER_SKIP = {"Press Release", "Disclosure under SEBI Takeover Regulations", "Shareholders meeting", "Copy of Newspaper Publication"}
STRONG_CALL_RX = re.compile(r"new\s+(?:c\.?e\.?o|c\.?f\.?o|m\.?d\b|managing|chief)|as\s+(?:the\s+|our\s+)?(?:new\s+|group\s+)?(?:c\.?e\.?o|c\.?f\.?o|m\.?d\b|managing|chief)|"
                            r"designate|elect\b|stepp\w+\s+down|step\s+down|last\s+|final\s+|first\s+", re.I)


BIG_ALLOTMENT_PCT = 10.0


def big_allotment(sym: str, row: dict, shares: int, issued: dict[str, float]) -> dict | None:
    """A preferential allotment that is a tenth or more of the company:
    {'date', 'shares', 'pct'}. The shares are set against today's count
    taken back through the splits and bonuses since (later issues make the
    true share then larger, so the figure errs low)."""
    now = issued.get(sym) or issued.get(T.symbol_on(sym, dt.date.today().isoformat()))
    if not shares or not now:
        return None
    then = now * T.adjustment(sym, row["date"], dt.date.today().isoformat())["factor"]
    pct = round(100 * shares / then, 1) if then else 0
    return {"date": row["date"], "shares": shares, "pct": min(pct, 99.0)} if pct >= BIG_ALLOTMENT_PCT else None


def build_candidates(today: dt.date, days: int = M.WINDOW_DAYS, only: set[str] | None = None,
                     workers: int = 6) -> dict[str, dict]:
    """{symbol: {'company', 'seat': {...}, 'own': {...}}} — everything the
    mechanical read found, per company, with why it is (or is not) a
    candidate for the judge."""
    members = M.FA.universe()
    filings = [r for r in M.load_filings(today, days + LEAD_DAYS) if r["symbol"] in members and (not only or r["symbol"] in only)]
    scans = scan_all(filings, workers)
    symbols = sorted(only & set(members)) if only else sorted(members)
    warm_calls(symbols, workers)
    shp_rows = M.MF.read_csv(M.MF.SHP)
    moves = M.shareholding_moves(shp_rows, today, days)
    sast = M.sast_summary(M.MF.read_csv(M.MF.SAST), today, days)
    deals = M.deals_summary(M.MF.read_csv(M.MF.DEALS), today, M.shares_outstanding(today), days)
    issued = M.shares_outstanding(None)                  # the shares in issue now, to size a preferential allotment against
    notes = defaultdict(list)
    start, end = M.window(today, days)
    for r in shp_rows:
        if r.get("notes") and start <= r["as_of"] <= end:
            notes[r["symbol"]].append((r["as_of"], r["notes"]))
    by_sym: dict[str, list[dict]] = defaultdict(list)
    for r in filings:
        by_sym[r["symbol"]].append(r)
    out = {}
    for sym in symbols:
        rows = by_sym.get(sym, [])
        seat_rows, own_rows, allotments = [], [], []
        for r in rows:
            s = scans.get(r["ann_id"]) or {}
            if s.get("kmp_flags"):
                seat_rows.append({**r, "flags": s["kmp_flags"], "hits": s.get("kmp", [])})
            big = big_allotment(sym, r, s.get("allot") or 0, issued)
            if big:
                allotments.append(big)
            if s.get("own_flags") or r["category"] in OPEN_OFFER_CATEGORIES or big:
                own_rows.append({**r, "flags": s.get("own_flags", []) + (["open_offer_filing"] if r["category"] in OPEN_OFFER_CATEGORIES else [])
                                 + (["large_preferential_allotment"] if big else []),
                                 "hits": s.get("own", [])})
        ctext = M.call_text(sym)
        chits = M.call_hits(sym, today, text=ctext) if ctext else []
        rost = M.roster_changes(sym, today, text=ctext, company=members[sym]) if ctext else []
        if rost:
            # the calls list a new holder: any filing that names that person is read too, flagged or not
            have = {r["ann_id"] for r in seat_rows}
            names = [n for x in rost for n in x["after"] if len(n.split()) >= 2]
            extra = []
            for r in sorted(rows, key=lambda r: r["date"], reverse=True):
                if r["ann_id"] in have or r["category"] in ROSTER_SKIP:
                    continue
                flat = _flat(M.text_of(r)[:40_000])
                if any(name_in(n, flat) for n in names) and re.search(r"appoint|resign|retir|cessat|ceas|charge|designat|elevat|succe", flat):
                    extra.append({**r, "flags": ["named in a call roster"], "hits": []})
                    if len(extra) >= 5:
                        break
            seat_rows += extra
        seat_calls = [h for h in chits if h["kind"] == "kmp"]
        own_calls = [h for h in chits if h["kind"] == "ownership"]
        strong_calls = [h for h in seat_calls if STRONG_CALL_RX.search(h["term"])]
        seat_why = []
        if seat_rows:
            seat_why.append(f"{len(seat_rows)} filing(s) whose text has an appointment or cessation beside a CEO / MD / CFO seat")
        if rost:
            seat_why.append("the calls list a different " + ", ".join(r["seat"] for r in rost))
        if len(strong_calls) >= 1 and not seat_rows:
            seat_why.append(f"{len(strong_calls)} mention(s) of a new or departing CEO / CFO on the calls")
        mv, ss, dd = moves.get(sym, {}), sast.get(sym, {}), deals.get(sym, {})
        strong_text = [r for r in own_rows if set(r["flags"]) & (set(M.OWN_STRONG) | {"open_offer_filing"})]
        own_why = []
        if mv.get("level") == "major":
            own_why.append(f"promoter holding {mv['base'][1]}% ({mv['base'][0]}) → {mv['latest'][1]}% ({mv['latest'][0]})"
                           + (f"; crossed {', '.join(mv['crossed'])}" if mv.get("crossed") else ""))
        if ss.get("level") == "major":
            own_why.append(f"Reg 29: promoters sold {ss['promoter_sold']}%"
                           + (f"; outsider at {max(o['pct_after'] for o in ss['outsiders'])}%" if ss.get("outsiders") else ""))
        if dd.get("level") == "major":
            own_why.append(f"bulk / block deals: one client sold {dd['top_seller_pct']}% net")
        if any(r["category"] in OPEN_OFFER_CATEGORIES for r in own_rows):
            own_why.append("an open-offer filing")
        if len(strong_text) >= 2 or any("open_offer" in r["flags"] and "change_of_control" in r["flags"] for r in own_rows):
            own_why.append(f"{len(strong_text)} filing(s) whose text speaks of control, an open offer or a promoter reclassification")
        minor = [k for k, v in (("shareholding", mv), ("Reg 29", ss), ("deals", dd)) if v.get("level") == "minor"]
        if not own_why and (len(minor) >= 2 or (minor and (strong_text or len(own_calls) >= 2))):
            own_why.append("smaller moves in " + ", ".join(minor) + (" with ownership language in the filings or calls" if strong_text or own_calls else ""))
        if not own_why and len(own_calls) >= 2 and strong_text:
            own_why.append("ownership language on the calls and in the filings")
        if allotments:
            a = max(allotments, key=lambda x: x["pct"])
            # new shares on this scale can hand control to whoever takes them — with no open offer, and before any register shows it
            own_why.append(f"a preferential allotment of {a['shares']:,} shares on {a['date']} — about {a['pct']:g}% of the shares in issue: "
                           "a possible new controlling holder or co-promoter")
        told = [r for r in own_rows if M.is_summary(r) and set(r["flags"]) & (set(M.OWN_STRONG) | set(M.SUMMARY_RULES))]
        if not own_why and told and not mv.get("base"):
            # an older year with no register to set it against: one archived announcement that says so is enough to read the company
            own_why.append(f"{len(told)} archived announcement(s) that speak of an open offer, a reclassification or a promoter's sale; "
                           "no shareholding register for this year")
        out[sym] = {"symbol": sym, "company": members[sym],
                    "seat": {"candidate": bool(seat_why), "why": seat_why, "filings": seat_rows, "calls": seat_calls, "roster": rost},
                    "own": {"candidate": bool(own_why), "why": own_why, "filings": own_rows, "calls": own_calls,
                            "shareholding": mv, "sast": {k: v for k, v in ss.items() if k != "rows"},
                            "sast_rows": (ss.get("rows") or [])[-25:], "deals": dd, "notes": notes.get(sym, [])[-3:],
                            "minor": minor, "allotments": allotments,
                            "archive": M.archive_context(sym, (dt.date.fromisoformat(start) - dt.timedelta(days=LEAD_DAYS)).isoformat(), end) if own_why else []}}
    return out


# ---------------------------------------------------------- the documents

def docs_text(rows: list[dict], budget: int = DOC_CHARS, head: int = DOC_HEAD) -> str:
    """The filings a judge must read, newest first. Complete when they fit;
    otherwise every filing gives its opening pages first, then whole
    filings shortest first, so no filing is crowded out by a long one."""
    docs, seen = [], set()
    for r in sorted(rows, key=lambda r: r["date"], reverse=True):
        t = M.text_of(r)
        key = J.stamp_of(t[:3000])
        if not t.strip() or key in seen:
            continue
        seen.add(key)
        docs.append((r, t))
    if not docs:
        return ""
    heads = [f"### FILING {r['date']} · {r['category']} · {re.sub(chr(10), ' ', r['headline'])[:150]}\n" for r, _ in docs]
    room = budget - sum(len(h) for h in heads)
    sizes = [len(t) for _, t in docs]
    if sum(sizes) <= room:
        take = sizes[:]
    else:
        h = max(1200, min(head, int(room * 0.6 / len(docs))))
        take = [min(n, h) for n in sizes]
        left = room - sum(take)
        for i in sorted(range(len(docs)), key=lambda i: sizes[i]):
            need = sizes[i] - take[i]
            if 0 < need <= left:
                take[i], left = sizes[i], left - need
        cut = [i for i in range(len(docs)) if take[i] < sizes[i]]
        for i in cut:
            take[i] += min(sizes[i] - take[i], max(0, left) // len(cut))
    parts = []
    for (r, t), hd, n in zip(docs, heads, take):
        parts.append(hd + (t if n >= len(t) else f"[the first {n:,} of {len(t):,} characters]\n" + t[:max(n, 0)]))
    return "\n\n".join(parts)


def calls_block(hits: list[dict], cap: int = 14_000) -> str:
    out, used = [], 0
    for h in hits:
        line = f"[call of {h['call']}] …{h['snippet']}…"
        if used + len(line) > cap:
            break
        out.append(line)
        used += len(line)
    return "\n".join(out)


# ------------------------------------------------------------ the judge

def seat_prompt(c: dict, docs: str, calls: str, start: str, end: str) -> str:
    rost = "; ".join(f"{r['seat']}: {', '.join(r['before'])} (call of {r['from_call']}) → {', '.join(r['after'])} (call of {r['to_call']})"
                     for r in c["seat"].get("roster") or [])
    return (
        f"You are reading the stock-exchange filings of {c['company']} ({c['symbol']}) for an investor who tracks "
        f"MANAGEMENT CHANGE. From the complete documents below and nothing else — never from memory — decide whether "
        f"the company's own CHIEF EXECUTIVE or its CHIEF FINANCIAL OFFICER changed, or was announced to change, "
        f"between {start} and {end}.\n"
        f"The chief executive seat: CEO, Managing Director, MD & CEO, Chairman & Managing Director, or an Executive "
        f"Chairman / Whole-time Director / 'Manager' who IS the company's chief executive. The finance seat: CFO, or "
        f"Director (Finance) of a public-sector company.\n"
        f"A CHANGE is: a new person appointed to the seat; the holder resigning, retiring, dying, being removed, or "
        f"completing a term that is not renewed; an interim or additional-charge holder taking the seat; the seat "
        f"falling vacant; a person RE-DESIGNATED INTO the seat from another post (Executive Director made Managing "
        f"Director, Deputy CFO made CFO, a Whole-time Director made CEO) — the seat has a new holder even though the "
        f"person was already in the company.\n"
        f"NOT a change (report it with is_change false and the reason, so the reader sees it was read): the same "
        f"person re-appointed or extended in the seat they already hold; a title added to a person who ALREADY holds "
        f"the seat (MD made MD & CEO, CFO made Executive Director & CFO); the head of a division, business, region, "
        f"plant or subsidiary; a deputy, joint or assistant seat; one of several Managing Directors who serve under a "
        f"Chairman or CEO who is the chief executive (State Bank of India, LIC); any other senior management; a "
        f"director who is not the chief executive; a company secretary; an auditor; a person's PAST jobs in a "
        f"profile; a letter merely addressed to or signed by the MD or CFO.\n"
        f"Answer STRICT JSON only. Every field from the documents; \"not stated\" when they do not say; quotes verbatim.\n"
        '{"changes": [{'
        '"seat": "CEO" | "MD" | "MD & CEO" | "CMD" | "Executive Chairman" | "CFO", '
        '"designation_as_written": "<the seat in the document\'s words>", '
        '"is_change": true | false, '
        '"not_a_change_because": "<empty when is_change; else: re-appointment | same person, new title | division or subsidiary seat | deputy or joint seat | not the chief executive | other senior management | not this company | other: …>", '
        '"outgoing": {"name": "<full name, no title; empty when a newly created seat>", "last_day": "<YYYY-MM-DD or not stated>", '
        '"reason": "resignation" | "retirement" | "end of term" | "death" | "removal" | "moved to another role in the company or group" | "interim holder replaced" | "not stated", '
        '"reason_in_their_words": "<verbatim, <=40 words; or not stated>", '
        '"in_seat_since": "<YYYY-MM or YYYY when the documents say when this person took the seat; else not stated>", '
        '"stays_on_as": "<another role they keep or move to; or empty>"}, '
        '"incoming": {"name": "<full name, no title; empty when no successor is named>", "effective": "<YYYY-MM-DD or not stated>", '
        '"interim": true | false, '
        '"from_where": "internal" | "external" | "promoter family" | "group company" | "government appointee" | "not stated", '
        '"age": "<years or not stated>", "qualifications": "<as written or not stated>", '
        '"experience_years": "<as written or not stated>", '
        '"previous_roles": [{"company": "<employer>", "role": "<role there>", "from": "<year or not stated>", "to": "<year or not stated>"}], '
        '"profile": "<the documents\' own profile of this person, verbatim, <=120 words; or not stated>"}, '
        '"status": "effective" | "announced, not yet effective" | "seat vacant — no successor named", '
        '"announced_on": "<YYYY-MM-DD of the filing that first says it; when only a call speaks of it, the first day of that call\'s month>", '
        '"quote": "<one verbatim sentence from the documents that STATES the appointment or the departure — never a signature line or a list of names>"}], '
        '"read": "<one sentence: what these documents are about, when there is no change>"}\n'
        "One entry per seat that changed. When one person leaves and another takes the same seat, that is ONE entry "
        "with both. A person who holds two seats (MD & CEO) is one entry. Give every date the documents give: the "
        "outgoing person's last day and the day the incoming person takes the seat decide whether it falls in the period.\n\n"
        + (f"WHAT THE CALL TRANSCRIPTS LIST AS MANAGEMENT (a cross-check, not proof): {rost}\n\n" if rost else "")
        + f"THE FILINGS (newest first):\n{docs or '(no filing text)'}\n\n"
        + (f"PASSAGES FROM THE COMPANY'S EARNINGS CALLS:\n{calls}\n" if calls else "")
    )


def own_prompt(c: dict, docs: str, calls: str, start: str, end: str) -> str:
    o = c["own"]
    mv = o.get("shareholding") or {}
    facts = []
    if mv.get("series"):
        facts.append("Promoter-and-group holding by quarter (exchange shareholding register): "
                     + ", ".join(f"{d}: {v}%" for d, v in mv["series"]))
    for d, n in o.get("notes") or []:
        facts.append(f"Company's note to the {d} shareholding pattern: {n}")
    s = o.get("sast") or {}
    if s:
        facts.append(f"Reg 29 disclosures in the window: promoters sold {s.get('promoter_sold', 0)}% and bought "
                     f"{s.get('promoter_bought', 0)}% of the capital.")
    for r in (o.get("sast_rows") or [])[-18:]:
        facts.append(f"Reg 29 · {r['date']} · {r['acquirer']} ({'promoter' if (r.get('promoter') or '').upper().startswith('Y') else 'not a promoter'}) · "
                     f"{r.get('kind', '')} via {r.get('mode', '')} · acquired {r.get('pct_acquired') or 0}% / sold {r.get('pct_sold') or 0}% · holds {r.get('pct_after') or '?'}% after")
    for cl in (o.get("deals") or {}).get("clients", [])[:6]:
        if abs(cl.get("net_sold_pct") or 0) >= 0.5:
            facts.append(f"Bulk / block deals · {cl['client']} · sold {cl.get('sold_pct')}% and bought {cl.get('bought_pct')}% of the shares outstanding")
    for a in o.get("allotments") or []:
        facts.append(f"Preferential allotment · {a['date']} · {a['shares']:,} new shares — about {a['pct']:g}% of the shares in issue (today's count taken "
                     "back through splits and bonuses; an approximation). New shares on this scale can pass control to whoever was allotted them: "
                     "find who that was in the documents and the archive below.")
    archive = o.get("archive") or []
    archive_block = ("THE EXCHANGE'S ARCHIVE OF THIS COMPANY'S ANNOUNCEMENTS (each line is the exchange's own summary of an announcement; the "
                     "attachments were not read, so a line may say less than the filing did — read them together: an allotment, a disclosure by "
                     "a named acquirer and new directors in the same weeks are one event):\n"
                     + "\n".join(f"- {x['date']} · {x['category']}: {x['text']}" for x in archive) + "\n\n") if archive else ""
    return (
        f"You are reading the record of {c['company']} ({c['symbol']}) for an investor who tracks MANAGEMENT CHANGE "
        f"of the first kind: the PROMOTERS / OWNERS of the company changing. From the exchange facts and the complete "
        f"documents below and nothing else — never memory — decide what happened to the ownership of THIS "
        f"company between {start} and {end}.\n\n"
        f"STEP 1 — LOOK THROUGH THE VEHICLES. Promoters hold through funds, holding companies, trusts and special-purpose "
        f"entities. For every holder name the ULTIMATE OWNER: the name an investor would recognise as the owner. That is "
        f"the sponsor behind a fund or special-purpose vehicle (\"BCP Topco VII Pte. Ltd.\" and \"BCP Asia II Holdco VII "
        f"Pte. Ltd.\" are both Blackstone); the operating company or group itself when the holder is one (Emirates NBD, "
        f"Tata Steel, JSW Group) — not that company's own shareholders; the family; or the Government for a state "
        f"holding.\n\n"
        f"STEP 2 — SORT THE PROMOTERS INTO THREE LISTS, by their position before and after:\n"
        f"- LEAVING: a promoter before who is NOT a promoter after (sold out, reclassified as public, lost control).\n"
        f"- STAYING: a promoter before who is STILL a promoter after, whatever happened to the size of the stake. "
        f"A founder whose stake is diluted by a merger or a share issue but who remains a promoter is STAYING, not "
        f"leaving.\n"
        f"- ARRIVING: someone who was not a promoter before and is one after.\n"
        f"Nobody belongs in two lists. An empty list is a normal answer.\n\n"
        f"STEP 3 — CHOOSE ONE verdict:\n"
        f"- \"change_of_control\": a DIFFERENT ultimate owner now controls the company and the old controller is LEAVING "
        f"or has lost control (share purchase agreement, open offer, insolvency resolution, the parent itself was "
        f"acquired by another group, a new majority owner where there was none).\n"
        f"- \"new_co_promoter\": an existing promoter is STAYING and a new one is ARRIVING beside it — by a merger, a share "
        f"issue or a purchase — so the company now has both (joint control, or the newcomer as a co-promoter).\n"
        f"- \"promoter_exit\": a promoter is LEAVING and nobody is ARRIVING — sold to the market, or reclassified as public "
        f"— leaving the company with its other promoters or with none.\n"
        f"- \"same_owner_different_vehicle\": the same sponsor, group or family moved its holding from one of its own funds "
        f"or entities to another; the ultimate owner is unchanged — whatever the legal form, and even when the transfer "
        f"needed an open offer.\n"
        f"- \"stake_change_no_control_change\": the promoters or a sponsor sold or bought a block but the same people are "
        f"still the promoters and still control the company.\n"
        f"- \"within_promoter_family\": control passed INSIDE the same promoter family or group — a family settlement or "
        f"separation, a generation handing over — and either 5% or more of the capital moved or a different person or "
        f"branch now leads. A small gift, the transmission of a deceased relative's few shares, or a minor member "
        f"reclassified is \"none\".\n"
        f"- \"dilution_only\": the promoter percentage moved only because the company issued shares (QIP, ESOPs, IPO) or "
        f"bought shares back; nobody arrived as a promoter and nobody left.\n"
        f"- \"none\": no change in ownership (a company buying ANOTHER company is not its own ownership changing; a "
        f"routine pledge is not either).\n\n"
        f"Answer STRICT JSON only. Every field from the documents and facts; \"not stated\" when they do not say. "
        f"Names are short: the entity's name without addresses, CINs or lists of persons acting in concert.\n"
        '{"verdict": "change_of_control" | "new_co_promoter" | "promoter_exit" | "same_owner_different_vehicle" | "stake_change_no_control_change" | "within_promoter_family" | "dilution_only" | "none", '
        '"stage": "completed" | "in progress", '
        '"what_happened": "<at most 45 words, plain, complete sentences>", '
        '"leaving": [{"name": "<the entity or person>", "ultimate_owner": "<the recognisable owner behind it, at most 5 words; or the same name>", '
        '"kind": "founder family" | "corporate parent" | "private-equity sponsor" | "government" | "other", '
        '"stake_before": "<%>", "stake_after": "<%>", "why": "<their stated reason, at most 30 words; or not stated>"}], '
        '"staying": [{"name": "<the entity or person>", "ultimate_owner": "<at most 5 words>", '
        '"kind": "founder family" | "corporate parent" | "private-equity sponsor" | "government" | "other", '
        '"stake_before": "<%>", "stake_after": "<%>"}], '
        '"arriving": [{"name": "<the entity or person>", "ultimate_owner": "<the recognisable owner behind it, at most 5 words — e.g. Blackstone, Emirates NBD, Tata Steel>", '
        '"kind": "strategic buyer" | "private-equity fund" | "founder family member" | "government" | "other", '
        '"stake_after": "<%>", "price_per_share": "<e.g. ₹280; or not stated>", "deal_value": "<e.g. ₹26,853 crore; or not stated>", '
        '"who_they_are": "<what the documents say about them, at most 40 words; or not stated>"}], '
        '"listing_after": "stays listed" | "delisting announced or under way" | "delisted" | "not stated", '
        '"listing_note": "<at most 25 words: whether THIS company\'s own shares stay listed after the change — a delisting offer, a scheme or a resolution plan that takes THIS company off the exchange, or the acquirer\'s statement that it will stay listed. The delisting of the seller, of a parent or of another company is NOT this company\'s delisting. Or not stated>", '
        '"control_before": "<who controlled the company before, at most 10 words — e.g. the Moopen family; no promoter, widely held>", '
        '"control_after": "<who controls it after, at most 14 words — e.g. Emirates NBD (sole); the Moopen family and Blackstone jointly; no promoter, widely held>", '
        '"final_holding": {"outgoing": "<the percentage only: what the LEAVING promoter(s) TOGETHER hold in the company once the change is done — 0% when they have sold out completely; while it is still in progress, what they will hold on completion; not stated when the documents do not say; not applicable when nobody is leaving>", '
        '"incoming": "<the percentage only: what the ARRIVING promoter(s) TOGETHER hold once the change is done, counting the shares actually acquired in any open offer; while it is still in progress, what they will hold on completion as the documents state; not applicable when nobody is arriving>", '
        '"staying": "<the percentage only: what the STAYING promoter(s) together hold once the change is done; not applicable when nobody is staying>", '
        '"basis": "<at most 18 words: the date or condition these figures stand on — e.g. after the open offer closed on 12 March 2026; on completion, before any open-offer acceptances; not stated>"}, '
        '"acquired_by": ["<EVERY route by which the arriving promoter got its stake, in the order used — or, when nobody arrives, by which the leaving promoter went. Each one of: ' + " | ".join(ROUTES) + '>"], '
        '"how_acquired": "<at most 45 words, plain complete sentences: how the new promoter acquired its stake — from whom, by which routes in what order, how much of the capital each route gave and at what price (e.g. bought 44.0% from the promoters under a share purchase agreement at ₹280, then 8.3% in the open offer at ₹282). When nobody arrives: how the leaving promoter went — sold on the market, to whom, or reclassified as public>", '
        '"mode": "share purchase agreement" | "open offer" | "block or bulk deal" | "offer for sale" | "preferential issue" | "scheme of arrangement" | "insolvency resolution" | "reclassification of promoters" | "gift or inheritance" | "share issue (dilution)" | "other" | "not stated", '
        '"open_offer": {"made": true | false, "price": "<e.g. ₹282.38; or not stated>", "size": "<% of capital or not stated>", "status": "<announced | tendering | completed | not stated>"}, '
        '"board_or_management_change_with_it": "<what the documents say about directors / CEO changing with the ownership, at most 35 words; or not stated>", '
        '"dates": [{"event": "<agreement | public announcement | approval | open offer opens | completion | block deal | other>", "date": "<YYYY-MM-DD>"}], '
        '"announced_on": "<YYYY-MM-DD of the first filing or disclosure that shows it>", '
        '"quote": "<one verbatim sentence from the documents that states it; empty when only the exchange facts show it>"}\n\n'
        f"EXCHANGE FACTS:\n" + ("\n".join(f"- {x}" for x in facts) or "- (none)") + "\n\n"
        + archive_block +
        f"THE FILINGS (newest first):\n{docs or '(no filing text carries ownership language)'}\n\n"
        + (f"PASSAGES FROM THE COMPANY'S EARNINGS CALLS:\n{calls}\n" if calls else "")
    )


# how a stake changes hands: the question's vocabulary → the short name printed in a table cell
ROUTE_NAME = {
    "share purchase from the earlier promoter": "Share purchase (buyout)",
    "open offer to public shareholders": "Open offer",
    "preferential issue of new shares": "Preferential issue",
    "conversion of warrants or convertibles": "Warrants / convertibles",
    "merger or scheme of arrangement": "Merger / scheme",
    "insolvency resolution plan": "Insolvency resolution",
    "block or bulk deal on the exchange": "Block / bulk deal",
    "acquisition of the parent company (indirect)": "Parent acquired (indirect)",
    "rights issue": "Rights issue",
    "gift, inheritance or family settlement": "Gift / inheritance",
    "market sale or offer for sale by the promoter": "Market sale / OFS",
    "reclassification of promoters as public": "Reclassification",
    "other": "Other",
}
ROUTES = tuple(ROUTE_NAME)
MODE_ROUTE = {"share purchase agreement": "share purchase from the earlier promoter", "open offer": "open offer to public shareholders",
              "block or bulk deal": "block or bulk deal on the exchange", "offer for sale": "market sale or offer for sale by the promoter",
              "preferential issue": "preferential issue of new shares", "scheme of arrangement": "merger or scheme of arrangement",
              "insolvency resolution": "insolvency resolution plan", "reclassification of promoters": "reclassification of promoters as public",
              "gift or inheritance": "gift, inheritance or family settlement"}


def _route(s: str) -> str:
    """One route from the answer → the vocabulary's own wording; '' when it is none of them."""
    f = _flat(s)
    for r in ROUTES:
        if f == _flat(r) or (f and (f in _flat(r) or _flat(r) in f)):
            return r
    key = (("open offer", ROUTES[1]), ("share purchase", ROUTES[0]), ("preferential", ROUTES[2]), ("warrant", ROUTES[3]), ("convert", ROUTES[3]),
           ("scheme", ROUTES[4]), ("merger", ROUTES[4]), ("amalgamat", ROUTES[4]), ("insolvency", ROUTES[5]), ("resolution plan", ROUTES[5]),
           ("block", ROUTES[6]), ("bulk", ROUTES[6]), ("parent", ROUTES[7]), ("indirect", ROUTES[7]), ("rights", ROUTES[8]),
           ("gift", ROUTES[9]), ("inherit", ROUTES[9]), ("settlement", ROUTES[9]), ("offer for sale", ROUTES[10]), ("market sale", ROUTES[10]),
           ("reclassif", ROUTES[11]))
    return next((r for k, r in key if k in f), "other" if f and f != "not stated" else "")


def routes_of(res: dict) -> list[str]:
    """Every route of the change, in order, without repeats: the answer's own
    list, else what its single 'mode' and its open offer say."""
    xs = res.get("acquired_by")
    out = []
    for x in xs if isinstance(xs, list) else ([xs] if isinstance(xs, str) else []):
        r = _route(str(x))
        if r and r not in out:
            out.append(r)
    if not out or out == ["other"]:
        m = MODE_ROUTE.get(_clean(res.get("mode")).lower())
        out = [m] if m else out
    oo = res.get("open_offer") if isinstance(res.get("open_offer"), dict) else {}
    if oo.get("made") is True and ROUTES[1] not in out:      # an open offer the answer itself records is a route
        out.append(ROUTES[1])
    return out


def routes_cell(o: dict) -> str:
    """The routes, in order. Where nobody arrives they are how the promoter LEFT, and the cell says so."""
    s = " + ".join(ROUTE_NAME[r] for r in o.get("routes") or []) or "not stated"
    return s if o.get("arriving") or not o.get("leaving") or s == "not stated" else f"Promoter left by: {s}"


def routes_line(o: dict) -> str:
    """The explanation's line: the routes and the sentence that describes them."""
    head = "How the stake was acquired" if o.get("arriving") or not o.get("leaving") else "How the promoter left"
    s = " + ".join(ROUTE_NAME[r] for r in o.get("routes") or []) or "not stated"
    how = o.get("how_acquired") or ""
    return f"**{head}:** {s}" + (f" — {how}" if how and how.lower() != "not stated" else ".")


def _entity(name: str) -> str:
    """A holder's name short enough for a cell and never cut: the first of a list 'and others', brackets and addresses dropped."""
    n = re.split(r"\s*[;(]|, with |\balong with\b| together with ", _clean(name))[0].strip(" ,")
    parts = [p.strip() for p in re.split(r",\s*|\s+and\s+", n) if p.strip()]
    if len(parts) > 2 and len(n) > 60:
        n = f"{parts[0]} and others"
    return _fit(n, 70)


def owners_names(xs: list[dict], none: str = "nobody", most: int = 0) -> str:
    """Names only, for a cell: each ultimate owner once, its vehicles together
    in the brackets. `most` > 0 shows that many owners and counts the rest."""
    groups: dict[str, list[str]] = {}
    for x in xs:
        u = re.sub(r"\s*\(.*?\)", "", _clean(x.get("ultimate_owner"))).strip()
        u = "" if u.lower() == "not stated" else u
        n = _entity(x.get("name"))
        head = u or n
        veh = n if u and n and _flat(u) not in _flat(n) and _flat(n) not in _flat(u) else ""
        groups.setdefault(head, [])
        if veh and veh not in groups[head]:
            groups[head].append(veh)
    items = [h + (f" ({'; '.join(v[:2])}{' and others' if len(v) > 2 else ''})" if v else "") for h, v in groups.items()]
    if most and len(items) > most:
        items = items[:most] + [f"and {len(items) - most} others"]
    return "; ".join(items) or none


def staying_cell(o: dict) -> str:
    """Who stays, for the table: the names, then what they hold at the end."""
    xs = o.get("staying") or []
    if not xs:
        return "nobody"
    f = final_cell(o, "staying")
    return owners_names(xs, most=3) + (f": {f}" if f not in ("—", "not stated") else "")


def final_of(xs: list[dict], stated) -> dict:
    """What a side holds once the change is done: {'pct', 'from': 'stated' |
    'sum of the holders' | ''}. The answer's own total first; else the
    holders' own final stakes added up, when every one of them is given."""
    v = _pct_of(stated)
    if v is None and re.match(r"\s*nil\b", str(stated or ""), re.I):
        v = 0.0
    if v is not None:
        return {"pct": v, "from": "stated"}
    each = [(_pct_of(x.get("stake_after")) if not re.match(r"\s*nil\b", str(x.get("stake_after") or ""), re.I) else 0.0) for x in xs]
    if xs and all(e is not None for e in each):
        return {"pct": round(sum(each), 2), "from": "sum of the holders"}
    return {"pct": None, "from": ""}


def final_cell(o: dict, side: str) -> str:
    """A table cell: the final holding of one side ('outgoing' | 'incoming' | 'staying'), with where it came from."""
    xs = o.get({"outgoing": "leaving", "incoming": "arriving", "staying": "staying"}[side]) or []
    if not xs:
        return "—"
    f = (o.get("final") or {}).get(side) or {}
    if f.get("pct") is None:
        return "not stated"
    before = [_pct_of(x.get("stake_before")) for x in xs]
    was = round(sum(before), 2) if side != "incoming" and all(b is not None for b in before) else 0
    s = f"**{f['pct']:g}%**" + (f" (was {was:g}%)" if side != "incoming" and was and abs(was - f["pct"]) >= 0.01 else "")
    if side == "outgoing" and f["pct"] >= 0.1:               # left the promoter group but kept shares
        s += ", kept as a public shareholder"
    return s + (" on completion" if o.get("status") == "in progress" else "")


def final_line(o: dict) -> str:
    """The explanation's sentence: each side's final holding, the basis, and the register beside it."""
    bits = []
    for side, word, key in (("outgoing", "Outgoing promoter", "leaving"), ("incoming", "New promoter", "arriving"), ("staying", "Staying promoter", "staying")):
        xs = o.get(key) or []
        if xs:
            bits.append(f"{word} — {owners_names(xs)}: {final_cell(o, side)}")
    basis = (o.get("final") or {}).get("basis") or ""
    derived = (" *A figure here is worked out by the reading, not printed in the filings.*"
               if (o.get("checks") or {}).get("final_holdings_in_record") is False else "")
    return "; ".join(bits) + (f". *Basis: {_fit(basis, 160).rstrip('.')}.*" if basis and basis.lower() != "not stated" else ("." if bits else "")) + derived


def stake_of(x: dict) -> str:
    a, b = _hold(x.get("stake_before")), _hold(x.get("stake_after"))
    return f"{a} → {b}" if a != "—" and b != "—" else (b if b != "—" else (f"was {a}" if a != "—" else ""))


def owners_cell(xs: list[dict], none: str = "—", leaving: bool = False) -> str:
    """Owners for a table cell or a line: the ultimate owner first, the vehicle after it, with the stake. A holder
    who leaves the promoter group but keeps shares is said to hold them now as a public shareholder."""
    def one(x: dict) -> str:
        s = owner_name(x) + (f", {stake_of(x)}" if stake_of(x) else "")
        if leaving and (_pct_of(x.get("stake_after")) or 0) >= 0.1:
            s += " (kept, now as a public shareholder)"
        return s
    return "; ".join(one(x) for x in xs) or none


def small_note(o: dict) -> str:
    """The sentence that calls out a small exit; '' when it is not one."""
    if not o.get("small_exit"):
        return ""
    stay = owners_cell(o.get("staying") or [], "")
    return (f"**Small holding.** The promoter who left held only {o['leaving_pct']:g}% of the company"
            + (f"; the promoter who stays — {stay} — is unchanged" if stay else "")
            + (f". Control after: {o['control_after']}" if o.get("control_after") else "") + ".")


def own_context(o: dict) -> str:
    """Who is leaving, staying and arriving, in one line, for the questions that follow the ownership reading."""
    return (f"{o.get('what_happened', '')} Leaving as promoter: {owners_cell(o.get('leaving') or [], 'nobody', leaving=True)}. "
            f"Staying as promoter: {owners_cell(o.get('staying') or [], 'nobody')}. "
            f"Arriving as promoter: {owners_cell(o.get('arriving') or [], 'nobody')}. "
            f"Control before: {o.get('control_before') or 'not stated'}; after: {o.get('control_after') or 'not stated'}.")


def buyer_prompt(c: dict, docs: str, calls: str) -> str:
    o = c.get("ownership") or {}
    inc = "; ".join(x["name"] for x in o.get("arriving") or []) or (o.get("incoming_owner") or {}).get("name") or "the incoming owner"
    return (
        f"The ownership of {c['company']} ({c['symbol']}) is changing: {own_context(o)}\n"
        f"You are writing the profile of the INCOMING OWNER — {inc} — for an investor deciding whether the new owner is "
        f"good for the company. Use only the documents below (open-offer documents, share purchase agreements, exchange "
        f"disclosures, the calls) — never memory. Write \"not stated\" when they do not say.\n"
        f"If there is NO single incoming owner (a promoter sold out to the market, or a sale process has no buyer yet), "
        f"say so in `who_they_are` and fill what applies.\n"
        f"WRITE TO BE READ. Each value is printed as one line of a report: plain, complete sentences in your own words, "
        f"within the word limit given, with the numbers that matter. Do not string quotations together and do not copy "
        f"legal boilerplate; one short verbatim sentence goes in `quote` only.\n"
        f"Answer STRICT JSON only:\n"
        '{"incoming_owner": "<the short everyday name, at most 8 words, e.g. Emirates NBD Bank>", '
        '"ultimate_owner": "<who finally controls them, at most 6 words, e.g. Government of Dubai; or not stated>", '
        '"who_they_are": "<their business and standing, at most 45 words>", '
        '"who_controls_them": "<the parent, sponsor, family or government behind the acquirer, with the stake when stated, at most 25 words; or not stated>", '
        '"kind": "strategic buyer in the same industry" | "strategic buyer from another industry" | "private-equity or financial sponsor" | "founder or family" | "government" | "no single owner" | "not stated", '
        '"size": "<their own revenue, assets, net worth, AUM or market value with the year, at most 30 words; or not stated>", '
        '"financials": [{"year": "<e.g. FY2025>", "revenue": "<e.g. ₹12,400 crore; or not stated>", "profit": "<e.g. ₹1,150 crore; or not stated>", "net_worth": "<e.g. ₹8,900 crore; or not stated>"}], '
        '"other_holdings": ["<another company or business they own or control — the name only, at most 8 words; at most 6 items>"], '
        '"record": "<their record: years in this business, earlier acquisitions and how they went, listed companies they run; at most 45 words; or not stated>", '
        '"why_they_are_buying": "<the rationale of the acquisition, at most 40 words>", '
        '"plans_for_the_company": "<their stated intentions — business, merger, delisting, name, dividend, assets; at most 40 words; or not stated>", '
        '"board_and_management": "<directors they are nominating and any change of CEO / MD / CFO with the deal, at most 40 words; or not stated>", '
        '"stake_and_price": "<stake after the deal, price per share, premium to market if stated, deal value; at most 40 words>", '
        '"funding": "<how the purchase is paid for — own funds, debt, pledge; at most 25 words; or not stated>", '
        '"approvals": "<approvals obtained and pending, at most 35 words; or not stated>", '
        '"disclosed_concerns": "<litigation, penalties, regulatory action or encumbrances the documents disclose about the acquirer or the deal, at most 35 words; or none stated>", '
        '"not_in_the_documents": "<what an investor would want to know about this owner that these documents do not give, at most 30 words>", '
        '"quote": "<one verbatim sentence from the documents about the acquirer, at most 35 words>"}\n\n'
        f"THE DOCUMENTS (newest first):\n{docs or '(no filing text)'}\n\n"
        + (f"PASSAGES FROM THE COMPANY'S EARNINGS CALLS:\n{calls}\n" if calls else "")
    )


def judge_buyer(c: dict, allow_ai: bool = True, runner=None) -> dict:
    """The profile of the incoming owner, from the complete ownership documents."""
    docs = docs_text(c["own"]["filings"])
    calls = calls_block(c["own"]["calls"])
    if not docs and not calls:
        return {"status": "no documents"}
    prompt = buyer_prompt(c, docs, calls)
    return J.ask(f"{c['symbol']}::buyer{KEY_SUFFIX}", J.stamp_of(prompt, BUYER_PROMPT_VERSION), prompt, allow_ai, runner,
                 require=("incoming_owner", "who_they_are"))


def settle_buyer(c: dict, res: dict) -> dict:
    """The buyer's profile, cleaned; `verified` when its quote is in the documents."""
    if not J.ok(res):
        return {"status": res.get("status", "not assessed") if isinstance(res, dict) else "not assessed"}
    hay = _flat(" ".join(M.text_of(r) for r in c["own"]["filings"]) + " " + " ".join(h["snippet"] for h in c["own"]["calls"]))
    out = {"status": res["status"]}
    for k in ("incoming_owner", "ultimate_owner", "who_they_are", "who_controls_them", "kind", "size", "record", "why_they_are_buying",
              "plans_for_the_company", "board_and_management", "stake_and_price", "funding", "approvals",
              "disclosed_concerns", "not_in_the_documents", "quote"):
        out[k] = _clean(res.get(k))
    out["financials"] = [{k: _clean(f.get(k)) for k in ("year", "revenue", "profit", "net_worth")}
                         for f in (res.get("financials") or []) if isinstance(f, dict) and _clean(f.get("year"))][:5]
    out["other_holdings"] = [_clean(x) for x in (res.get("other_holdings") or []) if isinstance(x, str) and _clean(x)][:12]
    out["verified"] = quote_in(out["quote"], hay) if out["quote"] else False
    return out


LEGS = ("share purchase agreement", "preferential issue", "warrants", "open offer", "block or bulk deal", "off-market transfer",
        "scheme of arrangement", "insolvency resolution", "reclassification of promoters", "indirect acquisition (the parent changed hands)",
        "offer for sale", "gift or inheritance", "other")


def structure_prompt(c: dict, docs: str, calls: str) -> str:
    o = c.get("ownership") or {}
    mv = (c["own"].get("shareholding") or {}).get("series") or []
    return (
        f"The ownership of {c['company']} ({c['symbol']}) is changing: {own_context(o)}\n"
        f"Set out HOW THE CHANGE OF OWNERSHIP WAS STRUCTURED and its TIMELINE — what happened when, and what each step did "
        f"to who owns the company — for an investor. Use only the documents below (open-offer documents, agreements, "
        f"exchange disclosures, board and shareholder outcomes, the calls) and the exchange facts given — never memory. "
        f"Write \"not stated\" when they do not say; never estimate a holding.\n"
        f"WRITE FOR A TABLE. Every value below is printed in a table cell, so it must be SHORT and COMPLETE — never a "
        f"long quotation, never a sentence that trails off. Names are the short everyday name (\"Emirates NBD\", "
        f"\"Blackstone (BCP Asia II Holdco VII)\", \"public shareholders\"), not the full legal style with addresses.\n"
        f"Answer STRICT JSON only:\n"
        '{"structure": "<at most 60 words, plain complete sentences: the legs of the deal, in what order, and what each does to the holdings>", '
        '"legs": [{"leg": "' + '" | "'.join(LEGS) + '", '
        '"from": "<who sells, transfers or issues the shares — at most 6 words>", "to": "<who receives them — at most 6 words>", '
        '"shares": "<the number only, e.g. 929,134,820; or not stated>", "pct_of_capital": "<the percentage only, e.g. 60.00%; or not stated>", '
        '"price": "<per share, e.g. ₹280; or not stated>", "value": "<total in crore, e.g. ₹26,853 crore; or not stated>", '
        '"status": "completed" | "pending" | "lapsed or nil", "waits_on": "<what this leg still waits on, at most 10 words; or none>"}], '
        '"timeline": [{"date": "<YYYY-MM-DD>", "event": "<what happened on this date, at most 22 words, one complete sentence>", '
        '"leg": "<which leg above, or: board approval | agreement signed | public announcement | regulatory approval | shareholder approval | classification as promoter | completion | other>", '
        '"moved": "<shares and % of the capital that changed hands or were issued ON THIS DATE, e.g. 929,134,820 shares (60.00%); or none>", '
        '"price": "<per share, e.g. ₹280; or empty>", '
        '"incoming_owner_holds": "<the percentage only: what the incoming owner holds AFTER this event, as stated; or not stated>", '
        '"earlier_promoter_holds": "<the percentage only: what the promoter(s) who were there BEFORE the change — leaving or staying — hold AFTER this event, as stated; or not stated>", '
        '"promoter_group_holds": "<the percentage only: the promoter and promoter group in total AFTER this event, as stated; or not stated>", '
        '"who_controls": "<the short name of who controls the company after this event, when the documents say; or empty>", '
        '"source": "<the filing that gives it, at most 6 words, e.g. Letter of Offer, 22 May 2026>"}], '
        '"before": "<at most 35 words: who held what BEFORE it began — each promoter and the public, with %>", '
        '"after": "<at most 35 words: who holds what now, or will on completion>", '
        '"still_to_come": "<at most 40 words: the steps not yet done, with expected dates; or none>"}\n'
        "The timeline is oldest first and has EVERY dated step in the documents: board approvals, the agreement, the public "
        "announcement, each regulatory and shareholder approval, each allotment, each tranche or block, the open offer's "
        "opening, closing and result, the classification of the new owner as promoter, the reclassification of the old one, "
        "and completion. One entry per date and step.\n\n"
        + ("EXCHANGE FACT — promoter-and-group holding by quarter (NSE shareholding register): "
           + ", ".join(f"{d}: {v}%" for d, v in mv) + "\n\n" if mv else "")
        + f"THE DOCUMENTS (newest first):\n{docs or '(no filing text)'}\n\n"
        + (f"PASSAGES FROM THE COMPANY'S EARNINGS CALLS:\n{calls}\n" if calls else "")
    )


def judge_structure(c: dict, allow_ai: bool = True, runner=None) -> dict:
    """How the change of ownership was put together, and its dated steps."""
    docs = docs_text(c["own"]["filings"])
    calls = calls_block(c["own"]["calls"])
    if not docs and not calls:
        return {"status": "no documents"}
    prompt = structure_prompt(c, docs, calls)
    return J.ask(f"{c['symbol']}::structure{KEY_SUFFIX}", J.stamp_of(prompt, STRUCTURE_PROMPT_VERSION), prompt, allow_ai, runner,
                 require=("structure", "timeline"))


def settle_structure(res: dict) -> dict:
    """The structure, cleaned: legs, and the timeline's dated steps oldest first."""
    if not J.ok(res):
        return {"status": res.get("status", "not assessed") if isinstance(res, dict) else "not assessed"}
    out = {"status": res["status"], "structure": _clean(res.get("structure")), "before": _clean(res.get("before")),
           "after": _clean(res.get("after")), "still_to_come": _clean(res.get("still_to_come")), "legs": [], "timeline": []}
    for leg in res.get("legs") or []:
        if isinstance(leg, dict) and _clean(leg.get("leg")):
            out["legs"].append({k: _clean(leg.get(k)) for k in ("leg", "from", "to", "shares", "pct_of_capital", "price", "value", "status", "waits_on")})
    for ev in res.get("timeline") or []:
        if not isinstance(ev, dict) or not _date(ev.get("date")) or not _clean(ev.get("event")):
            continue
        row = {k: _clean(ev.get(k)) for k in ("event", "leg", "moved", "price", "incoming_owner_holds", "outgoing_owner_holds",
                                               "promoter_group_holds", "who_controls", "source")}
        row["outgoing_owner_holds"] = row["outgoing_owner_holds"] or _clean(ev.get("earlier_promoter_holds"))
        row["date"] = _date(ev["date"]).isoformat()
        if row["moved"].lower() in ("none", "nil"):
            row["moved"] = ""
        out["timeline"].append(row)
    out["timeline"].sort(key=lambda r: r["date"])
    return out


def exchange_events(c: dict, today: dt.date, days: int, shares: dict[str, float] | None = None) -> list[dict]:
    """The exchange's own dated record of the same change, to sit beside the
    documents' timeline: each quarter the promoter-and-group holding moved
    (shareholding register), each Regulation 29 disclosure of half a point
    or more, and each bulk / block deal of one percent or more."""
    sym = c["symbol"]
    start = (today - dt.timedelta(days=days + LEAD_DAYS)).isoformat()
    out = []
    o = c.get("ownership") or {}
    parties = set()
    for x in (o.get("leaving") or []) + (o.get("staying") or []) + (o.get("arriving") or []):
        parties |= _sponsor_words(x.get("name", ""), x.get("ultimate_owner", ""))
    ser = (c["own"].get("shareholding") or {}).get("series") or []
    for k, (d, v) in enumerate(ser):
        prev = ser[k - 1][1] if k else None
        if k == 0 or abs(v - prev) >= 0.05:
            out.append({"date": d, "kind": "NSE shareholding register",
                        "event": "Promoter-and-group holding at the quarter end" + (f" (was {prev}%)" if k else " — the starting point"),
                        "promoter_group_holds": f"{v}%"})
    for r in M.MF.read_csv(M.MF.SAST):
        if r.get("symbol") != sym or not (start <= (r.get("date") or "") <= today.isoformat()):
            continue
        sold, got = M._f(r.get("pct_sold")) or 0.0, M._f(r.get("pct_acquired")) or 0.0
        if max(sold, got) < 0.5:
            continue
        prom = (r.get("promoter") or "").upper().startswith("Y")
        if not prom and not (_sponsor_words(r.get("acquirer", "")) & parties):
            continue                                  # a mutual fund or a lenders' trustee crossing a threshold is not this change
        out.append({"date": r["date"], "kind": "Reg 29 disclosure",
                    "event": f"{r['acquirer']} ({'promoter' if prom else 'not a promoter'}) "
                             f"{'acquired' if got >= sold else 'sold'} via {(r.get('mode') or 'mode not stated').lower()}"
                             + (f", trades of {r['period']}" if r.get("period") else ""),
                    "moved": f"{max(sold, got)}% of the capital", "holder_after": f"{r.get('pct_after') or '?'}%"})
    n = (shares or {}).get(sym)
    if n:
        for r in M.MF.read_csv(M.MF.DEALS):
            if r.get("symbol") != sym or not (start <= (r.get("date") or "") <= today.isoformat()):
                continue
            q = M._f(r.get("quantity")) or 0.0
            pct = round(100 * q / n, 2)
            if pct < 1:
                continue
            out.append({"date": r["date"], "kind": f"{r.get('deal', 'bulk')} deal",
                        "event": f"{(r.get('client') or '').title()} {'sold' if (r.get('side') or '').upper().startswith('S') else 'bought'}",
                        "moved": f"{int(q):,} shares, {pct}% of the capital", "price": r.get("price", "")})
    return sorted(out, key=lambda r: (r["date"], r["kind"]))


def judge_seat(c: dict, start: str, end: str, allow_ai: bool = True, runner=None) -> dict:
    docs = docs_text(c["seat"]["filings"])
    calls = calls_block(c["seat"]["calls"])
    if not docs and not calls and not c["seat"].get("roster"):
        return {"status": "no documents"}
    prompt = seat_prompt(c, docs, calls, start, end)
    return J.ask(f"{c['symbol']}::seat{KEY_SUFFIX}", J.stamp_of(prompt, KMP_PROMPT_VERSION), prompt, allow_ai, runner, require=("changes",))


def judge_own(c: dict, start: str, end: str, allow_ai: bool = True, runner=None) -> dict:
    docs = docs_text(c["own"]["filings"])
    calls = calls_block(c["own"]["calls"])
    prompt = own_prompt(c, docs, calls, start, end)
    return J.ask(f"{c['symbol']}::own{KEY_SUFFIX}", J.stamp_of(prompt, OWN_PROMPT_VERSION), prompt, allow_ai, runner, require=("verdict",))


# -------------------------------------------------------------- checking

def _flat(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def name_in(name: str, haystack_flat: str) -> bool:
    """A person's name is in the documents: its surname and first name (or
    initial) both appear, within a short span of each other."""
    words = [w for w in M.norm_name(name).split() if w]
    if not words:
        return False
    if len(words) >= 2 and len(words[0] + words[-1]) >= 7:
        # a PDF whose words run together ('Mr.MonuRatra,whowas…'): the name is there without its spaces
        dense = haystack_flat.replace(" ", "")
        if "".join(words) in dense or (words[0] + words[-1]) in dense:
            return True
    if len(words) == 1:
        return f" {words[0]} " in f" {haystack_flat} "
    first, last = words[0], words[-1]
    for m in re.finditer(r"\b" + re.escape(last) + r"\b", haystack_flat):
        span = haystack_flat[max(0, m.start() - 60):m.end() + 60]
        if re.search(r"\b" + re.escape(first) + (r"\b" if len(first) > 1 else ""), span):
            return True
    return False


def quote_in(quote: str, haystack_flat: str) -> bool:
    """The quote is verbatim: a run of its words appears in the documents
    (PDF text breaks lines and drops punctuation, so 8 consecutive words
    are asked for, not the whole string)."""
    q = _flat(quote).split()
    if len(q) < 4:
        return False
    n = min(8, len(q))
    if any(" ".join(q[i:i + n]) in haystack_flat for i in range(0, len(q) - n + 1)):
        return True
    # the same run with the spaces out: line breaks inside words, or a PDF with no spaces at all
    dense, qd = haystack_flat.replace(" ", ""), "".join(q)
    return len(qd) >= 30 and any(qd[i:i + 36] in dense for i in range(0, max(1, len(qd) - 36 + 1), 6))


CHIEF_SEATS = ("CEO", "MD", "CMD", "EXECUTIVE CHAIRMAN", "MANAGING", "CHIEF EXECUTIVE", "MANAGER")


def seat_group(seat: str, written: str = "") -> str:
    s = f"{seat} {written}".upper()
    if "CFO" in s or "FINANC" in s:
        if not any(k in (seat or "").upper() for k in ("CEO", "MD", "CMD", "CHAIRMAN")):
            return "CFO"
    return "CEO/MD"


def _date(s: str) -> dt.date | None:
    """'2026-01-05' → that day; '2026-01' → the first of the month (a model
    often has only the month); anything else → None."""
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", str(s or ""))
    try:
        if m:
            return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        m = re.fullmatch(r"\s*(\d{4})-(\d{2})\s*", str(s or ""))
        if m:
            return dt.date(int(m.group(1)), int(m.group(2)), 1)
    except ValueError:
        return None
    return None


def settle_seat(c: dict, res: dict, start: str, end: str) -> list[dict]:
    """The judge's seat changes, checked: kept when it is a change, falls in
    the window, and its people and quote are in the documents. Each carries
    `verified` and, when it failed a check, `dropped` with the reason."""
    if not J.ok(res):
        return []
    hay = _flat(" ".join(M.text_of(r) for r in c["seat"]["filings"]) + " " + " ".join(h["snippet"] for h in c["seat"]["calls"]))
    lo, hi = dt.date.fromisoformat(start), dt.date.fromisoformat(end)
    out, seen = [], set()
    for ch in res.get("changes") or []:
        if not isinstance(ch, dict):
            continue
        o = ch.get("outgoing") if isinstance(ch.get("outgoing"), dict) else {}
        i = ch.get("incoming") if isinstance(ch.get("incoming"), dict) else {}
        oname, iname = _clean(o.get("name")), _clean(i.get("name"))
        row = {"seat": str(ch.get("seat") or ""), "designation": _clean(ch.get("designation_as_written")),
               "group": seat_group(str(ch.get("seat") or ""), str(ch.get("designation_as_written") or "")),
               "is_change": bool(ch.get("is_change")), "not_a_change_because": _clean(ch.get("not_a_change_because")),
               "outgoing": {**o, "name": oname}, "incoming": {**i, "name": iname},
               "status": _clean(ch.get("status")), "announced_on": _clean(ch.get("announced_on")), "quote": _clean(ch.get("quote"))}
        if not row["is_change"]:
            row["dropped"] = "not a change: " + (row["not_a_change_because"] or "judge")
            out.append(row)
            continue
        if not oname and not iname:
            row["dropped"] = "no person named"
            out.append(row)
            continue
        dates = [d for d in (_date(row["announced_on"]), _date(o.get("last_day")), _date(i.get("effective"))) if d]
        when = _date(row["announced_on"]) or (min(dates) if dates else None)
        src = sources_for([oname, iname], c["seat"]["filings"], when.isoformat() if when else "")
        if not dates and src:
            # the judge gave no date: the earliest filing that names these people stands in, and says so
            when = min(_date(s["date"]) for s in src)
            dates = [when]
            row["date_basis"] = "the date of the filing that names them"
        if not dates:
            # only the calls speak of it: the first call that names them stands in
            said = sorted(h["date"] for h in c["seat"]["calls"] if h.get("date")
                          and any(name_in(n, _flat(h["snippet"])) for n in (oname, iname) if n))
            if said:
                when = _date(said[0])
                dates = [when]
                row["date_basis"] = f"first mentioned on the call of {said[0][:7]}; the documents give no date"
        row["when"] = when.isoformat() if when else ""
        # the event itself — the day the new person took the seat, or the old one left — decides the window;
        # a shareholders' vote months later on an appointment already in effect does not bring it back in
        event = [d for d in (_date(o.get("last_day")), _date(i.get("effective"))) if d]
        latest = max(event) if event else (max(dates) if dates else None)
        if not dates:
            row["dropped"] = "no date in the documents (the change may predate the window)"
        elif latest and latest < lo:
            row["dropped"] = f"before the window ({latest.isoformat()})"
        elif when and when > hi:
            row["dropped"] = f"dated after the run ({when.isoformat()})"
        names_ok = all(name_in(n, hay) for n in (oname, iname) if n)
        q_ok = quote_in(row["quote"], hay)
        says = bool(M.APPOINT_RX.search(row["quote"]) or M.CEASE_RX.search(row["quote"])
                    or re.search(r"\bnew\b|\bfirst\b|\bwelcome\b|\bcharge\b|\bvice\b|\bin place of\b", row["quote"], re.I))
        row["verified"] = bool(names_ok and q_ok and says)
        row["checks"] = {"names_in_documents": names_ok, "quote_in_documents": q_ok, "quote_states_a_change": says}
        if not names_ok and "dropped" not in row:
            row["dropped"] = "a name the judge gave is not in the documents"
        key = (row["group"], M.norm_name(oname), M.norm_name(iname))
        if key in seen:
            continue
        seen.add(key)
        row["sources"] = src
        out.append(row)
    return out


def sources_for(names: list[str], filings: list[dict], near: str = "", n: int = 4) -> list[dict]:
    """The filings that name these people, the ones nearest the announcement
    first — the documents a reader should open for this change."""
    hits = []
    for r in filings:
        flat = _flat(M.text_of(r))
        if any(name_in(x, flat) for x in names if x):
            gap = abs((_date(r["date"]) - _date(near)).days) if _date(near) and _date(r["date"]) else 9999
            hits.append((gap, r["date"], r))
    hits.sort(key=lambda x: (x[0], x[1]))
    return [{k: r.get(k, "") for k in ("date", "category", "headline", "attachment", "ann_id")} for _, _, r in hits[:n]]


def _clean(x) -> str:
    s = re.sub(r"\s+", " ", str(x or "")).strip()
    return "" if s.lower() in ("not stated", "none", "n/a", "na", "null", "-", "—", "empty") else s


SMALL_HOLDING_PCT = 5.0      # a promoter who leaves holding less than this is called out: the change is small
STAKE_MIN = 2.0             # a stake change under the same controller is listed from two points of the capital

OWN_KEEP = ("change_of_control", "new_co_promoter", "promoter_exit", "stake_change_no_control_change", "within_promoter_family",
            "same_owner_different_vehicle")
SPONSOR_GENERIC = {"limited", "ltd", "private", "pvt", "pte", "holdings", "holding", "holdco", "topco", "bidco", "midco", "investments",
                   "investment", "capital", "fund", "funds", "partners", "partner", "asia", "india", "indian", "global", "international",
                   "group", "company", "corporation", "trust", "family", "ventures", "management", "advisors", "llp", "llc", "inc",
                   "mauritius", "singapore", "cayman", "netherlands", "and", "the", "of", "through", "its", "with", "promoter", "promoters",
                   "public", "shareholders", "government", "president", "ministry", "not", "stated", "single", "owner", "entities", "other"}


def _sponsor_words(*names: str) -> set[str]:
    """The distinctive words of an owner's name(s): 'BCP Topco VII Pte. Ltd.' → {'bcp'}; 'Blackstone' → {'blackstone'}."""
    out = set()
    for n in names:
        for w in re.findall(r"[a-z][a-z&]{2,}", (n or "").lower()):
            if w not in SPONSOR_GENERIC and not re.fullmatch(r"[ivx]+", w):
                out.add(w)
    return out


def same_ultimate_owner(o: dict, i: dict) -> str:
    """The name the outgoing and the incoming holder share, when they are
    the same sponsor in two vehicles — by the ultimate owner the judge
    named, or by the entities' own names ('BCP …' on both sides). ''
    when they are different owners."""
    ou, iu = _sponsor_words(o.get("ultimate_owner", "")), _sponsor_words(i.get("ultimate_owner", ""))
    if ou and iu and ou & iu:
        return sorted(ou & iu, key=len, reverse=True)[0]
    on = (re.findall(r"[a-z][a-z&]{2,}", (o.get("name") or "").lower()) or [""])[0]
    inn = (re.findall(r"[a-z][a-z&]{2,}", (i.get("name") or "").lower()) or [""])[0]
    if on and on == inn and on not in SPONSOR_GENERIC:
        return on
    return ""


OWN_LABEL = {"change_of_control": "New controlling owner", "new_co_promoter": "New co-promoter beside the existing one",
             "promoter_exit": "A promoter leaves; no new one arrives", "same_owner_different_vehicle": "Same owner, different vehicle",
             "stake_change_no_control_change": "Large stake change, same controller", "within_promoter_family": "Within the promoter family / group",
             "dilution_only": "Dilution only (shares issued)", "none": "No ownership change"}
OWN_KIND = {"change_of_control": "New controlling owner", "new_co_promoter": "New co-promoter", "promoter_exit": "Promoter exit"}


def _owners(x) -> list[dict]:
    """A list of owners from the judge, cleaned; entries without a name are dropped."""
    out = []
    for d in x if isinstance(x, list) else ([x] if isinstance(x, dict) else []):
        if isinstance(d, dict) and _clean(d.get("name")):
            out.append({k: _clean(v) for k, v in d.items()})
    return out


def _same_holder(a: dict, b: dict) -> bool:
    """Two entries are the same holder: the same name, or the same distinctive words in name and ultimate owner."""
    wa, wb = _sponsor_words(a.get("name", "")), _sponsor_words(b.get("name", ""))
    ua, ub = _flat(a.get("ultimate_owner")), _flat(b.get("ultimate_owner"))
    # Siemens Energy's vehicles leaving and Siemens AG's staying are two holders, though both names begin 'Siemens'
    return bool(_flat(a.get("name")) == _flat(b.get("name")) or (wa and wb and (wa <= wb or wb <= wa) and (not ua or not ub or ua == ub)))


def settle_own(c: dict, res: dict) -> dict:
    """The judge's reading of the ownership, held to its own lists: who is
    LEAVING, who is STAYING, who is ARRIVING decides the kind of change —
    a promoter cannot be 'outgoing' while still a promoter (Aster DM: the
    Moopen family stays and Blackstone joins beside it), and an owner that
    is the same sponsor on both sides has not changed (Aadhar: Blackstone
    fund to Blackstone fund)."""
    if not J.ok(res):
        return {}
    v = str(res.get("verdict") or "none")
    status = "in progress" if "progress" in str(res.get("stage") or "").lower() or v == "control_change_in_progress" else "completed"
    if v == "control_change_in_progress":                 # an older answer's name for a change of control not yet completed
        v = "change_of_control"
    hay = _flat(" ".join(M.text_of(r) for r in c["own"]["filings"]) + " " + " ".join(h["snippet"] for h in c["own"]["calls"])
                + " " + " ".join(n for _, n in c["own"].get("notes") or [])
                + " " + " ".join(x["text"] for x in c["own"].get("archive") or [])
                + " " + " ".join(f"{r.get('acquirer', '')}" for r in c["own"].get("sast_rows") or [])
                + " " + " ".join(cl["client"] for cl in (c["own"].get("deals") or {}).get("clients", [])))
    leaving, staying, arriving = _owners(res.get("leaving")), _owners(res.get("staying")), _owners(res.get("arriving"))
    if not (leaving or staying or arriving):              # an older answer: one outgoing and one incoming owner
        leaving, arriving = _owners(res.get("outgoing_owner")), _owners(res.get("incoming_owner"))
    # nobody is in two lists: a promoter named as leaving who is also staying, stays
    leaving = [x for x in leaving if not any(_same_holder(x, y) for y in staying)]
    arriving = [x for x in arriving if not any(_same_holder(x, y) for y in staying)]
    why = ""
    if v in REPORT_OWNERSHIP:
        shared = next((same_ultimate_owner(a, b) for a in leaving for b in arriving if same_ultimate_owner(a, b)), "")
        if shared and all(any(same_ultimate_owner(a, b) for a in leaving) for b in arriving):
            v, why = "same_owner_different_vehicle", f"both sides are the same owner ('{shared}'): the vehicle changed, not the owner"
        elif arriving and staying and not leaving and v != "new_co_promoter":
            v, why = "new_co_promoter", "nobody is leaving: an existing promoter stays and a new one joins beside it"
        elif arriving and leaving and not staying and v == "new_co_promoter":
            v, why = "change_of_control", "no promoter stays: the old one leaves and a new one arrives"
        elif leaving and not arriving and v != "promoter_exit":
            v, why = "promoter_exit", "a promoter leaves and nobody arrives"
        elif arriving and not leaving and not staying and v == "promoter_exit":
            v, why = "change_of_control", "a new owner arrives where there was no promoter"
    out = {"verdict": v, "status": status if v in REPORT_OWNERSHIP else "completed", "label": OWN_LABEL.get(v, v), "kind": OWN_KIND.get(v, ""),
           "keep": v in OWN_KEEP, "looked_through": why,
           "what_happened": _clean(res.get("what_happened")),
           "leaving": leaving, "staying": staying, "arriving": arriving,
           "outgoing_owner": leaving[0] if leaving else {}, "incoming_owner": arriving[0] if arriving else {},
           "control_before": _clean(res.get("control_before")), "control_after": _clean(res.get("control_after")),
           "listing_after": (_clean(res.get("listing_after")) or "not stated").lower(), "listing_note": _clean(res.get("listing_note")),
           "mode": _clean(res.get("mode")),
           "routes": routes_of(res), "how_acquired": _clean(res.get("how_acquired")),
           "open_offer": res.get("open_offer") if isinstance(res.get("open_offer"), dict) else {},
           "control_changes": v == "change_of_control",
           "board_or_management_change_with_it": _clean(res.get("board_or_management_change_with_it")),
           "dates": [d for d in (res.get("dates") or []) if isinstance(d, dict) and _date(d.get("date"))],
           "announced_on": _clean(res.get("announced_on")), "quote": _clean(res.get("quote"))}
    fh = res.get("final_holding") if isinstance(res.get("final_holding"), dict) else {}
    out["final"] = {"outgoing": final_of(leaving, fh.get("outgoing")), "incoming": final_of(arriving, fh.get("incoming")),
                    "staying": final_of(staying, fh.get("staying")), "basis": _clean(fh.get("basis"))}
    # a promoter who leaves holding very little: said in so many words, in the table and under it
    left = round(sum(_pct_of(x.get("stake_before")) or 0 for x in leaving), 2)
    out["leaving_pct"] = left if leaving and left > 0 else None
    out["small_exit"] = bool(leaving and 0 < left < SMALL_HOLDING_PCT)
    q_ok = quote_in(out["quote"], hay) if out["quote"] else None
    names = [x["name"] for x in leaving + arriving]
    # an owner's name is a company or a person: its first distinctive word must be in the record
    def owner_in(n: str) -> bool:
        ws = [w for w in _flat(n).split() if len(w) > 3 and w not in ("limited", "private", "group", "family", "promoter", "promoters", "public", "holdings")]
        return not ws or any(f" {w} " in f" {hay} " for w in ws[:3])
    n_ok = all(owner_in(n) for n in names)
    # a final holding the answer states is a figure of the record: in the filings' text, or the holders' own stakes, or nil
    raw = (" ".join(M.text_of(r) for r in c["own"]["filings"]) + " " + " ".join(n for _, n in c["own"].get("notes") or [])
           + " " + " ".join(x["text"] for x in c["own"].get("archive") or []))
    def figure_in(side: str, xs: list[dict]) -> bool | None:
        f = out["final"][side]
        if not xs or f["pct"] is None:
            return None
        v = f["pct"]
        each = round(sum(_pct_of(x.get("stake_after")) or 0 for x in xs), 2)
        forms = {f"{v:.2f}", f"{v:g}", f"{v:.1f}"}
        return bool(v == 0 or f["from"] != "stated" or abs(each - v) <= 0.05
                    or any(re.search(rf"(?<![\d.]){re.escape(s)}\s*%", raw) for s in forms))
    f_ok = [x for x in (figure_in("outgoing", leaving), figure_in("incoming", arriving)) if x is not None]
    out["checks"] = {"names_in_record": n_ok, "quote_in_documents": q_ok, "final_holdings_in_record": all(f_ok) if f_ok else None}
    out["verified"] = bool(n_ok and q_ok is not False)
    # how much of the capital the exchange's own registers show moving
    mv, ss, dd = c["own"].get("shareholding") or {}, c["own"].get("sast") or {}, c["own"].get("deals") or {}
    moved = max(abs(mv.get("change") or 0), abs(mv.get("max_step") or 0), ss.get("promoter_sold") or 0, ss.get("promoter_bought") or 0,
                dd.get("top_seller_pct") or 0, dd.get("top_buyer_pct") or 0,
                max((x.get("pct_acquired") or 0 for x in ss.get("outsiders") or []), default=0))
    out["moved_pct"] = round(moved, 2)
    if v == "stake_change_no_control_change" and moved < STAKE_MIN:
        out["keep"] = False
        out["label"] = f"Stake change under {STAKE_MIN:g} points, same controller"
    return out


# -------------------------------------------------------------- analysis

def _company_symbol(name: str, members: dict[str, str]) -> str:
    """A universe company named in a profile ('ex-CFO of Tata Steel Limited') → its symbol."""
    want = M.FA.__dict__.get("_norm") or None
    def norm(n):
        n = re.sub(r"\b(limited|ltd\.?|private|pvt\.?|india|the|company|corporation|corp\.?)\b", " ", n or "", flags=re.I)
        return re.sub(r"[^a-z0-9]", "", n.lower())
    key = norm(name)
    if len(key) < 4:
        return ""
    for sym, co in members.items():
        if norm(co) == key:
            return sym
    return ""


TOP_ROLE_RX = re.compile(r"chief\s+executive|\bc\.?e\.?o\b|managing\s+director|\bm\.?d\b|chief\s+financ|\bc\.?f\.?o\b|"
                         r"whole[\s-]?time\s+director|executive\s+director|director\s*\(?finance|\bpresident\b|country\s+(?:head|manager)|chairman", re.I)
LOWER_ROLE_RX = re.compile(r"\b(?:deputy|dy\.?|vice|assistant|asst\.?|associate|trainee|regional|zonal|joint)\b", re.I)
CONTEXT_YEARS = 5


def outgoing_record(sym: str, ch: dict) -> dict:
    """The company's results while the outgoing person held the seat."""
    o = ch["outgoing"]
    if not o.get("name"):
        return {"available": False, "why": "no outgoing person (a new seat, or not named)"}
    since, basis = T.fy_of(o.get("in_seat_since")), "the filing"
    at_floor = False
    if not since:
        floor = T.seat_since(sym, o["name"], ch["group"].split("/")[0])
        at_floor = bool(floor and floor == T.reports_floor(sym))
        since, basis = floor, ("the earliest annual report on file — they held the seat at least since then, possibly for years before"
                               if at_floor else "the annual reports on file")
    last = _date(o.get("last_day")) or _date(ch.get("announced_on"))
    end_fy = None
    if last:
        fy = T.fy_of(last.isoformat())
        end_fy = fy if (last.month == 3 and last.day >= 25) else fy - 1
    rec = T.tenure_record(sym, since, end_fy)
    if not since:
        # the date they took the seat is not on file: the company's last few years, as context only
        s = T.series(sym)
        fys = [fy for fy, v in zip(s.get("fy") or [], s.get("revenue") or []) if fy and v is not None]
        if fys:
            last = min(end_fy or max(fys), max(fys))
            rec = T.tenure_record(sym, last - CONTEXT_YEARS + 1, last)
            rec["context_only"] = True
    rec.update({"name": o["name"], "since_fy": since, "since_basis": basis if since else "", "at_floor": at_floor,
                "elsewhere": T.seats_held(o["name"], exclude_symbol=sym)})
    return rec


def incoming_record(sym: str, ch: dict, members: dict[str, str]) -> dict:
    """What is on file about the incoming person: the documents' profile,
    earlier seats the annual reports on file show them in, and — where an
    earlier employer is a universe company — its results in those years."""
    i = ch["incoming"]
    if not i.get("name"):
        return {"available": False, "why": "no successor named"}
    out = {"available": True, "name": i["name"], "from_where": _clean(i.get("from_where")), "age": _clean(i.get("age")),
           "qualifications": _clean(i.get("qualifications")), "experience_years": _clean(i.get("experience_years")),
           "profile": _clean(i.get("profile")), "previous_roles": [], "seats_on_file": [], "records": []}
    for p in i.get("previous_roles") or []:
        if not isinstance(p, dict) or not _clean(p.get("company")):
            continue
        row = {"company": _clean(p.get("company")), "role": _clean(p.get("role")), "from": _clean(p.get("from")), "to": _clean(p.get("to"))}
        psym = _company_symbol(row["company"], members)
        row["symbol"] = psym
        out["previous_roles"].append(row)
        a, b = T.fy_of(row["from"]), T.fy_of(row["to"])
        if psym and psym != sym and a and TOP_ROLE_RX.search(row["role"]) and not LOWER_ROLE_RX.search(row["role"]):
            rec = T.tenure_record(psym, a, (b - 1) if b else None)
            if rec.get("available"):
                out["records"].append({**rec, "company": row["company"], "role": row["role"], "basis": "the filing's profile"})
    # seats at OTHER companies only: an insider's earlier years here are in the company's own numbers above,
    # and the annual-report read of names is too loose to draw a record from a single year
    for s in T.seats_held(i["name"], exclude_symbol=sym):
        out["seats_on_file"].append(s)
        if any(r.get("symbol") == s["symbol"] for r in out["records"]) or s["last_fy"] - s["first_fy"] < 1:
            continue
        if not TOP_ROLE_RX.search(s["role"]):
            continue
        rec = T.tenure_record(s["symbol"], s["first_fy"], s["last_fy"])
        if rec.get("available"):
            out["records"].append({**rec, "company": members.get(s["symbol"], s["symbol"]), "role": s["role"],
                                   "basis": f"annual reports on file show the seat FY{s['first_fy']}–FY{s['last_fy']}"})
    return out


def owner_record(owner: dict, members: dict[str, str]) -> dict:
    """An incoming or outgoing owner that is itself a universe company: its
    last three years."""
    sym = _company_symbol(owner.get("name", ""), members)
    if not sym:
        return {"available": False}
    return {"available": True, "symbol": sym, "company": members[sym], "financials": T.financials(sym)}


def call_exchanges(sym: str, names: list[str], kind_rx: re.Pattern, today: dt.date, months: int = 13) -> list[dict]:
    """Every exchange on the calls of the window about the change — the
    question and every answer to it, uncut; complete sentences from the
    prepared remarks. Reuses the speaker-turn reader of the SpinOffSkill."""
    text = M.call_text(sym)
    if not text:
        return []
    try:
        sys.path.insert(0, str(INDIA / "Skills" / "SpinOffSkill" / "scripts"))
        import deal as DL                                # noqa: PLC0415
    except Exception:                                    # noqa: BLE001
        return []
    surnames = [w for n in names for w in [M.norm_name(n).split()[-1:] or [""]][0:1] for w in w if len(w) >= 4]
    extra = "|".join(r"\b" + re.escape(M.norm_name(n)).replace(r"\ ", r"\s+") + r"\b" for n in names if len(M.norm_name(n).split()) >= 2)
    rx = re.compile(kind_rx.pattern + ("|" + extra if extra else ""), re.I | re.S)
    cutoff = dt.date(today.year, today.month, 1) - dt.timedelta(days=months * 31)
    out = []
    for label, d, body in M.call_sections(text):
        if d < cutoff or d > today:
            continue
        try:
            ex = DL.exchanges_in(body, rx)
        except Exception:                                # noqa: BLE001
            ex = []
        if ex:
            out.append({"call": label, "date": d.isoformat(), "exchanges": ex[:12]})
    return out


def corporate_actions(today: dt.date, days: int) -> dict[str, list[tuple[str, str]]]:
    """{symbol: [(ex-date, purpose)]} for splits, bonuses, demergers and
    rights in the window — a price across one of these is not comparable."""
    out: dict[str, list[tuple[str, str]]] = defaultdict(list)
    path = INDIA / "Announcements" / "NiftyTotalMarket" / "_demerger_ground_truth.csv"
    for r in M.MF.read_csv(path):
        d = r.get("record_date") or r.get("date") or ""
        if d:
            out[r.get("symbol", "")].append((d, r.get("purpose") or "demerger"))
    return out


_ACTIONS_RX = re.compile(r"split|sub-?division|bonus|demerger|rights|consolidation|capital reduction", re.I)


def price_block(sym: str, announced: str, today: dt.date, actions: dict) -> dict:
    p = T.price_since(sym, announced, today)
    if not p.get("available"):
        return p
    between = [(d, why) for d, why in actions.get(sym, []) if p["before"][0] < d <= p["latest"][0] and _ACTIONS_RX.search(why)]
    ratio = p["latest"][1] / p["before"][1] if p["before"][1] else 1
    if between or ratio < 0.45 or ratio > 2.6:
        p["not_comparable"] = (f"{between[0][1]} on {between[0][0]}" if between
                               else "the price moved by more than a split or demerger would explain away — check for a corporate action")
    return p


def other_disclosures(owner: str, own_symbol: str, n: int = 8) -> list[dict]:
    """Other universe companies where the same acquirer filed a Regulation 29
    disclosure — where else they hold a stake, from the exchange's feed."""
    key = [w for w in _flat(owner).split() if len(w) > 3 and w not in ("limited", "private", "holdings", "investments", "fund", "capital")][:2]
    if not key:
        return []
    best: dict[str, dict] = {}
    for r in M.MF.read_csv(M.MF.SAST):
        if r["symbol"] == own_symbol:
            continue
        flat = _flat(r.get("acquirer", ""))
        if all(f" {w} " in f" {flat} " for w in key):
            if r["symbol"] not in best or r["date"] > best[r["symbol"]]["date"]:
                best[r["symbol"]] = {"symbol": r["symbol"], "company": r.get("company", ""), "acquirer": r["acquirer"],
                                     "pct_after": r.get("pct_after", ""), "date": r["date"]}
    return sorted(best.values(), key=lambda x: x["symbol"])[:n]


def enrich(c: dict, today: dt.date, members: dict[str, str], actions: dict, ai: bool = True, runner=None,
           days: int = M.WINDOW_DAYS, shares: dict[str, float] | None = None) -> None:
    """Everything a reader needs for a company with a change."""
    sym = c["symbol"]
    seat = [ch for ch in c.get("seat_changes", []) if not ch.get("dropped")]
    own = c.get("ownership") if (c.get("ownership") or {}).get("keep") else None
    c["financials"] = T.financials(sym)
    announced = sorted([ch.get("when") or ch.get("announced_on") for ch in seat if ch.get("when") or ch.get("announced_on")]
                       + ([own["announced_on"]] if own and own.get("announced_on") else []))
    c["first_announced"] = announced[0] if announced else ""
    c["price"] = price_block(sym, c["first_announced"], today, actions) if c["first_announced"] else {"available": False}
    for ch in seat:
        ch["outgoing_record"] = outgoing_record(sym, ch)
        ch["incoming_record"] = incoming_record(sym, ch, members)
    names = [n for ch in seat for n in (ch["outgoing"].get("name"), ch["incoming"].get("name")) if n]
    c["call_exchanges"] = []
    if seat:
        c["call_exchanges"] += [{**x, "about": "the seat"} for x in call_exchanges(sym, names, M.CALL_KMP_RX, today)]
    if own:
        c["call_exchanges"] += [{**x, "about": "the ownership"} for x in call_exchanges(sym, [], M.CALL_OWN_RX, today)]
        own["incoming_record"] = owner_record(own.get("incoming_owner") or {}, members)
        own["outgoing_record"] = owner_record(own.get("outgoing_owner") or {}, members)
    scoped = own_in_scope(c)
    if scoped:                                          # the incoming owner, read in depth
        if scoped.get("arriving"):
            scoped["buyer"] = settle_buyer(c, judge_buyer(c, ai, runner))
            name = (scoped.get("incoming_owner") or {}).get("name") or scoped["buyer"].get("incoming_owner", "")
            scoped["buyer_elsewhere"] = other_disclosures(name, sym) if name else []
        else:
            scoped["buyer"], scoped["buyer_elsewhere"] = {"status": "no incoming owner"}, []
        scoped["structure"] = settle_structure(judge_structure(c, ai, runner))            # how it was put together, step by step
        scoped["exchange_events"] = exchange_events(c, today, days, shares)


# ------------------------------------------------------------- rendering

def _v(x) -> str:
    if x is None:
        return "—"
    if isinstance(x, (int, float)):
        return f"{x:,.1f}" if abs(x) < 100 else f"{x:,.0f}"
    return str(x)


def _rupee(x) -> str:
    s = str(x or "").strip()
    return s if re.match(r"(?:₹|rs\.?|inr|`)", s, re.I) else f"₹{s}"


def _short(x, n: int = 70) -> str:
    s = re.sub(r"\s+", " ", str(x or "")).replace("|", "/").strip()
    return s if len(s) <= n else s[:n - 1].rstrip() + "…"


def _cell(x) -> str:
    return re.sub(r"\s+", " ", str(x or "—")).replace("|", "/").strip() or "—"


def table_md(fin: dict) -> list[str]:
    A = ["| | " + " | ".join(fin["years"]) + " |", "|---|" + "---:|" * len(fin["years"])]
    for r in fin["rows"]:
        A.append(f"| {r['metric']} | " + " | ".join(_v(v) for v in r["values"]) + " |")
    return A


def record_md(rec: dict) -> list[str]:
    A = [f"| {rec['from']} → {rec['to']} | At the start | At the end | Change |", "|---|---:|---:|---|"]
    for r in rec["rows"]:
        A.append(f"| {r['metric']} | {_v(r['start'])} | {_v(r['end'])} | {r['change']} |")
    return A


def source_links(rows: list[dict], n: int = 6) -> str:
    out = []
    for r in sorted(rows, key=lambda r: r["date"], reverse=True)[:n]:
        label = f"{r['date']} {_short(r['category'], 34)}"
        out.append(f"[{label}]({r['attachment']})" if r.get("attachment") else label)
    more = f" · +{len(rows) - n} more" if len(rows) > n else ""
    return " · ".join(out) + more


def seat_line(ch: dict) -> tuple[str, str, str, str]:
    o, i = ch["outgoing"], ch["incoming"]
    out = o.get("name") or "— (new seat)"
    if o.get("name"):
        bits = [x for x in (_clean(o.get("reason")), f"last day {o['last_day']}" if _date(o.get("last_day")) else "") if x]
        out += f" ({'; '.join(bits)})" if bits else ""
    inc = i.get("name") or "— not named"
    if i.get("name"):
        bits = [x for x in ("interim" if i.get("interim") else "", _clean(i.get("from_where")),
                            f"from {i['effective']}" if _date(i.get("effective")) else "") if x]
        inc += f" ({'; '.join(bits)})" if bits else ""
    return ch.get("designation") or ch["seat"], out, inc, ch.get("status") or "—"


def render_company(c: dict, verbatim: bool = True) -> list[str]:
    sym = c["symbol"]
    seat = seats_in_scope(c)
    own = own_in_scope(c)
    kinds = ([own["label"]] if own else []) + (["MD / CEO change"] if seat else [])
    A = [f"## {sym} — {c['company']}", "", f"**{' · '.join(kinds)}**", ""]

    # 1 — what is changing
    A += ["### 1. What is changing", ""]
    if own:
        o, i = own["outgoing_owner"], own["incoming_owner"]
        A += [f"**Ownership — {own['label']}.** {own['what_happened']}", "",
              "| | Who | Kind | Stake before | Stake after |", "|---|---|---|---|---|",
              f"| Outgoing | {_cell(o.get('name'))} | {_cell(o.get('kind'))} | {_cell(o.get('stake_before'))} | {_cell(o.get('stake_after'))} |",
              f"| Incoming | {_cell(i.get('name'))} | {_cell(i.get('kind'))} | — | {_cell(i.get('stake_after'))} |", ""]
        A += [f"**Final shareholding:** {final_line(own)}", ""] if final_line(own) else []
        A += [routes_line(own), ""]
        bits = [f"mode: {own['mode']}" if own.get("mode") else "",
                f"price {_rupee(i['price_per_share'])}" if i.get("price_per_share") else "",
                f"deal value {i['deal_value']}" if i.get("deal_value") else "",
                "control changes" if own.get("control_changes") else "control does not change"]
        A += ["- " + " · ".join(b for b in bits if b)]
        oo = own.get("open_offer") or {}
        if oo.get("made"):
            A += [f"- Open offer: price {_cell(oo.get('price'))}, size {_cell(oo.get('size'))}, status {_cell(oo.get('status'))}"]
        if o.get("why"):
            A += [f"- Why the seller is selling, in their words: “{o['why']}”"]
        if own.get("board_or_management_change_with_it"):
            A += [f"- Management changing with it: {own['board_or_management_change_with_it']}"]
        if own.get("structure") or own.get("exchange_events"):
            A += ["", "**How it was structured, and the timeline:**", ""] + structure_block(c, full=True)[2:]
        elif own.get("dates"):
            A += ["- Dates: " + "; ".join(f"{d.get('event', 'event')} {d['date']}" for d in sorted(own["dates"], key=lambda d: d["date"]))]
        if own.get("quote"):
            A += [f"- In the documents: “{own['quote']}”"]
        mv = c["own"].get("shareholding") or {}
        if mv.get("series"):
            A += ["", "**Promoter-and-group holding, quarter by quarter (NSE shareholding register):** "
                  + " → ".join(f"{v}% ({d})" for d, v in mv["series"])]
        s = c["own"].get("sast") or {}
        if s.get("promoter_sold") or s.get("promoter_bought") or s.get("outsiders"):
            A += [f"**Reg 29 disclosures in the window:** promoters sold {s.get('promoter_sold', 0)}% and bought {s.get('promoter_bought', 0)}%"
                  + ("; outside acquirers at 10% or more: " + "; ".join(f"{x['acquirer']} {x['pct_after']}% ({x['date']})" for x in s["outsiders"][:4])
                     if s.get("outsiders") else "") + "."]
        dl = [cl for cl in (c["own"].get("deals") or {}).get("clients", []) if abs(cl.get("net_sold_pct") or 0) >= 1]
        if dl:
            A += ["**Bulk / block deals (net, % of shares outstanding):** "
                  + "; ".join(f"{cl['client'].title()} {'sold' if cl['net_sold_pct'] > 0 else 'bought'} {abs(cl['net_sold_pct'])}%" for cl in dl[:6]) + "."]
        if c["own"]["filings"]:
            A += ["", "*Filings read for the ownership:* " + source_links(c["own"]["filings"])]
        if not own.get("verified"):
            A += ["", "> ⚠ A name or the quote above could not be matched to the documents mechanically — read the filing before relying on it."]
        A += [""]
    if seat:
        A += ["| Seat | Outgoing | Incoming | Status | First said on |", "|---|---|---|---|---|"]
        for ch in seat:
            d, o_, i_, st = seat_line(ch)
            A.append(f"| **{_cell(d)}** | {_cell(o_)} | {_cell(i_)} | {_cell(st)} | {_cell(ch.get('announced_on'))} |")
        A += [""]
        for ch in seat:
            o = ch["outgoing"]
            if o.get("reason_in_their_words"):
                A += [f"- **Why {o.get('name') or 'the holder'} is leaving, in the filing's words:** “{o['reason_in_their_words']}”"
                      + (f" Stays on as: {o['stays_on_as']}." if o.get("stays_on_as") else "")]
            elif o.get("stays_on_as"):
                A += [f"- {o.get('name')} stays on as: {o['stays_on_as']}."]
            if ch.get("quote"):
                A += [f"- In the documents: “{ch['quote']}”"
                      + (" — " + source_links(ch["sources"], 3) if ch.get("sources") else "")]
            if not ch.get("verified"):
                ck = ch.get("checks") or {}
                why = ("the quote is in the documents but does not itself state an appointment or a departure"
                       if ck.get("quote_in_documents") and not ck.get("quote_states_a_change")
                       else "the quote could not be matched word for word to the documents")
                A += [f"  > ⚠ Not fully verified — {why}. Read the filing before relying on it."]
            if ch.get("date_basis"):
                A += [f"  > Date: {ch['date_basis']}."]
        A += ["", f"*All {len(c['seat']['filings'])} filing(s) read for the seats:* " + source_links(c["seat"]["filings"]), ""]

    # 2 — financials
    A += ["### 2. Financials — the last three years", ""]
    fin = c.get("financials") or {}
    if fin.get("available"):
        A += table_md(fin) + ["", f"*Source: {fin['source']}.*", ""]
    else:
        A += ["No statements on file for this company.", ""]
    p = c.get("price") or {}
    if p.get("available"):
        if p.get("not_comparable"):
            A += [f"**Share price since the announcement:** ₹{p['before'][1]:,.2f} ({p['before'][0]}) and ₹{p['latest'][1]:,.2f} "
                  f"({p['latest'][0]}) — not comparable: {p['not_comparable']}.", ""]
        else:
            idx = f"; Nifty 500 {p['index_change_pct']:+.1f}% over the same days" if p.get("index_change_pct") is not None else ""
            A += [f"**Share price since the announcement:** ₹{p['before'][1]:,.2f} on {p['before'][0]} (the close before) → "
                  f"₹{p['latest'][1]:,.2f} on {p['latest'][0]}: **{p['change_pct']:+.1f}%**{idx}. Unadjusted closes from the NSE bhavcopy.", ""]

    # 3 — outgoing
    A += ["### 3. Track record — the outgoing management", ""]
    any3 = False
    if own:
        o = own["outgoing_owner"]
        if o.get("name"):
            any3 = True
            A += [f"**{o['name']}** ({o.get('kind') or 'owner'}) — the outgoing owner. The record of the company under this ownership is the "
                  f"financials above; the promoter holding moved {_cell(o.get('stake_before'))} → {_cell(o.get('stake_after'))}.", ""]
            rec = own.get("outgoing_record") or {}
            if rec.get("available") and rec["financials"].get("available"):
                A += [f"The seller is itself in the universe ({rec['symbol']}); its own last three years:", ""] + table_md(rec["financials"]) + [""]
    for ch in seat:
        rec = ch.get("outgoing_record") or {}
        o = ch["outgoing"]
        if not o.get("name"):
            continue
        any3 = True
        A += [f"**{o['name']}** — {ch.get('designation') or ch['seat']}"
              + ((f", in the seat since at least FY{rec['since_fy']} ({rec['since_basis']})" if rec.get("at_floor")
                  else f", in the seat since FY{rec['since_fy']} per {rec['since_basis']}") if rec.get("since_fy")
                 else ", date of taking the seat not on file") + ".", ""]
        if rec.get("available") and rec.get("context_only"):
            A += [f"When they took the seat is not in the documents or annual reports on file, so no tenure can be drawn. For context "
                  f"only, the company's results over the last {rec['years']} fiscal years:", ""]
            A += record_md(rec) + [""]
        elif rec.get("available"):
            A += [("The company's results over the part of the tenure the reports on file cover" if rec.get("at_floor")
                   else "The company's results while they held the seat (the year before they took it, to the last full year they held it")
                  + ("; the statements on file start later than the tenure" if rec.get("clipped") else "")
                  + (":" if rec.get("at_floor") else "):"), ""]
            A += record_md(rec) + [""]
        else:
            A += [f"*No tenure record: {rec.get('why', 'not determinable')}.*", ""]
        for s in rec.get("elsewhere") or []:
            A += [f"- Also on file: {s['role']} at {s['symbol']} (FY{s['first_fy']}–FY{s['last_fy']}, annual reports)."]
        if rec.get("elsewhere"):
            A += [""]
    if not any3:
        A += ["No outgoing person or owner is named (a new seat, or the documents do not say).", ""]

    # 4 — incoming
    A += ["### 4. Track record — the incoming management", ""]
    any4 = False
    if own:
        i = own["incoming_owner"]
        if i.get("name"):
            any4 = True
            A += [f"**{i['name']}** ({i.get('kind') or 'owner'}) — the incoming owner."
                  + (f" Holding after: {i['stake_after']}." if i.get("stake_after") else ""), ""]
            if (own.get("buyer") or {}).get("status") in ("judged", "cached"):
                A += ["The incoming owner, read in full from the ownership documents:", ""] + owner_analysis(c, full=True)[4:]
            if i.get("who_they_are"):
                A += [f"What the documents say about them: “{i['who_they_are']}”", ""]
            rec = own.get("incoming_record") or {}
            if rec.get("available") and rec["financials"].get("available"):
                A += [f"The buyer is itself in the universe ({rec['symbol']}); its own last three years:", ""] + table_md(rec["financials"]) + [""]
            elif not i.get("who_they_are"):
                A += ["*The documents on file say nothing about the buyer's own record, and it is not a company in the universe.*", ""]
    for ch in seat:
        rec = ch.get("incoming_record") or {}
        if not rec.get("available"):
            continue
        any4 = True
        facts = [x for x in (f"from: {rec['from_where']}" if rec.get("from_where") else "",
                             f"age {rec['age']}" if rec.get("age") else "",
                             f"experience: {rec['experience_years']}" if rec.get("experience_years") else "",
                             f"qualifications: {rec['qualifications']}" if rec.get("qualifications") else "") if x]
        A += [f"**{rec['name']}** — {ch.get('designation') or ch['seat']}" + (" (interim)" if ch["incoming"].get("interim") else "")
              + (". " + "; ".join(facts) if facts else "") + ".", ""]
        if rec.get("profile"):
            A += [f"The filing's own profile: “{rec['profile']}”", ""]
        if rec.get("previous_roles"):
            A += ["| Earlier role | Company | From | To |", "|---|---|---|---|"]
            for pr in rec["previous_roles"][:10]:
                A.append(f"| {_cell(pr['role'])} | {_cell(pr['company'])}{' (' + pr['symbol'] + ')' if pr.get('symbol') else ''} | {_cell(pr['from'])} | {_cell(pr['to'])} |")
            A += [""]
        for r in rec.get("records") or []:
            A += [f"Results of **{r['company']}** while they were {r['role']} there ({r['basis']}):", ""] + record_md(r) + [""]
        if not rec.get("profile") and not rec.get("previous_roles") and not rec.get("records"):
            A += ["*The filings on file give no profile of this person, and the annual reports on file do not show them in an earlier seat.*", ""]
    if not any4:
        A += ["No successor or new owner is named yet.", ""]

    # 5 — calls
    A += ["### 5. On the calls", ""]
    ex = c.get("call_exchanges") or []
    if ex:
        n = sum(len(x["exchanges"]) for x in ex)
        A += [f"{n} passage(s) from {len(ex)} call(s) in the window, oldest first — each question with every answer to it, as the transcript prints it.", ""]
        if verbatim:
            for x in ex:
                A += [f"#### {x['call']} — about {x['about']}", ""]
                for e in x["exchanges"]:
                    A += ["**" + ("Question and answer" if e.get("kind") == "qa" else "From the prepared remarks") + "**", ""]
                    for who, said in e["turns"]:
                        A += [f"> **{who}:** {said}", ">"]
                    A[-1] = ""
        else:
            A += ["| Call | About | Passages |", "|---|---|---:|"] + [f"| {x['call']} | {x['about']} | {len(x['exchanges'])} |" for x in ex]
            A += ["", f"*Every passage in full: [companies/{sym.replace('&', '_')}.md](companies/{sym.replace('&', '_')}.md).*", ""]
    else:
        A += ["Nothing about the change in the calls on file for the window" + ("" if M.call_text(sym) else " (no transcripts on file)") + ".", ""]
    return A


CHIEF_ROLE_RX = re.compile(r"chief\s+executive|\bc\.?e\.?o\b|managing\s+director|\bm\.?d\b|\bcmd\b|country\s+(?:head|manager|president)|"
                           r"\bpresident\b|\bchairman\s*(?:and|&)\s*managing", re.I)


def _link(sym: str) -> str:
    return f"companies/{sym.replace('&', '_')}.md"


def _detail(sym: str) -> str:
    """' · [full detail](…)' where the report has a file per company; '' where it has none (the multi-year report)."""
    return f" · [full detail]({_link(sym)})" if LINKS else ""


def _event_date(ch: dict) -> str:
    d = _date(ch["incoming"].get("effective")) or _date(ch["outgoing"].get("last_day")) or _date(ch.get("when")) or _date(ch.get("announced_on"))
    return d.isoformat() if d else ""


def analysed_changes(c: dict) -> list[dict]:
    """The MD / CEO changes whose incoming person is analysed: a named
    successor who has not since been replaced in the same seat (an interim
    holder who has already handed over is in the list, not analysed)."""
    seat = seats_in_scope(c)
    gone = {M.norm_name(x["outgoing"].get("name", "")) for x in seat if x["outgoing"].get("name")}
    out, seen = [], set()
    for ch in sorted(seat, key=_event_date):
        n = M.norm_name(ch["incoming"].get("name", ""))
        if not n or n in gone or n in seen:
            continue
        seen.add(n)
        out.append(ch)
    return out


def fin_line(fin: dict) -> str:
    """The company in one line: the latest year's revenue, margin, profit and return."""
    if not (fin or {}).get("available"):
        return "no statements on file"
    row = {r["metric"]: r["values"] for r in fin["rows"]}
    yr = fin["years"][-1]
    def last(prefix):
        k = next((m for m in row if m.startswith(prefix)), None)
        return row[k][-1] if k and row[k] else None
    rev_name = "revenue" if fin.get("lender") else "sales"
    rev, g = last("Sales (") if not fin.get("lender") else last("Revenue ("), last("Sales growth") if not fin.get("lender") else last("Revenue growth")
    op, pat, pg, roce, roe = last("Operating profit margin") or last("Financing profit margin"), last("PAT ("), last("PAT growth"), last("ROCE"), last("ROE")
    bits = [f"{rev_name} ₹{_v(rev)} cr" + (f" ({g:+.1f}%)" if g is not None else "") if rev is not None else "",
            f"operating margin {op}%" if op is not None and not fin.get("lender") else "",
            f"PAT ₹{_v(pat)} cr" + (f" ({pg:+.1f}%)" if pg is not None else "") if pat is not None else "",
            f"ROCE {_v(roce)}%" if roce is not None else (f"ROE {roe}%" if roe is not None else "")]
    return f"{yr}: " + ", ".join(b for b in bits if b)


def record_line(rec: dict) -> str:
    """A tenure record in one line."""
    if not (rec or {}).get("available"):
        return ""
    row = {r["metric"]: r for r in rec["rows"]}
    def pick(prefix):
        return next((v for k, v in row.items() if k.startswith(prefix)), None)
    rev, pat, roce, roe = pick("Sales (") or pick("Revenue ("), pick("PAT ("), pick("ROCE"), pick("ROE")
    bits = []
    if rev and rev["change"] not in ("—", ""):
        bits.append(("sales " if "Sales" in rev["metric"] else "revenue ") + rev["change"].replace(" over ", " for "))
    if pat and pat["change"] not in ("—", ""):
        bits.append("PAT " + pat["change"].split(" over ")[0])
    r = roce if roce and roce["start"] is not None and roce["end"] is not None else roe
    if r and r["start"] is not None and r["end"] is not None:
        bits.append(f"{r['metric'].split(' ')[0]} {_v(r['start'])}% → {_v(r['end'])}%")
    return f"{rec['from']} → {rec['to']}: " + "; ".join(bits) if bits else ""


def led_before(rec: dict) -> str:
    """Whether the filing's profile shows the person has run a company before."""
    roles = [p for p in rec.get("previous_roles") or [] if CHIEF_ROLE_RX.search(p.get("role") or "") and not LOWER_ROLE_RX.search(p.get("role") or "")]
    seats = [s for s in rec.get("seats_on_file") or [] if CHIEF_ROLE_RX.search(s.get("role") or "")]
    if roles:
        return "yes — " + "; ".join(f"{p['role']}, {p['company']}" for p in roles[:2])
    if seats:
        return "yes — " + "; ".join(f"{s['role']} at {s['symbol']} (FY{s['first_fy']}–FY{s['last_fy']}, annual reports)" for s in seats[:2])
    if rec.get("previous_roles") or rec.get("profile"):
        return "not shown — the profile lists no earlier chief-executive seat"
    return "not known — the filings give no profile"


def _pct_of(s: str) -> float | None:
    m = re.search(r"(\d{1,3}(?:\.\d+)?)\s*%", str(s or ""))
    return float(m.group(1)) if m else None


# procedure, not substance: notices, publications, deadlines, applications, restated quarter-ends
STEP_NOISE_RX = re.compile(
    r"newspaper|published|publication|corrigendum|draft letter of offer|last date|identified date|advertisement|relevant date|"
    r"dispatch|daily|quarter-end|register show|shareholding register|results? (?:were )?filed|schedule of activities|notice (?:was )?(?:filed|issued|dated)|"
    r"egm notice|postal ballot notice|applied to|application (?:was )?(?:made|filed)|cut-off date|record date for", re.I)
STEP_KEY_RX = re.compile(
    r"agreement|signed|executed|public announcement|approv|sanction|allot|transferr|acquir|sold\b|\bsale\b|purchas|"
    r"open offer (?:opens|opened|closes|closed)|offer (?:opens|closes)|tendering period|\bresult\b|complet|control|classif|"
    r"effective|terminat|nominee|withdr|\border\b|nclt|observation letter|no objection|block deal|bulk deal|tranche|converted|warrants", re.I)


def _hold(s: str) -> str:
    """A holding as a bare percentage ('Nil (0.00%)' → '0%', '60.00% (929,134,820 shares)' → '60%'); '—' when none is stated."""
    s = str(s or "")
    v = _pct_of(s)
    if v is None:
        return "0%" if re.match(r"\s*nil\b", s, re.I) else "—"
    return f"{v:g}%"


STEP_STRONG_RX = re.compile(r"agreement (?:was )?(?:executed|signed|entered)|\bsigned\b|\bexecuted\b|public announcement of|open offer (?:opens|opened|closes|closed)|"
                            r"offer (?:opens|closes)|complet|classif|became (?:the |its )?promoter|acquired control|effective|\bnclt\b|sanction|"
                            r"last of the|all (?:required )?(?:statutory )?approvals", re.I)
MAX_STEPS = 14


def _who(s: str) -> str:
    """Who controls, for comparison: the name without what follows a comma or 'as promoter'."""
    return re.split(r"[,;(]| as ", (s or "").lower())[0].strip()[:40]


def key_steps(timeline: list[dict], limit: int = MAX_STEPS) -> list[dict]:
    """The steps of a timeline that matter to who owns the company: shares
    moving, a holding changing, control passing, and the agreement,
    approval and open-offer milestones — without the notices, publications
    and deadlines around them. A long deal is cut further, to the steps
    that move something and the firm milestones."""
    out, last = [], None
    for r in timeline:
        holds = (_hold(r.get("incoming_owner_holds")), _hold(r.get("outgoing_owner_holds")), _hold(r.get("promoter_group_holds")), _who(r.get("who_controls")))
        changed = last is not None and (any(a != b and a != "—" for a, b in zip(holds[:3], last[:3])) or bool(holds[3] and holds[3] != last[3]))
        noise = bool(STEP_NOISE_RX.search(r["event"]))
        moved = bool(r.get("moved")) and not re.match(r"\s*none\b", r["moved"], re.I)
        why = "moved" if moved else "changed" if (changed and not noise) else "key" if (STEP_KEY_RX.search(r["event"]) and not noise) else ""
        if why:
            out.append((why, r))
        if any(h != "—" for h in holds[:3]) or holds[3]:
            last = tuple(h if h != "—" else (last[k] if last else "—") for k, h in enumerate(holds[:3])) + (holds[3] or (last[3] if last else ""),)
    if len(out) > limit:
        out = [(w, r) for w, r in out if w != "key" or STEP_STRONG_RX.search(r["event"])]
    return [r for _, r in out]


def _fit(text, n: int) -> str:
    """Text that fits about `n` characters WITHOUT being cut mid-sentence:
    whole when it fits; otherwise the complete sentences that fit; and only
    when the first sentence alone is too long, that sentence cut at a word
    with an ellipsis. Nothing in the report is chopped in the middle of a
    word or a number."""
    s = re.sub(r"\s+", " ", str(text or "")).replace("|", "/").strip()
    if len(s) <= n:
        return s
    ends = [m.end() for m in re.finditer(r"[.;!?](?=\s|$)", s[:n + 1])]
    ends = [e for e in ends if e >= n * 0.45]
    if ends:
        return s[:ends[-1]].rstrip(" ;")
    cut = s.rfind(" ", 0, n)
    return (s[:cut] if cut > n * 0.5 else s[:n]).rstrip(" ,;:(") + "…"


def _amount(s: str) -> str:
    """A price or value as the documents' bare figure: 'INR 280 per equity share (Subscription Price)' → '₹280'."""
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    m = re.search(r"(?:₹|`|\bINR\b|\bRs\.?)\s*([\d,]+(?:\.\d+)?)(\s*(?:crore|cr\b|lakh|million|billion|mn|bn))?", s, re.I)
    if m:
        return f"₹{m.group(1)}" + (m.group(2).lower().replace("cr", "crore").replace("crorecrore", "crore") if m.group(2) and "crore" not in m.group(2).lower()
                                    else (m.group(2) or ""))
    return _fit(s, 40) if s else "—"


def _shares(s: str) -> str:
    """A share count as the bare number: '929,134,820 Equity Shares allotted (against…)' → '929,134,820'."""
    m = re.search(r"\d{1,3}(?:,\d{2,3})+|\d{5,}", str(s or ""))
    return m.group(0) if m else (_fit(s, 30) if _clean(s) else "—")


def _moved(s: str) -> str:
    """What changed hands on a date, short: '929,134,820 shares (60.00%)'."""
    s = _clean(s)
    if not s or re.match(r"none\b|nil\b", s, re.I):
        return "—"
    n, pc = re.search(r"\d{1,3}(?:,\d{2,3})+|\d{5,}", s), _pct_of(s)
    if n and pc is not None:
        return f"{n.group(0)} shares ({pc:g}%)"
    if n:
        return f"{n.group(0)} shares"
    return f"{pc:g}% of the capital" if pc is not None else _fit(s, 60)


def owner_name(o: dict, fallback: str = "—") -> str:
    """An owner for a table cell: the ultimate owner first, the vehicle after
    it — 'Blackstone (BCP Topco VII Pte. Ltd.)' — or whichever is known."""
    u, n = _clean(o.get("ultimate_owner")), _fit(re.split(r"\s*[;(]|, with |\balong with\b| together with ", _clean(o.get("name")))[0], 70)
    if u and n and _flat(u) not in _flat(n) and _flat(n) not in _flat(u):
        return f"{u} ({n})"
    return u or n or fallback


def timeline_rows(c: dict, full: bool = False) -> list[dict]:
    """The rows of one company's timeline, oldest first: the documents' dated
    steps ('src': 'doc') and the exchange's own record of the same change
    ('exchange'), each with the share price beside it ('px': the close, the
    move on the day, the move since the previous row — {} when the price
    files do not cover the date)."""
    o = c["ownership"]
    steps = (o.get("structure") or {}).get("timeline") or []
    rows = [{**r, "src": "doc"} for r in (steps if full else key_steps(steps))]
    if not rows:                                         # no step-by-step reading: the dates the ownership reading gave
        rows = [{"date": d["date"], "event": d.get("event", "event"), "src": "doc"} for d in o.get("dates") or []]
    rows += [{**r, "src": "exchange"} for r in o.get("exchange_events") or []]
    rows.sort(key=lambda r: (r["date"], r["src"] != "doc"))
    for r, px in zip(rows, T.step_prices(c["symbol"], [r["date"] for r in rows])):
        r["px"] = px
    return rows


def _pct(v: float | None) -> str:
    return "—" if v is None else f"{v:+.1f}%".replace("-", "−")


def _px_cell(px: dict) -> str:
    """The close on the date; the next session's, and which, when the market was shut that day."""
    if not px:
        return "—"
    return f"₹{px['close']:,.2f}" + (f" (next session, {px['session']})" if px.get("shifted") else "")


def _move_cell(px: dict, key: str) -> str:
    if not px or px.get(key) is None:
        return "—"
    return _pct(px[key]) + ("†" if px.get("breaks") else "")


def price_notes(c: dict, rows: list[dict]) -> list[str]:
    """Under a timeline: the share price from before its first step to the
    latest close, beside the index, and whatever the moves allow for."""
    priced = [r for r in rows if r.get("px")]
    if not priced:
        return ["*Share price: the exchange's price files on hand do not cover these dates.*", ""]
    A = []
    upto = (c.get("listing") or {}).get("as_of") or dt.date.today().isoformat()
    span = T.price_span(c["symbol"], priced[0]["date"], upto)
    if span:
        A.append(f"**Share price over the change:** ₹{span['from'][1]:,.2f} on {span['from'][0]}, the last close before the first step → "
                 f"₹{span['to'][1]:,.2f} on {span['to'][0]}: **{_pct(span['change_pct'])}**"
                 + (f" (Nifty 500 {_pct(span['index_change_pct'])} over the same days)" if span.get("index_change_pct") is not None else "") + "."
                 + ("†" if span.get("breaks") else ""))
    adjusted = sorted({n for r in priced for n in r["px"].get("adjusted") or []} | set((span or {}).get("adjusted") or []))
    breaks = sorted({n for r in priced for n in r["px"].get("breaks") or []} | set((span or {}).get("breaks") or []))
    if adjusted:
        A.append(f"*The moves allow for: {'; '.join(adjusted)}. The prices shown are the closes as they traded on each date.*")
    if breaks:
        A.append(f"*† {'; '.join(breaks)} fell between these two prices: they are not directly comparable.*")
    return [x for a in A for x in (a, "")]


def structure_block(c: dict, full: bool = False) -> list[str]:
    """How one change of ownership was put together: what happened, the
    legs, then ONE timeline — the documents' dated steps and, in italics,
    the exchange's own record of the same change (register, Reg 29, deals)
    — with what each step did to the holdings. Table cells hold short
    values; anything longer is a sentence under the table."""
    o = c["ownership"]
    st = o.get("structure") or {}
    A = [f"#### {c['symbol']} — {c['company']}", ""]
    if o.get("what_happened"):
        A += [f"**What is happening:** {o['what_happened']}", ""]
    A += [f"- **Leaving as promoter:** {owners_cell(o.get('leaving') or [], 'nobody', leaving=True)}",
          f"- **Staying as promoter:** {owners_cell(o.get('staying') or [], 'nobody')}",
          f"- **Arriving as promoter:** {owners_cell(o.get('arriving') or [], 'nobody')}",
          f"- **Control:** {o.get('control_before') or 'not stated'} → {o.get('control_after') or 'not stated'}", ""]
    if o.get("verified") is False:
        A += ["> ⚠ Not fully verified: a name or the quote of this reading was not found in the text of the filings read — it rests on the "
              "exchange's registers. Read the filings before relying on it.", ""]
    if final_line(o):
        A += [f"**Final shareholding:** {final_line(o)}", ""]
    A += [routes_line(o), ""]
    if returns_line(c):
        A += [returns_line(c), ""]
    if small_note(o):
        A += [f"> {small_note(o)}", ""]
    if st.get("structure"):
        A += [f"**How it was structured:** {st['structure']}", ""]
    else:
        A += ["*The step-by-step reading of the structure was not run for this company; the dates below are from the ownership reading and the exchange.*", ""]
    if st.get("legs"):
        A += ["| Leg | From | To | Shares | % of capital | Price | Value | Status |", "|---|---|---|---:|---:|---:|---:|---|"]
        waits = []
        for k, g in enumerate(st["legs"], 1):
            pending = "pending" in (g.get("status") or "")
            if pending and g.get("waits_on") and g["waits_on"].lower() != "none":
                waits.append(f"{g['leg']} ({_fit(g['to'] or '', 60)}): waits on {_fit(g['waits_on'], 160)}")
            A.append(f"| {g['leg']} | {_fit(g['from'] or '—', 70)} | {_fit(g['to'] or '—', 70)} | {_shares(g['shares'])} | {_hold(g['pct_of_capital'])} | "
                     f"{_amount(g['price'])} | {_amount(g['value']) if _clean(g['value']) else '—'} | {g.get('status') or '—'} |")
        A += [""]
        if waits:
            A += ["*Still pending:* " + "; ".join(waits) + ".", ""]
    steps = st.get("timeline") or []
    rows = timeline_rows(c, full)
    if rows:
        A += ["| Date | What happened | Shares moved | Deal price | Share price (NSE close) | Move on the day | Move since the previous step | "
              "Incoming owner holds | Earlier promoter holds | Promoter group in total | Source |",
              "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|"]
        ctrl = ""
        for r in rows:
            px = f"{_px_cell(r['px'])} | {_move_cell(r['px'], 'day_pct')} | {_move_cell(r['px'], 'since_prev_pct')}"
            if r["src"] == "doc":
                who = r.get("who_controls") or ""
                ev = _fit(r["event"], 240) + (f" **Control: {_fit(who, 70)}.**" if who and (full or _who(who) != ctrl) else "")
                ctrl = _who(who) or ctrl
                A.append(f"| {r['date']} | {ev} | {_moved(r.get('moved'))} | {_amount(r.get('price')) if _clean(r.get('price')) else '—'} | {px} | "
                         f"{_hold(r.get('incoming_owner_holds'))} | {_hold(r.get('outgoing_owner_holds'))} | {_hold(r.get('promoter_group_holds'))} | "
                         f"{_fit(r.get('source') or 'filings', 70)} |")
            else:
                A.append(f"| {r['date']} | *{_fit(r['event'], 200)}*" + (f" *— holds {r['holder_after']} after*" if r.get("holder_after") else "")
                         + f" | {_moved(r.get('moved'))} | {_amount(r['price']) if r.get('price') else '—'} | {px} | — | — | "
                         f"{('**' + r['promoter_group_holds'] + '**') if r.get('promoter_group_holds') else '—'} | *{r['kind']}* |")
        n_doc = len([r for r in rows if r["src"] == "doc"])
        if not full and len(steps) > n_doc:
            A += ["", f"*{len(steps) - n_doc} other dated steps (notices, publications, deadlines, intermediate approvals) are left out here"
                      + (f"; the complete timeline is in [{c['symbol']}]({_link(c['symbol'])}).*" if LINKS else "; every step is in `_ownership_timelines.csv`.*")]
        A += [""] + price_notes(c, rows)
    if st.get("before") or st.get("after"):
        A += [f"**Before:** {st.get('before') or 'not stated'}", "", f"**After:** {st.get('after') or 'not stated'}", ""]
    if st.get("still_to_come") and st["still_to_come"].lower() != "none":
        A += [f"**Still to come:** {st['still_to_come']}", ""]
    return A


def announced_day(c: dict) -> str:
    """The day the change was first shown: the reading's own date, else the first dated step of its timeline."""
    o = c["ownership"]
    if _date(o.get("announced_on")):
        return o["announced_on"][:10]
    steps = sorted(r["date"] for r in (o.get("structure") or {}).get("timeline") or [] if _date(r.get("date")))
    return steps[0] if steps else ""


def returns_of(c: dict) -> dict:
    """The share price at the announcement, the present price and the return between them ({} when it cannot be had)."""
    day = announced_day(c)
    upto = (c.get("listing") or {}).get("as_of") or dt.date.today().isoformat()
    return T.returns_since(c["symbol"], day, upto) if day else {}


def _then_cell(r: dict) -> str:
    """The price at the announcement as it traded, and in today's shares when a split or bonus came after."""
    if not r:
        return "—"
    s = f"₹{r['then'][1]:,.2f} ({r['then'][0]})"
    return s + (f"; ₹{r['then_today']:,.2f} in today's shares" if abs(r["then_today"] - r["then"][1]) > 0.005 else "")


def _return_cell(r: dict) -> str:
    if not r:
        return "—"
    mark = "†" if r.get("breaks") else ""
    if r.get("cagr_pct") is None:
        return f"{_pct(r['total_pct'])}{mark} in {max(1, round(r['years'] * 12))} months (under a year: not annualised)"
    return f"**{_pct(r['cagr_pct'])} a year**{mark} ({_pct(r['total_pct'])} in {r['years']:.1f} years)"


def returns_line(c: dict) -> str:
    """The explanation's sentence: then, now, the return and the index beside it."""
    r = returns_of(c)
    if not r:
        return ""
    s = (f"**Share price since the announcement:** {_then_cell(r)} → ₹{r['now'][1]:,.2f} on {r['now'][0]}: {_return_cell(r)}")
    if r.get("index_total_pct") is not None:
        s += (f"; Nifty 500 {_pct(r['index_cagr_pct'])} a year ({_pct(r['index_total_pct'])})" if r.get("index_cagr_pct") is not None
              else f"; Nifty 500 {_pct(r['index_total_pct'])} over the same days")
    s += ". Price only, dividends not included."
    if r.get("adjusted"):
        s += f" Allows for: {'; '.join(r['adjusted'])}."
    if r.get("breaks"):
        s += f" † {'; '.join(r['breaks'])} fell in between: the two prices are not directly comparable."
    return s


def returns_table(own: list[dict]) -> list[str]:
    """Every change with a price on both days, best annual return first; the changes under a year old after them."""
    rows = [(c, returns_of(c)) for c in own]
    rows = [(c, r) for c, r in rows if r]
    rows.sort(key=lambda x: (x[1].get("cagr_pct") is None, -(x[1]["cagr_pct"] if x[1].get("cagr_pct") is not None else x[1]["total_pct"])))
    A = ["| Company | Kind of change | Announced | Share price at announcement | Present share price | Return till today | CAGR | Nifty 500 CAGR | "
         "CAGR over the index | How the change happened |",
         "|---|---|---|---:|---:|---:|---:|---:|---:|---|"]
    for c, r in rows:
        o = c["ownership"]
        mark = "†" if r.get("breaks") else ""
        cagr, idx = r.get("cagr_pct"), r.get("index_cagr_pct")
        A.append(f"| **{c['symbol']}** — {c['company']} | {o.get('kind') or o['label']} | {announced_day(c)} | {_then_cell(r)} | ₹{r['now'][1]:,.2f} | "
                 f"{_pct(r['total_pct'])}{mark} | {('**' + _pct(cagr) + '**' + mark) if cagr is not None else 'under a year'} | "
                 f"{_pct(idx) if idx is not None else (_pct(r['index_total_pct']) + ' (total)' if r.get('index_total_pct') is not None else '—')} | "
                 f"{(format(cagr - idx, '+.1f').replace('-', '−') + ' pts') if cagr is not None and idx is not None else '—'} | {way_cell(o)} |")
    return A


# The way a change of promoters happened — one per change, so like ones can sit together. In display order.
WAYS = ("Share purchase from the promoter", "Preferential issue", "Open offer / market purchases", "Parent company acquired",
        "Merger / scheme", "Insolvency resolution", "Family transfer", "Rights issue",
        "Promoter sold on the market", "Promoter sold in a private sale", "Reclassified as public", "Other / not stated")
_WAY_ROUTES = {"Share purchase from the promoter": {"share purchase from the earlier promoter"},
               "Preferential issue": {"preferential issue of new shares", "conversion of warrants or convertibles"},
               "Open offer / market purchases": {"open offer to public shareholders", "block or bulk deal on the exchange"},
               "Parent company acquired": {"acquisition of the parent company (indirect)"},
               "Merger / scheme": {"merger or scheme of arrangement"}, "Insolvency resolution": {"insolvency resolution plan"},
               "Family transfer": {"gift, inheritance or family settlement"}, "Rights issue": {"rights issue"},
               "Promoter sold on the market": {"market sale or offer for sale by the promoter", "block or bulk deal on the exchange"},
               "Promoter sold in a private sale": {"share purchase from the earlier promoter"},
               "Reclassified as public": {"reclassification of promoters as public"}}


def change_way(o: dict) -> str:
    """The one way a change happened, from every route the reading found.
    What decides control comes first: an insolvency plan, a merger, the
    parent being bought; then, where a new owner arrives, new shares issued
    to it before shares bought from the promoter, and those before an open
    offer or market purchases on their own. Where nobody arrives, how the
    promoter left: a sale on the market, a private sale, or reclassification
    alone."""
    r = set(o.get("routes") or [])
    for way in ("Insolvency resolution", "Merger / scheme", "Parent company acquired"):
        if r & _WAY_ROUTES[way]:
            return way
    if o.get("arriving"):
        order = ("Preferential issue", "Share purchase from the promoter", "Open offer / market purchases", "Family transfer", "Rights issue")
    else:
        order = ("Promoter sold on the market", "Promoter sold in a private sale", "Family transfer", "Reclassified as public")
    return next((w for w in order if r & _WAY_ROUTES[w]), "Other / not stated")


def way_cell(o: dict) -> str:
    """The way, in bold, with the other routes used beside it."""
    way = change_way(o)
    rest = [ROUTE_NAME[x] for x in o.get("routes") or [] if x not in _WAY_ROUTES.get(way, set())]
    return f"**{way}**" + (f" (with {', '.join(rest)})" if rest else "")


def by_way(own: list[dict]) -> list[dict]:
    """The changes grouped by the way they happened, in WAYS order; the order within a group kept."""
    return sorted(own, key=lambda c: WAYS.index(change_way(c["ownership"])))


def _till_today(r: dict) -> str:
    """The share's total move from the announcement to today, and over how long."""
    if not r:
        return "—"
    span = f"{r['years']:.1f} years" if r["years"] >= 1 else f"{max(1, round(r['years'] * 12))} months"
    return f"**{_pct(r['total_pct'])}**{'†' if r.get('breaks') else ''} in {span}"


def _cagr_cell(r: dict) -> str:
    if not r:
        return "—"
    return "under a year" if r.get("cagr_pct") is None else f"{_pct(r['cagr_pct'])} a year{'†' if r.get('breaks') else ''}"


def ownership_list(own: list[dict]) -> list[str]:
    """Section 1's table: one short row per company — the kind of change,
    the outgoing promoter and what it holds at the end, the new promoter and
    what it holds at the end (each by its ultimate owner, the vehicle in
    brackets), who stays, the promoter group in the exchange's register,
    where it stands, the share price then and now, the return till today,
    and — beside it — the way the change happened. Rows are grouped by that
    way: every preferential issue together, every insolvency together."""
    A = ["| Company | Kind of change | Outgoing promoter | Outgoing promoter's final holding | New promoter | New promoter's final holding | "
         "Staying promoter | Promoter group (NSE register) | Status | Share price at announcement | Present share price | "
         "Return till today | CAGR | How the change happened |",
         "|---|---|---|---|---|---|---|---|---|---:|---:|---:|---:|---|"]
    for c in by_way(own):
        o = c["ownership"]
        mv = c["own"].get("shareholding") or {}
        hold = f"{mv['base'][1]}% → {mv['latest'][1]}%" if mv.get("base") else "—"
        kind = (o.get("kind") or o["label"]) + (f" — **small holding: the leaving promoter held {o['leaving_pct']:g}%**" if o.get("small_exit") else "")
        names = owners_names
        ret = returns_of(c)
        out_name, out_final = names(o.get("leaving") or []), final_cell(o, "outgoing")
        before = _clean(o.get("control_before"))
        if out_name == "nobody" and o["verdict"] == "promoter_exit" and not o.get("arriving"):
            # the registers show a promoter gone, but the filings read do not name it: say so, with the register's own figure
            known = before and not re.search(r"no promoter|not stated|not named", before, re.I)
            out_name = (_fit(before, 70) if known else "the earlier promoter") + " (not named in the filings read)"
            if mv.get("latest") and mv["latest"][1] == 0:
                out_final = "**0%** (NSE register)"
        status = ((f"in progress when last read ({o['status_as_of']})" if o.get("status_as_of") and o.get("status") == "in progress"
                   else f"{o.get('status') or 'completed'}") + (f", first shown {_cell(o['announced_on'])}" if o.get("announced_on") else "")
                  + (" ⚠ names not matched in the filings read" if o.get("verified") is False else ""))
        A.append(f"| **{c['symbol']}** — {c['company']} | {kind} | {out_name} | {out_final} | "
                 f"{names(o.get('arriving') or [])} | {final_cell(o, 'incoming')} | {staying_cell(o)} | {hold} | {status} | "
                 f"{_then_cell(ret)} | {('₹' + format(ret['now'][1], ',.2f')) if ret else '—'} | {_till_today(ret)} | {_cagr_cell(ret)} | {way_cell(o)} |")
    return A


def returns_by_way(own: list[dict]) -> list[str]:
    """How the share did after each kind of change: per way, the number of changes, the median return till today and the
    median CAGR beside the index's. A median, not an average: one stock that rose fifty-fold would carry an average."""
    import statistics as st
    rows = []
    for way in WAYS:
        rs = [returns_of(c) for c in own if change_way(c["ownership"]) == way]
        rs = [r for r in rs if r]
        if not rs:
            continue
        cg = [r for r in rs if r.get("cagr_pct") is not None]
        over = [r["cagr_pct"] - r["index_cagr_pct"] for r in cg if r.get("index_cagr_pct") is not None]
        rows.append(f"| **{way}** | {len(rs)} | {_pct(round(st.median(r['total_pct'] for r in rs), 1))} | "
                    f"{(_pct(round(st.median(r['cagr_pct'] for r in cg), 1)) + ' a year') if cg else '—'} ({len(cg)} of a year or more) | "
                    f"{(format(round(st.median(over), 1), '+.1f').replace('-', '−') + ' pts') if over else '—'} | "
                    f"{sum(1 for r in cg if r.get('index_cagr_pct') is not None and r['cagr_pct'] > r['index_cagr_pct'])} of {len(over)} |")
    if not rows:
        return []
    return ["| How the change happened | Changes priced | Median return till today | Median CAGR | Median CAGR over the Nifty 500 | Beat the index |",
            "|---|---:|---:|---:|---:|---:|"] + rows


def same_owner_list(same: list[dict]) -> list[str]:
    """Holdings that moved between two vehicles of the SAME owner: read, looked through, and not an ownership change."""
    A = ["| Company | The owner on both sides | From | To | Promoter holding (NSE register) | What moved |", "|---|---|---|---|---|---|"]
    for c in same:
        o = c["ownership"]
        mv = c["own"].get("shareholding") or {}
        hold = f"{mv['base'][1]}% → {mv['latest'][1]}%" if mv.get("base") else "—"
        who = (_clean(o["incoming_owner"].get("ultimate_owner")) or _clean(o["outgoing_owner"].get("ultimate_owner"))
               or owners_names((o.get("staying") or [])[:1], "") or _fit(o.get("control_after") or "", 60) or "the same owner")
        A.append(f"| **{c['symbol']}** — {c['company']} | {who} | {_fit(o['outgoing_owner'].get('name') or '—', 90)} | "
                 f"{_fit(o['incoming_owner'].get('name') or '—', 90)} | {hold} | {_fit(o.get('what_happened'), 320)} |")
    return A


OWNER_FIT = {"Who they are": 520, "Who controls them": 320, "Size": 360, "Their record": 520, "Why they are buying": 480,
             "What they plan for the company": 480, "Board and management changing with it": 480, "Stake and price": 480,
             "How it is paid for": 320, "Approvals": 420, "Concerns the documents disclose": 420, "What the documents do not say": 360}


def owner_analysis(c: dict, full: bool = False) -> list[str]:
    """Section 2: the incoming owner of one company — each point a short,
    complete line. `full` (the company's own file) prints the reading
    whole, whatever its length."""
    o = c["ownership"]
    b = o.get("buyer") or {}
    inc, out = o.get("incoming_owner") or {}, o.get("outgoing_owner") or {}
    name = _clean(b.get("incoming_owner")) or owner_name(inc, "no single incoming owner")
    name = _fit(re.split(r"\s+[—–]\s+|\(CIN", name)[0], 90)
    ult = _clean(b.get("ultimate_owner")) or _clean(inc.get("ultimate_owner"))
    A = [f"### {c['symbol']} — {c['company']}", ""]
    if not o.get("arriving"):
        A += [f"**No new owner arrives** · {o['label']}", "",
              f"- **Leaving as promoter:** {owners_cell(o.get('leaving') or [], 'nobody', leaving=True)}",
              f"- **Staying as promoter:** {owners_cell(o.get('staying') or [], 'nobody')}",
              f"- **Control after:** {o.get('control_after') or 'not stated'}"]
        if small_note(o):
            A.append(f"- {small_note(o)}")
        why = next((x["why"] for x in o.get("leaving") or [] if x.get("why")), "")
        if why:
            A.append(f"- **Why they are leaving:** {why}")
        A += ["", f"*The company:* {fin_line(c.get('financials') or {})}.",
              f"*Documents:* {source_links(c['own']['filings'], 3) or 'exchange registers'}{_detail(c['symbol'])}", ""]
        return A
    role = "Incoming co-promoter" if o["verdict"] == "new_co_promoter" else "Incoming owner"
    A += [f"**{role}: {name}**" + (f" · ultimately {ult}" if ult and _flat(ult) not in _flat(name) else "") + f" · {o['label']} · {o.get('status', 'completed')}", ""]
    if o.get("staying"):
        A.append(f"- **Beside them, staying as promoter:** {owners_cell(o['staying'])}")
    if o.get("control_after"):
        A.append(f"- **Control after:** {o['control_after']}")

    def line(label: str, val: str) -> None:
        if val:
            A.append(f"- **{label}:** {val if full else _fit(val, OWNER_FIT.get(label, 420))}")
    line("Who they are", b.get("who_they_are") or inc.get("who_they_are", ""))
    line("Who controls them", b.get("who_controls_them", ""))
    line("Kind of owner", b.get("kind") or inc.get("kind", ""))
    line("Size", b.get("size", ""))
    fin = [f for f in b.get("financials") or [] if any(f.get(k) for k in ("revenue", "profit", "net_worth"))]
    if fin:
        A += ["", "| The owner's own numbers, as the documents give them | Revenue | Profit | Net worth |", "|---|---:|---:|---:|"]
        A += [f"| {_fit(f['year'], 60)} | {_fit(f['revenue'] or '—', 60)} | {_fit(f['profit'] or '—', 60)} | {_fit(f['net_worth'] or '—', 60)} |" for f in fin]
        A += [""]
    held = b.get("other_holdings") or []
    line("What else they own", "; ".join(held if full else [_fit(x, 80) for x in held[:6]]))
    line("Their record", b.get("record", ""))
    line("Why they are buying", b.get("why_they_are_buying", ""))
    line("What they plan for the company", b.get("plans_for_the_company", ""))
    line("Board and management changing with it", b.get("board_and_management") or o.get("board_or_management_change_with_it", ""))
    line("Stake and price", b.get("stake_and_price") or "; ".join(x for x in (
        f"stake after {inc['stake_after']}" if inc.get("stake_after") else "", f"price {_rupee(inc['price_per_share'])}" if inc.get("price_per_share") else "",
        inc.get("deal_value", "")) if x))
    line("How it is paid for", b.get("funding", ""))
    line("Approvals", b.get("approvals", ""))
    line("Concerns the documents disclose", b.get("disclosed_concerns", ""))
    line("What the documents do not say", b.get("not_in_the_documents", ""))
    if b.get("quote"):
        q = b["quote"].strip("“”\"' ")
        A.append(f"- **In the documents:** “{q if full else _fit(q, 360)}”" + ("" if b.get("verified") else " *(not matched word for word)*"))
    rec = o.get("incoming_record") or {}
    if rec.get("available") and (rec.get("financials") or {}).get("available"):
        A += ["", f"The incoming owner is itself in the universe ({rec['symbol']}) — its last three years:", ""] + table_md(rec["financials"]) + [""]
    if o.get("buyer_elsewhere"):
        A.append("- **Other companies in the universe where the exchange shows them disclosing a stake:** "
                 + "; ".join(f"{x['symbol']} ({x['pct_after']}% after, {x['date']})" for x in o["buyer_elsewhere"]))
    if o.get("leaving"):
        A += ["", f"*Leaving:* {owners_cell(o['leaving'])}" + (f" — {out['kind']}" if out.get("kind") else "")
              + (f". Why: {_fit(out['why'], 320)}" if out.get("why") else ".")]
    else:
        A += ["", "*Nobody is leaving as promoter.*"]
    A.append(f"*The company:* {fin_line(c.get('financials') or {})}.")
    A.append(f"*Documents:* {source_links(c['own']['filings'], 3) or 'exchange registers'}{_detail(c['symbol'])}")
    if not b or b.get("status") not in ("judged", "cached"):
        A.append("> The in-depth reading of the incoming owner was not run for this company; the lines above are from the ownership reading.")
    return A + [""]


SEAT_NAME = {"CEO": "CEO", "MD": "Managing Director", "MD & CEO": "MD & CEO", "CMD": "Chairman & MD", "Executive Chairman": "Executive Chairman", "CFO": "CFO"}


def _seat_returns(c: dict, ch: dict) -> str:
    """The share from the day the new MD / CEO took over (or, before that, the day it was announced) to the latest close: four cells."""
    upto = (c.get("listing") or {}).get("as_of") or dt.date.today().isoformat()
    day = _event_date(ch)
    if not day or day > upto:
        day = (_date(ch.get("announced_on")) or _date(ch.get("when")) or dt.date(1, 1, 1)).isoformat()
    r = T.returns_since(c["symbol"], day, upto) if day > "0001-01-01" else {}
    return (f"{_then_cell(r)} | {('₹' + format(r['now'][1], ',.2f')) if r else '—'} | {_till_today(r)} | {_cagr_cell(r)}")


def chief_list(rows: list[tuple[dict, dict]]) -> list[str]:
    """Section 3's table: short cells only — the seat by its plain name, a
    person and why they leave, a person and where they come from, the date."""
    A = ["| Company | Seat | Outgoing | Why | Incoming | From | Date | Status | Share price then | Present share price | Return till today | CAGR |",
         "|---|---|---|---|---|---|---|---|---:|---:|---:|---:|"]
    for c, ch in rows:
        o, i = ch["outgoing"], ch["incoming"]
        came = "; ".join(x for x in ("interim" if i.get("interim") else "", _clean(i.get("from_where"))) if x)
        status = {"effective": "effective", "announced, not yet effective": "announced"}.get(ch.get("status") or "", "seat vacant" if "vacant" in (ch.get("status") or "") else (ch.get("status") or "—"))
        A.append(f"| **{c['symbol']}** — {c['company']} | {SEAT_NAME.get(ch['seat'], ch['seat'])} | {o.get('name') or '— (new seat)'} | "
                 f"{_clean(o.get('reason')) or '—'} | {i.get('name') or '— not named'} | {came or '—'} | {_event_date(ch) or '—'} | {status} | "
                 + _seat_returns(c, ch) + " |")
    return A


def chief_analysis(c: dict, ch: dict) -> list[str]:
    """Section 4: one new MD / CEO. Every line is whole — nothing is cut."""
    i, o = ch["incoming"], ch["outgoing"]
    rec, prev = ch.get("incoming_record") or {}, ch.get("outgoing_record") or {}
    seat = ch.get("designation") or ch["seat"]
    A = [f"### {c['symbol']} — {c['company']}", "",
         f"**{i['name']}** · {seat}" + (" · interim" if i.get("interim") else ""), ""]
    when = _date(i.get("effective"))
    takes = (f"{when.isoformat()}" if when else "date not stated") + (f" ({ch.get('status')})" if ch.get("status") else "")
    came = _clean(i.get("from_where"))
    A.append(f"- **Takes the seat:** {takes}" + (f" · {came}" if came else ""))
    if o.get("name"):
        since = (f"in the seat since at least FY{prev['since_fy']}" if prev.get("at_floor") else f"in the seat since FY{prev['since_fy']}") if prev.get("since_fy") else ""
        A.append(f"- **Replaces:** {o['name']}" + (f" — {_clean(o.get('reason'))}" if _clean(o.get("reason")) else "")
                 + (f"; last day {o['last_day']}" if _date(o.get("last_day")) else "") + (f"; {since}" if since else "")
                 + (f"; stays on as {o['stays_on_as']}" if o.get("stays_on_as") else "") + ".")
    else:
        A.append("- **Replaces:** no predecessor named in the filings.")
    facts = [x for x in (f"age {rec['age']}" if rec.get("age") else "", rec.get("qualifications", ""),
                         f"experience: {rec['experience_years']}" if rec.get("experience_years") else "") if x]
    if facts:
        A.append("- **Background:** " + "; ".join(x.rstrip(" .") for x in facts) + ".")
    A.append(f"- **Has run a company before:** {led_before(rec)}.")
    roles = rec.get("previous_roles") or []
    if roles:
        A.append("- **Earlier roles:** " + "; ".join(
            f"{p['role'] or 'role not stated'}, {p['company']}" + (f" ({p['from'] or '?'}–{p['to'] or '?'})" if p.get("from") or p.get("to") else "")
            for p in roles[:6]) + (f"; and {len(roles) - 6} earlier" if len(roles) > 6 else "") + ".")
    for r in rec.get("records") or []:
        ln = record_line(r)
        if ln:
            A.append(f"- **Record at {r['company']} as {r['role']}** ({r['basis']}) — {ln}.")
    if rec.get("profile"):
        A.append(f"- **In the filing's words:** “{rec['profile']}”")
    elif not roles:
        A.append("- **Profile:** the filings on file give none, and the annual reports on file do not show this person in an earlier seat.")
    A.append(f"- **The company they take over:** {fin_line(c.get('financials') or {})}."
             + (f" Under the predecessor ({record_line(prev)})." if record_line(prev) and not prev.get("context_only") else ""))
    if not ch.get("verified"):
        A.append("- ⚠ Not fully verified against the documents — read the filing before relying on it.")
    A.append(f"- *Documents:* {source_links(ch.get('sources') or c['seat']['filings'], 2)} · [full detail]({_link(c['symbol'])})")
    return A + [""]


def render_report(record: dict) -> str:
    m = record["meta"]
    cos = record["companies"]
    own = sorted([c for c in cos if own_in_scope(c)],
                 key=lambda c: (REPORT_OWNERSHIP.index(c["ownership"]["verdict"]), bool(c["ownership"].get("small_exit")),
                                c["ownership"].get("status") != "completed", c["symbol"]))
    chiefs = [(c, ch) for c in cos for ch in seats_in_scope(c)]
    chiefs.sort(key=lambda x: (_event_date(x[1]), x[0]["symbol"]), reverse=True)
    analysed = [(c, ch) for c in sorted(cos, key=lambda c: c["symbol"]) for ch in analysed_changes(c)]
    k = m.get("counts", {})
    A = ["# Management change — NiftyTotalMarket", "",
         f"*Run {m['run_date']} · window {m['window_from']} → {m['window_to']} · {m['universe']} companies.*", "",
         "| | |", "|---|---:|",
         f"| 1. Companies where the ownership is changing | **{len(own)}** — "
         + ", ".join(f"{sum(1 for c in own if c['ownership']['verdict'] == v)} {OWN_KIND[v].lower()}" for v in REPORT_OWNERSHIP
                     if any(c['ownership']['verdict'] == v for c in own))
         + f"; {sum(1 for c in own if c['ownership'].get('status') == 'in progress')} in progress"
         + (f"; {sum(1 for c in own if c['ownership'].get('small_exit'))} of them the exit of a promoter who held under {SMALL_HOLDING_PCT:g}%"
            if any(c['ownership'].get('small_exit') for c in own) else "") + " |",
         f"| 3. MD / CEO changes | **{len(chiefs)}** at {len({c['symbol'] for c, _ in chiefs})} companies |",
         f"| 4. New MDs / CEOs analysed | **{len(analysed)}** |", "",
         "What is listed, and what is not. **Ownership** means a change in who the promoters are: a new controlling owner, a new co-promoter "
         "joining one who stays, or a promoter leaving. A promoter selling a block while keeping control, shares moving inside a promoter "
         "family, and the same owner moving its holding between its own funds are not listed. "
         "**MD / CEO** means the company's own chief executive — Managing Director, CEO, MD & CEO, Chairman & Managing Director; not the CFO, "
         "not other directors, not the head of a division or subsidiary, not a re-appointment. Every entry was read from the text of the "
         "filings (never the headline) and NSE's own registers, and each name and quote was checked back against the documents.", ""]

    same = sorted([c for c in cos if (c.get("ownership") or {}).get("verdict") == "same_owner_different_vehicle"], key=lambda c: c["symbol"])
    gone = sorted([c for c in cos if c.get("left_out")], key=lambda c: c["symbol"])
    known = [c for c in cos if (c.get("listing") or {}).get("known")]
    if known:
        as_of = known[0]["listing"]["as_of"]
        A += [f"**Listed companies only.** Every company below traded on NSE in the {known[0]['listing'].get('sessions', 5)} sessions to {as_of} "
              "(the exchange's daily price files), and none is being taken off the exchange by the change itself. "
              + (f"{len(gone)} with a change are left out for that reason and listed at the end." if gone else "No company with a change was left out on this test."), ""]
    A += ["## 1. Companies where the ownership is changing", "",
          "Each row gives the **outgoing promoter** and what it holds at the end (0% when it sold out; what it kept, as a public "
          "shareholder, when it did not), the **new promoter** and what it holds at the end (\"on completion\" while the change is still "
          "in progress), and **how the stake was acquired** — every route, in the order used: a share purchase from the earlier promoter "
          "(a buyout), an open offer to the public, a preferential issue of new shares, a merger, an insolvency resolution, a block deal; "
          "where nobody arrives, how the promoter left. A promoter who remains a promoter is shown as **staying**, never as outgoing. "
          "Each owner is named by who ultimately controls it (the sponsor, group, family or government), with the holding entity in "
          f"brackets. Where the promoter who left held less than {SMALL_HOLDING_PCT:g}% of the company, the row says so: the change is "
          "real but small. Then **the share price at the announcement** (the close on the day the change was first shown), **the present "
          "share price** (the latest close on file), **the return till today** — the total move, with the CAGR beside it once a year has "
          "passed; price only, allowing for splits and bonuses — and **how the change happened**: the way that decided it, in bold, with "
          "any other routes used. The rows are grouped by that way — every share purchase from the promoter together, then every "
          "preferential issue, open offer or market purchase, parent acquired, merger, insolvency; then, where nobody arrived, every "
          "promoter who sold on the market, sold privately, or was reclassified. Under the table, each company's explanation repeats the "
          "final shareholding, the route and the return in words, then the legs and the timeline.", ""]
    A += ownership_list(own) + [""]
    if returns_by_way(own):
        A += ["**Returns by the way the change happened** — the share from the announcement to the latest close, per way "
              "(medians; price only):", ""] + returns_by_way(own) + [""]
    if same:
        A += ["**Not a change of owner — the same owner moved its holding between its own vehicles.** These were read, looked through to "
              "the ultimate owner, and are not counted above.", ""]
        A += same_owner_list(same) + [""]
    A += ["### How each change was structured — the timelines", "",
          "For each company above: what is happening, the legs of the deal, then one timeline of what happened when and what it did to the "
          "holdings. Rows in plain type are the documents' own dated steps; rows in *italics* are the exchange's record of the same change — "
          "the quarter-end promoter holding from NSE's shareholding register (in bold), Regulation 29 disclosures, and bulk or block deals. "
          "A holding is shown only where the documents or the exchange state it; a dash means they do not.", "",
          "Beside every date is **the share price**: the NSE close on that date (the next session's, and which, when the market was shut "
          "that day), **the move on the day** against the previous session's close, and **the move since the previous step** of the "
          "timeline. \"Deal price\" is the price of the transaction itself. Moves allow for splits and bonuses in between, and say so "
          "under the table; a demerger in between is marked †. A dash means the date is in the future or outside the price files.", ""]
    for c in own:
        A += structure_block(c)

    A += ["## 2. The incoming owners", "",
          "For each company above: who the new owner or co-promoter is, who stands behind them, their size and record, why they are buying and what they "
          "say they will do, as the open-offer documents, agreements and exchange disclosures put it. Where the documents are silent the "
          "line says so; nothing is added from outside them.", ""]
    for c in own:
        A += owner_analysis(c)

    A += ["## 3. MD / CEO changes", "",
          f"{len(chiefs)} changes at {len({c['symbol'] for c, _ in chiefs})} companies, newest first. The date is the day the incoming person "
          "takes the seat, or the outgoing one leaves. An interim or additional-charge holder is a change and is marked; a seat left vacant "
          "shows no incoming name. The exact designation and the filing are in section 4.", ""]
    A += chief_list(chiefs) + [""]

    A += ["## 4. The new MDs and CEOs", "",
          f"{len(analysed)} people, by company. For each: when they take the seat and whom they replace, their background and earlier roles "
          "from the filing's own profile, whether they have run a company before, their record at an earlier company where it is on file, "
          "and the company they take over in one line. An interim holder who has already handed over is in the list above but not here.", ""]
    for c, ch in analysed:
        A += chief_analysis(c, ch)

    if gone:
        A += ["---", "", "## Left out — no longer listed, or being taken off the exchange", "",
              "These have an ownership or MD / CEO change in the window but are not reported above, because the share has stopped trading "
              "or the change itself delists the company.", "",
              "| Company | The change | Why it is left out |", "|---|---|---|"]
        for c in gone:
            o = c.get("ownership") or {}
            what = (o.get("kind") + ": " + _fit(o.get("what_happened"), 220)) if o.get("verdict") in REPORT_OWNERSHIP else "MD / CEO change"
            A.append(f"| **{c['symbol']}** — {c['company']} | {what} | {c['left_out']} |")
        A += [""]
    A += ["---", "",
          f"*Read but not listed here:* {k.get('stake_change_no_control_change', 0)} companies where promoters sold or bought a block without a change of "
          f"control and {k.get('within_promoter_family', 0)} transfers inside a promoter family (`_ownership_changes.csv`); {k.get('cfo_changes', 0)} CFO "
          f"changes (`_seat_changes.csv`); candidates read and set aside (`_candidates.csv`). Each listed company's financials, the outgoing "
          f"management's record and the call passages are in `companies/<SYMBOL>.md`. The checks on this run are in `MANAGEMENT_CHANGE_EVAL.md`.", ""]
    return "\n".join(A) + "\n"


def write_company_files(record: dict) -> int:
    folder = OUT_DIR / "companies"
    folder.mkdir(parents=True, exist_ok=True)
    keep = set()
    for c in record["companies"]:
        if not c.get("has_change"):
            continue
        name = f"{c['symbol'].replace('&', '_')}.md"
        keep.add(name)
        body = [f"*Run {record['meta']['run_date']} · part of [MANAGEMENT_CHANGE_REPORT.md](../MANAGEMENT_CHANGE_REPORT.md).*", ""]
        (folder / name).write_text("\n".join(body + render_company(c, verbatim=True)) + "\n")
    for p in folder.glob("*.md"):
        if p.name not in keep:
            p.unlink()
    return len(keep)


# ------------------------------------------------------------------- run

def slim(c: dict) -> dict:
    """A company's record without the bulky evidence (the hits' snippets
    stay; the text stays on disk)."""
    d = dict(c)
    for kind in ("seat", "own"):
        k = dict(d[kind])
        k["filings"] = [{x: r[x] for x in ("date", "symbol", "category", "headline", "attachment", "ann_id", "text_path", "origin", "flags")
                         } | {"hits": r.get("hits", [])[:3]} for r in k["filings"]]
        k["calls"] = k["calls"][:8]
        d[kind] = k
    return d


def count(record_cos: list[dict]) -> dict:
    n = defaultdict(int)
    for c in record_cos:
        o = c.get("ownership") or {}
        if o.get("keep"):
            n[o["verdict"]] += 1
        groups = {ch["group"] for ch in c.get("seat_changes", []) if not ch.get("dropped")}
        for ch in c.get("seat_changes", []):
            if not ch.get("dropped"):
                n["ceo_md_changes" if ch["group"] == "CEO/MD" else "cfo_changes"] += 1
        if "CEO/MD" in groups:
            n["ceo_md_companies"] += 1
        if "CFO" in groups:
            n["cfo_companies"] += 1
        if own_in_scope(c):
            n["ownership_changing"] += 1
        n["chiefs_analysed"] += len(analysed_changes(c))
    return dict(n)


def set_aside(cos: list[dict]) -> dict:
    n = defaultdict(int)
    for c in cos:
        if c["seat"]["candidate"] and not any(not ch.get("dropped") for ch in c.get("seat_changes", [])):
            reasons = {re.sub(r"[:(].*", "", ch["dropped"]).strip() for ch in c.get("seat_changes", []) if ch.get("dropped")}
            n["seat — " + (sorted(reasons)[0] if reasons else ("judge not run" if not J.ok(c.get("seat_judge")) else "no change in the documents"))] += 1
        if c["own"]["candidate"] and not (c.get("ownership") or {}).get("keep"):
            o = c.get("ownership") or {}
            n["ownership — " + (o.get("label") or "judge not run")] += 1
    return dict(n)


def candidate_rows(cos: list[dict]) -> list[dict]:
    out = []
    for c in cos:
        if not (c["seat"]["candidate"] or c["own"]["candidate"]):
            continue
        seat = [ch for ch in c.get("seat_changes", [])]
        o = c.get("ownership") or {}
        out.append({"symbol": c["symbol"], "company": c["company"],
                    "seat_candidate": c["seat"]["candidate"], "seat_why": "; ".join(c["seat"]["why"]),
                    "seat_filings": len(c["seat"]["filings"]),
                    "seat_kept": sum(1 for ch in seat if not ch.get("dropped")),
                    "seat_dropped": "; ".join(sorted({f"{ch['seat']}: {ch['dropped']}" for ch in seat if ch.get("dropped")}))[:400],
                    "seat_judge": (c.get("seat_judge") or {}).get("status", ""),
                    "seat_read": _short((c.get("seat_judge") or {}).get("read"), 200),
                    "own_candidate": c["own"]["candidate"], "own_why": "; ".join(c["own"]["why"]),
                    "own_verdict": o.get("verdict", ""), "own_what": _short(o.get("what_happened"), 240),
                    "own_judge": (c.get("own_judge") or {}).get("status", "")})
    return out


def seat_rows(cos: list[dict]) -> list[dict]:
    out = []
    for c in cos:
        for ch in c.get("seat_changes", []):
            if ch.get("dropped"):
                continue
            o, i = ch["outgoing"], ch["incoming"]
            out.append({"symbol": c["symbol"], "company": c["company"], "group": ch["group"], "seat": ch["seat"],
                        "designation": ch.get("designation", ""), "outgoing": o.get("name", ""), "outgoing_reason": _clean(o.get("reason")),
                        "outgoing_last_day": _clean(o.get("last_day")), "outgoing_in_seat_since": _clean(o.get("in_seat_since")),
                        "incoming": i.get("name", ""), "incoming_effective": _clean(i.get("effective")),
                        "incoming_from": _clean(i.get("from_where")), "interim": bool(i.get("interim")),
                        "status": ch.get("status", ""), "announced_on": ch.get("announced_on", ""), "verified": ch.get("verified"),
                        "quote": ch.get("quote", "")})
    return out


def _returns_csv(c: dict) -> dict:
    r = returns_of(c) if (c.get("ownership") or {}).get("verdict") in REPORT_OWNERSHIP else {}
    return {"announcement_price_date": r["then"][0] if r else "", "announcement_price": r["then"][1] if r else "",
            "announcement_price_in_todays_shares": r.get("then_today", "") if r else "", "present_price_date": r["now"][0] if r else "",
            "present_price": r["now"][1] if r else "", "total_return_pct": r.get("total_pct", "") if r else "",
            "years": r.get("years", "") if r else "", "cagr_pct": "" if not r or r.get("cagr_pct") is None else r["cagr_pct"],
            "nifty500_cagr_pct": "" if not r or r.get("index_cagr_pct") is None else r["index_cagr_pct"]}


def own_rows(cos: list[dict]) -> list[dict]:
    out = []
    for c in cos:
        o = c.get("ownership") or {}
        if not o:
            continue
        mv = c["own"].get("shareholding") or {}
        out.append({"symbol": c["symbol"], "company": c["company"], "verdict": o["verdict"], "kept": o["keep"],
                    "status": o.get("status", ""), "what_happened": o["what_happened"],
                    "leaving": owners_cell(o.get("leaving") or [], ""), "staying": owners_cell(o.get("staying") or [], ""),
                    "arriving": owners_cell(o.get("arriving") or [], ""), "control_before": o.get("control_before", ""),
                    "control_after": o.get("control_after", ""), "looked_through": o.get("looked_through", ""),
                    "leaving_pct": o.get("leaving_pct") or "", "small_exit": bool(o.get("small_exit")),
                    "listing_after": o.get("listing_after", ""), "listing_note": o.get("listing_note", ""),
                    "trading_on_nse": (c.get("listing") or {}).get("trading", ""), "last_traded": (c.get("listing") or {}).get("last_traded", ""),
                    "left_out_of_report": c.get("left_out", ""),
                    "outgoing_owner": o["outgoing_owner"].get("name", ""),
                    "incoming_owner": o["incoming_owner"].get("name", ""), "mode": o.get("mode", ""),
                    "outgoing_final_pct": ((o.get("final") or {}).get("outgoing") or {}).get("pct"),
                    "incoming_final_pct": ((o.get("final") or {}).get("incoming") or {}).get("pct"),
                    "staying_final_pct": ((o.get("final") or {}).get("staying") or {}).get("pct"),
                    "final_basis": (o.get("final") or {}).get("basis", ""),
                    "acquired_by": " + ".join(ROUTE_NAME[r] for r in o.get("routes") or []), "how_acquired": o.get("how_acquired", ""),
                    **_returns_csv(c),
                    "promoter_base": mv.get("base", ["", ""])[1] if mv.get("base") else "", "promoter_latest": mv.get("latest", ["", ""])[1] if mv.get("latest") else "",
                    "control_changes": o.get("control_changes"), "announced_on": o.get("announced_on", ""), "verified": o.get("verified"),
                    "quote": o.get("quote", "")})
    return out


def write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as fh:
        if not rows:
            fh.write("symbol\n")
            return
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def timeline_csv_rows(cos: list[dict]) -> list[dict]:
    """Every dated step of every reported ownership change, with the share price beside it."""
    out = []
    for c in cos:
        if not own_in_scope(c):
            continue
        for r in timeline_rows(c, full=True):
            px = r.get("px") or {}
            out.append({"symbol": c["symbol"], "company": c["company"], "date": r["date"], "from": "documents" if r["src"] == "doc" else "exchange",
                        "event": r.get("event", ""), "shares_moved": _moved(r.get("moved")), "deal_price": _amount(r.get("price")) if _clean(r.get("price")) else "",
                        "price_session": px.get("session", ""), "share_price_close": px.get("close", ""),
                        "move_on_the_day_pct": "" if px.get("day_pct") is None else px["day_pct"],
                        "move_since_previous_step_pct": "" if px.get("since_prev_pct") is None else px["since_prev_pct"],
                        "adjusted_for": "; ".join(px.get("adjusted") or []), "not_comparable": "; ".join(px.get("breaks") or []),
                        "incoming_owner_holds": _hold(r.get("incoming_owner_holds")) if r["src"] == "doc" else "",
                        "promoter_group_holds": r.get("promoter_group_holds", ""), "source": r.get("source") or r.get("kind", "")})
    return out


def finish(record: dict) -> str:
    cos = record["companies"]
    for c in cos:
        c["left_out"] = left_out(c) if ((c.get("ownership") or {}).get("verdict") in REPORT_OWNERSHIP
                                        or any(not ch.get("dropped") and ch.get("group") in REPORT_SEAT_GROUPS for ch in c.get("seat_changes", []))) else ""
        c["has_change"] = bool(own_in_scope(c) or seats_in_scope(c))
    record["meta"]["counts"] = count(cos)
    record["meta"]["set_aside"] = set_aside(cos)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    LATEST.write_text(json.dumps(record, indent=1, default=str, ensure_ascii=False))
    md = render_report(record)
    REPORT.write_text(md)
    write_company_files(record)
    write_csv(CHANGES_CSV, seat_rows(cos))
    write_csv(OWNERSHIP_CSV, own_rows(cos))
    write_csv(CANDIDATES_CSV, candidate_rows(cos))
    write_csv(TIMELINE_CSV, timeline_csv_rows(cos))
    return md


def cmd_run(args, runner=None) -> dict:
    today = dt.date.fromisoformat(args.as_of) if getattr(args, "as_of", None) else dt.date.today()
    days = args.days
    start, end = M.window(today, days)
    if getattr(args, "out", None):
        set_out_dir(Path(args.out))
    only = {s.strip().upper() for s in (args.only or "").split(",") if s.strip()} or None
    ai = not args.quick
    cands = build_candidates(today, days, only, workers=max(2, min(8, args.workers)))
    members = M.FA.universe()
    part = getattr(args, "part", "all") or "all"
    seat_c = [c for c in cands.values() if c["seat"]["candidate"]] if part != "ownership" else []
    own_c = [c for c in cands.values() if c["own"]["candidate"]]
    log(f"[candidates] {len(seat_c)} companies for the seats, {len(own_c)} for the ownership (of {len(cands)})")
    jobs = [("seat", c) for c in seat_c] + [("own", c) for c in own_c]

    def one(job):
        kind, c = job
        if kind == "seat":
            c["seat_judge"] = judge_seat(c, start, end, ai, runner)
            c["seat_changes"] = settle_seat(c, c["seat_judge"], start, end)
        else:
            c["own_judge"] = judge_own(c, start, end, ai, runner)
            c["ownership"] = settle_own(c, c["own_judge"])
        return kind, c["symbol"], (c.get("seat_judge") if kind == "seat" else c.get("own_judge") or {}).get("status", "")
    done = 0
    with cf.ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        for kind, sym, status in ex.map(one, jobs):
            done += 1
            if status.startswith("judge failed"):
                log(f"  {sym} {kind}: {status}")
            if done % 25 == 0:
                log(f"[judge] {done}/{len(jobs)}")
    actions = corporate_actions(today, days)
    cos = list(cands.values())
    # "still listed" is a question about now: the newest price files on hand, also when --as-of pins the window to an earlier day
    ts, renamed = T.trading_statuses(max(today, dt.date.today())), current_symbols()
    for c in cos:                                         # is the share still trading? (unknown without price files)
        c["listing"] = listing_of(c["symbol"], ts, renamed)
    with cf.ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:      # the incoming owners, read in parallel (cached for enrich)
        list(ex.map(lambda c: (judge_buyer(c, ai, runner) if c["ownership"].get("arriving") else None, judge_structure(c, ai, runner)),
                    [c for c in cos if own_in_scope(c)]))
    shares = M.shares_outstanding(today)
    for c in cos:
        if (c.get("ownership") or {}).get("keep") or any(not ch.get("dropped") for ch in c.get("seat_changes", [])):
            enrich(c, today, members, actions, ai, runner, days, shares)
    n_read = sum(1 for r in M.load_filings(today, days + LEAD_DAYS) if not only or r["symbol"] in only)
    meta = {"run_date": today.isoformat(), "window_from": start, "window_to": end, "universe": len(cands), "part": part,
            "filings_read": n_read, "judged_seat": len(seat_c), "judged_own": len(own_c),
            "judge": (f"{J.MODEL} read each candidate company's complete documents" if ai else "not run (--quick): mechanical read only")}
    record = {"meta": meta, "companies": [slim(c) for c in cos]}
    md = finish(record)
    k = record["meta"]["counts"]
    print(f"wrote {REPORT} ({len(md.splitlines())} lines); {k.get('ownership_changing', 0)} companies where the ownership is changing "
          f"({k.get('change_of_control', 0)} new controlling owner, {k.get('new_co_promoter', 0)} new co-promoter, {k.get('promoter_exit', 0)} promoter exit); "
          f"{k.get('ceo_md_changes', 0)} MD/CEO changes at {k.get('ceo_md_companies', 0)} companies; {k.get('chiefs_analysed', 0)} new MDs/CEOs analysed")
    return record


def cmd_render(args) -> None:
    if getattr(args, "out", None):
        set_out_dir(Path(args.out))
    record = json.loads(LATEST.read_text())
    md = finish(record)
    print(f"re-rendered {REPORT} ({len(md.splitlines())} lines) from the run of {record['meta']['run_date']}")


# ------------------------------------------------------- several years

def history_dir(years: int) -> Path:
    return OUT_DIR / f"PromoterChange{years}Y"


def _same_event(a: dict, b: dict) -> bool:
    """Two years' readings of one company are the same change: the same
    holder — or the same owner behind another vehicle or under another name
    ('Burman Group', 'Burman family') — arriving in both, or leaving in both;
    or the one who arrives in the earlier reading is the promoter who stays
    in the later one (the change completed in between)."""
    oa, ob = a["ownership"], b["ownership"]
    same = lambda x, y: bool(_same_holder(x, y) or same_ultimate_owner(x, y))                           # noqa: E731
    if any(same(x, y) for k in ("arriving", "leaving") for x in oa.get(k) or [] for y in ob.get(k) or []):
        return True
    late, early = (oa, ob) if a["window"][1] >= b["window"][1] else (ob, oa)
    return any(same(x, y) for x in early.get("arriving") or [] for y in late.get("staying") or [])


_RANK = {"change_of_control": 2, "new_co_promoter": 1, "promoter_exit": 0}


def merge_history(records: list[dict]) -> dict:
    """The years' reported changes as one list of events, newest first. A
    change announced in one year and completed in the next is read in both
    (each year also reads the 120 days before it): it is listed once, with
    the day it was first shown. The reading kept is the one that says the
    most — an arriving owner over an exit seen a year later, then a completed
    change over one in progress, then the one with more dated steps — and it
    carries the latest year's word on whether the change is complete."""
    events, same, gone = [], [], []
    for rec in records:                                      # newest year first
        w = (rec["meta"]["window_from"], rec["meta"]["window_to"])
        for c in rec["companies"]:
            o = c.get("ownership") or {}
            if o.get("verdict") == "same_owner_different_vehicle":
                same.append({**c, "window": w})
            elif o.get("verdict") in REPORT_OWNERSHIP and left_out(c):
                gone.append({**c, "window": w})
            elif own_in_scope(c):
                events.append({**c, "window": w, "windows": [w[1]]})
    def key(c: dict) -> tuple:
        o = c["ownership"]
        return (_RANK.get(o["verdict"], 0), o.get("status") != "in progress", len((o.get("structure") or {}).get("timeline") or []), c["window"][1])
    near = lambda k, e: min(abs((dt.date.fromisoformat(x) - dt.date.fromisoformat(e["window"][1])).days) for x in k["windows"]) <= 370   # noqa: E731
    kept: list[dict] = []
    for e in events:
        twin = next((k for k in kept if k["symbol"] == e["symbol"] and near(k, e) and _same_event(k, e)), None)
        if not twin:
            kept.append(e)
            continue
        best, other = (twin, e) if key(twin) >= key(e) else (e, twin)
        latest = max((twin, e), key=lambda c: c["window"][1])
        days = [x for x in (twin["ownership"].get("announced_on"), e["ownership"].get("announced_on")) if x]
        own = {**best["ownership"], "announced_on": min(days) if days else ""}
        if latest["ownership"].get("status") != "in progress":      # an earlier reading's 'in progress' has since completed
            own["status"] = "completed"
        notes = list(best.get("other_years") or []) + list(other.get("other_years") or [])
        notes.append({"year_to": other["window"][1], "label": other["ownership"].get("kind") or other["ownership"]["label"],
                      "what_happened": other["ownership"].get("what_happened", "")})
        windows = sorted(set(twin["windows"]) | set(e["windows"]))
        kept[kept.index(twin)] = {**best, "ownership": own, "windows": windows, "other_years": notes,
                                  "also_read_in": [x for x in windows if x != best["window"][1]]}
    newest = max((c["window"][1] for c in kept), default="")
    for i, c in enumerate(kept):                             # an older year's 'in progress' is where the reading of that year stopped
        if c["ownership"].get("status") == "in progress" and max(c["windows"]) < newest:
            kept[i] = {**c, "ownership": {**c["ownership"], "status_as_of": max(c["windows"])}}
    seen = set()
    same = [c for c in same if not ((c["symbol"], c["ownership"].get("what_happened", "")[:60]) in seen
                                    or seen.add((c["symbol"], c["ownership"].get("what_happened", "")[:60])))]
    # an older year's reclassification known only from the exchange's one-line summary: who left and with how much is not
    # on file, so it cannot be told from a minor relative's 0.1% — listed apart, not counted as a promoter exit
    unsized = [c for c in kept if unsized_exit(c)]
    kept = [c for c in kept if not unsized_exit(c)]
    return {"events": kept, "same": same, "left_out": gone, "unsized": unsized}


def unsized_exit(c: dict) -> bool:
    o = c["ownership"]
    own = c.get("own") or {}
    return bool(o.get("verdict") == "promoter_exit" and o.get("leaving_pct") is None and not (own.get("shareholding") or {}).get("base")
                and own.get("filings") and all(M.is_summary(r) for r in own["filings"]))


def fallback_readings(records: list[dict]) -> list[str]:
    """'SYMBOL (kind, year to …)' for every reading of these years that a fallback model answered."""
    cache, out = J._cache(), []
    for k, rec in enumerate(records):
        suffix = "" if k == 0 else f"@{rec['meta']['window_to']}"
        for c in rec["companies"]:
            for kind, label in (("own", "ownership"), ("buyer", "incoming owner"), ("structure", "timeline")):
                ans = (cache.get(f"{c['symbol']}::{kind}{suffix}") or {}).get("answer") or {}
                if ans.get("_model") and ans["_model"] != J.MODEL:
                    out.append(f"{c['symbol']} ({label}, year to {rec['meta']['window_to']}, {ans['_model']})")
    return out


def render_history(records: list[dict], merged: dict, years: int) -> str:
    ev, same, gone = merged["events"], merged["same"], merged["left_out"]
    unsized = merged.get("unsized") or []
    span = (records[-1]["meta"]["window_from"], records[0]["meta"]["window_to"])
    by_w = defaultdict(list)
    for c in ev:
        by_w[c["window"]].append(c)
    order = {"change_of_control": 0, "new_co_promoter": 1, "promoter_exit": 2}
    for w in by_w:
        by_w[w].sort(key=lambda c: (order.get(c["ownership"]["verdict"], 9), bool(c["ownership"].get("small_exit")), c["symbol"]))
    n = lambda v: sum(1 for c in ev if c["ownership"]["verdict"] == v)                                     # noqa: E731
    lst = next((c["listing"] for c in ev if (c.get("listing") or {}).get("known")), {})
    A = [f"# Promoter change — NiftyTotalMarket, {years} years", "",
         f"*{span[0]} → {span[1]} · {records[0]['meta']['universe']} companies (today's index members) · read a year at a time, the ownership part only.*", "",
         "| Year read | Changes | New controlling owner | New co-promoter | Promoter exit | of which a holding under "
         f"{SMALL_HOLDING_PCT:g}% | Same owner, other vehicle (not counted) |", "|---|---:|---:|---:|---:|---:|---:|"]
    for rec in records:
        w = (rec["meta"]["window_from"], rec["meta"]["window_to"])
        xs = by_w.get(w, [])
        A.append(f"| {w[0]} → {w[1]} | **{len(xs)}** | {sum(1 for c in xs if c['ownership']['verdict'] == 'change_of_control')} | "
                 f"{sum(1 for c in xs if c['ownership']['verdict'] == 'new_co_promoter')} | {sum(1 for c in xs if c['ownership']['verdict'] == 'promoter_exit')} | "
                 f"{sum(1 for c in xs if c['ownership'].get('small_exit'))} | {sum(1 for c in same if c['window'] == w)} |")
    A += [f"| **All {years} years** | **{len(ev)}** | {n('change_of_control')} | {n('new_co_promoter')} | {n('promoter_exit')} | "
          f"{sum(1 for c in ev if c['ownership'].get('small_exit'))} | {len(same)} |", "",
          "What is listed. A change in WHO the promoters are: a **new controlling owner**, a **new co-promoter** beside one who stays, or a "
          "**promoter exit** with nobody arriving. A promoter selling a block while keeping control, shares moving inside a promoter family, "
          "and the same owner moving its holding between its own vehicles are read but not counted. Every entry was read from the text of the "
          "filings and from NSE's own registers — the quarterly shareholding register, Regulation 29 disclosures, bulk and block deals — and "
          "each name and quote was checked back against the documents.", "",
          "**Listed companies only.** The companies are today's index members, and each traded on NSE in the "
          + (f"{lst.get('sessions', 5)} sessions to {lst.get('as_of', '')}" if lst else "latest sessions on file")
          + ". A company taken off the exchange by its change of owner is not here"
          + (f"; {len(gone)} such are named at the end." if gone else "."), "",
          "**A change that runs across two years** — announced in one, completed in the next — is listed once, under the year whose reading "
          "is the more complete, with the day it was first shown.", ""]
    failed = {f"{rec['meta']['window_from']} → {rec['meta']['window_to']}": sorted(
        c["symbol"] for c in rec["companies"] if str((c.get("own_judge") or {}).get("status", "")).startswith("judge failed")) for rec in records}
    if any(failed.values()):
        A += ["> **Incomplete.** The reading model failed on some candidate companies, so their year is NOT read and a change there can be "
              "missing: " + "; ".join(f"{w}: {len(s)} companies ({', '.join(s[:12])}{'…' if len(s) > 12 else ''})" for w, s in failed.items() if s)
              + ". Run `analyze.py history` again: only these are asked again.", ""]
    A += ["## Returns since each change", "",
          "For every change: the share price at the announcement (the close on the day the change was first shown — the next session's when "
          "the market was shut), the present share price (the latest close on file), the total move, and the **CAGR** — the yearly rate that "
          "turns the first price into the second — beside the Nifty 500 over the same days. Best first; changes under a year old come last and "
          "are not annualised. Price only: dividends are not included. Where a split or bonus came after the announcement the earlier price is "
          "also given in today's shares, and the return is worked on that; † marks a demerger in between, which makes the two prices not "
          "directly comparable.", ""]
    A += ["**By the way the change happened**, all years together — the return from the announcement to the latest close (medians, so "
          "that one stock's fifty-fold rise does not carry a group; price only):", ""] + returns_by_way(ev) + ["", "**Every change, best CAGR first:**", ""]
    A += returns_table(ev) + [""]
    A += ["## 1. Companies where the promoters changed", "",
          "Each row gives the **outgoing promoter** and what it holds at the end, the **new promoter** and what it holds at the end, **how the "
          "stake was acquired** (every route, in order; where nobody arrives, how the promoter left) and who is **staying**. Each owner is "
          f"named by who ultimately controls it, with the holding entity in brackets. A promoter who left holding under {SMALL_HOLDING_PCT:g}% "
          "is marked: the change is real but small. \"Promoter group (NSE register)\" is the register's figure at the start and the end of "
          "that year. Then the share price at the announcement, the present share price, **the return till today** (the total move, and "
          "the CAGR beside it), and **how the change happened** — the way that decided it, in bold, with any other routes used. Within "
          "each year the rows are grouped by that way: share purchases from the promoter together, then preferential issues, open offers "
          "and market purchases, parent companies acquired, mergers, insolvency resolutions; then, where nobody arrived, promoters who sold "
          "on the market, in a private sale, or were reclassified.", ""]
    for rec in records:
        w = (rec["meta"]["window_from"], rec["meta"]["window_to"])
        xs = by_w.get(w, [])
        A += [f"### {w[0]} → {w[1]} — {len(xs)} change{'s' if len(xs) != 1 else ''}", ""]
        A += (ownership_list(xs) if xs else ["None."]) + [""]
    if same:
        A += ["### Not a change of owner — the same owner moved its holding between its own vehicles", "",
              "Read, looked through to the ultimate owner, and not counted above.", ""]
        A += same_owner_list(sorted(same, key=lambda c: (c["window"][1], c["symbol"]), reverse=True)) + [""]
    if unsized:
        A += ["### Promoter reclassifications of the older years whose size is not on file", "",
              f"Not counted above. For {len(unsized)} companies the only record on file is the exchange's one-line summary of an announcement that "
              "a promoter or promoter-group member was being reclassified as public: it does not say how much they held, and often not who. "
              "Most such requests are from relatives or minor group entities holding a fraction of a percent; a few are real exits. They are "
              "listed so that none is hidden — read the filing before treating any as a change of owner.", "",
              "| Company | First shown | Who, as the summary names them | Status when last read | Share price at announcement | Present share price | Return since (CAGR) |",
              "|---|---|---|---|---:|---:|---|"]
        for c in sorted(unsized, key=lambda c: (announced_day(c), c["symbol"]), reverse=True):
            o, r = c["ownership"], returns_of(c)
            who = owners_names(o.get("leaving") or [], "") or "not named"
            A.append(f"| **{c['symbol']}** — {c['company']} | {announced_day(c) or '—'} | {who} | {o.get('status') or 'completed'} | {_then_cell(r)} | "
                     f"{('₹' + format(r['now'][1], ',.2f')) if r else '—'} | {_return_cell(r)} |")
        A += [""]
    A += ["## 2. How each change was structured — the timelines, with the share price", "",
          "For each change, newest year first: what happened, the final shareholding, how the stake was acquired, the legs of the deal, then "
          "one timeline. Rows in plain type are the documents' dated steps; rows in *italics* are the exchange's record of the same change. "
          "Beside every date: the NSE close on that date (the next session's when the market was shut), the move on the day, and the move "
          "since the previous step. Under each table, the share price from the last close before the first step **to the latest close on "
          "file** — what the share has done since the change began — beside the Nifty 500. Moves allow for splits and bonuses and say so; "
          "a demerger in between is marked †.", ""]
    for rec in records:
        w = (rec["meta"]["window_from"], rec["meta"]["window_to"])
        if by_w.get(w):
            A += [f"### {w[0]} → {w[1]}", ""]
        for c in by_w.get(w, []):
            A += structure_block(c)
            if c.get("also_read_in"):
                A += [f"*Also read in the year to {', '.join(c['also_read_in'])}; listed once, here.*", ""]
                for x in c.get("other_years") or []:
                    if x.get("what_happened") and x["what_happened"] != c["ownership"].get("what_happened"):
                        A += [f"*As read in the year to {x['year_to']} ({x['label']}):* {x['what_happened']}", ""]
    arriving = [c for rec in records for c in by_w.get((rec["meta"]["window_from"], rec["meta"]["window_to"]), []) if c["ownership"].get("arriving")]
    A += ["## 3. The incoming owners", "",
          f"For the {len(arriving)} changes in which somebody arrived: who the new owner or co-promoter is, who stands behind them, their record, "
          "why they bought and what they said they would do — from the offer documents and the company's filings of the time.", ""]
    for c in arriving:
        A += owner_analysis(c)
    if gone:
        A += ["## Left out — no longer listed, or being taken off the exchange", "", "| Company | Year read | What happened | Why it is left out |", "|---|---|---|---|"]
        A += [f"| **{c['symbol']}** — {c['company']} | {c['window'][0]} → {c['window'][1]} | {_fit(c['ownership'].get('what_happened'), 240)} | {left_out(c)} |" for c in gone]
        A += [""]
    A += ["## How this was read, and its limits", "",
          "- **A year at a time.** Each year is the skill's ordinary run with the seat (MD / CEO) reading switched off: the mechanical read of "
          "every filing and register for recall, a reading model on each candidate company's complete documents for precision, and a check of "
          "every name, quote and figure against the record.",
          "- **Before mid-2021 the exchange's own site could not be read for this run** (it refused this session's requests), so those years "
          "rest on two other public sources: the exchange's archive of each trading day, which carries every announcement as the exchange's "
          "own summary of it — without the attachment — and the regulator's (SEBI's) list of takeover filings, whose documents (public "
          "announcement, letter of offer, post-offer advertisement) were read in full for every index company on it. There is no quarterly "
          "shareholding register, Regulation 29 feed or deals feed for those years. New controlling owners and co-promoters, which need an "
          "open offer, are therefore well covered; a promoter's exit is seen only where an announcement's summary says so, and the size of "
          "the holding is often not on file — those are listed apart, not counted.",
          "- **The years from mid-2021 rest on a narrower set of filings than the latest.** The store of every filing's first pages begins in 2024. Before it, the text "
          "read in full is: every filing in an ownership category (open offers, offers for sale, schemes, agreements, acquisitions); every "
          "board outcome, update, press release, shareholders' meeting and takeover disclosure of a company from five months before to eight "
          "months after each move the exchange's registers show (a point or more in the quarterly promoter holding, a Regulation 29 disclosure, "
          "a large deal); and any such filing whose index line itself speaks of promoters, control, an open offer or reclassification. A small "
          "promoter's reclassification that moved the register by less than a point and was filed under a silent headline can be missed there.",
          "- **Today's index members only.** A company that left the index or the exchange during the five years is not followed.",
          *([f"- **Readings made by the fallback model.** The main reading model ({J.MODEL}) was at its usage limit for "
             f"{len(fallback_readings(records))} readings, which {J.FALLBACK or 'another model'} made instead: "
             + "; ".join(fallback_readings(records)) + "."] if fallback_readings(records) else []),
          "- **A company is followed under the symbols it carried** (NSE's list of symbol changes), in the filings, the registers and the prices.",
          "- **Final holdings and prices** are as the documents and the exchange state them; a holding is never estimated, and a date outside "
          "the price files is a dash.", ""]
    return "\n".join(A) + "\n"


def cmd_history(args, runner=None) -> dict:
    global KEY_SUFFIX, LINKS
    today = dt.date.fromisoformat(args.as_of) if getattr(args, "as_of", None) else dt.date.today()
    home = OUT_DIR
    base = Path(args.out) if getattr(args, "out", None) else history_dir(args.years)
    records = []
    try:
        for k in range(args.years):
            end = today - dt.timedelta(days=365 * k)
            wdir = base / f"year_to_{end.isoformat()}"
            if getattr(args, "render", False):
                records.append(json.loads((wdir / "management_change_latest.json").read_text()))
                continue
            KEY_SUFFIX = "" if k == 0 else f"@{end.isoformat()}"          # the latest year shares its readings with the ordinary run
            log(f"[history] the year to {end}")
            sub = argparse.Namespace(as_of=end.isoformat(), days=M.WINDOW_DAYS, out=str(wdir), only=getattr(args, "only", ""),
                                     quick=getattr(args, "quick", False), workers=args.workers, part="ownership")
            records.append(cmd_run(sub, runner))
    finally:
        KEY_SUFFIX = ""
    LINKS = False
    try:
        merged = merge_history(records)
        md = render_history(records, merged, args.years)
        base.mkdir(parents=True, exist_ok=True)
        report = base / f"PROMOTER_CHANGE_{args.years}Y_REPORT.md"
        report.write_text(md)
        (base / "promoter_change_history.json").write_text(json.dumps(
            {"years": args.years, "as_of": today.isoformat(), "windows": [r["meta"] for r in records],
             "events": merged["events"], "same_owner": merged["same"], "left_out": merged["left_out"],
             "unsized_reclassifications": merged.get("unsized") or []}, indent=1, default=str, ensure_ascii=False))
        rows = []
        for c in merged["events"]:
            rows += [{"year_read": f"{c['window'][0]} → {c['window'][1]}", **r} for r in own_rows([c])]
        write_csv(base / "_promoter_changes.csv", rows)
        write_csv(base / "_ownership_timelines.csv", [{"year_read": c["window"][1], **r} for c in merged["events"] for r in timeline_csv_rows([c])])
    finally:
        LINKS = True
        set_out_dir(home)
    n_failed = sum(1 for rec in records for c in rec["companies"] if str((c.get("own_judge") or {}).get("status", "")).startswith("judge failed"))
    print(f"wrote {report} ({len(md.splitlines())} lines); {len(merged['events'])} promoter changes over {args.years} years; "
          f"{len(merged['same'])} same-owner moves; {len(merged.get('unsized') or [])} unsized reclassifications listed apart; "
          f"{len(merged['left_out'])} left out; {n_failed} readings FAILED")
    return {"records": records, **merged}


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--days", type=int, default=M.WINDOW_DAYS)
    r.add_argument("--as-of", dest="as_of", default=None)
    r.add_argument("--only", default="")
    r.add_argument("--quick", action="store_true", help="no judge: the mechanical candidates only")
    r.add_argument("--workers", type=int, default=6)
    r.add_argument("--out", default=None)
    r.add_argument("--part", default="all", help="all | ownership (the promoters only: no MD / CEO reading)")
    h = sub.add_parser("history", help="the ownership part over several years, a year at a time, in one report")
    h.add_argument("--years", type=int, default=5)
    h.add_argument("--as-of", dest="as_of", default=None)
    h.add_argument("--only", default="")
    h.add_argument("--quick", action="store_true")
    h.add_argument("--workers", type=int, default=6)
    h.add_argument("--out", default=None)
    h.add_argument("--render", action="store_true", help="re-render from the windows already run")
    x = sub.add_parser("render")
    x.add_argument("--out", default=None)
    args = ap.parse_args()
    {"run": cmd_run, "render": cmd_render, "history": cmd_history}[args.cmd](args)


if __name__ == "__main__":
    main()
