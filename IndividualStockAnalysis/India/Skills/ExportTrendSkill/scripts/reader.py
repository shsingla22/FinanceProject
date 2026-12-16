"""
reader.py — reading a company's export evidence into a record.

The passages gathered by evidence.py are given to the reading model with
one instruction: say what this company exports, how much of its revenue
that is, where it goes, what management has said about trade agreements
and tariffs — and quote the company's own words for every figure. What
comes back is checked: a quotation that is not in the passages is
dropped, and the figure that hung on it with it.

A company with nothing on file is read from the model's memory instead;
that record is marked 'from memory' and never carries a quotation.

The model is the category skill's judge (the `claude` CLI, answers
cached per company and per evidence); EXPORT_READER_MODEL names it.
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent.parent / "CategoryResearchSkill" / "scripts"))

import judge as J           # noqa: E402

CACHE = Path(os.environ.get("EXPORT_READER_CACHE") or HERE.parent / ".reader_cache.json")
PROMPT_VERSION = "r3"
BANDS = {"none": 0.0, "under 10%": 5.0, "10-25%": 17.0, "25-50%": 37.0, "over 50%": 65.0}
REQUIRED = ("exports", "sector", "export_share_band")


def use_own_cache() -> None:
    """Point the shared judge at this skill's cache and model."""
    J.CACHE = CACHE
    J._MEM = None
    if os.environ.get("EXPORT_READER_MODEL"):
        J.MODEL = os.environ["EXPORT_READER_MODEL"]


FIELDS = """{{
 "exports": "goods" | "services" | "both" | "none" | "unclear",
 "sector": one of: {sectors},
 "what_it_exports": "what is sold abroad, in under 25 plain words; empty if nothing",
 "export_share_pct": the share of the company's revenue earned by selling abroad goods MADE IN INDIA or services DELIVERED FROM INDIA, latest full year, as a number 0-100; null if {share_rule},
 "export_share_quote": {quote_rule},
 "export_share_period": "the year or quarter the figure is for, e.g. FY26; empty if none",
 "export_share_band": "none" | "under 10%" | "10-25%" | "25-50%" | "over 50%" | "unknown"  (your best reading even when no exact figure is stated),
 "made_abroad_pct": share of revenue from goods made in the company's plants OUTSIDE India (these are not Indian exports), a number or null,
 "destinations": {{"us": n, "eu": n, "uk": n, "efta": n, "gulf": n, "anz": n, "canada": n, "other": n}} — how its EXPORTS split by destination in per cent (eu = European Union; efta = Switzerland, Norway, Iceland; gulf = UAE and Oman; anz = Australia and New Zealand; other = everywhere else). If shares are stated, use them ("stated"). If only the main markets are named, give your best rough split ("inferred"). null only if no market is named at all,
 "destinations_basis": "stated" | "inferred" | "unknown",
 "trend": "growing" | "steady" | "falling" | "unknown"  (its exports over the last year or two),
 "trend_quote": {quote_rule},
 "trade": [ {{"market": one of us, eu, uk, efta, gulf, anz, canada, other, "effect": "helps" | "hurts" | "neutral", "says": "what management said about a trade agreement, tariff or duty for that market, in under 30 words", "quote": {quote_rule}}} ]  (at most 4, the ones about trade AGREEMENTS first; empty list if nothing was said),
 "trade_action": "none" | "talk" | "concrete"  (only about a trade agreement or duty cut that HELPS its exports: talk = management expects a gain; concrete = orders won, customers added, capacity built or prices gained that management itself ties to it; none = nothing, or only complaints about tariffs),
 "tariff_hurt": "how a foreign tariff or trade barrier has hurt it, in under 30 words; empty if not",
 "import_risk": "none" | "low" | "medium" | "high"  (the risk to its sales IN India from India lowering its own import duties under these agreements: {concessions}),
 "import_risk_why": "under 25 words; empty if none",
 "confidence": "high" | "medium" | "low"
}}"""

DOC_PROMPT = """You are reading one listed Indian company's own documents to record its exports. Use ONLY the passages below.

COMPANY: {name} ({symbol}) — industry tag: {industry}

Rules:
- Exports mean goods made in India and shipped abroad, or services delivered from India to customers abroad. Sales by plants or subsidiaries abroad are NOT exports — put them under made_abroad_pct.
- Every figure must rest on the company's own words. Where a quotation is asked for, copy one sentence or clause EXACTLY as it appears in a passage (no paraphrase, no ellipsis). If no passage states it, give null — do not estimate a percentage.
- A bank, insurer, lender, hospital, retailer, utility, builder or other business serving customers in India has exports "none", sector "none".
- Passages are in order of likely usefulness and each carries its source and date; prefer the most recent.

PASSAGES ABOUT EXPORTS AND OVERSEAS SALES
{passages}

PASSAGES ABOUT TRADE AGREEMENTS, TARIFFS AND DUTIES
{trade}

Reply with ONE JSON object and nothing else:
""" + FIELDS

MEMORY_PROMPT = """Nothing is on file for this listed Indian company, so answer from what you know of it. Be conservative: where you do not know, say so with null, "unknown" or an empty string. Do not guess a precise percentage.

COMPANY: {name} ({symbol}) — industry tag: {industry}

Exports mean goods made in India and shipped abroad, or services delivered from India to customers abroad. Sales by plants or subsidiaries abroad are not exports.

Reply with ONE JSON object and nothing else:
""" + FIELDS


def _norm(s: str) -> str:
    """Letters and digits only, no spaces: text from PDFs breaks words
    and scatters spaces, so quotations are compared without them."""
    return re.sub(r"[^a-z0-9]+", "", (s or "").lower())


def grounded(quote, haystack: str) -> bool:
    """Is the quotation really in the passages? A long quotation passes
    on its first 70 characters; one too short to identify fails."""
    q = _norm(quote if isinstance(quote, str) else "")
    if len(q) < 15:
        return False
    return q in haystack or q[:70] in haystack


def _block(passages: list[dict]) -> str:
    if not passages:
        return "(none)"
    return "\n\n".join(f"[{i}] {p['label']} ({p['store'].replace('_', ' ')})\n{p['text']}" for i, p in enumerate(passages, 1))


def tidy(ans: dict, tmap: dict, haystack: str | None) -> dict:
    """The answer, cleaned and checked. `haystack` is the normalised text
    of the passages; None for an answer from memory (nothing can be
    quoted)."""
    rec = {"notes": []}
    exports = str(ans.get("exports", "unclear")).strip().lower()
    rec["exports"] = exports if exports in ("goods", "services", "both", "none", "unclear") else "unclear"
    sector = str(ans.get("sector", "none")).strip().lower()
    rec["sector"] = sector if sector in tmap["sectors"] else "none"
    rec["what_it_exports"] = str(ans.get("what_it_exports") or "").strip()
    band = str(ans.get("export_share_band", "unknown")).strip().lower()
    rec["export_share_band"] = band if band in BANDS or band == "unknown" else "unknown"
    pct = ans.get("export_share_pct")
    try:
        pct = float(pct) if pct is not None else None
    except (TypeError, ValueError):
        pct = None
    if pct is not None and not 0 <= pct <= 100:
        pct = None
    quote = ans.get("export_share_quote")
    if pct is not None and haystack is not None and not grounded(quote, haystack):
        rec["notes"].append("the stated export share could not be found in the company's words and was set aside")
        pct, quote = None, None
    if haystack is None:
        pct, quote = None, None                       # memory gives a band, never a figure
    rec["export_share_pct"] = pct
    rec["export_share_quote"] = quote.strip() if isinstance(quote, str) and pct is not None else ""
    rec["export_share_period"] = str(ans.get("export_share_period") or "").strip() if pct is not None else ""
    try:
        made = float(ans.get("made_abroad_pct")) if ans.get("made_abroad_pct") is not None else None
    except (TypeError, ValueError):
        made = None
    rec["made_abroad_pct"] = made if made is not None and 0 <= made <= 100 else None
    import trade_map as TM
    rec["destinations"] = TM.clean_mix(ans.get("destinations"), tmap)
    basis = str(ans.get("destinations_basis", "unknown")).strip().lower()
    rec["destinations_basis"] = basis if rec["destinations"] and basis in ("stated", "inferred") else "unknown"
    trend = str(ans.get("trend", "unknown")).strip().lower()
    rec["trend"] = trend if trend in ("growing", "steady", "falling") and haystack is not None else "unknown"   # memory cannot know this year's trend
    tq = ans.get("trend_quote")
    rec["trend_quote"] = tq.strip() if haystack is not None and grounded(tq, haystack) else ""
    if rec["trend"] != "unknown" and haystack is not None and not rec["trend_quote"]:
        rec["notes"].append("the export trend rests on the reader's reading, not on a quoted sentence")
    trade = []
    for t in ans.get("trade") or []:
        if not isinstance(t, dict):
            continue
        market = str(t.get("market", "")).strip().lower()
        if market not in tmap["markets"] or not str(t.get("says") or "").strip():
            continue
        if haystack is not None and not grounded(t.get("quote"), haystack):
            continue                                   # an unquoted claim about an agreement is not kept
        effect = str(t.get("effect", "neutral")).strip().lower()
        trade.append({"market": market, "effect": effect if effect in ("helps", "hurts") else "neutral",
                      "says": str(t["says"]).strip(),
                      "quote": str(t.get("quote") or "").strip() if haystack is not None else ""})
    rec["trade"] = trade[:4] if haystack is not None else []
    action = str(ans.get("trade_action", "none")).strip().lower()
    action = action if action in ("talk", "concrete") else "none"
    rec["trade_action"] = action if any(t["effect"] == "helps" for t in rec["trade"]) else "none"
    rec["tariff_hurt"] = str(ans.get("tariff_hurt") or "").strip()
    risk = str(ans.get("import_risk", "none")).strip().lower()
    rec["import_risk"] = risk if risk in ("low", "medium", "high") else "none"
    rec["import_risk_why"] = str(ans.get("import_risk_why") or "").strip() if rec["import_risk"] != "none" else ""
    conf = str(ans.get("confidence", "low")).strip().lower()
    rec["confidence"] = conf if conf in ("high", "medium", "low") else "low"
    if rec["exports"] == "none":
        rec.update(sector="none", export_share_pct=None, export_share_band="none", destinations=None,
                   destinations_basis="unknown", trade_action="none")
    return rec


def read(sym: str, meta: dict, ev: dict, how: str, tmap: dict, allow_ai: bool = True, runner=None) -> dict:
    """One company's export record. `how` is evidence.route's answer."""
    base = {"symbol": sym, "route": how, "export_hits": ev.get("export_hits", 0), "trade_hits": ev.get("trade_hits", 0)}
    if how == "no evidence":
        return {**base, "status": "read", "exports": "none", "sector": "none", "what_it_exports": "",
                "export_share_pct": None, "export_share_quote": "", "export_share_period": "",
                "export_share_band": "none", "made_abroad_pct": None, "destinations": None,
                "destinations_basis": "unknown", "trend": "unknown", "trend_quote": "", "trade": [],
                "trade_action": "none", "tariff_hurt": "", "import_risk": "none", "import_risk_why": "",
                "confidence": "medium",
                "notes": ["its stored documents barely mention exports, so it is read as a business serving India"]}
    sectors = ", ".join(tmap["sectors"])
    concessions = "; ".join(c["what"] for c in tmap["concessions"])
    if how == "documents":
        prompt = DOC_PROMPT.format(name=meta.get("company", sym), symbol=sym, industry=meta.get("industry") or "not tagged",
                                   passages=_block(ev["passages"]), trade=_block(ev["trade_passages"]),
                                   sectors=sectors, concessions=concessions,
                                   share_rule="no passage states it",
                                   quote_rule="the exact words from a passage that state it, or null")
        stamp = J.stamp_of(PROMPT_VERSION, tmap["as_of"], ev["stamp"])
        haystack = _norm(" ".join(p["text"] for p in ev["passages"] + ev["trade_passages"]))
    else:
        prompt = MEMORY_PROMPT.format(name=meta.get("company", sym), symbol=sym, industry=meta.get("industry") or "not tagged",
                                      sectors=sectors, concessions=concessions,
                                      share_rule="always null here — give only the band",
                                      quote_rule="always null here")
        stamp = J.stamp_of(PROMPT_VERSION, tmap["as_of"], "memory", meta.get("company", sym))
        haystack = None
    res = J.ask(f"export::{sym}", stamp, prompt, allow_ai=allow_ai, runner=runner, require=REQUIRED)
    if not J.ok(res):
        return {**base, "status": res["status"]}
    rec = tidy(res, tmap, haystack)
    if how == "memory":
        rec["notes"].append("nothing is on file for this company: read from the model's memory, unconfirmed")
        rec["confidence"] = "low"
    return {**base, "status": "read", **rec}
