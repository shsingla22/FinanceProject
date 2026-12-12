"""
corpus.py — every stored document of every company, swept for a category.

The stores, all read from disk (no network):

  name           the company's name and the exchange's industry tag
  overview       the AnalystSkill's "About the business" — what the
                 company does and its parts, written from its calls
  calls          three years of conference-call transcripts
  presentations  investor presentations
  annual_reports annual reports
  filings        every exchange filing of the last ~2.5 years: the
                 headline and the first pages of its attachment

A sweep returns, per company, how many documents of each store were on
file, how often the category's terms occur in each, and the PASSAGES —
the text around every strong term, with where it came from and a
mechanical first reading of its role: does the company SELL this
("our cyber security practice won…") or is it describing its OWN USE or
exposure ("the risk committee reviewed cyber risk")? The reading model
makes the decision later; the role only orders and shortlists.
"""

from __future__ import annotations

import csv
import gzip
import json
import re
import shutil
import subprocess
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDIA = HERE.parents[2]
UNIVERSE = "NiftyTotalMarket"
CONSTITUENTS = INDIA / UNIVERSE / "niftytotalmarket_constituents.csv"
CALLS = INDIA / "ConferenceCalls" / UNIVERSE
CALL_TEXT = CALLS / ".category_text_cache"
REPORTS = INDIA / "AnnualReports" / UNIVERSE
DECKS = INDIA / "InvestorPresentations" / UNIVERSE
FILINGS = INDIA / "Announcements" / UNIVERSE
OVERVIEWS = INDIA / "Skills" / "AnalystSkill" / ".overview_cache.json"
STORED_ANALYSIS = INDIA / "Analysis" / "NiftyTotalMarketAnalysis" / "QualityAnalysis"

STORES = ("name", "overview", "calls", "presentations", "annual_reports", "filings")
STORE_WORDS = {"name": "company name", "overview": "business description", "calls": "conference calls",
               "presentations": "investor presentations", "annual_reports": "annual reports",
               "filings": "exchange filings"}
WINDOW = 320                 # characters kept either side of a term
PER_DOC = 6                  # passages kept per document …
PER_STORE = 14               # … and per store, best first
HIGHLIGHT_PER_STORE = 5      # passages kept per store for a highlight
SWEEP_VERSION = "s2"

# The company speaking as a SELLER of the thing.
SELL_RX = re.compile(
    r"\b(?:our|we|company'?s?)\b[^.\n]{0,90}\b(?:offer|provid|deliver|sell|launch|practice|portfolio|solution|"
    r"platform|product|capabilit|business|service line|suite)|"
    r"\b(?:revenue|order book|orders?|deals?|contracts?|customers?|clients?|won|wins?|pipeline|segment|vertical|"
    r"service lines?|business unit|offerings?|go[- ]to[- ]market|partnership|partnered|acquired|acquisition|"
    r"market share|product launch|managed services?|practice)\b", re.I)
# The company speaking about ITSELF as a user, or about its exposure.
OWN_RX = re.compile(
    r"\b(?:risks?|threats?|incidents?|breach(?:es)?|attacks?|polic(?:y|ies)|committee|audit(?:s|or|ors)?|"
    r"awareness|training|insurance|mitigat\w+|safeguard\w*|compliance|business continuity|governance|"
    r"framework|internal controls?|our (?:it )?systems|our (?:it )?infrastructure|board of directors|"
    r"vulnerabilit\w+ of (?:our|the company))\b", re.I)
PAGE_RX = re.compile(r"=== page (\d+) ===")
CALL_RX = re.compile(r"^\s*Call:\s*([A-Z][a-z]{2}\s+\d{4})\s*$", re.M)


# ------------------------------------------------------------- the universe

ONBOARDED = INDIA / "ListedUniverse" / "onboarded_companies.csv"


def universe() -> dict[str, dict]:
    """Every company the stores can hold documents for: the
    NiftyTotalMarket constituents file, and the companies brought into
    the stores from outside it (ListedUniverse/onboarded_companies.csv)."""
    out = {}
    with open(CONSTITUENTS, newline="") as fh:
        for r in csv.DictReader(fh):
            sym = (r.get("nse_symbol") or "").strip()
            if sym:
                out[sym] = {"symbol": sym, "company": (r.get("company_name") or sym).strip(),
                            "industry": (r.get("industry") or "").strip(), "source": (r.get("source") or "").strip(),
                            "mcap_rank": int(r["mcap_rank"]) if (r.get("mcap_rank") or "").strip().isdigit() else None,
                            "exchange": "NSE", "ticker": sym}
    if ONBOARDED.exists():
        with open(ONBOARDED, newline="") as fh:
            for r in csv.DictReader(fh):
                sym = (r.get("symbol") or "").strip()
                if not sym:
                    continue
                if sym in out:
                    out[sym]["onboarded"] = True
                    # the size list writes some names in clipped capitals ("ESDS SOFTWARE SOLUTION L")
                    if out[sym]["company"].isupper() and (r.get("company_name") or "").strip():
                        out[sym]["company"] = r["company_name"].strip()
                    continue
                out[sym] = {"symbol": sym, "company": (r.get("company_name") or sym).strip().title()
                            if (r.get("company_name") or "").isupper() else (r.get("company_name") or sym).strip(),
                            "industry": "", "source": "onboarded", "mcap_rank": None, "onboarded": True,
                            "exchange": (r.get("exchange") or "").strip(), "ticker": (r.get("ticker") or sym).strip()}
    return out


def _variants(sym: str) -> list[str]:
    return list(dict.fromkeys([sym, sym.replace("&", "_AND_"), sym.replace("&", "_")]))


# --------------------------------------------------------------- the texts

def call_text(sym: str) -> str:
    """The merged transcript PDF as text, cached beside the PDFs."""
    pdf = next((CALLS / f"{v}.pdf" for v in _variants(sym) if (CALLS / f"{v}.pdf").exists()), None)
    if pdf is None:
        return ""
    cache = CALL_TEXT / f"{pdf.stem}.txt"
    if cache.exists() and cache.stat().st_mtime >= pdf.stat().st_mtime:
        return cache.read_text(errors="replace")
    text = ""
    exe = shutil.which("pdftotext")
    if exe:
        try:
            text = subprocess.run([exe, "-q", str(pdf), "-"], capture_output=True, timeout=300
                                  ).stdout.decode("utf-8", "replace").replace("\f", "\n")
        except (subprocess.SubprocessError, OSError):
            text = ""
    if not text.strip():
        try:
            import PyPDF2                                   # noqa: PLC0415
            text = "\n".join((pg.extract_text() or "") for pg in PyPDF2.PdfReader(str(pdf), strict=False).pages)
        except Exception:                                   # noqa: BLE001
            text = ""
    CALL_TEXT.mkdir(parents=True, exist_ok=True)
    cache.write_text(text, encoding="utf-8")
    return text


_OVERVIEWS: dict | None = None


def overview_text(sym: str) -> str:
    """What the company does, from the AnalystSkill's stored overview; the
    stored report's 'About the business' section when the cache has none."""
    global _OVERVIEWS
    if _OVERVIEWS is None:
        try:
            _OVERVIEWS = json.loads(OVERVIEWS.read_text()) if OVERVIEWS.exists() else {}
        except json.JSONDecodeError:
            _OVERVIEWS = {}
    ov = (_OVERVIEWS.get(sym) or {}).get("overview") or {}
    if ov.get("what_it_does"):
        parts = "\n".join(f"- {p.get('name', '')}: {p.get('what', '')}" for p in ov.get("parts") or [])
        return f"{ov['what_it_does']}\n{parts}".strip()
    for v in _variants(sym):
        p = STORED_ANALYSIS / f"{v}_analysis.md"
        if p.exists():
            m = re.search(r"^## About the business\s*\n(.*?)(?=^## )", p.read_text(errors="replace"), re.S | re.M)
            if m:
                return m.group(1).strip()
    return ""


def _folder(base: Path, sym: str) -> Path | None:
    return next((base / v for v in _variants(sym) if (base / v).is_dir()), None)


def documents(sym: str) -> list[dict]:
    """Every stored text document of one company, filings apart:
    [{store, label, ref, text}]. `ref` is the path under India/."""
    docs = []
    ov = overview_text(sym)
    if ov:
        docs.append({"store": "overview", "label": "About the business (AnalystSkill)", "ref": "", "text": ov})
    ct = call_text(sym)
    if ct.strip():
        marks = list(CALL_RX.finditer(ct))
        pdf = next((f"ConferenceCalls/{UNIVERSE}/{v}.pdf" for v in _variants(sym) if (CALLS / f"{v}.pdf").exists()), "")
        if not marks:
            docs.append({"store": "calls", "label": "Conference calls", "ref": pdf, "text": ct})
        for i, m in enumerate(marks):
            end = marks[i + 1].start() if i + 1 < len(marks) else len(ct)
            docs.append({"store": "calls", "label": f"Call, {m.group(1)}", "ref": pdf, "text": ct[m.end():end]})
    for store, base, word in (("annual_reports", REPORTS, ""), ("presentations", DECKS, "")):
        folder = _folder(base, sym)
        if folder is None:
            continue
        for f in sorted(folder.glob("*.txt")):
            label = f.stem.replace("_", " ")
            if store == "presentations":
                label = "Presentation, " + f.stem.split("_")[0]
            docs.append({"store": store, "label": label, "ref": str(f.relative_to(INDIA)),
                         "text": f.read_text(errors="replace")})
    return docs


_FILINGS: dict | None = None


def filings_by_symbol() -> dict[str, list[dict]]:
    """Every universe filing on file, by symbol: date, category, headline,
    attachment URL and the stored first-pages text file."""
    global _FILINGS
    if _FILINGS is None:
        _FILINGS = {}
        p = FILINGS / "_all_filings.csv.gz"
        if p.exists():
            csv.field_size_limit(10 ** 9)
            with gzip.open(p, "rt", newline="", errors="replace") as fh:
                for r in csv.DictReader(fh):
                    _FILINGS.setdefault(r.get("symbol", ""), []).append(r)
    return _FILINGS


def filing_documents(sym: str, rows: list[dict]) -> list[dict]:
    docs = []
    for r in rows:
        text = (r.get("headline") or "")
        tf = (r.get("first_text") or "").strip()
        if tf:
            p = FILINGS / tf
            if p.exists():
                text += "\n" + p.read_text(errors="replace")
        docs.append({"store": "filings", "label": f"Filing, {r.get('date', '')} — {(r.get('category') or '').strip()}",
                     "ref": (r.get("attachment") or "").strip(), "text": text, "date": r.get("date", "")})
    return docs


# ------------------------------------------------------------ the passages

def _clean(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def role_of(passage: str, own_use_rx: re.Pattern | None = None) -> str:
    """A mechanical first reading of one passage: 'sells' | 'own use' |
    'mixed' | 'mention'. The category's own-use phrases count double —
    'cyber security policy' is a policy, whatever else is said nearby."""
    sell = len(SELL_RX.findall(passage))
    own = len(OWN_RX.findall(passage)) + (2 * len(own_use_rx.findall(passage)) if own_use_rx else 0)
    if sell == 0 and own == 0:
        return "mention"
    if sell > own:
        return "sells"
    if own > sell:
        return "own use"
    return "mixed"


def passages_in(text: str, cat, per_doc: int = PER_DOC) -> tuple[int, int, list[dict]]:
    """(strong hits, supporting hits, passages) for one document. A
    passage is the text around a strong term, cut at sentence ends;
    overlapping windows merge into one."""
    strong = [m for m in cat.strong_rx.finditer(text)]
    supporting = len(cat.supporting_rx.findall(text)) if cat.supporting_rx else 0
    if not strong:
        return 0, supporting, []
    spans: list[list] = []
    for m in strong:
        a, b = max(0, m.start() - WINDOW), min(len(text), m.end() + WINDOW)
        head = text[a:m.start()]
        cut = max(head.rfind(". "), head.rfind(".\n"), head.rfind("\n\n"))
        if cut != -1 and len(head) - cut < WINDOW:
            a += cut + 1
        tail = text[m.end():b]
        stops = [i for i in (tail.find(". ", 60), tail.find(".\n", 60), tail.find("\n\n", 60)) if i != -1]
        if stops:
            b = m.end() + min(stops) + 1
        if spans and a <= spans[-1][1]:
            spans[-1][1] = max(spans[-1][1], b)
            spans[-1][2].append(m.group(0))
        else:
            spans.append([a, b, [m.group(0)], m.start()])
    out = []
    for a, b, terms, at in spans:
        body = _clean(PAGE_RX.sub(" ", text[a:b]))
        page = None
        pm = None
        for pm in PAGE_RX.finditer(text, 0, at):             # the page the term itself is on
            pass
        if pm:
            page = int(pm.group(1))
        out.append({"text": body[:1400], "terms": sorted({_clean(t).lower() for t in terms}), "page": page,
                    "role": role_of(body, cat.own_use_rx)})
    out.sort(key=lambda p: ({"sells": 0, "mixed": 1, "mention": 2, "own use": 3}[p["role"]], -len(p["terms"])))
    return len(strong), supporting, out[:per_doc]


def sweep_company(sym: str, meta: dict, cat, filing_rows: list[dict] | None = None) -> dict:
    """One company's evidence for the category across every store."""
    ev = {"symbol": sym, "company": meta.get("company", sym), "industry": meta.get("industry", ""),
          "documents": {s: 0 for s in STORES}, "strong": {s: 0 for s in STORES},
          "supporting": {s: 0 for s in STORES}, "roles": {s: {} for s in STORES}, "passages": []}
    name = f"{meta.get('company', '')} — {meta.get('industry', '')}"
    ev["documents"]["name"] = 1
    if cat.strong_rx.search(name):
        ev["strong"]["name"] = 1
        ev["passages"].append({"store": "name", "label": "Company name / industry tag", "ref": "", "text": name,
                               "terms": [], "page": None, "role": "sells"})
    docs = documents(sym) + filing_documents(sym, filing_rows or [])
    by_store: dict[str, list[dict]] = {}
    marks = {k: {"hits": {}, "found": []} for k in getattr(cat, "highlights", {})}
    for d in docs:
        s = d["store"]
        ev["documents"][s] += 1
        for k, h in getattr(cat, "highlights", {}).items():
            if not d["text"] or not h["rx"].search(d["text"]):
                continue

            class _Mark:                           # the same cutter, cut around the highlight's terms
                strong_rx, supporting_rx, own_use_rx = h["rx"], None, cat.own_use_rx
            n, _supp, ps = passages_in(d["text"], _Mark, per_doc=3)
            marks[k]["hits"][s] = marks[k]["hits"].get(s, 0) + n
            for p in ps:
                p.update(store=s, label=d["label"], ref=d["ref"])
                if d.get("date"):
                    p["date"] = d["date"]
                marks[k]["found"].append(p)
        if not d["text"] or not cat.any_rx.search(d["text"]):
            continue
        n_strong, n_supp, ps = passages_in(d["text"], cat)
        ev["strong"][s] += n_strong
        ev["supporting"][s] += n_supp
        for p in ps:
            p.update(store=s, label=d["label"], ref=d["ref"])
            if d.get("date"):
                p["date"] = d["date"]
            by_store.setdefault(s, []).append(p)
    order = {"sells": 0, "mixed": 1, "mention": 2, "own use": 3}
    for s, ps in by_store.items():
        for p in ps:
            ev["roles"][s][p["role"]] = ev["roles"][s].get(p["role"], 0) + 1
        # newest first inside a role: the latest call says what the business is now
        ps.sort(key=lambda p: (order[p["role"]], _recency(p)))
        ev["passages"] += ps[:PER_STORE]
    if marks:
        rank = {"overview": 0, "calls": 1, "presentations": 2, "filings": 3, "annual_reports": 4}
        ev["highlights"] = {}
        for k, m in marks.items():
            kept: list[dict] = []
            for s in sorted({p["store"] for p in m["found"]}, key=lambda x: rank.get(x, 9)):
                ps = sorted((p for p in m["found"] if p["store"] == s), key=lambda p: (order[p["role"]], _recency(p)))
                kept += ps[:HIGHLIGHT_PER_STORE]
            ev["highlights"][k] = {"hits": m["hits"], "passages": kept}
    return ev


def supporting_passages(sym: str, cat, limit: int = 12) -> list[dict]:
    """For a LEAD whose documents never use a strong term: the text
    around the category's SUPPORTING terms instead, so a company that
    describes itself in other words ("PKI", "digital signature
    certificates") is still read rather than passed over unread. Not
    part of the sweep — nobody is shortlisted on these."""
    if cat.supporting_rx is None:
        return []

    class _Loose:                                  # the same cutter, cut around the supporting terms
        strong_rx, supporting_rx, own_use_rx = cat.supporting_rx, None, cat.own_use_rx
    order = {"sells": 0, "mixed": 1, "mention": 2, "own use": 3}
    stores = {"overview": 0, "calls": 1, "presentations": 2, "filings": 3, "annual_reports": 4}
    found = []
    docs = documents(sym) + filing_documents(sym, filings_by_symbol().get(sym, []))
    for d in docs:
        if not d["text"] or not cat.supporting_rx.search(d["text"]):
            continue
        for p in passages_in(d["text"], _Loose, per_doc=3)[2]:
            p.update(store=d["store"], label=d["label"], ref=d["ref"], supporting_only=True)
            found.append(p)
    found.sort(key=lambda p: (order[p["role"]], stores.get(p["store"], 9), _recency(p)))
    return found[:limit]


_MONTHS = {m: i for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}


def _recency(p: dict) -> tuple:
    """Sort key, newest first, from the passage's own label or date."""
    if p.get("date"):
        y, m = p["date"][:4], p["date"][5:7]
        return (-int(y), -int(m)) if y.isdigit() and m.isdigit() else (0, 0)
    m = re.search(r"([A-Z][a-z]{2}) (\d{4})", p.get("label", ""))
    if m and m.group(1).lower() in _MONTHS:
        return (-int(m.group(2)), -_MONTHS[m.group(1).lower()])
    m = re.search(r"(\d{4})(?:-(\d{2}))?", p.get("label", ""))
    if m:
        return (-int(m.group(1)), -int(m.group(2) or 0))
    return (0, 0)


def _work(args):
    sym, meta, cat_dict, rows = args
    import category as CAT                                  # noqa: PLC0415
    cat = CAT.Category(cat_dict["name"], cat_dict, cat_dict.get("source", "curated"), key=cat_dict.get("slug"))
    return sweep_company(sym, meta, cat, rows)


def sweep(cat, symbols: list[str] | None = None, workers: int = 4, progress=None) -> dict[str, dict]:
    """The whole universe (or `symbols`) swept for the category."""
    uni = universe()
    syms = [s for s in (symbols or list(uni)) if s in uni]
    fil = filings_by_symbol()
    jobs = [(s, uni[s], cat.as_dict(), fil.get(s, [])) for s in syms]
    out: dict[str, dict] = {}
    if workers <= 1 or len(jobs) < 8:
        for i, j in enumerate(jobs, 1):
            out[j[0]] = _work(j)
            if progress and i % 100 == 0:
                progress(i, len(jobs))
        return out
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for i, ev in enumerate(pool.map(_work, jobs, chunksize=8), 1):
            out[ev["symbol"]] = ev
            if progress and i % 100 == 0:
                progress(i, len(jobs))
    return out


def fingerprint(sym: str, n_filings: int = 0) -> str:
    """What is on file for one company, cheaply: the sweep re-reads a
    company only when this changes."""
    parts = []
    for v in _variants(sym):
        p = CALLS / f"{v}.pdf"
        if p.exists():
            st = p.stat()
            parts.append(f"c{st.st_size}:{st.st_mtime_ns}")
        for tag, base in (("a", REPORTS), ("p", DECKS)):
            d = base / v
            if d.is_dir():
                files = sorted(d.glob("*.txt"))
                parts.append(f"{tag}{len(files)}:{sum(f.stat().st_size for f in files)}")
    parts.append(f"o{len(overview_text(sym))}")
    parts.append(f"f{n_filings}")
    return "|".join(parts)


def fingerprints(symbols: list[str]) -> dict[str, str]:
    fil = filings_by_symbol()
    return {s: fingerprint(s, len(fil.get(s, []))) for s in symbols}
