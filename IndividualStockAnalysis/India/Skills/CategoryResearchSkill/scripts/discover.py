"""
discover.py — leads from beyond the stores.

The sweep can only read a company whose documents are on file, and the
stores were built for the NiftyTotalMarket constituents. A category's
specialists are often smaller than that — SME-board listings, BSE-only
names. This module finds LEADS among every listed company
(ListedUniverse/listed_universe.csv: NSE main board, NSE Emerge, BSE),
by three routes, none of which is evidence:

  name       the company's own name carries the category
             ("TechD Cybersecurity Limited")
  knowledge  the reading model, shown the whole list of listed names,
             names the companies it knows to sell in the category
  nominated  a name someone put forward — reference/nominated/<category>.csv
             (symbol, name, source, note): a chart, an article, a hunch
  earlier    a company fetched into the stores as a lead for this category
             in an earlier run stays a lead in every later one

A lead with no document on file is ONBOARDED — its statements, calls,
reports and filings fetched into the stores by
ListedUniverse/onboard_companies.py, from the exchanges and screener.in —
and is then read and placed like any other company, on its own documents
and a quote found in them. A lead decides nothing.
"""

from __future__ import annotations

import csv
import re
import subprocess
import sys
from pathlib import Path

import category as CAT
import corpus as C
import identify as I

HERE = Path(__file__).resolve().parent
LISTED_DIR = C.INDIA / "ListedUniverse"
LISTED = LISTED_DIR / "listed_universe.csv"
REGISTRY = LISTED_DIR / "onboarded_companies.csv"
ONBOARD = LISTED_DIR / "onboard_companies.py"
NOMINATED = HERE.parent / "reference" / "nominated"
MAX_ONBOARD = 60
_DROP = {"limited", "ltd", "the", "india", "indian", "company", "co", "corporation", "corp", "pvt", "private", "and"}


def _csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def listed() -> dict[str, dict]:
    """Every listed company, by symbol."""
    return {r["symbol"]: r for r in _csv(LISTED)}


def registry() -> dict[str, dict]:
    return {r["symbol"]: r for r in _csv(REGISTRY)}


def name_key(name: str) -> tuple[str, ...]:
    """A company name as comparable words: 'Quick Heal Technologies Ltd.'
    → ('quick', 'heal', 'technologies')."""
    words = re.findall(r"[a-z0-9]+", (name or "").lower().replace("&", " and "))
    return tuple(w for w in words if w not in _DROP)


def resolve_name(name: str, lst: dict[str, dict]) -> tuple[str, str]:
    """A put-forward name → (symbol, '') or ('', why not). Exact words
    first; else the name's words must open exactly one listed name."""
    want = name_key(name)
    if not want:
        return "", "no name given"
    exact = [s for s, r in lst.items() if name_key(r["company_name"]) == want]
    if len(exact) == 1:
        return exact[0], ""
    opens = [s for s, r in lst.items() if name_key(r["company_name"])[:len(want)] == want]
    pool = exact or opens
    if len(pool) == 1:
        return pool[0], ""
    if not pool:
        return "", "not found on the NSE or BSE lists"
    return "", "matches several listed companies: " + ", ".join(sorted(pool)[:5])


def nominated(cat) -> tuple[dict[str, dict], list[dict]]:
    """({symbol: row}, [rows that could not be placed on the exchange lists])."""
    lst = listed()
    uni = C.universe()
    found, lost = {}, []
    for r in _csv(NOMINATED / f"{cat.slug}.csv"):
        sym = (r.get("symbol") or "").strip().upper()
        why = ""
        if sym and sym not in lst and sym not in uni:
            sym, why = "", f"symbol {sym} is not on the NSE or BSE lists"
        if not sym and not why:
            sym, why = resolve_name(r.get("name", ""), lst)
        if sym:
            found[sym] = r
        else:
            lost.append({**r, "why": why})
    return found, lost


def name_leads(cat, lst: dict[str, dict]) -> dict[str, str]:
    """Listed companies whose own name carries the category."""
    words = [w for w in dict.fromkeys(cat.strong + cat.aliases) if w]
    rx = CAT.compile_terms(words)
    # a one-word form of the category inside a longer word of the name: 'Cybersecurity', 'Infosec'
    glued = [re.sub(r"[^a-z0-9]", "", w.lower()) for w in words]
    glued = [g for g in glued if len(g) >= 7]
    out = {}
    for s, r in lst.items():
        name = r["company_name"]
        flat = re.sub(r"[^a-z0-9]", "", name.lower())
        if (rx and rx.search(name)) or any(g in flat for g in glued):
            out[s] = name
    return out


def knowledge_leads(cat, lst: dict[str, dict], allow_ai: bool = True, runner=None) -> dict:
    """The reading model's own knowledge over every listed name AND every
    company in the stores. {'status', 'named': {symbol: {what, confidence}}}."""
    uni = C.universe()
    names = {s: {"company": r["company_name"], "industry": r["exchange"]} for s, r in lst.items()}
    for s, r in uni.items():
        names[s] = {"company": r["company"], "industry": r["industry"] or names.get(s, {}).get("industry", "")}
    return I.knowledge_sweep(cat, names, allow_ai=allow_ai, runner=runner, key="knowledge-listed", workers=4)


def leads(cat, allow_ai: bool = True, runner=None) -> dict:
    """Every lead, with the route(s) that gave it.
    {'rows': {symbol: {symbol, company, exchange, routes: [...], note}},
     'knowledge': {...}, 'not_listed': [nominated rows not on the lists], 'listed': n}"""
    lst = listed()
    uni = C.universe()
    rows: dict[str, dict] = {}

    def add(sym, route, note=""):
        src = lst.get(sym) or {}
        name = src.get("company_name") or (uni.get(sym) or {}).get("company", sym)
        row = rows.setdefault(sym, {"symbol": sym, "company": name.title() if name.isupper() else name,
                                    "exchange": src.get("exchange", "NSE" if sym in uni else ""), "routes": [],
                                    "note": ""})
        if route not in row["routes"]:
            row["routes"].append(route)
        if note and not row["note"]:
            row["note"] = note

    for s in name_leads(cat, lst):
        add(s, "name")
    know = knowledge_leads(cat, lst, allow_ai=allow_ai, runner=runner) if lst or uni else {"status": "no list", "named": {}}
    for s, k in know["named"].items():
        add(s, "knowledge", k.get("what", ""))
    nom, lost = nominated(cat)
    for s, r in nom.items():
        add(s, "nominated", (r.get("source") or "").strip())
    # a lead stays a lead: the model's list of names varies a little from run to run, so every company
    # once fetched into the stores as a lead for THIS category is read again, whoever names it today
    mine = f"category lead: {cat.name}".lower()
    for s, r in registry().items():
        if (r.get("reason") or "").lower().startswith(mine):
            add(s, "earlier lead")
    return {"rows": rows, "knowledge": know, "not_listed": lost, "listed": len(lst)}


def to_onboard(lead_rows: dict[str, dict], limit: int = MAX_ONBOARD) -> tuple[list[str], list[str]]:
    """(leads to fetch now, leads left for a later run). A lead is fetched
    when no call, report or presentation of it is on file and it has not
    been onboarded before — a second attempt is `onboard_companies.py --force`."""
    reg = registry()
    need = [s for s in lead_rows if s not in reg and not has_documents(s)]
    # the leads more than one route gave first, then nominated, then the rest
    need.sort(key=lambda s: (-len(lead_rows[s]["routes"]), "nominated" not in lead_rows[s]["routes"], s))
    return need[:limit], need[limit:]


def has_documents(sym: str) -> bool:
    return bool(any((C.CALLS / f"{v}.pdf").exists() for v in C._variants(sym))
                or any(any((b / v).glob("*.txt")) for b in (C.REPORTS, C.DECKS) for v in C._variants(sym)
                       if (b / v).is_dir()))


def onboard(symbols: list[str], reason: str, note=print, timeout: int = 6 * 3600) -> str:
    """The stores' own onboarding script, in its own process."""
    if not symbols:
        return "nothing to onboard"
    if not ONBOARD.exists():
        return "failed: ListedUniverse/onboard_companies.py is missing"
    proc = subprocess.Popen([sys.executable, str(ONBOARD), "--only", ",".join(symbols), "--reason", reason],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, cwd=str(LISTED_DIR))
    tail = ""
    try:
        for line in proc.stdout:
            tail = line.strip() or tail
            note("[onboard] " + line.rstrip()[:200])
        proc.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        proc.kill()
        return "failed: timed out"
    return "ok" if proc.returncode == 0 else f"failed: {tail[-160:]}"
