"""
judge.py — what the SupplyDemand skill asks the reading model (Opus 5.5), and how each answer is held to what it was given.

    management(symbol, facts)   entrepreneurial or caretaker: who runs the company, and do they own it?
    buybacks(symbol, filings)   the buybacks in the company's filings of two years: size, price, status

Each prompt sets out labelled sources (S: the shareholding pattern, M: management changes, B: the company as the NewSkill
reading describes it, T: the opening of the latest call, F1…: filings). An answer's quotes must be found in the source
they name (verify.found); a buyback must name a filing that was given. An answer that keeps nothing is not used.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
import llm as L               # noqa: E402
import md as M                # noqa: E402
import stocks as S            # noqa: E402
import verify as V            # noqa: E402

import config as K           # noqa: E402

STORE = S.ANALYSIS / "SupplyDemandAnalysis" / "judgements"
VERSION = "2"
CALL_OPENING = 6000            # the characters of the latest call's opening given (management introduce themselves there)
FILING_CHARS = 3500

MANAGEMENT_Q = """
THE QUESTION
"Pick entrepreneurial managements rather than caretakers. Large companies are often run by conservative and caretaker
management. In most cases top management of large companies don't have significant stake. Most new products, services and
inventions come from young, hungry and innovative small teams."

From the sources above only, judge who runs this company and whether they are entrepreneurs with their own money in it or
caretakers. Kinds:
  founder_led              the founder (or a co-founder) is the chief executive or the executive chairman
  promoter_family_led      the promoter family runs it day to day and holds a large stake
  professional_with_stake  a professional chief executive who owns a meaningful stake (or large stock options)
  promoter_owned_professional_run  the promoters own a large stake but do not run it; a hired chief with little stake does
  professional_caretaker   a professional chief executive with little or no stake, in a widely held company
  mnc_subsidiary           run for a foreign parent that is the promoter
  government               a public-sector company
Every quote must be copied exactly from the source it names (S, M, B or T).

Answer with exactly this JSON:
{"chief": {"name": "… or null", "role": "… or null", "founder_or_promoter": true},
 "kind": "founder_led | promoter_family_led | professional_with_stake | promoter_owned_professional_run | professional_caretaker | mnc_subsidiary | government",
 "why": "2-4 sentences, from the sources",
 "evidence": [{"source": "S", "quote": "…"}]}
"""

BUYBACK_Q = """
THE QUESTION
"Look for companies doing buybacks. 10% buyback is considered big and good."
List each buyback these filings announce (one per buyback, not per filing). Use only the filings above; copy each quote
exactly from the filing it names. Percent of equity is of the paid-up shares before the buyback, as the filing states it
(null when not stated).

Answer with exactly this JSON:
{"buybacks": [{"announced": "YYYY-MM-DD", "shares": null, "pct_of_equity": null, "amount_cr": null, "price": null,
               "method": "tender | open_market | unclear", "status": "proposed | approved | completed | withdrawn",
               "doc": "F1", "quote": "…"}]}
"""


def management_prompt(f: dict) -> tuple[str, dict[str, str]]:
    """The prompt and its sources {label: text}."""
    shp = f.get("shp") or {}
    q = (shp.get("quarters") or [None])[0]
    lines = []
    if q:
        cats = shp["categories"][q]
        for k, name in (("ShareholdingOfPromoterAndPromoterGroup", "promoter and promoter group"), ("DirectorsAndDirectorsRelatives", "directors and their relatives"),
                        ("KeyManagerialPersonnel", "key managerial personnel"), ("PublicShareholding", "public"),
                        ("InstitutionsForeign", "foreign institutions"), ("InstitutionsDomestic", "domestic institutions")):
            if k in cats and cats[k]["pct"] is not None:
                lines.append(f"{name}: {cats[k]['pct'] * 100:.2f}% of the shares")
        named = sorted((h for h in shp["holders"].get(q, []) if h["category"] in S.PROMOTER_HOLDERS),
                       key=lambda h: -(h["pct"] or 0))[:15]
        lines += [f"promoter-group holder: {h['name']} ({h['category']}): {(h['pct'] or 0) * 100:.2f}%" for h in named]
    sources = {"S": f"Shareholding pattern for the quarter ended {q}:\n" + "\n".join(lines) if lines else "",
               "M": "\n".join(f"{m['announced_on']}: {m['seat']} — {m.get('incoming') or 'no one named'} ({m.get('designation', '')}); "
                              f"from {m.get('incoming_from') or 'not stated'}; after {m.get('outgoing') or '—'}" for m in f.get("seats") or []),
               "B": " ".join(x for x in (f.get("business_today"), f.get("summary")) if x),
               "T": (f.get("call") or "")[:CALL_OPENING]}
    head = (f"COMPANY: {f['company']} ({f['symbol']}); industry {f.get('industry') or '—'}; sales of the last four quarters "
            f"{M.crore(f.get('sales_cr'))}; listed {f.get('listed') or '—'}.\n\n")
    body = "\n\n".join(f"SOURCE {k}\n{v}" for k, v in sources.items() if v)
    return head + body + "\n\n" + MANAGEMENT_Q.strip() + "\n", sources


def held_management(ans: dict | None, sources: dict[str, str]) -> dict | None:
    """The answer with only its quotes that were found in their source; None without a kind or a found quote."""
    if not isinstance(ans, dict) or ans.get("kind") not in K.RATE_MANAGEMENT:
        return None
    ev = [e for e in ans.get("evidence") or [] if isinstance(e, dict) and V.found(e.get("quote", ""), sources.get(e.get("source"), ""))]
    if not ev:
        return None
    return {"kind": ans["kind"], "chief": ans.get("chief") or {}, "why": ans.get("why") or "", "evidence": ev,
            "dropped": len(ans.get("evidence") or []) - len(ev)}


def fallback_management(shp: dict | None) -> dict:
    """With no verified reading: the shareholding alone. Promoters of STAKE_FOR_FALLBACK or more with individuals
    among the named promoter holders → family-led; otherwise a caretaker. Marked as not read."""
    q = ((shp or {}).get("quarters") or [None])[0]
    if not q:
        return {"kind": None, "why": "no shareholding pattern on file", "fallback": True}
    promoter = (shp["categories"][q].get("ShareholdingOfPromoterAndPromoterGroup") or {}).get("pct") or 0.0
    people = any(h["category"] == "IndividualsOrHUF" for h in shp["holders"].get(q, []))
    kind = "promoter_family_led" if promoter >= K.STAKE_FOR_FALLBACK and people else "professional_caretaker"
    return {"kind": kind, "why": f"from the shareholding alone: promoters hold {promoter * 100:.1f}%" + (", individuals among them" if people else ""),
            "fallback": True, "evidence": []}


def management(f: dict, runner=None) -> dict:
    prompt, sources = management_prompt(f)
    res = L.ask(STORE / "management", f["symbol"], prompt, ("kind", "evidence"), VERSION, runner=runner)
    held = held_management(res.get("answer"), sources)
    out = held or fallback_management(f.get("shp"))
    return dict(out, model=res.get("model"), status=res.get("status"), fallback=held is None)


def buyback_filings(rows: list[dict], as_of: str) -> list[dict]:
    first = str(int(as_of[:4]) - 2) + as_of[4:]
    return [r for r in rows if first <= r["date"] <= as_of and any(w in (r.get("category", "") + " " + r.get("headline", "")).lower() for w in K.BUYBACK_SUBJECTS)]


def buybacks(symbol: str, rows: list[dict], as_of: str, text_of=S.filing_text, runner=None) -> dict:
    """The buybacks of two years' filings, each held to a filing given and a quote found in it."""
    fl = buyback_filings(rows, as_of)
    if not fl:
        return {"buybacks": [], "filings": 0, "status": "no buyback filing"}
    sources = {}
    for k, r in enumerate(fl[-12:], 1):
        sources[f"F{k}"] = f"{r['date']} · {r['category']} · {r['headline']}\n{(text_of(symbol, r['ann_id']) or '')[:FILING_CHARS]}"
    prompt = "\n\n".join(f"FILING {k}\n{v}" for k, v in sources.items()) + "\n\n" + BUYBACK_Q.strip() + "\n"
    res = L.ask(STORE / "buybacks", symbol, prompt, ("buybacks",), VERSION, runner=runner)
    kept = []
    for x in (res.get("answer") or {}).get("buybacks") or []:
        if isinstance(x, dict) and x.get("doc") in sources and V.found(x.get("quote", ""), sources[x["doc"]]):
            kept.append(x)
    return {"buybacks": kept, "filings": len(fl), "status": res.get("status"), "model": res.get("model"),
            "dropped": len((res.get("answer") or {}).get("buybacks") or []) - len(kept), "sources": {k: v.split("\n")[0] for k, v in sources.items()}}


def dumps(x) -> str:
    return json.dumps(x, ensure_ascii=False)
