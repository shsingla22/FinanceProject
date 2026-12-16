"""
extract.py — who took a top seat and who left it, read from the filings' own words.

    python3 extract.py

The fall-back for the "new management" part: for companies the ManagementChange skill does not follow, every filing
whose subject can carry a move of a top seat is read — its headline, and its letter where the letter is on file — by
the patterns of seats.py. Writes _seat_moves.csv beside the results: symbol, date, id, source, move, seat, name, role,
succession, quote.
"""
from __future__ import annotations

import config as K
import data as D
import seats as S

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


def run_moves(docs: list[dict] | None = None) -> list[dict]:
    """The moves of the top seats, from every filing's headline and the letters on file; written to _seat_moves.csv."""
    docs = docs if docs is not None else [d for d in D.documents() if d["status"] == "read"]
    letters = {(d["symbol"], d["id"]): D.text_of(d) for d in docs if d["kind"] == "filing"}
    moves = seat_moves([f for fs in D.filings().values() for f in fs], letters)
    moves.sort(key=lambda m: (m["symbol"], m["date"], m["id"], m["move"], m["seat"]))
    D.write(D.MOVES, moves, D.MOVE_FIELDS)
    return moves


if __name__ == "__main__":
    print(f"[new] {len(run_moves())} moves of a top seat", flush=True)
