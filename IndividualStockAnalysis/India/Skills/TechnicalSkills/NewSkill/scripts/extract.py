"""
extract.py — read every document on file and keep the sentences that count.

    python3 extract.py [--workers 6]

For each transcript, presentation and annual report that fetch_filings.py reduced to text: its sentences (text.py),
and for each sentence that speaks of a new product, of what new products add to sales, of a shortage, of rising
prices or of a new technology, one row of evidence. A sentence said twice in a document counts once. For the first
pages of a filing only its subject line is kept (what the letter says it is about).

Writes, beside the results:
  _evidence.csv.gz       symbol, kind, date, id, topic, planned, percent, sentence
  _documents_read.csv    symbol, kind, date, id, sentences, and the count of each topic; subject (filings)
  _seat_moves.csv        symbol, date, id, source, move, seat, name, role, succession, quote — who took a top seat
                         and who left it, from each filing's headline and letter (seats.py)
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import re

import config as K
import data as D
import seats as S
import text as T

_SUBJECT = re.compile(r"\b(?:Sub(?:ject)?|Re)\s*[:.\-–—]+\s*(.+?)(?:\n\s*\n|\bDear\b|\bRef(?:erence)?\b\s*[:.]|\bPursuant\b|\Z)", re.S)
MAX_SUBJECT = 320


def subject(text: str) -> str:
    """The letter's subject line, on one line; '' when it has none."""
    m = _SUBJECT.search(text[:4000])
    if not m:
        return ""
    s = re.sub(r"\s+", " ", m.group(1)).strip(" .:-–—")
    return s[:MAX_SUBJECT]


def read(doc: dict, text: str) -> tuple[dict, list[dict]]:
    """(the document's row of counts, its rows of evidence)."""
    key = {"symbol": doc["symbol"], "kind": doc["kind"], "date": doc["date"], "id": doc["id"]}
    row = dict(key, sentences=0, subject="", **{t: 0 for t in T.TOPICS})
    if doc["kind"] == "filing":
        row["subject"] = subject(text)
        return row, []
    seen, ev = set(), []
    ss = T.sentences(text)
    row["sentences"] = len(ss)
    for s in ss:
        norm = re.sub(r"\W+", " ", s.lower()).strip()
        if norm in seen:
            continue
        seen.add(norm)
        for t in T.topics(s):
            row[t] += 1
            p = T.percent(s) if t == T.SHARE else None
            ev.append(dict(key, topic=t, planned=int(T.planned(s)) if t == T.PRODUCT else "",
                           percent="" if p is None else p, sentence=s))
    return row, ev


LETTER_CHARS = 9000            # a letter's first pages: the covering letter and the start of its annexure


def seat_moves(filings: list[dict], letters: dict[tuple, str]) -> list[dict]:
    """Every move of a top seat stated in a filing's headline or in its letter (`letters`: {(symbol, ann_id): text}).
    One row per filing, move, seat and person; the letter's reading is kept when both state it."""
    out = []
    for f in filings:
        if f["category"] not in K.SEAT_SUBJECTS:
            continue
        letter = letters.get((f["symbol"], f["ann_id"]), "")[:LETTER_CHARS]
        succession = int(S.says_succession(letter) or S.says_succession(f["headline"]))
        seen = []
        for source, text in (("letter", letter), ("headline", f["headline"])):
            for m in S.moves(text, f.get("company", "")):
                if any(a["move"] == m["move"] and a["seat"] == m["seat"] and S.same_person(a["name"], m["name"]) for a in seen):
                    continue
                seen.append(m)
                out.append({"symbol": f["symbol"], "date": f["date"], "id": f["ann_id"], "source": source,
                            "succession": succession, **m})
    return out


def _one(doc: dict) -> tuple[dict, list[dict]]:
    return read(doc, D.text_of(doc))


def run(workers: int = 6) -> tuple[list[dict], list[dict]]:
    docs = [d for d in D.documents() if d["status"] == "read"]
    gone = [d for d in docs if not (D.FILED / d["file"]).exists()]
    if gone:              # a count of zero for a document that was never opened would pass for "says nothing"
        kinds = sorted({d["kind"] for d in gone})
        raise SystemExit(f"[new] the text of {len(gone)} documents ({', '.join(kinds)}) is not on disk: run "
                         f"ExchangeFilings/fetch_filings.py again (it re-reads what is missing), or scan.py --no-extract")
    read_rows, evidence = [], []
    with cf.ProcessPoolExecutor(max_workers=workers) as ex:
        for i, (row, ev) in enumerate(ex.map(_one, docs, chunksize=40), 1):
            read_rows.append(row)
            evidence += ev
            if i % 2000 == 0:
                print(f"[new] read {i}/{len(docs)} documents", flush=True)
    order = lambda r: (r["symbol"], r["kind"], r["date"], r["id"])       # noqa: E731
    read_rows.sort(key=order)
    evidence.sort(key=lambda r: (*order(r), r["topic"]))
    D.write(D.READ, read_rows, D.READ_FIELDS)
    D.write(D.EVIDENCE, evidence, D.EVIDENCE_FIELDS)
    moves = run_moves(docs)
    print(f"[new] {len(read_rows)} documents read, {len(evidence)} sentences kept, {len(moves)} moves of a top seat", flush=True)
    return read_rows, evidence


def run_moves(docs: list[dict] | None = None) -> list[dict]:
    """The moves of the top seats, from every filing's headline and the letters on file; written to _seat_moves.csv."""
    docs = docs if docs is not None else [d for d in D.documents() if d["status"] == "read"]
    letters = {(d["symbol"], d["id"]): D.text_of(d) for d in docs if d["kind"] == "filing"}
    moves = seat_moves([f for fs in D.filings().values() for f in fs], letters)
    moves.sort(key=lambda m: (m["symbol"], m["date"], m["id"], m["move"], m["seat"]))
    D.write(D.MOVES, moves, D.MOVE_FIELDS)
    return moves


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--moves-only", action="store_true", help="read the top seats again; leave the sentences as they are")
    a = ap.parse_args()
    if a.moves_only:
        print(f"[new] {len(run_moves())} moves of a top seat", flush=True)
    else:
        run(a.workers)
