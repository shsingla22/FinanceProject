"""
technology.py — the technology of a category, explained and anchored.

A category report says WHO sells in a category and how good each company
is. It does not say what the thing they sell actually is. This module
builds and checks the folder that does —
`CategoryResearch/<category>/technology/` — in three parts:

  1. THE CONCEPT SWEEP (mechanical). `reference/technology/<category>.yaml`
     lays the technology out as layers and concepts, each with a plain-
     words definition and the terms company documents use for it. Every
     member's stored documents are swept with it: which concepts do the
     companies of this category actually talk about, which company talks
     about which, and in what words. Written to
     `concepts_in_company_documents.md`, `where_each_company_sits.md`
     and `_concepts.csv`. This anchors the explainer to what the listed
     companies really do.

  2. THE CHAPTERS (written, with sources). The explainer itself — basics,
     layers, a working system end to end, stakeholders, recent
     developments, risks, opportunities, glossary, sources — is prose,
     researched from standards bodies, academic and industry work and
     the technology leaders, and it lives in the category's folder.
     `check()` holds it to a contract: every chapter there and
     substantial, every layer of the concept map explained, the working
     system present, sources listed with links, the terms the companies
     use most all defined in the glossary.

  3. THE VIDEO (make_video.py) from `video/storyboard*.json` (one video, or a series).

Nothing here asks the reading model anything: the sweep is counting, the
check is a contract.
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

import yaml

import category as CAT
import corpus as C

HERE = Path(__file__).resolve().parent
MAPS = HERE.parent / "reference" / "technology"
FOLDER = "technology"
# file -> (what it must be about, the least it may hold in words)
CHAPTERS = {
    "00_START_HERE.md": ("the reading order and the short version", 250),
    "01_the_basics.md": ("the basics of the technology", 700),
    "02_the_layers_and_how_each_works.md": ("every layer and how it works", 1500),
    "03_a_working_system_end_to_end.md": ("a real working system, followed end to end", 900),
    "04_stakeholders_and_how_the_money_flows.md": ("every stakeholder and the money", 600),
    "05_recent_developments.md": ("recent developments", 600),
    "06_risks.md": ("the risks", 400),
    "07_opportunities.md": ("the opportunities", 400),
    "08_glossary.md": ("the glossary", 400),
    "09_sources.md": ("the sources", 120),
}
GENERATED = ("concepts_in_company_documents.md", "where_each_company_sits.md", "_concepts.csv")
STORE_RANK = {"overview": 0, "calls": 1, "presentations": 2, "filings": 3, "annual_reports": 4}
ROLE_RANK = {"sells": 0, "mixed": 1, "mention": 2, "own use": 3}


# --------------------------------------------------------- the concept map

def load_map(slug: str) -> dict:
    """The concept map of a category, validated. Each concept gets its
    compiled pattern under 'rx'."""
    path = MAPS / f"{slug}.yaml"
    if not path.exists():
        raise FileNotFoundError(f"no concept map for '{slug}': write {path.relative_to(HERE.parent)} first")
    return parse_map(yaml.safe_load(path.read_text()) or {})


def parse_map(raw: dict) -> dict:
    layers = raw.get("layers") or []
    if not layers:
        raise ValueError("a concept map needs at least one layer")
    seen_keys, seen_names = set(), set()
    out = {"category": raw.get("category", ""), "layers": []}
    for layer in layers:
        key, title = str(layer.get("key", "")).strip(), str(layer.get("title", "")).strip()
        if not key or not title:
            raise ValueError("every layer needs a key and a title")
        if key in seen_keys:
            raise ValueError(f"layer key '{key}' is used twice")
        seen_keys.add(key)
        concepts = []
        for c in layer.get("concepts") or []:
            name, plain = str(c.get("name", "")).strip(), " ".join(str(c.get("plain", "")).split())
            terms = [t for t in dict.fromkeys(str(t).strip() for t in c.get("terms") or []) if t]
            if not name or not plain or not terms:
                raise ValueError(f"concept '{name or '?'}' in layer '{key}' needs a name, a plain-words line and terms")
            if name in seen_names:
                raise ValueError(f"concept '{name}' appears twice")
            seen_names.add(name)
            concepts.append({"name": name, "plain": plain, "terms": terms, "rx": concept_pattern(terms)})
        if not concepts:
            raise ValueError(f"layer '{key}' has no concept")
        out["layers"].append({"key": key, "title": title, "question": " ".join(str(layer.get("question", "")).split()),
                              "concepts": concepts})
    return out


def concept_pattern(terms: list[str]) -> re.Pattern:
    """Whole words, flexible spacing. An ACRONYM (all capitals, up to five
    letters) matches only as written — 'PAM' is privileged access
    management, 'pam' is not; 'SOC', not 'soc' in 'social'."""
    parts = []
    for t in sorted(terms, key=len, reverse=True):
        pat = CAT.term_pattern(t)
        parts.append(pat if (t.isupper() and len(t) <= 5) else f"(?i:{pat})")
    return re.compile("|".join(parts))


# ------------------------------------------------------------------ the sweep

def sweep_company(sym: str, cmap: dict, docs: list[dict] | None = None) -> dict:
    """{concept name: {'hits', 'by_store', 'quote': best passage or None}}
    for one company."""
    docs = docs if docs is not None else (C.documents(sym) + C.filing_documents(sym, C.filings_by_symbol().get(sym, [])))
    out = {}
    for layer in cmap["layers"]:
        for c in layer["concepts"]:

            class _Cut:                                # the corpus cutter, cut around this concept's terms
                strong_rx, supporting_rx, own_use_rx = c["rx"], None, None
            hits, by_store, found = 0, {}, []
            for d in docs:
                if not d["text"] or not c["rx"].search(d["text"]):
                    continue
                n, _s, ps = C.passages_in(d["text"], _Cut, per_doc=2)
                hits += n
                by_store[d["store"]] = by_store.get(d["store"], 0) + n
                for p in ps:
                    p.update(store=d["store"], label=d["label"], ref=d["ref"])
                    found.append(p)
            found.sort(key=lambda p: (ROLE_RANK[p["role"]], STORE_RANK.get(p["store"], 9), C._recency(p)))
            if hits:
                out[c["name"]] = {"hits": hits, "by_store": by_store, "quote": found[0] if found else None}
    return out


def sweep(symbols: list[str], cmap: dict, progress=None) -> dict[str, dict]:
    out = {}
    for i, s in enumerate(symbols, 1):
        out[s] = sweep_company(s, cmap)
        if progress and i % 10 == 0:
            progress(i, len(symbols))
    return out


VOICE_STORES = ("overview", "calls", "presentations")
REPORT_STORES = ("annual_reports", "filings")


def speaks(got: dict, g: dict) -> bool:
    """Does the company speak of this concept as its business? Its best
    passage is in a seller's voice, or the concept is in its business
    description, calls or presentations at least three times — one stray
    mention is not a business. A company that holds no calls or
    presentations at all (many small ones publish only annual reports) is
    read from its reports instead, and asked for more: five mentions, or a
    seller's passage and two."""
    voiced = any(x["by_store"].get(s, 0) for x in got.values() for s in VOICE_STORES if s != "overview")
    sells = bool(g["quote"]) and g["quote"]["role"] == "sells"
    core = sum(g["by_store"].get(s, 0) for s in VOICE_STORES)
    if core >= 3 or (sells and core >= 1):
        return True
    if voiced:
        return False
    reports = sum(g["by_store"].get(s, 0) for s in REPORT_STORES)
    return reports >= 5 or (sells and reports >= 2)


def tally(found: dict[str, dict], cmap: dict) -> list[dict]:
    """Per concept: how many companies speak of it as their business
    (see `speaks`), how many mention it at all, the total hits."""
    rows = []
    for layer in cmap["layers"]:
        for c in layer["concepts"]:
            mention, speak, hits = [], [], 0
            for sym, got in found.items():
                g = got.get(c["name"])
                if not g:
                    continue
                mention.append(sym)
                hits += g["hits"]
                if speaks(got, g):
                    speak.append(sym)
            rows.append({"layer": layer["key"], "layer_title": layer["title"], "concept": c["name"], "plain": c["plain"],
                         "companies_speaking": sorted(speak, key=lambda s: -found[s][c["name"]]["hits"]),
                         "companies_mentioning": len(mention), "hits": hits})
    return rows


# ------------------------------------------------------------------ writing

def _esc(s) -> str:
    return re.sub(r"\s+", " ", str(s if s is not None else "")).replace("|", "\\|").strip()


def _short(s: str, n: int) -> str:
    s = _esc(s)
    return s if len(s) <= n else s[:n - 1].rsplit(" ", 1)[0] + "…"


def render_concepts(category: str, members: dict[str, dict], found: dict[str, dict], cmap: dict) -> str:
    """Which concepts the category's companies actually talk about, with
    each one's plain meaning and the companies' own words."""
    rows = tally(found, cmap)
    L = [f"# {category} — the concepts, as the companies themselves use them", "",
         f"*Built by sweeping the stored documents of the {len(members)} member companies — business descriptions, "
         f"conference calls, investor presentations, exchange filings, annual reports — for every concept in the "
         f"technology map. Counting only: no model wrote this file. Use it beside the chapters: they explain what a "
         f"concept IS; this shows who actually sells it and how they describe it.*", "",
         "## The concepts that matter most here", "",
         "*Ranked by how many member companies speak of the concept as part of their business.*", "",
         "| # | Concept | In plain words | Companies speaking of it | Layer |", "|---:|---|---|---:|---|"]
    ranked = sorted(rows, key=lambda r: (-len(r["companies_speaking"]), -r["hits"]))
    for i, r in enumerate(ranked, 1):
        L.append(f"| {i} | {_esc(r['concept'])} | {_esc(r['plain'])} | {len(r['companies_speaking'])} | {_esc(r['layer_title'])} |")
    L.append("")
    quiet = [r["concept"] for r in rows if not r["companies_speaking"]]
    if quiet:
        L += [f"*In the map but no member speaks of it as its business: {', '.join(quiet)}.*", ""]
    for layer in cmap["layers"]:
        L += [f"## {layer['title']}", ""]
        if layer["question"]:
            L += [f"*{layer['question']}*", ""]
        for c in layer["concepts"]:
            r = next(x for x in rows if x["concept"] == c["name"])
            L += [f"### {c['name']}", "", f"**In plain words:** {c['plain']}", "",
                  f"**Who:** {len(r['companies_speaking'])} member companies speak of it as their business; "
                  f"{r['companies_mentioning']} mention it at all ({r['hits']:,} mentions)."
                  + (f" Most: {', '.join(r['companies_speaking'][:12])}." if r["companies_speaking"] else ""), ""]
            shown = 0
            for sym in r["companies_speaking"]:
                q = found[sym][c["name"]]["quote"]
                if not q or q["role"] == "own use":
                    continue
                L.append(f"- **{members[sym].get('company', sym)} ({sym})**, {q['label']}: \"{_short(q['text'], 380)}\"")
                shown += 1
                if shown == 3:
                    break
            if shown:
                L.append("")
    return "\n".join(L) + "\n"


def render_company_map(category: str, members: dict[str, dict], found: dict[str, dict], cmap: dict) -> str:
    """Every member against every layer: where each company sits."""
    layers = cmap["layers"]
    speak = {r["concept"]: set(r["companies_speaking"]) for r in tally(found, cmap)}
    L = [f"# {category} — where each listed company sits", "",
         "*One row per member company, one column per layer of the technology. A number is how many concepts of "
         "that layer the company speaks of as its business in its own documents; a dot means none. It shows the "
         "SHAPE of each company — a specialist in one layer, or a generalist across many — not its quality. "
         "Counting only: no model wrote this file.*", "",
         "| Company | Place in the category | " + " | ".join(l["title"] for l in layers) + " | Layers |",
         "|---|---|" + "---:|" * (len(layers) + 1)]
    rows = []
    for sym, m in members.items():
        counts = [sum(1 for c in l["concepts"] if sym in speak[c["name"]]) for l in layers]
        rows.append((sym, m, counts, sum(1 for n in counts if n)))
    order = {"pure play": 0, "core segment": 1, "offering": 2}
    rows.sort(key=lambda r: (order.get(r[1].get("tier", ""), 9), -r[3], r[0]))
    for sym, m, counts, breadth in rows:
        L.append(f"| **{sym}** {_esc(m.get('company', sym))} | {m.get('tier', '')} | "
                 + " | ".join(str(n) if n else "·" for n in counts) + f" | {breadth} |")
    L += ["", "## Each layer's companies", ""]
    for l in layers:
        syms = sorted({s for c in l["concepts"] for s in speak[c["name"]]},
                      key=lambda s: -sum(found[s].get(c["name"], {}).get("hits", 0) for c in l["concepts"]))
        L += [f"**{l['title']}** ({len(syms)}): " + (", ".join(syms) if syms else "no member"), ""]
    return "\n".join(L) + "\n"


def write_generated(out_dir: Path, category: str, members: dict[str, dict], found: dict[str, dict], cmap: dict) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "concepts_in_company_documents.md").write_text(render_concepts(category, members, found, cmap))
    (out_dir / "where_each_company_sits.md").write_text(render_company_map(category, members, found, cmap))
    rows = tally(found, cmap)
    with open(out_dir / "_concepts.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["layer", "concept", "plain_words", "companies_speaking", "companies_mentioning", "mentions",
                    "which_companies"])
        for r in rows:
            w.writerow([r["layer_title"], r["concept"], r["plain"], len(r["companies_speaking"]),
                        r["companies_mentioning"], r["hits"], "; ".join(r["companies_speaking"])])
    return {"concepts": len(rows), "spoken": sum(1 for r in rows if r["companies_speaking"])}


# ------------------------------------------------------------------ the check

def words(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", text))


def most_spoken(out_dir: Path, cmap: dict, found: dict[str, dict] | None, top: int) -> list[str]:
    """The concepts most companies speak about — from a sweep just made,
    else from the stored `_concepts.csv`."""
    if found is not None:
        rows = [(r["concept"], len(r["companies_speaking"])) for r in tally(found, cmap)]
    elif (out_dir / "_concepts.csv").exists():
        with open(out_dir / "_concepts.csv", newline="") as fh:
            rows = [(r["concept"], int(r["companies_speaking"] or 0)) for r in csv.DictReader(fh)]
    else:
        return []
    return [c for c, n in sorted(rows, key=lambda x: -x[1])[:top] if n]


def check(out_dir: Path, cmap: dict, found: dict[str, dict] | None = None, top: int = 15) -> list[str]:
    """What the technology folder still owes. [] when it keeps the contract."""
    owed = []
    texts = {}
    for name, (about, least) in CHAPTERS.items():
        p = out_dir / name
        if not p.exists():
            owed.append(f"{name} is missing ({about})")
            continue
        texts[name] = p.read_text()
        n = words(texts[name])
        if n < least:
            owed.append(f"{name} is too thin for {about}: {n} words, at least {least} expected")
    for name in GENERATED:
        if not (out_dir / name).exists():
            owed.append(f"{name} is missing — run the concept sweep")
    layers_text = texts.get("02_the_layers_and_how_each_works.md", "").lower()
    for layer in cmap["layers"]:
        if layers_text and layer["title"].lower() not in layers_text:
            owed.append(f"the layers chapter never names the layer '{layer['title']}'")
    system = texts.get("03_a_working_system_end_to_end.md", "")
    if system and len(re.findall(r"^#{2,3} .*\b(?:step|stage|minute|hour|day|\d{1,2}[:.]\d{2})\b", system, re.M | re.I)) < 5:
        owed.append("the working-system chapter does not walk through the system step by step (fewer than five dated or numbered stages)")
    sources = texts.get("09_sources.md", "")
    if sources and len(set(re.findall(r"https?://[^\s)>\]]+", sources))) < 15:
        owed.append("the sources chapter lists fewer than 15 distinct links")
    for name in ("05_recent_developments.md",):
        if name in texts and len(re.findall(r"\b20\d\d\b", texts[name])) < 10:
            owed.append(f"{name} dates fewer than ten things")
    glossary = texts.get("08_glossary.md", "").lower()
    if glossary:
        for concept in most_spoken(out_dir, cmap, found, top):
            short_name = re.sub(r"\s*\(.*?\)", "", concept).lower()
            abbreviations = [a.strip().lower() for a in re.findall(r"\(([^)]*)\)", concept) for a in a.split("/")]
            if short_name not in glossary and not any(a and re.search(rf"\b{re.escape(a)}\b", glossary) for a in abbreviations):
                owed.append(f"the glossary does not define '{concept}', one of the {top} concepts the companies use most")
    video = out_dir / "video"
    boards = sorted(video.glob("storyboard*.json"))
    if not boards:
        owed.append("video/storyboard.json is missing")
    for b in boards:
        try:
            title = json.loads(b.read_text()).get("title", "")
        except ValueError:
            title = ""
        name = re.sub(r"[^a-z0-9]+", "_", title.lower()).strip("_")
        if name and not (video / f"{name}.mp4").exists() or not name and not list(video.glob("*.mp4")):
            owed.append(f"the video for {b.name} has not been rendered — run make_video.py")
    return owed


def members_of(category_dir: Path) -> dict[str, dict]:
    """The members of a stored category run: {symbol: {company, tier}}."""
    latest = category_dir / "category_latest.json"
    if not latest.exists():
        raise FileNotFoundError(f"no stored run in {category_dir} — run the category first")
    run = json.loads(latest.read_text())
    return {f["symbol"]: {"company": f["company"], "tier": f["tier"]} for f in run["facts"]}


def explain(category: str, category_dir: Path, resweep: bool = True, video: bool = False, voice: bool = True,
            note=print) -> dict:
    """Bring a category's technology folder up to date and say what it
    still owes: sweep the members' documents with the concept map, write
    the generated files, check the written chapters against the contract,
    and (asked) render the video from its storyboard."""
    key = CAT.slug(category)
    cmap = load_map(key)
    out_dir = category_dir / FOLDER
    members = members_of(category_dir)
    found = None
    if resweep or not all((out_dir / g).exists() for g in GENERATED):
        note(f"[technology] sweeping {len(members)} companies' documents for {sum(len(l['concepts']) for l in cmap['layers'])} concepts")
        found = sweep(sorted(members), cmap)
        res = write_generated(out_dir, category, members, found, cmap)
        note(f"[technology] {res['spoken']} of {res['concepts']} concepts are spoken about by at least one company")
    made = None
    if video:
        import make_video
        made = make_video.build(out_dir, voice=voice, note=note)
    return {"folder": out_dir, "owed": check(out_dir, cmap, found), "video": made}
