"""verify.py — holding the reading model to what it was given: a quote must be in the text it names."""
from __future__ import annotations

import re

MIN_WORDS = 4
SHINGLE = 5
CLOSE = 0.85


def words(s: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", (s or "").lower().replace("&amp;", "&"))


def found(quote: str, text: str) -> bool:
    """The quote is in the text, word for word once punctuation and case are set aside, or nearly so (85% of its runs
    of five words are there)."""
    q, t = words(quote), words(text)
    if len(q) < MIN_WORDS:
        return False
    joined = " " + " ".join(t) + " "
    if " " + " ".join(q) + " " in joined:
        return True
    grams = {" ".join(q[i:i + SHINGLE]) for i in range(len(q) - SHINGLE + 1)}
    have = {" ".join(t[i:i + SHINGLE]) for i in range(len(t) - SHINGLE + 1)}
    return bool(grams) and len(grams & have) / len(grams) >= CLOSE


def same_name(a: str, b: str) -> bool:
    """Two names are the same once case, punctuation and the words 'limited', 'ltd', 'private', 'pvt' are set aside."""
    drop = {"limited", "ltd", "private", "pvt", "the", "m", "s"}
    return [w for w in words(a) if w not in drop] == [w for w in words(b) if w not in drop]
