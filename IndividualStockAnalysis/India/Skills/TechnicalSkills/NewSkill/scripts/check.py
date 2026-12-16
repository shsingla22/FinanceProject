"""
check.py — hold the reading model to the documents.

Every item of a reading carries a quote and the id of the document it is said to be in. Here each quote is looked for
in that document:

  "exact"     the quote is in the document word for word (letters and digits compared; spacing, case and punctuation
              are not, since a PDF's line breaks and quote marks do not survive copying)
  "close"     nearly every run of five words of the quote is in the document, in one stretch of it (a dropped
              word, a number re-spaced)
  "elsewhere" not in the document named but word for word in another document of the pack
  "missing"   not found: the item is not used

An item with no quote that is found is dropped from everything that is scored or counted, and listed as dropped.
A figure in a reading is also checked: an order book, an order value or a revenue the reading gives must be a figure
its own quotes or its documents carry, in some unit (crore, billion, million, lakh).

    verify(answer, pack) -> (the answer with a "found" mark on every quote and unsupported items removed, a tally)
"""
from __future__ import annotations

import copy
import re

EXACT, CLOSE, ELSEWHERE, MISSING = "exact", "close", "elsewhere", "missing"
SHINGLE = 5
CLOSE_SHARE = 0.85       # of the quote's five-word runs found in the document
MIN_WORDS = 4            # a "quote" of fewer words proves nothing
ENUMS = {
    "kind": ("business_line", "product", "geography", "customer_class", "order", "partnership", "acquisition", "capacity", "technology"),
    "newness": ("new_to_company", "adjacent", "more_of_the_same"),
    "stage": ("announced", "developing", "first_orders", "launched", "scaling", "significant"),
    "potential_share_of_sales": ("under_2", "2_to_5", "5_to_10", "10_to_25", "over_25", "unclear"),
}
INDUSTRY_KINDS = ("shortage", "price_increase", "new_technology", "regulation", "demand_shift", "other")
EFFECTS = ("tailwind", "headwind")
STRENGTHS = ("strong", "moderate", "weak")


def words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", (text or "").lower())


def squash(text: str) -> str:
    return " ".join(words(text))


def find(quote: str, document: str) -> str | None:
    """EXACT or CLOSE when the quote is in the document, else None."""
    q = words(quote)
    if len(q) < MIN_WORDS:
        return None
    d = " ".join(words(document))
    if " ".join(q) in d:
        return EXACT
    if len(q) < SHINGLE + 2:
        return None
    runs = [" ".join(q[i:i + SHINGLE]) for i in range(len(q) - SHINGLE + 1)]
    hits = [d.find(r) for r in runs]
    found = [h for h in hits if h >= 0]
    if len(found) / len(runs) < CLOSE_SHARE:
        return None
    # … and in one stretch of the document, not gathered from all over it
    span = max(found) - min(found)
    return CLOSE if span <= 3 * len(" ".join(q)) else None


def locate(quote: str, doc: str, pack) -> str:
    """Where a quote stands: in the document named, in another document of the pack, or nowhere."""
    section = pack.get(doc) if doc else None
    if section is not None:
        hit = find(quote, section.title + "\n" + section.text)
        if hit:
            return hit
    for s in pack.sections:
        if s is not section and find(quote, s.title + "\n" + s.text) == EXACT:
            return ELSEWHERE
    return MISSING


def _mark(item: dict, pack, tally: dict) -> bool:
    """Mark the item's quote(s); True when at least one is found."""
    quotes = item.get("evidence") if isinstance(item.get("evidence"), list) else [item]
    ok = False
    for q in quotes:
        if not isinstance(q, dict):
            continue
        q["found"] = locate(q.get("quote") or "", q.get("doc") or "", pack)
        tally[q["found"]] = tally.get(q["found"], 0) + 1
        ok = ok or q["found"] != MISSING
    if isinstance(item.get("evidence"), list):
        item["evidence"] = [q for q in quotes if isinstance(q, dict)]
    return ok


def _clean_enums(item: dict, tally: dict) -> None:
    """A graded field with a value outside its list is set to the cautious end, and counted."""
    for key, allowed in ENUMS.items():
        if item.get(key) not in allowed:
            tally["bad_values"] = tally.get("bad_values", 0) + 1
            item[key] = {"kind": "product", "newness": "more_of_the_same", "stage": "announced",
                         "potential_share_of_sales": "unclear"}[key]


def figures(text: str) -> set[float]:
    """Every amount a text states, in ₹ crore, read under each unit it could be in: "251 billion" → 25,100;
    "₹13 billion" → 1,300; "1400 crore" → 1,400; "900 cr" → 900; "62 lakh" → 0.62; "600 million" → 60."""
    out = set()
    for m in re.finditer(r"(\d[\d,]*(?:\.\d+)?)\s*(lakh crores?|crores?|cr\b|billion|bn\b|million|mn\b|lakhs?|lacs?)", (text or "").lower()):
        n = float(m.group(1).replace(",", ""))
        unit = m.group(2)
        out.add(n * (100000 if unit.startswith("lakh crore") else 1 if unit.startswith("cr") else 100 if unit[0] == "b"
                     else 0.1 if unit[0] == "m" else 0.01))
    return out


def figure_in(value, texts: list[str], tolerance: float = 0.02) -> bool:
    """A figure in ₹ crore is one the texts state (within 2%: "about 13 billion" for 1,300)."""
    if value in (None, ""):
        return True
    try:
        v = float(value)
    except (TypeError, ValueError):
        return False
    have = set().union(*[figures(t) for t in texts]) if texts else set()
    return any(abs(v - h) <= tolerance * max(abs(v), 1e-9) for h in have)


def verify(answer: dict, pack) -> tuple[dict, dict]:
    """The reading with every quote marked and every item no quote supports removed; and the tally of what was
    found: quotes by mark, items kept and dropped by list, bad graded values, the order book's standing."""
    a = copy.deepcopy(answer)
    tally: dict = {"dropped": {}, "kept": {}}
    for key in ("new", "orders", "partnerships", "industry"):
        kept = []
        for item in a.get(key) or []:
            if not isinstance(item, dict):
                continue
            if _mark(item, pack, tally):
                if key == "new":
                    _clean_enums(item, tally)
                if key == "industry":
                    if item.get("effect") not in EFFECTS or item.get("strength") not in STRENGTHS:
                        tally["bad_values"] = tally.get("bad_values", 0) + 1
                        item["effect"] = item.get("effect") if item.get("effect") in EFFECTS else "headwind"
                        item["strength"] = item.get("strength") if item.get("strength") in STRENGTHS else "weak"
                    if item.get("kind") not in INDUSTRY_KINDS:
                        item["kind"] = "other"
                kept.append(item)
            else:
                tally["dropped"][key] = tally["dropped"].get(key, 0) + 1
        a[key] = kept
        tally["kept"][key] = len(kept)
    ob = a.get("order_book")
    if isinstance(ob, dict) and ob.get("value_cr") not in (None, ""):
        ob["found"] = locate(ob.get("quote") or "", ob.get("doc") or "", pack)
        section = pack.get(ob.get("doc") or "")
        ob["figure_found"] = figure_in(ob["value_cr"], [ob.get("quote") or ""] + ([section.text] if section else []))
        if ob["found"] == MISSING:
            a["order_book"] = {"value_cr": None, "as_of": None, "doc": None, "quote": None, "dropped": True}
            tally["dropped"]["order_book"] = 1
    else:
        a["order_book"] = {"value_cr": None, "as_of": None, "doc": None, "quote": None}
    for o in a["orders"]:
        section = pack.get(o.get("doc") or "")
        o["figure_found"] = figure_in(o.get("value_cr"), [o.get("quote") or ""] + ([section.title, section.text] if section else []))
    return a, tally
