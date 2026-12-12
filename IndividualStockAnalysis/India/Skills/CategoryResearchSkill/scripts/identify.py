"""
identify.py — which companies belong to the category.

Three readings, in order, each kept beside the others:

  1. THE SWEEP (corpus.py) — every document of every company, mechanical
     and complete: counts and passages per store.
  2. THE SHORTLIST — a company goes to the reading model when its own
     business description or name carries the category, when it speaks
     of the category as a seller in its calls, presentations or filings
     (annual reports alone do not count: every one of them discusses the
     company's own risks), or when the model's own
     knowledge names it (the knowledge sweep, a second and independent
     route, so a company whose documents use other words is not lost).
  3. THE JUDGE — reads the company's passages and places it:

       pure play      the category is the company's main business
       core segment   a named, separately reported business line
       offering       sold as one part of a broader offering
       peripheral     touches the category at the edge
       not a member   a buyer, a victim, or no real connection

     Every placement of a member must carry a verbatim quote that is
     found in the passages it was given; a member whose quotes cannot be
     found is not listed as one — it is set aside, named, with the reason.

Without the model the placement is the mechanical one, and labelled so.
"""

from __future__ import annotations

import json
import re
from concurrent.futures import ThreadPoolExecutor

import corpus as C
import judge as J

PROMPT_VERSION = "m2"
MEMBER_TIERS = ("pure play", "core segment", "offering")
TIERS = MEMBER_TIERS + ("peripheral", "not a member")
TIER_WORDS = {
    "pure play": "the category is the company's main business",
    "core segment": "a named, separately run business line",
    "offering": "sold as one part of a broader offering",
    "peripheral": "touches the category only at the edge",
    "not a member": "a buyer, a victim, or no real connection",
}
SHORTLIST_SCORE = 4.0        # points from the calls, presentations and filings — where a business is described
REPORT_ONLY_SCORE = 6.0      # from annual reports, for a company with no call or presentation on file
PASSAGE_BUDGET = 15000       # characters of passages put to the judge
STORE_ORDER = ("name", "overview", "calls", "presentations", "filings", "annual_reports")
# what a 'sells' passage is worth, and the most a store can contribute
WEIGHTS = {"calls": (2.0, 20.0), "presentations": (2.0, 16.0), "filings": (2.0, 10.0), "annual_reports": (1.0, 8.0)}


# ------------------------------------------------------------ mechanical

def mechanical(ev: dict) -> dict:
    """The score the documents give on their own, with its arithmetic."""
    parts = []
    score = business = report_pts = 0.0
    if ev["strong"].get("name"):
        score += 12
        parts.append("the company's name or industry tag carries the category (+12)")
    ov = min(ev["strong"].get("overview", 0), 2)
    if ov:
        score += 8 * ov
        parts.append(f"its business description names the category {ev['strong']['overview']} time"
                     f"{'s' if ev['strong']['overview'] != 1 else ''} (+{8 * ov})")
    for store, (w, cap) in WEIGHTS.items():
        roles = ev["roles"].get(store, {})
        pts = min(w * roles.get("sells", 0) + 0.5 * w * roles.get("mixed", 0), cap)
        if pts:
            score += pts
            if store == "annual_reports":
                report_pts = pts
            else:
                business += pts
            parts.append(f"{roles.get('sells', 0)} selling and {roles.get('mixed', 0)} mixed passage(s) in the "
                         f"{C.STORE_WORDS[store]} (+{pts:g})")
    strong = sum(ev["strong"].values())
    supp = sum(ev["supporting"].values())
    if strong and supp:
        pts = min(0.25 * supp, 4.0)
        score += pts
        parts.append(f"{supp} supporting term(s) beside them (+{pts:g})")
    if business >= 20 or ev["strong"].get("name") or ev["strong"].get("overview"):
        guess = "likely member"
    elif business >= SHORTLIST_SCORE:
        guess = "possible member"
    elif strong:
        guess = "mention only"
    else:
        guess = "no mention"
    return {"score": round(score, 2), "business_score": round(business, 2), "report_score": round(report_pts, 2),
            "guess": guess, "strong_hits": strong, "supporting_hits": supp,
            "derivation": "; ".join(parts) if parts else "no strong term in any stored document"}


def shortlisted(ev: dict, mech: dict) -> bool:
    """Goes to the reading model: the name or the business description
    carries the category, or the company speaks of it as a seller in its
    calls, presentations or filings. Annual reports alone do not
    shortlist — every annual report discusses the company's own risks —
    unless they are the only business document the company has on file."""
    if ev["strong"].get("name") or ev["strong"].get("overview") or mech["business_score"] >= SHORTLIST_SCORE:
        return True
    docs = ev["documents"]
    return bool(not docs.get("calls") and not docs.get("presentations") and mech["report_score"] >= REPORT_ONLY_SCORE)


# ------------------------------------------------------- knowledge sweep

KNOW_PROMPT = """You know the listed companies of India. Below is a list of companies (NSE symbol | name | industry tag).

CATEGORY: "{name}"
A MEMBER: {in_scope}
NOT A MEMBER: {out_of_scope}

From your own knowledge of what each company actually does, name EVERY company in the list that is a member — including companies for which the category is one business line among several, and subsidiaries' businesses reported inside the listed company. Do not guess from the name alone: leave out a company you do not actually know to sell in this category.

Reply with ONE JSON object and nothing else:
{{"members": [{{"symbol": "SYMBOL exactly as listed", "what": "what it sells in this category, one short sentence", "confidence": "high" | "medium"}}]}}

THE LIST
{rows}"""


def knowledge_sweep(cat, uni: dict, allow_ai: bool = True, runner=None, chunk: int = 420, key: str = "knowledge",
                    workers: int = 1) -> dict:
    """The model's own knowledge of a list of companies, a route
    independent of the stored documents.
    {'status', 'named': {symbol: {what, confidence}}}. `key` names the
    list in the cache, so two lists never answer for each other."""
    syms = sorted(uni)
    named: dict[str, dict] = {}
    statuses = []
    parts = [syms[i:i + chunk] for i in range(0, len(syms), chunk)]

    def one(job):
        n, part = job
        rows = "\n".join(f"{s} | {uni[s]['company']} | {uni[s]['industry'] or 'not tagged'}" for s in part)
        prompt = KNOW_PROMPT.format(name=cat.name, in_scope=cat.in_scope, out_of_scope=cat.out_of_scope, rows=rows)
        return part, J.ask(f"{cat.slug}::{key}::{n}", J.stamp_of(PROMPT_VERSION, cat.stamp(), rows),
                           prompt, allow_ai=allow_ai, runner=runner, require=("members",))

    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        answers = list(pool.map(one, enumerate(parts)))
    for part, res in answers:
        statuses.append(res["status"])
        if not J.ok(res):
            continue
        for m in res.get("members") or []:
            if not isinstance(m, dict):
                continue
            s = str(m.get("symbol", "")).strip().upper()
            if s in uni and s in part:                       # a symbol the model invents is dropped
                named[s] = {"what": str(m.get("what", "")).strip(),
                            "confidence": str(m.get("confidence", "medium")).strip().lower()}
    if all(s in ("judged", "cached") for s in statuses):
        status = "ok"
    elif any(s in ("judged", "cached") for s in statuses):
        status = "partial: " + ", ".join(sorted(set(s for s in statuses if s not in ("judged", "cached"))))
    else:
        status = statuses[0] if statuses else "not assessed"
    return {"status": status, "named": named}


# ---------------------------------------------------------------- the judge

JUDGE_PROMPT = """You are placing one listed Indian company in or out of an investment category, from its own documents only.

CATEGORY: "{name}"
A MEMBER: {in_scope}
NOT A MEMBER: {out_of_scope}

COMPANY: {company} ({symbol}) — exchange industry tag: {industry}

Below are numbered passages from the company's stored documents (its business description, earnings calls, investor presentations, exchange filings, annual reports) — the text around every mention of the category. Read them as an analyst would: who is speaking, and is the company SELLING this to customers or describing its own protection, policy, risk or an incident it suffered?

Place the company:
- "pure play": the category is the company's main business (most of its revenue).
- "core segment": the category is a NAMED business line, segment, practice, subsidiary or product family that the company reports or describes separately.
- "offering": the company genuinely sells in the category, as one part of a broader offering, without it being a named line.
- "peripheral": it touches the category at the edge — a single order, reselling a partner's product, an adjacent product.
- "not a member": it only buys, uses, governs or suffered the category, or there is no real connection.

Use ONLY the passages. If they do not show the company selling in the category, it is "not a member" whatever you know from elsewhere.

Reply with ONE JSON object and nothing else:
{{
 "membership": "pure play" | "core segment" | "offering" | "peripheral" | "not a member",
 "what_it_sells": "what the company sells in this category, in one or two plain sentences; empty when not a member",
 "share_of_business": "the size of this business as the passages state it (revenue, share of sales, order value, customers), with the figure; 'not stated' when they do not",
 "why": "two sentences: the reasoning for the placement",
 "evidence": [{{"passage": <number>, "quote": "a VERBATIM run of at most 35 words copied from that passage"}}],
 "confidence": "high" | "medium" | "low"
}}
Give one to three evidence items for a member or a peripheral company; an empty list for "not a member".

PASSAGES
{passages}"""


def pick_passages(ev: dict, budget: int = PASSAGE_BUDGET) -> list[dict]:
    """The passages put to the judge: store by store in STORE_ORDER, the
    sweep's order inside each (selling first, newest first), round-robin
    so no store crowds the others out, within the character budget."""
    by = {s: [p for p in ev["passages"] if p["store"] == s] for s in STORE_ORDER}
    out, used, i = [], 0, 0
    while any(by.values()):
        took = False
        for s in STORE_ORDER:
            # a round takes more from the stores that say what the business IS
            for _ in range(3 if s in ("overview", "calls", "presentations") else 1):
                if not by[s]:
                    break
                p = by[s].pop(0)
                if p["role"] == "own use" and i > 0 and s == "annual_reports":
                    continue                                  # boilerplate risk sections after the first round
                n = len(p["text"]) + 60
                if used + n > budget:
                    by[s] = []
                    break
                out.append(p)
                used += n
                took = True
        i += 1
        if not took:
            break
    return out


def _fmt(passages: list[dict]) -> str:
    return "\n\n".join(f"[{i}] ({p['label']}{', page ' + str(p['page']) if p.get('page') else ''})\n{p['text']}"
                       for i, p in enumerate(passages, 1))


def _norm(s: str) -> str:
    s = (s or "").lower().replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def ground(answer: dict, passages: list[dict]) -> list[dict]:
    """The evidence items whose quote is really in the passages given.
    A quote is matched on letters and digits only (spacing, case and
    punctuation ignored); an ellipsis splits it into runs that must each
    be present. The passage number is corrected when the quote sits in
    another passage; a quote found nowhere is dropped."""
    norm = [_norm(p["text"]) for p in passages]
    kept = []
    for e in answer.get("evidence") or []:
        if not isinstance(e, dict):
            continue
        quote = str(e.get("quote", "")).strip()
        runs = [_norm(r) for r in re.split(r"\.{3,}|…", quote)]
        runs = [r for r in runs if len(r) >= 12]
        if not runs:
            continue
        try:
            want = int(e.get("passage", 0)) - 1
        except (TypeError, ValueError):
            want = -1
        order = ([want] if 0 <= want < len(norm) else []) + [i for i in range(len(norm)) if i != want]
        hit = next((i for i in order if all(r in norm[i] for r in runs)), None)
        if hit is None:
            continue
        p = passages[hit]
        kept.append({"quote": quote, "store": p["store"], "label": p["label"], "ref": p.get("ref", ""),
                     "page": p.get("page")})
    return kept


def judge_company(cat, ev: dict, allow_ai: bool = True, runner=None, fallback=None) -> dict:
    """The judge's placement of one company, grounded.
    {'status', 'membership', 'what_it_sells', 'share_of_business', 'why',
     'evidence': [grounded], 'confidence', 'grounded': bool, 'passages_read'}"""
    passages = pick_passages(ev)
    loose = None
    if not passages and fallback is not None:
        # a lead whose documents never use a strong term is read on the supporting terms instead
        loose = fallback()
        passages = pick_passages({"passages": loose})
    if not passages:
        return {"status": "no passages", "membership": "not a member", "evidence": [], "grounded": True,
                "passages_read": 0, "why": "No stored document of the company uses the category's terms."}
    text = _fmt(passages)
    prompt = JUDGE_PROMPT.format(name=cat.name, in_scope=cat.in_scope, out_of_scope=cat.out_of_scope,
                                 company=ev["company"], symbol=ev["symbol"], industry=ev["industry"] or "not tagged",
                                 passages=text)
    res = J.ask(f"{cat.slug}::member::{ev['symbol']}", J.stamp_of(PROMPT_VERSION, cat.stamp(), text), prompt,
                allow_ai=allow_ai, runner=runner, require=("membership",))
    if not J.ok(res):
        return {"status": res["status"], "passages_read": len(passages)}
    tier = str(res.get("membership", "")).strip().lower().replace("_", " ")
    if tier not in TIERS:
        return {"status": f"judge failed: unknown membership '{tier[:40]}'", "passages_read": len(passages)}
    kept = ground(res, passages)
    out = {"status": res["status"], "membership": tier,
           "what_it_sells": str(res.get("what_it_sells", "")).strip(),
           "share_of_business": str(res.get("share_of_business", "not stated")).strip() or "not stated",
           "why": str(res.get("why", "")).strip(), "confidence": str(res.get("confidence", "")).strip().lower(),
           "evidence": kept, "passages_read": len(passages), "model": res.get("_model", ""),
           "grounded": bool(kept) or tier == "not a member"}
    if loose is not None:
        out["read_on_supporting_terms"] = loose     # kept with the evidence, so the quote can be checked later
    return out


# ------------------------------------------------------------ the highlights

FOCUS = ("core", "significant", "emerging", "none")
FOCUS_WORDS = {"core": "the centre of its business in this category",
               "significant": "an established line — commercial revenue, dedicated capacity or named customers",
               "emerging": "being built — capacity under way, early projects, stated plans",
               "none": "incidental mentions only", "mentioned": "mentioned; not read by the model",
               "unverified": "the model's quotes could not be found"}
HIGHLIGHT_PROMPT = """You are reading one listed Indian company, a member of the investment category "{category}", for one sub-theme inside that category.

SUB-THEME: {about}

COMPANY: {company} ({symbol})

Below are numbered passages from the company's stored documents — the text around every mention of the sub-theme. Decide how much of a focus it is FOR THIS COMPANY, from the passages only:
- "core": the sub-theme is the centre of the company's business in this category.
- "significant": an established line — commercial revenue, dedicated capacity, or named customer programmes.
- "emerging": being built — capacity under construction, pilot or early-phase projects, stated plans, first orders.
- "none": the mentions are incidental — about the industry, competitors, or a passing remark.

Reply with ONE JSON object and nothing else:
{{
 "focus": "core" | "significant" | "emerging" | "none",
 "what": "what the company does in the sub-theme, in one or two plain sentences; empty when none",
 "made_for": "customers" | "its own products" | "both" | "not clear",
 "scale": "the size as the passages state it — capacity, revenue, share, number of projects or molecules — with the figure; 'not stated' when they do not",
 "evidence": [{{"passage": <number>, "quote": "a VERBATIM run of at most 35 words copied from that passage"}}]
}}
One to three evidence items unless the focus is "none".

PASSAGES
{passages}"""


def judge_highlight(cat, key: str, ev: dict, allow_ai: bool = True, runner=None) -> dict:
    """How much of a focus one highlight is for one member, grounded."""
    h = cat.highlights[key]
    found = (ev.get("highlights") or {}).get(key) or {}
    hits = sum((found.get("hits") or {}).values())
    if not hits:
        return {"focus": "none", "hits": 0, "basis": "no mention", "what": "", "scale": "not stated", "evidence": [],
                "made_for": ""}
    passages = pick_passages({"passages": found.get("passages") or []}, budget=12000)
    text = _fmt(passages)
    prompt = HIGHLIGHT_PROMPT.format(category=cat.name, about=h["about"], company=ev["company"], symbol=ev["symbol"],
                                     passages=text)
    res = J.ask(f"{cat.slug}::highlight::{key}::{ev['symbol']}",
                J.stamp_of("h1", cat.highlight_stamp(), key, text), prompt, allow_ai=allow_ai, runner=runner,
                require=("focus",))
    if not J.ok(res):
        return {"focus": "mentioned", "hits": hits, "basis": "mechanical" if res["status"] == "not assessed"
                else res["status"], "what": "", "scale": "not stated", "evidence": [], "made_for": ""}
    focus = str(res.get("focus", "")).strip().lower()
    if focus not in FOCUS:
        return {"focus": "mentioned", "hits": hits, "basis": f"judge failed: unknown focus '{focus[:30]}'", "what": "",
                "scale": "not stated", "evidence": [], "made_for": ""}
    kept = ground(res, passages)
    out = {"focus": focus, "hits": hits, "basis": "judge", "what": str(res.get("what", "")).strip(),
           "made_for": str(res.get("made_for", "")).strip().lower(),
           "scale": str(res.get("scale", "not stated")).strip() or "not stated", "evidence": kept}
    if focus != "none" and not kept:
        out["focus"] = "unverified"
    return out


def highlight_members(cat, evidence: dict, rows: dict, symbols: list[str], allow_ai: bool = True, workers: int = 6,
                      runner=None, progress=None) -> None:
    """Every highlight of the category, for every member: rows[s]['highlights'][key]."""
    jobs = [(s, k) for s in symbols for k in cat.highlights]
    if not jobs:
        return

    def one(job):
        s, k = job
        return s, k, judge_highlight(cat, k, evidence[s], allow_ai=allow_ai, runner=runner)
    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        for i, (s, k, res) in enumerate(pool.map(one, jobs), 1):
            rows[s].setdefault("highlights", {})[k] = res
            if progress and (i % 20 == 0 or i == len(jobs)):
                progress(i, len(jobs))


# ------------------------------------------------------------- the decision

def decide(ev: dict, mech: dict, verdict: dict | None, known: dict | None, has_business_docs: bool) -> dict:
    """One company's final placement and the route that gave it.

    basis: 'judge'       the reading model placed it from its documents
           'mechanical'  no model: the documents' own score
           'knowledge'   no business document on file; the model's own
                         knowledge names it (listed apart, never mixed in)
    """
    if verdict and verdict.get("status") == "no passages" and has_business_docs and known:
        verdict = {**verdict, "status": "judged", "confidence": "",
                   "why": "A lead, but none of its stored documents uses the category's terms, strong or supporting."}
    row = {"symbol": ev["symbol"], "company": ev["company"], "industry": ev["industry"],
           "score": mech["score"], "score_derivation": mech["derivation"], "strong_hits": mech["strong_hits"],
           "named_by_model": bool(known), "model_note": (known or {}).get("what", ""),
           "documents": ev["documents"], "strong": ev["strong"], "set_aside": ""}
    if verdict and verdict.get("status") in ("judged", "cached"):
        row.update(basis="judge", tier=verdict["membership"], what_it_sells=verdict.get("what_it_sells", ""),
                   share_of_business=verdict.get("share_of_business", "not stated"), why=verdict.get("why", ""),
                   confidence=verdict.get("confidence", ""), evidence=verdict.get("evidence", []),
                   passages_read=verdict.get("passages_read", 0))
        if row["tier"] in MEMBER_TIERS + ("peripheral",) and not verdict.get("grounded"):
            row["set_aside"] = (f"the reading model placed it as '{row['tier']}' but none of its quotes could be "
                                f"found in the passages it was given")
            row["tier"] = "unverified"
        elif row["tier"] == "not a member" and known and not has_business_docs:
            row.update(basis="knowledge", tier="known, unconfirmed", what_it_sells=known.get("what", ""),
                       why="No call, presentation, annual report or business description of this company is on "
                           "file; the reading model names it from its own knowledge.")
        return row
    status = (verdict or {}).get("status", "")
    if known and not has_business_docs:
        row.update(basis="knowledge", tier="known, unconfirmed", what_it_sells=known.get("what", ""),
                   share_of_business="not stated", confidence=known.get("confidence", ""), evidence=[],
                   why="No call, presentation, annual report or business description of this company is on file; "
                       "the reading model names it from its own knowledge.", passages_read=0)
        return row
    guess = mech["guess"]
    tier = {"likely member": "likely member (mechanical)", "possible member": "possible member (mechanical)"
            }.get(guess, "not a member")
    row.update(basis="mechanical", tier=tier, what_it_sells="", share_of_business="not stated", evidence=[],
               confidence="", passages_read=0,
               why=("Not read by the model" + (f" ({status})" if status and status != "not assessed" else "")
                    + f"; placed on the documents' own score: {mech['derivation']}."))
    return row


def identify(cat, evidence: dict[str, dict], allow_ai: bool = True, workers: int = 6, runner=None,
             knowledge_runner=None, progress=None, knowledge: dict | None = None,
             leads: set[str] | None = None) -> dict:
    """The whole identification. Returns
    {'rows': {symbol: row}, 'knowledge': {...}, 'counts': {...}, 'judge': str}.

    `knowledge` is a knowledge sweep already made (over every listed
    company, by discover.py); without it the sweep is made here over the
    companies in `evidence`. `leads` are companies to read whatever the
    documents' own score — put forward by name or nomination."""
    uni = C.universe()
    mech = {s: mechanical(ev) for s, ev in evidence.items()}
    know = knowledge if knowledge is not None else knowledge_sweep(
        cat, {s: uni[s] for s in evidence if s in uni}, allow_ai=allow_ai,
        runner=knowledge_runner if knowledge_runner is not None else runner)
    named = {s: v for s, v in know["named"].items() if s in evidence}
    leads = leads or set()
    queue = [s for s, ev in evidence.items() if shortlisted(ev, mech[s]) or s in named or s in leads]
    verdicts: dict[str, dict] = {}

    def one(s):
        loose = (lambda: C.supporting_passages(s, cat)) if (s in leads or s in named) else None
        return s, judge_company(cat, evidence[s], allow_ai=allow_ai, runner=runner, fallback=loose)

    if queue:
        with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
            for i, (s, v) in enumerate(pool.map(one, queue), 1):
                if v.get("read_on_supporting_terms"):
                    evidence[s]["passages"] = v.pop("read_on_supporting_terms")
                verdicts[s] = v
                if progress and (i % 10 == 0 or i == len(queue)):
                    progress(i, len(queue))
    rows = {}
    for s, ev in evidence.items():
        docs = ev["documents"]
        has_docs = any(docs.get(k) for k in ("overview", "calls", "presentations", "annual_reports"))
        rows[s] = decide(ev, mech[s], verdicts.get(s), named.get(s), has_docs)
        rows[s]["shortlisted"] = s in queue
        rows[s]["lead"] = s in leads
    counts: dict[str, int] = {}
    for r in rows.values():
        counts[r["tier"]] = counts.get(r["tier"], 0) + 1
    failed = sorted(s for s, v in verdicts.items() if str(v.get("status", "")).startswith("judge failed"))
    judged = sum(1 for v in verdicts.values() if v.get("status") in ("judged", "cached"))
    result = {"rows": rows, "knowledge": know, "counts": counts, "queue": len(queue), "judged": judged,
              "judge_failed": failed,
              "judge": (J.MODEL if judged else "not run — mechanical placement only")}
    if cat.highlights:
        highlight_members(cat, evidence, rows, members(result, include_peripheral=True), allow_ai=allow_ai,
                          workers=workers, runner=runner, progress=progress)
    return result


def members(result: dict, include_peripheral: bool = False, include_unconfirmed: bool = True) -> list[str]:
    """The symbols the analysis runs on, strongest tier first, then by score."""
    want = list(MEMBER_TIERS) + (["known, unconfirmed"] if include_unconfirmed else []) \
        + (["peripheral"] if include_peripheral else [])
    want += ["likely member (mechanical)"]
    rows = [r for r in result["rows"].values() if r["tier"] in want]
    rows.sort(key=lambda r: (want.index(r["tier"]), -r["score"], r["symbol"]))
    return [r["symbol"] for r in rows]
