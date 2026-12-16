"""
evidence.py — what a company's own documents say about exports and trade
agreements.

Every stored document of a company — the business description,
conference calls, investor presentations, annual reports — is searched
for passages about exports, overseas sales and trade agreements. The
passages most likely to carry a FACT (a share of revenue, a destination,
a named agreement, a recent date) are kept for the reader. Counting and
cutting only; nothing here asks a model anything.
"""

from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent.parent / "CategoryResearchSkill" / "scripts"))

import corpus as C          # noqa: E402  (the category skill's reader of the stores)

EXPORT_RX = re.compile(
    r"\b(exports?|exported|exporting|exporters?|export[- ]oriented|overseas|outside India|"
    r"international (?:business|markets?|sales|revenues?|operations|customers|geograph\w+)|"
    r"foreign exchange earn\w*|earnings in foreign (?:exchange|currency)|F\.?O\.?B\.? value|"
    r"global (?:markets?|customers|sales|business)|geograph\w+[- ](?:mix|split|wise|break\w*))\b", re.I)
TRADE_RX = re.compile(
    r"\b(FTAs?|free trade agreements?|trade agreements?|trade deals?|CETA|TEPA|CEPA|ECTA|BTA|"
    r"reciprocal tariffs?|US tariffs?|tariffs?|duty[- ]free|zero[- ]duty|duty advantage|duty differential|"
    r"anti[- ]dumping|CBAM|carbon border|RoDTEP|RoSCTL)\b")
SHARE_RX = re.compile(r"\d{1,3}(?:\.\d+)?\s?(?:%|per ?cent)")
WORTH_RX = re.compile(r"\b(share|contribut\w+|account\w*|revenue|sales|turnover|mix|of (?:our|total|the))\b", re.I)
PLACE_RX = re.compile(r"\b(US|USA|U\.S\.|United States|America|Europe\w*|EU|UK|U\.K\.|United Kingdom|Britain|UAE|"
                      r"Middle East|GCC|Gulf|Oman|Australia|New Zealand|Canada|Switzerland|Africa|Latin America|"
                      r"Japan|China|Germany|France)\b")
NEAR_RX = re.compile(
    r"(?:exports?|overseas|international|outside India|global)\b[^.]{0,90}?\d{1,3}(?:\.\d+)?\s?(?:%|per ?cent)|"
    r"\d{1,3}(?:\.\d+)?\s?(?:%|per ?cent)[^.]{0,90}?\b(?:exports?|overseas|international|outside India)", re.I)
YEAR_RX = re.compile(r"\b(20\d\d)\b")
STORE_WEIGHT = {"calls": 3, "presentations": 2, "overview": 2, "annual_reports": 1}
BEFORE, AFTER, LONGEST = 280, 460, 900
EXPORT_KEPT, TRADE_KEPT, PER_DOC = 12, 6, 3
MIN_HITS = 4                    # fewer mentions of exports than this, in documents that exist, is no evidence
VERSION = "e2"


def _clean(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def _year(label: str) -> int:
    ys = [int(y) for y in YEAR_RX.findall(label or "")]
    return max(ys) if ys else 0


def cut(text: str, rx: re.Pattern) -> list[tuple[str, int]]:
    """Passages for every match of `rx`: from the start of the sentence
    that carries the word to the end of a sentence a few hundred
    characters on; overlapping ones merged: [(passage, matches in it)]."""
    spans: list[list[int]] = []
    for m in rx.finditer(text):
        a, b = max(0, m.start() - BEFORE), min(len(text), m.end() + AFTER)
        head = text[a:m.start()]
        stop = max(head.rfind(". "), head.rfind(".\n"), head.rfind("\n\n"))
        if stop != -1:
            a += stop + 1
        tail = text[m.end():b]
        ends = [i for i in (tail.rfind(". "), tail.rfind(".\n")) if i > 60]
        if ends:
            b = m.end() + max(ends) + 1
        if spans and a <= spans[-1][1]:
            spans[-1][1] = max(spans[-1][1], b)
            spans[-1][2] += 1
        else:
            spans.append([a, b, 1])
    return [(_clean(text[a:b])[:LONGEST], n) for a, b, n in spans]


def worth(passage: str, store: str, year: int, newest: int, trade: bool) -> float:
    """How likely a passage is to carry a fact worth reading."""
    score = STORE_WEIGHT.get(store, 1)
    if SHARE_RX.search(passage):
        score += 2
        if WORTH_RX.search(passage):
            score += 1
        if NEAR_RX.search(passage):                     # a percentage beside the word itself
            score += 5
    score += min(2, len(set(m.group(0).lower() for m in PLACE_RX.finditer(passage))))
    if year and newest:
        score += max(0, 4 - 2 * (newest - year))        # this year's documents first
    if trade and re.search(r"\b(FTA|free trade|trade agreement|trade deal|CETA|TEPA|CEPA|ECTA)\b", passage):
        score += 3
    return score


def gather(sym: str, docs: list[dict] | None = None) -> dict:
    """The export and trade-agreement evidence of one company:
    {'documents', 'hits': {store: n}, 'trade_hits', 'passages': [...],
    'trade_passages': [...], 'stamp'}."""
    docs = C.documents(sym) if docs is None else docs
    newest = max([_year(d["label"]) for d in docs] or [0])
    hits: dict[str, int] = {}
    trade_hits = 0
    found, trade_found = [], []
    for d in docs:
        text = d.get("text") or ""
        if not text:
            continue
        year = _year(d["label"])
        here = []
        for passage, n in cut(text, EXPORT_RX):
            hits[d["store"]] = hits.get(d["store"], 0) + n
            here.append({"text": passage, "store": d["store"], "label": d["label"], "ref": d.get("ref", ""),
                         "worth": worth(passage, d["store"], year, newest, False)})
        found += sorted(here, key=lambda p: -p["worth"])[:PER_DOC]
        there = []
        for passage, n in cut(text, TRADE_RX):
            trade_hits += n
            there.append({"text": passage, "store": d["store"], "label": d["label"], "ref": d.get("ref", ""),
                          "worth": worth(passage, d["store"], year, newest, True)})
        trade_found += sorted(there, key=lambda p: -p["worth"])[:2]
    passages = sorted(found, key=lambda p: -p["worth"])[:EXPORT_KEPT]
    seen = {p["text"][:120] for p in passages}
    trade_passages = [p for p in sorted(trade_found, key=lambda p: -p["worth"]) if p["text"][:120] not in seen][:TRADE_KEPT]
    body = "\x1f".join(p["text"] for p in passages + trade_passages)
    return {"symbol": sym, "documents": len([d for d in docs if d.get("text")]),
            "stores": sorted({d["store"] for d in docs if d.get("text")}),
            "hits": hits, "export_hits": sum(hits.values()), "trade_hits": trade_hits,
            "passages": passages, "trade_passages": trade_passages,
            "stamp": hashlib.md5((VERSION + body).encode("utf-8", "replace")).hexdigest()}


def route(ev: dict) -> str:
    """How a company is read: 'documents' (enough said about exports to
    read it), 'no evidence' (documents exist and barely mention exports),
    'memory' (nothing on file — the reader's own knowledge, flagged)."""
    if ev["documents"] == 0:
        return "memory"
    return "documents" if ev["export_hits"] >= MIN_HITS and ev["passages"] else "no evidence"
