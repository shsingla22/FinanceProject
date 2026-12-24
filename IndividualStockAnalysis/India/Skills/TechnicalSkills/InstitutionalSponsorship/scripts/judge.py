"""
judge.py — what the InstitutionalSponsorship skill asks the reading model (Opus 5.5): who are these shareholders and deal
clients, and are any of them the growth investors the document names?

The model is given the company's named public shareholders of the last five quarters (H1…) and the clients of its bulk and
block deals of the year (D1…), and the document's list of growth investors. It says what kind each name is (a fund, a
growth investor, a trading firm, the promoter, a company, a person) and which names are which listed investor — the
person or a vehicle publicly known to be theirs, said as "associated". Ids that were not given, and investors not on the
list, are dropped.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
import llm as L               # noqa: E402
import stocks as S            # noqa: E402

import config as K           # noqa: E402

STORE = S.ANALYSIS / "InstitutionalSponsorshipAnalysis" / "judgements"
VERSION = "1"
KINDS = ("fund", "growth_investor", "trading_firm", "promoter", "company", "person", "other")

QUESTION = """
THE QUESTION
The document asks to "look for growth investors like {investors} etc." and to look at big purchases by funds.

For the names above (shareholders H… and deal clients D…):
1. Say what kind each is: fund (mutual fund, insurer, pension fund, foreign portfolio investor, alternative investment fund,
   bank), growth_investor (one of the listed investors, or a well-known individual growth investor of the same kind),
   trading_firm (a proprietary trader, high-frequency trader, market maker or broker trading its own book), promoter (of
   {company}), company, person, or other.
2. Say which names are one of the listed investors: "direct" when the name is the investor's own (a spelling variant
   counts), "associated" only when the name is a firm or fund that the investor is publicly known to run or own. Leave out
   any you are not sure of.
Use only the ids given.

Answer with exactly this JSON:
{{"kinds": {{"H1": "fund", "D1": "trading_firm"}},
  "investors": [{{"investor": "one of the listed names, as written there", "ids": ["H3"], "how": "direct | associated", "note": "…"}}]}}
"""


def names_of(shp: dict | None, deals: list[dict], since: str) -> dict[str, str]:
    """{id: name}: the named public shareholders of the last quarters, then the deal clients since `since`."""
    seen, out = [], {}
    if shp:
        for q in shp["quarters"][: K.TREND_QUARTERS]:
            for h in shp["holders"].get(q, []):
                if h["category"] not in S.PROMOTER_HOLDERS and h["name"] not in seen:
                    seen.append(h["name"])
    for k, n in enumerate(seen, 1):
        out[f"H{k}"] = n
    clients = []
    for d in deals:
        if d["date"] >= since and d["client"] not in clients:
            clients.append(d["client"])
    for k, n in enumerate(clients, 1):
        out[f"D{k}"] = n
    return out


def prompt(company: str, symbol: str, ids: dict[str, str]) -> str:
    body = "\n".join(f"{k}: {v}" for k, v in ids.items())
    return (f"COMPANY: {company} ({symbol})\n\nNAMES\n{body}\n\n"
            + QUESTION.format(investors=", ".join(K.GROWTH_INVESTORS), company=company).strip() + "\n")


def held(ans: dict | None, ids: dict[str, str]) -> dict:
    """{"kinds": {name: kind}, "investors": [{investor, names, how, note}]} — only ids given, kinds and investors listed."""
    ans = ans if isinstance(ans, dict) else {}
    kinds = {ids[k]: v for k, v in (ans.get("kinds") or {}).items() if k in ids and v in KINDS}
    invs = []
    for x in ans.get("investors") or []:
        if not isinstance(x, dict) or x.get("investor") not in K.GROWTH_INVESTORS:
            continue
        names = [ids[k] for k in x.get("ids") or [] if k in ids]
        if names:
            invs.append({"investor": x["investor"], "names": names, "how": x.get("how") if x.get("how") in ("direct", "associated") else "associated",
                         "note": x.get("note") or ""})
            for n in names:
                kinds[n] = "growth_investor"
    return {"kinds": kinds, "investors": invs}


def judge(company: str, symbol: str, shp: dict | None, deals: list[dict], since: str, runner=None) -> dict:
    ids = names_of(shp, deals, since)
    if not ids:
        return {"kinds": {}, "investors": [], "status": "no names", "ids": {}}
    res = L.ask(STORE, symbol, prompt(company, symbol, ids), ("kinds", "investors"), VERSION, runner=runner)
    out = held(res.get("answer"), ids)
    return dict(out, status=res.get("status"), model=res.get("model"), ids=ids)
