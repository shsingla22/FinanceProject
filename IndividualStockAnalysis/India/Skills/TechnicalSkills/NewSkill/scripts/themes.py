"""
themes.py — the same new thing turning up at several companies.

Every new thing the readings found is listed — company, industry, what it is, how far along — and the reading model
is asked once to group them into themes: one market or technology that several companies are entering (the peptide
and GLP-1 value chain, data centres, defence electronics, energy storage …). It is given only the list; it adds no
company and no fact. Each member it names is checked against the list: an id that is not in it is dropped, and a
theme with fewer than THEME_MIN companies is not kept.

    draw(recs)   the themes, from the model (or from _themes.json when the list has not changed). When the only change
                 is a company added since they were drawn, the themes are kept and the model is asked only where the
                 added company's new things fit among them (extend) — an addition does not redraw every theme.
    saved()      the themes last drawn
"""
from __future__ import annotations

import hashlib
import json
import re

import config as K
import data as D
import reader as RD

PATH = D.OUT / "_themes.json"
VERSION = "1"
SYSTEM = "You group a list of business developments into themes. You answer with one strict JSON object and nothing else."
QUESTION = """
Above is every new thing found in the documents of listed Indian companies, one per line:
id | company symbol | the company's industry | the new thing | kind | stage

Group them into THEMES: the same new market, technology or opportunity that THREE OR MORE different companies are
entering or building. A theme is specific — "peptide and GLP-1 drugs and their supply chain", "data centres and their
equipment", "battery energy storage", "defence electronics", "electronics manufacturing for others",
"semiconductor packaging", "quick commerce" — not a general activity such as "capacity expansion", "new products",
"exports", "acquisitions" or "premiumisation".

Rules:
- Use only the lines above. A line belongs to at most one theme; most lines belong to none — leave those out.
- Put a line in a theme only when the new thing itself is about that theme, not because the company's industry is.
- Up to 40 themes, the ones with the most companies first.

Answer with exactly this JSON shape:
{"themes": [{"theme": "short name", "what": "one or two sentences: what the theme is and what these companies are doing in it", "ids": [12, 480, 733]}]}
"""


def lines(recs: list[dict]) -> list[dict]:
    """Every new thing of every company read, numbered."""
    out = []
    for r in sorted(recs, key=lambda r: r["symbol"]):
        for t in r["new_things"]:
            out.append({"id": len(out) + 1, "symbol": r["symbol"], "industry": r["industry"], "name": t["name"], "kind": t["kind"],
                        "stage": t["stage"], "potential": t["potential"]})
    return out


def listing(items: list[dict]) -> str:
    flat = lambda s: re.sub(r"[\s|]+", " ", str(s or "")).strip()                 # noqa: E731
    return "\n".join(f"{i['id']} | {i['symbol']} | {flat(i['industry'])} | {flat(i['name'])} | {i['kind']} | {i['stage']}" for i in items)


def settle(answer: dict, items: list[dict]) -> list[dict]:
    """The model's themes held to the list: ids that are in it, each in the first theme that names it, and only
    themes of THEME_MIN companies or more; the widest first."""
    by = {i["id"]: i for i in items}
    used, out = set(), []
    for th in answer.get("themes") or []:
        members = []
        for ident in th.get("ids") or []:
            if isinstance(ident, int) and not isinstance(ident, bool) and ident in by and ident not in used:
                used.add(ident)
                members.append({k: by[ident][k] for k in ("symbol", "name", "stage", "potential")})
        if len({m["symbol"] for m in members}) >= K.THEME_MIN and th.get("theme"):
            out.append({"theme": str(th["theme"]), "what": str(th.get("what") or ""), "members": sorted(members, key=lambda m: m["symbol"])})
    return sorted(out, key=lambda t: -len({m["symbol"] for m in t["members"]}))


EXTEND = """
Above, first, are THEMES already drawn across listed Indian companies, numbered; then NEW LINES, one per new thing found
at a company added since: id | company symbol | the company's industry | the new thing | kind | stage

For each new line that is about one of the themes, say which. Put a line in a theme only when the new thing itself is
about that theme, not because the company's industry is. Most lines fit no theme — leave those out. Add no theme.

Answer with exactly this JSON shape:
{"fits": [{"id": 3, "theme": 12}]}
"""


def signature(items: list[dict]) -> dict[str, str]:
    """{symbol: a stamp of its lines} — to tell a company added from one whose new things changed."""
    by: dict[str, list[str]] = {}
    for i in items:
        by.setdefault(i["symbol"], []).append("|".join(str(i[k]) for k in ("industry", "name", "kind", "stage")))
    return {s: hashlib.sha256("\n".join(v).encode()).hexdigest()[:16] for s, v in by.items()}


def place(answer: dict, themes: list[dict], items: list[dict]) -> list[dict]:
    """The added lines put into the themes the model named: ids among the added lines, themes among those drawn."""
    by = {i["id"]: i for i in items}
    out = [dict(t, members=list(t["members"])) for t in themes]
    used = set()
    for f in answer.get("fits") or []:
        ident, k = f.get("id"), f.get("theme")
        if not all(isinstance(x, int) and not isinstance(x, bool) for x in (ident, k)):
            continue
        if ident in by and ident not in used and 1 <= k <= len(out):
            used.add(ident)
            out[k - 1]["members"] = sorted(out[k - 1]["members"] + [{x: by[ident][x] for x in ("symbol", "name", "stage", "potential")}],
                                           key=lambda m: m["symbol"])
    return sorted(out, key=lambda t: -len({m["symbol"] for m in t["members"]}))


def extend(themes: list[dict], added: list[dict], runner=None) -> list[dict] | None:
    """The themes with the added lines placed among them; None when the model gives no answer."""
    if not added:
        return themes
    head = "\n".join(f"{k}. {t['theme']} — {t['what']}" for k, t in enumerate(themes, 1))
    res = (runner or (lambda p: RD.call(p, system=SYSTEM)))("THEMES\n" + head + "\n\nNEW LINES\n" + listing(added) + "\n\n" + EXTEND.strip() + "\n")
    m = re.search(r"\{.*\}", re.sub(r"```(?:json)?", "", res.get("text") or ""), re.S)
    try:
        answer = json.loads(m.group(0)) if (res.get("ok") and m) else None
    except json.JSONDecodeError:
        answer = None
    return place(answer, themes, added) if isinstance(answer, dict) else None


def saved() -> list[dict]:
    if not PATH.exists():
        return []
    return json.loads(PATH.read_text(encoding="utf-8")).get("themes", [])


def draw(recs: list[dict], runner=None) -> list[dict]:
    items = lines(recs)
    if not items:
        return []
    text = listing(items)
    stamp = hashlib.sha256((VERSION + RD.MODEL + text).encode()).hexdigest()[:32]
    sig = signature(items)
    d = json.loads(PATH.read_text(encoding="utf-8")) if PATH.exists() else {}
    if d.get("stamp") == stamp:
        return d["themes"]
    if runner is None and not RD.available():
        return saved()
    old = d.get("listed") or {}
    if old and all(sig.get(s) == v for s, v in old.items()):           # nothing changed but companies added
        added = [i for i in items if i["symbol"] not in old]
        themes = extend(d["themes"], added, runner)
        if themes is not None:
            PATH.write_text(json.dumps(dict(d, stamp=stamp, things=len(items), listed=sig, themes=themes,
                                            added=sorted(set(d.get("added") or []) | {i["symbol"] for i in added})),
                                       ensure_ascii=False, indent=1), encoding="utf-8")
            return themes
    res = (runner or (lambda p: RD.call(p, system=SYSTEM)))(text + "\n\n" + QUESTION.strip() + "\n")
    m = re.search(r"\{.*\}", re.sub(r"```(?:json)?", "", res.get("text") or ""), re.S)
    try:
        answer = json.loads(m.group(0)) if (res.get("ok") and m) else None
    except json.JSONDecodeError:
        answer = None
    if not isinstance(answer, dict):
        print(f"[new] the themes could not be drawn ({(res.get('error') or 'no JSON')[:120]}); the last ones are kept", flush=True)
        return saved()
    themes = settle(answer, items)
    PATH.write_text(json.dumps({"stamp": stamp, "model": res.get("model", RD.MODEL), "things": len(items), "listed": sig, "themes": themes},
                               ensure_ascii=False, indent=1), encoding="utf-8")
    return themes
