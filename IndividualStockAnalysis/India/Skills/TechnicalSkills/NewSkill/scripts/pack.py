"""
pack.py — everything the reading model is given for one company, in one text.

A pack is the company's documents of the last year, each under an id the model must cite:

  T1, T2 …   its earnings-call transcripts, the newest first (whole, up to CALL_CHARS each)
  P1, P2 …   its latest investor presentations
  R1         its latest annual report — only when it has no call and no presentation (the opening, where the
             business review and the management's discussion are)
  F001 …     its filings with the exchange, oldest first: date, the exchange's subject, the headline, and for the
             filings in which new business is told (orders, agreements, joint ventures, acquisitions, launches,
             press releases, updates) the opening of the letter itself

and a few figures of the company from its reported results, so that a size can be set against its sales.

Nothing is chosen by a search for words: the calls and presentations go in whole, and every filing of the year
that is not housekeeping is listed. Only length is cut, newest kept first, and the pack says what it left out.
"""
from __future__ import annotations

import csv
import datetime as dt
import re
from dataclasses import dataclass, field

import config as K
import data as D

# the exchange's subjects that are housekeeping: they tell nothing of what the company is doing
NOISE = {
    "Trading Window", "Copy of Newspaper Publication", "Loss of Share Certificates", "Issue of Duplicate Share Certificate",
    "Certificate under SEBI (Depositories and Participants) Regulations, 2018", "ESOP/ESOS/ESPS", "Record Date",
    "Book Closure", "Dividend", "Dividend Updates", "Date of payment of dividend", "Shareholders meeting",
    "Monitoring Agency Report", "Statement of deviation(s) or variation(s) under Reg. 32", "Spurt in Volume",
    "Price movement", "Structural Digital Database", "Registrar & Share Transfer Agent Update", "Address Change",
    "Change in Company Secretary/Compliance Officer", "Change in Auditors", "Committee Meeting Updates",
    "Integrated Filing- Financial", "Integrated Filing- Governance", "Financial Result Updates", "Trading Plan under PIT",
    "Code of Conduct under SEBI(PIT) Reg., 2015", "Amendment to AOA/MOA", "Corrigendum", "Revised Record date",
    "Clarification - Financial Results", "Reply to Clarification- Financial results", "Interest Rates Updates",
    "Related Party Transactions", "Allotment of Securities", "Options to purchase securities",
    "Giving guarantees/indemnity/ becoming a surety for third party", "Disclosure under SEBI Takeover Regulations",
    "Resignation of Independent director", "Resignation of Statutory Auditor", "Credit Rating", "Credit Rating- Revision",
    "Credit Rating- New", "Credit Rating- Others", "Limited Review Report", "Demise", "Suspension of Trading",
}
SCHEDULES = re.compile(r"schedule of|link of recording|audio recording|video recording|intimation of (?:schedule|analyst|investor)", re.I)
# subjects whose letter is opened for the model, the most telling first (the order decides what is kept when space runs out)
LETTERS = (
    "Bagging/Receiving of orders/contracts", "Awarding of order(s)/contract(s)", "Adoption of new line(s) of business",
    "Product launch", "Agreements", "Memorandum of Understanding/Agreements", "Joint Venture",
    "Arrangements for strategic, technical, manufacturing, or marketing tie up", "Acquisition", "Incorporation",
    "Commencement of commercial production/operations", "Capacity addition",
    "Granting/withdrawal/surrender/cancellation/suspension of key licenses/ regulatory approvals",
    "Diversification/Disinvestment", "Amalgamation/Merger", "Scheme of Arrangement", "Sale or disposal",
    "Press Release", "Press Release (Revised)", "Monthly Business Updates", "Disclosure of material issue", "Updates",
    "General Updates",
)


@dataclass
class Section:
    id: str
    kind: str            # transcript, presentation, report, filing
    date: str
    title: str
    text: str
    doc_id: str = ""     # the id of the document in the store (a filing's ann_id)


@dataclass
class Pack:
    symbol: str
    company: str
    as_of: dt.date
    facts: dict
    sections: list = field(default_factory=list)
    left_out: list = field(default_factory=list)

    def get(self, ident: str) -> Section | None:
        return next((s for s in self.sections if s.id == ident), None)


def tidy(text: str) -> str:
    """The text with page furniture thinned: runs of blank lines and of spaces cut down."""
    text = re.sub(r"[ \t ]+", " ", text.replace("\f", "\n"))
    return re.sub(r"\n\s*\n\s*\n+", "\n\n", text).strip()


_SUBJECT = re.compile(r"^\s*(?:sub(?:ject)?|re)\s*[:.\-–—]", re.I | re.M)
_SALUTE = re.compile(r"^\s*dear (?:sir|madam|sirs)[^\n]*\n", re.I | re.M)
_SIGNED = re.compile(r"\n\s*(?:thanking you|yours (?:faithfully|sincerely|truly)|for and on behalf of)\b", re.I)


def letter_opening(text: str, chars: int) -> str:
    """The opening of a letter without its address block and its signature: from the subject line (else from after
    the salutation), `chars` characters; what is annexed after the signature follows where there is room."""
    t = tidy(text)
    m = _SUBJECT.search(t[:3000]) or _SALUTE.search(t[:3000])
    body = t[m.start():] if m else t
    cut = _SIGNED.search(body)
    if cut and cut.start() > 80:
        rest = body[cut.end():]
        after = re.search(r"\n\s*(?:annexure|press release|media release|enclos)", rest, re.I)
        body = body[:cut.start()] + ("\n" + rest[after.start():] if after else "")
    return body[:chars].strip()


def quarterly(symbol: str) -> dict[str, dict[str, float]]:
    """{line: {quarter: value}} of the company's quarterly results on file."""
    path = D.INDIA / "QuarterlyResults" / "NiftyTotalMarket" / f"{symbol}.csv"
    if not path.exists():
        return {}
    out = {}
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    head = rows[0][2:]
    for r in rows[1:]:
        vals = {}
        for q, v in zip(head, r[2:]):
            try:
                vals[q] = float(v)
            except ValueError:
                pass
        out.setdefault(r[0], vals)
    return out


def facts(symbol: str, earnings: dict) -> dict:
    """The company's size and growth from its reported results: sales (a lender's revenue) of the last four quarters
    and of the four before, in ₹ crore; the latest quarter; the industry."""
    q = quarterly(symbol)
    line = q.get("Sales") or q.get("Revenue") or {}
    quarters = list(line)
    last4, before4 = quarters[-4:], quarters[-8:-4]
    ttm = sum(line[p] for p in last4) if len(last4) == 4 else None
    prev = sum(line[p] for p in before4) if len(before4) == 4 else None
    return {"sales_ttm_cr": ttm, "sales_prev_ttm_cr": prev, "sales_ttm_to": quarters[-1] if quarters else "",
            "sales_latest_quarter_cr": line.get(quarters[-1]) if quarters else None,
            "sales_growth_latest_quarter": earnings.get("sales_growth"), "opm_pct": earnings.get("opm"),
            "industry": earnings.get("industry") or "", "broad_industry": earnings.get("broad_industry") or "",
            "market_value_rank": earnings.get("rank")}


def build(symbol: str, company: str, as_of: dt.date, filings: list[dict], documents: list[dict], earnings: dict,
          text_of=D.text_of) -> Pack:
    """The pack of one company. `filings` are its rows of the filings file; `documents` the rows of the documents
    file for it (those read)."""
    p = Pack(symbol, company, as_of, facts(symbol, earnings))
    first = (as_of - dt.timedelta(days=K.READ_DAYS)).isoformat()
    last = as_of.isoformat()
    docs = [d for d in documents if d["status"] == "read" and first <= d["date"] <= last]
    by_kind = {k: sorted((d for d in docs if d["kind"] == k), key=lambda d: (d["date"], d["id"]), reverse=True)
               for k in ("transcript", "presentation")}
    budget = K.PACK_CHARS
    for kind, letter, most, each in (("transcript", "T", K.CALLS_READ, K.CALL_CHARS), ("presentation", "P", K.PRESENTATIONS_READ, K.PRESENTATION_CHARS)):
        for i, d in enumerate(by_kind[kind], 1):
            if i > most:
                p.left_out.append(f"{len(by_kind[kind]) - most} older {kind}s of the year")
                break
            text = tidy(text_of(d))
            if len(text) > each:
                p.left_out.append(f"the end of {letter}{i} (it runs to {len(text):,} characters)")
            text = text[:each]
            if len(text) > budget - K.FILINGS_CHARS:
                p.left_out.append(f"{letter}{i} and older {kind}s (the pack is full)")
                break
            budget -= len(text)
            title = "Earnings call or investor call transcript" if kind == "transcript" else "Investor presentation"
            p.sections.append(Section(f"{letter}{i}", kind, d["date"], title, text, d["id"]))
    if not p.sections:                         # nothing said to investors on file: the latest annual report's opening
        reports = sorted((d for d in documents if d["status"] == "read" and d["kind"] == "report"
                          and (as_of - dt.timedelta(days=K.WINDOW_DAYS)).isoformat() <= d["date"] <= last), key=lambda d: d["date"])
        if reports:
            text = tidy(text_of(reports[-1]))
            if len(text) > K.REPORT_CHARS:
                p.left_out.append(f"the annual report after its first {K.REPORT_CHARS:,} characters (its financial statements and notes)")
            p.sections.append(Section("R1", "report", reports[-1]["date"], f"Annual report for the year to {reports[-1]['date']} (its opening part)",
                                      text[:K.REPORT_CHARS], reports[-1]["id"]))
    # the filings of the year that are not housekeeping, oldest first
    letters = {d["id"]: d for d in documents if d["status"] == "read" and d["kind"] == "filing"}
    year = [f for f in sorted(filings, key=lambda f: (f["date"], f.get("time", ""), f["ann_id"]))
            if first <= f["date"] <= last and f["category"] not in NOISE
            and not (f["category"].startswith("Analysts/Institutional") or f["category"] == "Investor Presentation")
            and not SCHEDULES.search(f["headline"])]
    if len(year) > K.FILINGS_LISTED:
        p.left_out.append(f"{len(year) - K.FILINGS_LISTED} older filings of the year (the newest {K.FILINGS_LISTED} are listed)")
        year = year[-K.FILINGS_LISTED:]
    # which letters are opened: by how telling the subject is, then the newest
    rank = {c: i for i, c in enumerate(LETTERS)}
    openable = sorted((f for f in year if f["category"] in rank and f["ann_id"] in letters),
                      key=lambda f: (rank[f["category"]], -int(f["date"].replace("-", ""))))
    room, opened = K.FILINGS_CHARS, {}
    for f in openable:
        body = letter_opening(text_of(letters[f["ann_id"]]), K.LETTER_CHARS)
        if len(body) < 80:
            continue
        if len(body) > room:
            p.left_out.append(f"the letters of {len(openable) - len(opened)} filings (their headlines are listed)")
            break
        room -= len(body)
        opened[f["ann_id"]] = body
    for i, f in enumerate(year, 1):
        head = re.sub(r"^.*?has informed the Exchange (?:regarding|about)\s*", "", f["headline"], flags=re.I).strip() or f["headline"]
        p.sections.append(Section(f"F{i:03d}", "filing", f["date"], f"{f['category']} — {head[:400]}", opened.get(f["ann_id"], ""), f["ann_id"]))
    return p


def index(p: Pack) -> dict:
    """What the pack held, without its text: enough to build the same pack again from the store."""
    return {"as_of": p.as_of.isoformat(), "facts": p.facts, "left_out": p.left_out,
            "sections": [{"id": s.id, "kind": s.kind, "date": s.date, "title": s.title, "doc_id": s.doc_id,
                          "opened": bool(s.text) if s.kind == "filing" else True} for s in p.sections]}


def restore(symbol: str, company: str, given: dict, documents: list[dict], text_of=D.text_of) -> Pack:
    """The pack a reading was made from, built again from its index and the store."""
    by = {(d["kind"], d["id"]): d for d in documents if d["status"] == "read"}
    limit = {"transcript": K.CALL_CHARS, "presentation": K.PRESENTATION_CHARS, "report": K.REPORT_CHARS}
    p = Pack(symbol, company, dt.date.fromisoformat(given["as_of"]), given.get("facts", {}), left_out=given.get("left_out", []))
    for s in given.get("sections", []):
        d = by.get((s["kind"], s["doc_id"]))
        if s["kind"] == "filing":
            text = letter_opening(text_of(d), K.LETTER_CHARS) if (d and s.get("opened")) else ""
        else:
            text = tidy(text_of(d))[:limit[s["kind"]]] if d else ""
        p.sections.append(Section(s["id"], s["kind"], s["date"], s["title"], text, s["doc_id"]))
    return p


def money(x: float | None) -> str:
    return "not on file" if x is None else f"₹{x:,.0f} crore"


def render(p: Pack) -> str:
    """The pack as the text the model reads."""
    f = p.facts
    L = [f"COMPANY: {p.company} (NSE: {p.symbol})", f"TODAY: {p.as_of.isoformat()}",
         f"INDUSTRY (the data source's label): {f['industry'] or 'not on file'}",
         "", "FIGURES FROM ITS REPORTED RESULTS (consolidated where the company reports so):",
         f"- Sales of the last four quarters (to {f['sales_ttm_to'] or '—'}): {money(f['sales_ttm_cr'])}",
         f"- Sales of the four quarters before: {money(f['sales_prev_ttm_cr'])}",
         f"- Sales of the latest quarter: {money(f['sales_latest_quarter_cr'])}"
         + ("" if f["sales_growth_latest_quarter"] is None else f" ({f['sales_growth_latest_quarter'] * 100:+.1f}% on the same quarter a year earlier)"),
         f"- Operating margin of the latest quarter: {'not on file' if f['opm_pct'] is None else str(round(f['opm_pct'])) + '%'}",
         "", "DOCUMENTS"]
    talk = [s for s in p.sections if s.kind != "filing"]
    files = [s for s in p.sections if s.kind == "filing"]
    for s in talk:
        L += ["", f"===== [{s.id}] {s.title}, filed {s.date} =====", s.text]
    L += ["", f"===== FILINGS WITH THE EXCHANGE, {len(files)} of the last year, oldest first ====="]
    for s in files:
        L.append(f"[{s.id}] {s.date} | {s.title}")
        if s.text:
            L += ["    | " + line for line in s.text.splitlines() if line.strip()]
    if p.left_out:
        L += ["", "LEFT OUT FOR LENGTH: " + "; ".join(p.left_out) + "."]
    if not talk:
        L += ["", "NOTE: no call transcript, presentation or annual report of this company is on file."]
    return "\n".join(L)
