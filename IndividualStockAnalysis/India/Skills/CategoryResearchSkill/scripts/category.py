"""
category.py — what a category IS, in terms a machine can sweep for.

A category definition carries the terms that name it (`strong`), the
terms that belong to it but also occur elsewhere (`supporting`), the
rule the reading model is held to (`in_scope`, `out_of_scope`) and the
phrases of a company that only buys or suffers the category (`own_use`).
Curated definitions live in reference/categories.yaml; a category not
there is defined once by the reading model and saved under
reference/learned/, reviewable and editable; with no model on hand the
category's own name is its one defining term, and the run says so.
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
REFERENCE = HERE.parent / "reference"
LEARNED = REFERENCE / "learned"
DEFINITION_VERSION = "d1"


def slug(name: str) -> str:
    """'Cyber security' → 'cyber_security'. Stable: the output folder."""
    s = re.sub(r"[^a-z0-9]+", "_", (name or "").lower()).strip("_")
    if not s:
        raise ValueError("a category needs a name with at least one letter or digit")
    return s


def _norm(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (name or "").lower())


def term_pattern(term: str) -> str:
    """One phrase as a regex fragment: words joined by optional space or
    hyphen, an optional plural, whole words only. 'cyber security' finds
    cybersecurity, cyber-security, Cyber  Security and cyber securities —
    never 'cybersecurityx' or 'xcyber security'."""
    words = [re.escape(w) for w in re.split(r"[\s\-]+", term.strip()) if w]
    if not words:
        raise ValueError("empty term")
    # an acronym (SIEM, EV) matches as written, case kept by the caller's flag
    body = r"[\s\-]*".join(words)
    return rf"(?<![A-Za-z0-9]){body}(?:s|es)?(?![A-Za-z0-9])"


def compile_terms(terms: list[str]) -> re.Pattern | None:
    terms = [t for t in dict.fromkeys(t.strip() for t in terms) if t]
    if not terms:
        return None
    # longest first, so 'cyber security incident' wins over 'cyber security'
    parts = [term_pattern(t) for t in sorted(terms, key=len, reverse=True)]
    return re.compile("|".join(parts), re.I)


class Category:
    def __init__(self, name: str, d: dict, source: str, key: str | None = None):
        self.name = name.strip()
        self.slug = slug(key or name)              # the folder: one per category, however its name was typed
        self.source = source                       # curated | learned | name-only
        self.aliases = list(d.get("aliases") or [])
        self.strong = list(dict.fromkeys(d.get("strong") or []))
        self.supporting = [t for t in dict.fromkeys(d.get("supporting") or []) if t not in self.strong]
        self.own_use = list(d.get("own_use") or [])
        self.in_scope = " ".join((d.get("in_scope") or "").split())
        self.out_of_scope = " ".join((d.get("out_of_scope") or "").split())
        if not self.strong:
            raise ValueError(f"category '{name}' has no strong term")
        self.strong_rx = compile_terms(self.strong)
        self.supporting_rx = compile_terms(self.supporting)
        self.any_rx = compile_terms(self.strong + self.supporting)
        self.own_use_rx = compile_terms(self.own_use)
        # highlights: sub-themes to single out INSIDE the category ("peptides" within CDMO)
        self.highlights: dict[str, dict] = {}
        for key, h in (d.get("highlights") or {}).items():
            terms = [t for t in dict.fromkeys((h or {}).get("terms") or []) if t]
            if terms:
                self.highlights[str(key)] = {"title": (h.get("title") or str(key).capitalize()).strip(), "terms": terms,
                                            "about": " ".join((h.get("about") or str(key)).split()),
                                            "rx": compile_terms(terms)}

    def stamp(self) -> str:
        canon = self.slug.replace("_", " ")
        blob = json.dumps([DEFINITION_VERSION, canon, self.strong, self.supporting, self.own_use,
                           self.in_scope, self.out_of_scope], sort_keys=True)
        return hashlib.md5(blob.encode()).hexdigest()[:12]

    def highlight_stamp(self) -> str:
        """'' with no highlight, so a category without one keeps its saved sweep."""
        if not self.highlights:
            return ""
        blob = json.dumps({k: [h["terms"], h["about"]] for k, h in sorted(self.highlights.items())}, sort_keys=True)
        return hashlib.md5(blob.encode()).hexdigest()[:10]

    def as_dict(self) -> dict:
        return {"name": self.name, "slug": self.slug, "source": self.source, "aliases": self.aliases,
                "strong": self.strong, "supporting": self.supporting, "own_use": self.own_use,
                "in_scope": self.in_scope, "out_of_scope": self.out_of_scope, "stamp": self.stamp(),
                "highlights": {k: {"title": h["title"], "terms": h["terms"], "about": h["about"]}
                               for k, h in self.highlights.items()}}


def _curated() -> dict:
    p = REFERENCE / "categories.yaml"
    return yaml.safe_load(p.read_text()) or {} if p.exists() else {}


def _find(name: str, book: dict) -> dict | None:
    want = _norm(name)
    for key, d in book.items():
        if want == _norm(key) or want in {_norm(a) for a in (d or {}).get("aliases") or []}:
            return {"_key": key, **(d or {})}
    return None


def name_only(name: str) -> dict:
    """The fallback definition: the name is the one strong term."""
    return {"strong": [" ".join(name.split())],
            "in_scope": f"The company sells products or services in {name}.",
            "out_of_scope": f"A company that only buys, uses or is exposed to {name} is not a member."}


DEFINE_PROMPT = """You are defining an investment CATEGORY so that a program can find every listed Indian company that belongs to it by sweeping company documents (earnings-call transcripts, annual reports, investor presentations, exchange filings).

CATEGORY: "{name}"

Reply with ONE JSON object and nothing else:
{{
 "strong": ["8-20 short phrases that NAME this category — a company describing its own business with one of them is evidence on its own; lower case; no company names"],
 "supporting": ["up to 15 phrases that belong to the category but also occur outside it"],
 "own_use": ["up to 10 phrases typical of a company that only BUYS, USES or is EXPOSED to the category rather than selling into it"],
 "in_scope": "two sentences: what a company must SELL or DO to be a member",
 "out_of_scope": "two sentences: the commonest look-alikes that are NOT members"
}}
Phrases are matched as whole words with flexible spacing and hyphens, so give each phrase once, singular."""


def learn(name: str, ask) -> dict | None:
    """Ask the reading model for a definition; save it. `ask(prompt) -> dict|None`."""
    ans = ask(DEFINE_PROMPT.format(name=name))
    if not isinstance(ans, dict) or not ans.get("strong"):
        return None
    d = {k: ans.get(k) for k in ("strong", "supporting", "own_use", "in_scope", "out_of_scope")}
    d["strong"] = [str(t).strip() for t in d["strong"] if str(t).strip()][:24]
    base = " ".join(name.split()).lower()
    if _norm(base) not in {_norm(t) for t in d["strong"]}:
        d["strong"].insert(0, base)                # the name itself always defines the category
    for k in ("supporting", "own_use"):
        d[k] = [str(t).strip() for t in (d.get(k) or []) if str(t).strip()][:20]
    LEARNED.mkdir(parents=True, exist_ok=True)
    (LEARNED / f"{slug(name)}.yaml").write_text(
        f"# Defined by the reading model for the category '{name}'. Edit freely; the next run uses this file.\n"
        + yaml.safe_dump({name.lower(): d}, sort_keys=False, allow_unicode=True, width=100))
    return d


def load(name: str, ask=None) -> Category:
    """Curated first, then a learned file, then the model (when `ask` is
    given), then the name alone."""
    if not (name or "").strip():
        raise ValueError("a category needs a name")
    hit = _find(name, _curated())
    if hit:
        key = hit.pop("_key")
        # shown as the user wrote it when that IS the category's name; an alias shows the category's own name
        shown = " ".join(name.split()) if _norm(name) == _norm(key) else key.capitalize()
        return Category(shown, hit, "curated", key=key)
    p = LEARNED / f"{slug(name)}.yaml"
    if p.exists():
        book = yaml.safe_load(p.read_text()) or {}
        if book:
            key = next(iter(book))
            return Category(name, book[key] or {}, "learned")
    if ask is not None:
        d = learn(name, ask)
        if d:
            return Category(name, d, "learned")
    return Category(name, name_only(name), "name-only")
