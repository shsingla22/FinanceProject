"""
report.py — the category's report, rendered from the run's records.

Nothing here decides anything. `facts()` flattens one company's records
from every sibling skill into the row the tables are built from;
`render_report` and `render_company` write those records out; the one
AI step, the read across the category (`synthesize`), is written
strictly from the same rows and is dropped — said so, in its place —
when it names a company, a rating or a verdict the rows do not hold.
"""

from __future__ import annotations

import csv
import json
import os
import re
from pathlib import Path

import corpus as C
import identify as I
import judge as J

INDIA = C.INDIA
OUT_ROOT = INDIA / "Analysis" / "NiftyTotalMarketAnalysis" / "CategoryResearch"
SYNTH_VERSION = "y2"

PATTERN_CODE = {"STRONG FIT": "S", "LIKELY FIT": "L", "QUANT SIGNAL": "q", "PARTIAL": "p", "NO FIT": "·",
                "NOT ASSESSED": "–"}
RISK_CODE = {"HIGH RISK": "H", "ELEVATED": "E", "WATCH": "w", "QUANT FLAG": "q", "LOW": "l", "NO SIGNAL": "·",
             "NOT ASSESSED": "–"}
TIER_TITLE = {"pure play": "Pure plays", "core segment": "A named business line", "offering": "Part of a broader offering",
              "known, unconfirmed": "Named from general knowledge — no document on file to confirm",
              "likely member (mechanical)": "Likely members — mechanical placement, not read by the model"}
EXCHANGE_WORDS = {"NSE": "NSE", "NSE-SME": "NSE Emerge (SME board)", "BSE": "BSE only", "BSE-SME": "BSE SME board"}
ROUTE_WORDS = {"name": "its own name", "knowledge": "the reading model's knowledge", "nominated": "put forward",
               "earlier lead": "a lead in an earlier run"}
OWN_WORDS = {"change_of_control": "change of control", "new_co_promoter": "new co-promoter",
             "promoter_exit": "promoter exit", "within_promoter_family": "hand-over inside the promoter family",
             "stake_change_no_control_change": "promoter stake change, control unchanged",
             "same_owner_different_vehicle": "same owner, different vehicle", "dilution_only": "dilution only"}


# ------------------------------------------------------------------ helpers

def esc(s) -> str:
    return re.sub(r"\s+", " ", str(s if s is not None else "")).replace("|", "\\|").strip()


def table(head: list[str], rows: list[list], align: str = "") -> list[str]:
    out = ["| " + " | ".join(head) + " |",
           "|" + "|".join(("---:" if i < len(align) and align[i] == "r" else "---") for i in range(len(head))) + "|"]
    out += ["| " + " | ".join(esc(c) for c in r) + " |" for r in rows]
    return out + [""]


def num(v, nd: int = 0, dash: str = "—") -> str:
    if v is None or v == "":
        return dash
    try:
        return f"{float(v):,.{nd}f}"
    except (TypeError, ValueError):
        return str(v)


def signed(v, nd: int = 0, dash: str = "—") -> str:
    if v is None or v == "":
        return dash
    try:
        return f"{float(v):+,.{nd}f}"
    except (TypeError, ValueError):
        return str(v)


def link(text: str, india_path: str, out_dir: Path) -> str:
    if not india_path:
        return text
    if india_path.startswith("http"):
        return f"[{text}]({india_path})"
    return f"[{text}]({os.path.relpath(INDIA / india_path, out_dir).replace(' ', '%20')})"


def short(s: str, n: int) -> str:
    s = esc(s)
    return s if len(s) <= n else s[:n - 1].rsplit(" ", 1)[0] + "…"


# -------------------------------------------------------------------- facts

def _darvas_facts(d: dict) -> dict:
    if not d or d.get("status") != "ok":
        return {"status": (d or {}).get("status", "not read")}
    vol, rec, mg, lg = d.get("volume") or {}, d.get("recommendation") or {}, d.get("month_gate") or {}, \
        d.get("ladder_gate") or {}
    lr = d.get("latest_run") or {}
    fq = bool(d.get("fully_qualifies"))
    state = d.get("box_state", "")
    position = {"BREAKOUT": "above its box", "IN_BOX": "inside its box", "BREAKDOWN": "below its box",
                "RECOVERY": "recovered above a broken box", "FORMING": "box still forming"}.get(state, state.lower())
    if fq:
        signal = f"{rec.get('action', '')} — all three gates passed"
    else:
        failed = [w for ok, w in ((vol.get("qualifies"), "weekly volume"), (mg.get("qualifies"), "month-vs-year volume"),
                                  (lg.get("qualifies"), "rising ladder")) if not ok]
        signal = f"no signal ({3 - len(failed)} of 3 gates)"
    return {"status": "ok", "as_of": d.get("to", ""), "source": d.get("bars_source", ""),
            "last_close": d.get("last_close"), "year_change_pct": d.get("price_change_pct"),
            "off_high_pct": d.get("off_high_pct"), "week_multiple": vol.get("volume_multiple"),
            "week_price_pct": vol.get("price_change_pct"), "partial_week": vol.get("partial_week"),
            "week_gate": bool(vol.get("qualifies")), "month_multiple": mg.get("month_vs_year_multiple"),
            "month_gate": bool(mg.get("qualifies")), "ladder_gate": bool(lg.get("qualifies")),
            "ladder_why": lg.get("why", ""), "fully_qualifies": fq, "signal": signal, "box_state": state,
            "gates_failed": [] if fq else failed,
            "position": position, "action": rec.get("action", ""), "box_top": rec.get("box_top"),
            "box_bottom": rec.get("box_bottom"), "stop_loss": rec.get("stop_loss"), "buy_above": rec.get("buy_above"),
            "boxes": len(d.get("boxes") or []), "volume_trend": (d.get("monthly_trend") or {}).get("verdict", ""),
            "earnings_power": (d.get("earnings_power") or {}).get("verdict", ""),
            "earnings_why": (d.get("earnings_power") or {}).get("why", ""),
            "new_age": (d.get("new_age") or {}).get("new_age", "not assessed"),
            "new_age_theme": (d.get("new_age") or {}).get("theme", ""),
            "in_ledger": (lr.get("ledger") or {}).get("action", ""), "ledger": lr.get("ledger"),
            "ladder_watch": lr.get("ladder_watch"), "latest_pick": lr.get("pick"), "events": lr.get("events") or []}


def _mgmt_facts(m: dict) -> dict:
    seats = m.get("seat_changes") or []
    chief = [s for s in seats if s.get("group") == "CEO/MD"]
    cfo = [s for s in seats if s.get("group") == "CFO"]
    own = [o for o in (m.get("ownership") or []) if o.get("verdict") not in ("", "none")]
    bits = []
    for s in chief:
        bits.append(f"{s.get('seat', 'CEO')}: {s.get('outgoing') or 'vacant'} → {s.get('incoming') or 'no successor named'}"
                    f" ({s.get('status', '')})")
    if cfo:
        bits.append(f"{len(cfo)} CFO change{'s' if len(cfo) != 1 else ''}")
    for o in own:
        bits.append(OWN_WORDS.get(o["verdict"], o["verdict"].replace("_", " ")) + f" ({o.get('status', '')})")
    return {"covered": bool(m.get("covered")), "chief": chief, "cfo": cfo, "ownership": own,
            "history": m.get("history") or [], "summary": "; ".join(bits) if bits else
            ("nothing in the window" if m.get("covered") else "outside the skill's universe")}


def _spin_facts(s: dict) -> dict:
    sits = s.get("situations") or []
    spin = [x for x in sits if x.get("confidence") in ("confirmed", "probable", "indicated", "completed")]
    other = [x for x in sits if x not in spin]
    bits = [f"{x.get('kind', '').replace('_', ' ')} — {x.get('confidence', '')}, {x.get('stage', '').replace('_', ' ')}"
            for x in spin]
    if other:
        bits.append(f"{len(other)} other scheme or capital filing{'s' if len(other) != 1 else ''}")
    fwd = [m for m in (s.get("call_mentions") or []) if m.get("tone") == "forward"]
    if fwd and not spin:
        bits.append(f"{len(fwd)} forward-looking mention{'s' if len(fwd) != 1 else ''} on the calls")
    if not spin and bits:
        bits.insert(0, "no spin-off")
    return {"spin": spin, "other": other, "offerings": s.get("offerings") or [], "forward_mentions": fwd,
            "summary": "; ".join(bits) if bits else "nothing on file"}


def facts(sym: str, row: dict, rec: dict, uni: dict) -> dict:
    """One company, flattened across every skill's record."""
    a, c = rec.get("analyst") or {}, rec.get("comparison") or {}
    rt = a.get("rating") or {}
    pil = rt.get("pillars") or {}
    crt = c.get("rating") or {}
    numbers = {n.get("measure", "").split(" (")[0]: n for n in c.get("numbers") or []}
    pv = {v["name"]: v["verdict"] for v in ((a.get("patterns") or {}).get("verdicts") or [])}
    rv = {v["name"]: v["verdict"] for v in ((a.get("risks") or {}).get("verdicts") or [])}
    ext = next((p for k, p in pil.items() if k.startswith("ext:StockToIndex")), {}) or {}
    rel = c.get("relative") or {}
    f = {
        "symbol": sym, "company": row.get("company", sym), "industry": row.get("industry", ""),
        "mcap_rank": (uni.get(sym) or {}).get("mcap_rank"),
        "exchange": (uni.get(sym) or {}).get("exchange", "") or "NSE",
        "onboarded": bool((uni.get(sym) or {}).get("onboarded")),
        "outside_constituents": (uni.get(sym) or {}).get("source") == "onboarded",
        "tier": row.get("tier", ""), "basis": row.get("basis", ""), "what": row.get("what_it_sells", ""),
        "share": row.get("share_of_business", "not stated"), "why": row.get("why", ""),
        "evidence": row.get("evidence") or [], "confidence": row.get("confidence", ""),
        "highlights": row.get("highlights") or {},
        "mcap_cr": (rec.get("market") or {}).get("mcap_cr"), "pe": (rec.get("market") or {}).get("pe"),
        "analyst_status": a.get("status", "not run"), "evidence_mode": (a.get("statuses") or {}).get("business", ""),
        "score": rt.get("score"), "grade": rt.get("grade", ""), "stars": rt.get("stars"),
        "derivation": rt.get("derivation", ""),
        "quality": (pil.get("quality") or {}).get("points"), "fit": (pil.get("patterns") or {}).get("points"),
        "safety": (pil.get("safety") or {}).get("points"), "index_pts": ext.get("points"),
        "pillar_why": {"Business quality": (pil.get("quality") or {}).get("derivation", ""),
                       "Multibagger fit": (pil.get("patterns") or {}).get("derivation", ""),
                       "Risk safety": (pil.get("safety") or {}).get("derivation", ""),
                       "Relative to the index": ext.get("derivation", "")},
        "index_verdict": ext.get("verdict", "") or rel.get("full_verdict", ""),
        "index_1y_verdict": rel.get("recent_verdict", ""), "index_windows": rel.get("windows") or [],
        "coverage": (a.get("business") or {}).get("coverage"),
        "comparison_status": c.get("status", "not run"),
        "recent_score": (crt.get("recent") or {}).get("score"), "recent_grade": (crt.get("recent") or {}).get("grade", ""),
        "delta": crt.get("delta"), "direction": crt.get("direction", ""), "comparison_line": crt.get("derivation", ""),
        "pillar_moves": c.get("pillars") or [], "areas": (c.get("business") or {}).get("areas") or [],
        "business_moves": (c.get("business") or {}).get("overall", ""),
        "improved": (c.get("business") or {}).get("improved") or [],
        "regressed": (c.get("business") or {}).get("regressed") or [],
        "pattern_moves": c.get("patterns") or {}, "risk_moves": c.get("risks") or {},
        "numbers": numbers,
        "patterns": pv, "pattern_records": (a.get("patterns") or {}).get("verdicts") or [],
        "gate": ((a.get("patterns") or {}).get("core_gate") or {}).get("status", ""),
        "gate_checks": ((a.get("patterns") or {}).get("core_gate") or {}).get("checks") or [],
        "strong": [n for n, v in pv.items() if v == "STRONG FIT"], "likely": [n for n, v in pv.items() if v == "LIKELY FIT"],
        "risks": rv, "risk_records": (a.get("risks") or {}).get("verdicts") or [],
        "high": [n for n, v in rv.items() if v == "HIGH RISK"], "elevated": [n for n, v in rv.items() if v == "ELEVATED"],
        "fragility": ((a.get("risks") or {}).get("fragility") or {}).get("status", ""),
        "fragility_why": ((a.get("risks") or {}).get("fragility") or {}).get("derivation", ""),
        "params": (a.get("business") or {}).get("params") or {},
        "darvas": _darvas_facts(rec.get("darvas") or {}),
        "mgmt": _mgmt_facts(rec.get("management_change") or {}),
        "spin": _spin_facts(rec.get("spin_off") or {}),
        "reports": rec.get("reports") or {}, "extensions": rec.get("extensions") or {},
    }
    return f


_PARAM_NAMES: dict | None = None


def param_names() -> dict:
    """The 34 checks' names, from the BusinessAnalysis taxonomy."""
    global _PARAM_NAMES
    if _PARAM_NAMES is None:
        _PARAM_NAMES = {}
        p = INDIA / "Skills" / "BusinessAnalysis" / "reference" / "parameters.yaml"
        try:
            import yaml                                      # noqa: PLC0415
            for q in (yaml.safe_load(p.read_text()) or {}).get("parameters") or []:
                _PARAM_NAMES[q["id"]] = q.get("name", q["id"])
        except Exception:                                    # noqa: BLE001
            pass
    return _PARAM_NAMES


def extremes(f: dict, n: int = 3) -> tuple[list, list]:
    """The checks scored highest and lowest, with their own rationale."""
    names = param_names()
    scored = [(v.get("score"), names.get(k, k), v.get("rationale", "")) for k, v in f["params"].items()
              if isinstance(v, dict) and v.get("score") is not None]
    best = sorted([s for s in scored if s[0] > 0], key=lambda s: -s[0])[:n]
    worst = sorted([s for s in scored if s[0] < 0], key=lambda s: s[0])[:n]
    return best, worst


# ------------------------------------------------------------ the synthesis

SYNTH_PROMPT = """You are an equity analyst writing the read across one investment category for an investor. Below are the records of every company identified in the category "{name}", produced by separate analysis skills. Write from these records ONLY — add no outside knowledge, no forecasts, no advice to buy or sell.

Rules, checked by a program after you answer (an answer that breaks one is discarded):
- Refer to a company ONLY by its NSE symbol in bold, e.g. **TCS**. Never bold anything else.
- Every rating you quote must be the number in the records, written like 63/100.
- Use the records' own words for grades, pattern names and risk names.
- Be selective: name at most six companies in any one section. This is a read, not a list — the tables carry the rest.

Reply with ONE JSON object and nothing else:
{{
 "headline": "one sentence: what kind of category this is for an investor, on the evidence",
 "strongest": "2-3 sentences: which companies the records rate highest and what earns it",
 "weakest": "2-3 sentences: which rate lowest and what costs them",
 "exposure": "2-3 sentences: how much of each kind of member's business the category actually is — the pure plays against those for whom it is one line",
 "shared_patterns": "1-2 sentences: the multibagger patterns that recur across the members",
 "shared_risks": "1-2 sentences: the risk channels that recur across the members",
 "momentum": "1-2 sentences: who has improved or declined over the last year, and what the Darvas reading says",
 "events": "1-2 sentences: the management or ownership changes and restructurings on record; say 'none on record' when there are none",
 "watch": ["three to five open questions an investor should watch, each naming the company or the pattern/risk it concerns"]
}}

THE RECORDS
{rows}"""


def synth_rows(fs: list[dict]) -> str:
    out = []
    for f in fs:
        d = f["darvas"]
        nb = f["numbers"]
        out.append(json.dumps({
            "symbol": f["symbol"], "company": f["company"], "place_in_category": f["tier"],
            "sells_in_category": short(f["what"], 260), "size_of_that_business": short(f["share"], 200),
            "rating": f"{f['score']}/100 ({f['grade']})" if f["score"] is not None else "not rated",
            "pillars": {"business quality": f["quality"], "multibagger fit": f["fit"], "risk safety": f["safety"],
                        "relative to the index": f["index_pts"]},
            "last_one_year": (f"{f['recent_score']}/100 ({f['recent_grade']}); {f['direction']}"
                              if f["recent_score"] is not None else "not rated"),
            "sales_cr": (nb.get("Sales") or {}).get("latest"), "sales_change": (nb.get("Sales") or {}).get("change"),
            "operating_margin_pct": (nb.get("Operating margin") or {}).get("latest"),
            "return_on_capital_pct": (nb.get("Return on capital employed") or {}).get("latest"),
            "strong_patterns": f["strong"], "likely_patterns": f["likely"],
            "high_risks": f["high"], "elevated_risks": f["elevated"], "financial_resilience": f["fragility"],
            "vs_index": f["index_verdict"],
            "darvas": d.get("signal", d.get("status")), "price_1y_pct": d.get("year_change_pct"),
            "management_change": f["mgmt"]["summary"], "restructuring": f["spin"]["summary"],
            **({"in_focus": {k: {"focus": h.get("focus"), "scale": short(h.get("scale", ""), 120)}
                             for k, h in f["highlights"].items() if h.get("focus") in ("core", "significant", "emerging")}}
               if any(h.get("focus") in ("core", "significant", "emerging") for h in f["highlights"].values()) else {}),
        }, ensure_ascii=False))
    return "\n".join(out)


def grounded(ans: dict, fs: list[dict]) -> tuple[bool, str]:
    """The synthesis may name only member symbols, and only their ratings."""
    text = " ".join(str(v) if not isinstance(v, list) else " ".join(map(str, v)) for v in ans.values())
    syms = {f["symbol"] for f in fs}
    for b in re.findall(r"\*\*([^*]+)\*\*", text):
        if b.strip() not in syms:
            return False, f"it bolds '{b.strip()[:40]}', which is not a member's symbol"
    scores = set()
    for f in fs:                                   # every number out of 100 the records hold: ratings and pillars
        scores |= {f[k] for k in ("score", "recent_score", "quality", "fit", "safety", "index_pts")
                   if f.get(k) is not None}
    for n in re.findall(r"(\d{1,3})\s*/\s*100", text):
        if int(n) not in scores:
            return False, f"it quotes {n}/100, a figure no record holds"
    return True, ""


def synthesize(cat: dict, fs: list[dict], allow_ai: bool = True, runner=None) -> dict:
    """{'status': 'ok'|'omitted: why', **sections}."""
    rated = [f for f in fs if f["score"] is not None]
    if len(rated) < 2:
        return {"status": "omitted: fewer than two rated members to read across"}
    rows = synth_rows(fs)
    need = ("headline", "strongest", "weakest", "exposure", "shared_patterns", "shared_risks", "momentum", "events",
            "watch")
    res = J.ask(f"{cat['slug']}::synthesis", J.stamp_of(SYNTH_VERSION, rows),
                SYNTH_PROMPT.format(name=cat["name"], rows=rows), allow_ai=allow_ai, runner=runner, require=need)
    if not J.ok(res):
        return {"status": "omitted: " + ("the reading model was not run" if res["status"] == "not assessed"
                                         else res["status"])}
    ans = {k: res[k] for k in need}
    good, why = grounded(ans, fs)
    if not good:
        return {"status": f"omitted: the model's summary could not be grounded — {why}"}
    return {"status": "ok", **ans}


# ---------------------------------------------------------------- rendering

def _member_groups(run: dict) -> list[tuple[str, list[dict]]]:
    order = list(I.MEMBER_TIERS) + ["likely member (mechanical)", "known, unconfirmed"]
    fs = run["facts"]
    return [(t, [f for f in fs if f["tier"] == t]) for t in order if any(f["tier"] == t for f in fs)]


FOCUS_ORDER = ("core", "significant", "emerging")
# The ComparisonSkill's words compare the latest-year view WITH the long-term view of the same company.
# Beside two rating columns "improved" was read the other way round, so the tables say which is stronger.
NOW_WORDS = {"improved": "stronger now", "declined": "weaker now", "held steady": "in line",
             "not comparable": "not comparable"}
LENS_NOTE = ("*Two ratings of the same company: **long-term** uses every year of evidence on file; **latest year** "
             "uses only the most recent fiscal year and the last four calls. Latest year ABOVE long-term means the "
             "business looks stronger now than its long-run record (\"stronger now\"); below means weaker now.*")


def now_word(f: dict) -> str:
    """'stronger now (+15)': the latest-year rating against the long-term one."""
    if f.get("delta") is None:
        return "—"
    return f"{NOW_WORDS.get(f.get('direction', ''), f.get('direction', ''))} ({signed(f['delta'])})"


def highlight_section(cat: dict, key: str, fs: list[dict], out_dir: Path) -> list[str]:
    """One highlight across the members: who is focused on it, how much, on what evidence."""
    h = (cat.get("highlights") or {}).get(key) or {}
    title = h.get("title", key.capitalize())
    L: list[str] = [f"### In focus — {title}", ""]
    rows = [(f, f["highlights"].get(key) or {}) for f in fs]
    made = {"customers": 0, "both": 1}                 # what is made FOR CUSTOMERS first: that is the category
    by = {lvl: sorted([(f, x) for f, x in rows if x.get("focus") == lvl],
                      key=lambda p: (made.get(p[1].get("made_for"), 2),
                                     -(p[0]["score"] if p[0]["score"] is not None else -1), p[0]["symbol"]))
          for lvl in FOCUS_ORDER}
    n = sum(len(v) for v in by.values())
    L.append(f"*Within the category: {h.get('about', title)}. Every member's documents were swept for it "
             f"({', '.join(h.get('terms') or [])}) and each member that mentions it was read for how much of a focus it "
             f"is. Each placement stands on a quote found in the company's own documents.*")
    L.append("")
    if not n:
        L += [f"No member's documents show {title.lower()} as more than an incidental mention.", ""]
    else:
        own = sorted(f["symbol"] for lvl in FOCUS_ORDER for f, x in by[lvl] if x.get("made_for") == "its own products")
        L.append(f"**{n} of the {len(fs)} members are focused on {title.lower()}:** "
                 + "; ".join(f"**{len(by[lvl])}** {lvl} ({I.FOCUS_WORDS[lvl]})" for lvl in FOCUS_ORDER if by[lvl]) + "."
                 + (f" For {len(own)} of them it is for their own products rather than for customers "
                    f"({', '.join(own)}) — see the 'Made for' column." if own else ""))
        L.append("")
        body = []
        for lvl in FOCUS_ORDER:
            for f, x in by[lvl]:
                ev = (x.get("evidence") or [{}])[0]
                src = ev.get("label", "") + (f", page {ev['page']}" if ev.get("page") else "")
                body.append([f"**{f['symbol']}** {f['company']}", f["tier"], lvl, x.get("made_for") or "—",
                             num(f["score"]), short(x.get("what", ""), 300), short(x.get("scale", ""), 220),
                             (f"\"{short(ev.get('quote', ''), 240)}\" — "
                              + (link(src, ev.get("ref", ""), out_dir) if ev.get("ref") else src)) if ev else "—"])
        L += table(["Company", "Place in the category", f"{title} focus", "Made for", "Long-term rating /100", "What it does",
                    "Scale, as stated", "In its own words"], body)
    quiet = sorted(f["symbol"] for f, x in rows if x.get("focus") == "none" and x.get("hits"))
    never = sorted(f["symbol"] for f, x in rows if not x.get("hits"))
    other = sorted(f"{f['symbol']} ({I.FOCUS_WORDS.get(x.get('focus'), x.get('focus'))})" for f, x in rows
                   if x.get("focus") in ("mentioned", "unverified"))
    if quiet:
        L += [f"*Mention it only in passing ({len(quiet)}): {', '.join(quiet)}.*", ""]
    if other:
        L += [f"*Not settled ({len(other)}): {', '.join(other)}.*", ""]
    if never:
        L += [f"*Never mention it in any stored document ({len(never)}): {', '.join(never)}.*", ""]
    return L


def _rating(f: dict) -> str:
    return f"{f['score']} — {f['grade']}" if f["score"] is not None else "not rated"


def _matrix(fs: list[dict], key: str, code: dict) -> list[str]:
    names: list[str] = []
    for f in fs:
        for n in f[key]:
            if n not in names:
                names.append(n)
    if not names:
        return ["*No company in the category could be assessed.*", ""]
    count = {n: sum(1 for f in fs if f[key].get(n) in list(code)[:2]) for n in names}
    names.sort(key=lambda n: -count[n])
    head = ["Company"] + [re.sub(r"\s*\(.*?\)", "", n) for n in names]
    rows = [[f["symbol"]] + [code.get(f[key].get(n, "NOT ASSESSED"), "–") for n in names] for f in fs if f[key]]
    out = table(head, rows)
    top = [f"{re.sub(r'\s*\(.*?\)', '', n)} ({count[n]} of {len(rows)})" for n in names if count[n]][:4]
    if top:
        out += [f"*Most common across the members: {', '.join(top)}.*", ""]
    return out


def render_report(run: dict, out_dir: Path) -> str:
    cat, meta, ident = run["category"], run["meta"], run["identification"]
    fs: list[dict] = run["facts"]
    rows = ident["rows"]
    L: list[str] = []
    A = L.append
    n_members = len(fs)
    A(f"# {cat['name']} — category research")
    A("")
    disc = ident.get("discovery") or {}
    A(f"*Run {meta['run_date']} · companies with documents in the stores: {meta['universe']:,}"
      + (f" · listed companies searched for leads: {disc['listed']:,} (NSE, NSE Emerge, BSE)" if disc.get("listed") else "")
      + f" · members identified: {n_members} · identification: {ident['judge']} · analysis: "
      f"{run['skills']['meta']['mode']}. Research tooling — not investment advice.*")
    A("")
    # ---- 1
    A("## 1. The category at a glance")
    A("")
    A(f"**What counts as a member.** {cat['in_scope']}")
    A("")
    A(f"**What does not.** {cat['out_of_scope']}")
    A("")
    c = ident["counts"]
    mention = sum(1 for r in rows.values() if r["strong_hits"])
    read_out = sum(1 for r in rows.values() if r["tier"] == "not a member" and r.get("shortlisted"))

    def n_are(n: int, one: str, many: str) -> str:
        return f"**{n}** {one if n == 1 else many}"
    if disc.get("ran"):
        leads = disc.get("rows") or {}
        fetched = disc.get("onboarded") or []
        A(f"**Where the search looked.** The stores were built for the NiftyTotalMarket constituents and the 1,250 "
          f"largest companies, and a category's specialists are often smaller than that. So leads were first sought "
          f"among all **{disc.get('listed', 0):,}** companies on the NSE main board, NSE Emerge and BSE — by the "
          f"company's own name, by the reading model's knowledge of the list, and from the names put forward for "
          f"this category: **{len(leads)}** leads. "
          + (f"**{sum(1 for r in leads.values() if r.get('onboarding'))}** of them had nothing on file until they "
             f"were fetched into the stores — statements, calls, annual reports, presentations and filings, from "
             f"the exchanges and screener.in"
             + (f" ({len(fetched)} of them in this run)" if fetched else " (in earlier runs; none in this one)") + ". "
             if any(r.get("onboarding") for r in leads.values()) else "None needed fetching. ")
          + "A lead decides nothing: each was then read and placed on its own documents (section 5 lists every lead "
            "from beyond the stores and what became of it).")
        A("")
    A(f"**How the list was built.** Every stored document of {meta['universe']:,} companies was swept for the "
      f"category's terms: **{mention}** companies use them somewhere; **{ident['queue']}** speak of the category in a "
      f"way that could be a seller's, or were leads, and were read in full. Of "
      f"those, {n_are(c.get('pure play', 0), 'is a pure play', 'are pure plays')}, "
      f"{n_are(c.get('core segment', 0), 'runs it as a named business line', 'run it as a named business line')}, "
      f"{n_are(c.get('offering', 0), 'sells it as part of a broader offering', 'sell it as part of a broader offering')}; "
      f"{n_are(c.get('peripheral', 0), 'touches it only at the edge', 'touch it only at the edge')} and "
      f"{n_are(read_out, 'turned out to be a buyer, a user or a victim of it', 'turned out to be buyers, users or victims of it')} "
      f"(section 5)."
      + (f" {n_are(c.get('known, unconfirmed', 0), 'more is', 'more are')} named from general knowledge with no "
         f"document on file to confirm." if c.get("known, unconfirmed") else "")
      + (f" The reading model was not run for {c.get('likely member (mechanical)', 0) + c.get('possible member (mechanical)', 0)} "
         f"of them: {n_are(c.get('likely member (mechanical)', 0), 'is listed as a likely member', 'are listed as likely members')} "
         f"on the documents' own score, and "
         f"{n_are(c.get('possible member (mechanical)', 0), 'is', 'are')} left as possible (section 5)."
         if c.get("likely member (mechanical)") or c.get("possible member (mechanical)") else ""))
    A("")
    if not fs:
        A("**No company in the universe was identified as a member of this category.** Section 5 lists what was "
          "read and set aside, and why.")
        A("")
    else:
        marks = cat.get("highlights") or {}
        for key in marks:
            L += highlight_section(cat, key, fs, out_dir)
        A("**Every member, every skill, one line each.**")
        A("")

        def focus_cell(f, key):
            x = (f["highlights"].get(key) or {}).get("focus", "")
            return x if x in FOCUS_ORDER else "—"
        L += table(["Company", "Place in the category"] + [m.get("title", k) for k, m in marks.items()]
                   + ["Long-term rating /100", "Latest-year rating /100", "Latest year vs long-term", "Darvas",
                      "Management / ownership", "Restructuring"],
                   [[f"**{f['symbol']}** {f['company']}", f["tier"]] + [focus_cell(f, k) for k in marks]
                    + [_rating(f), _rating({"score": f["recent_score"], "grade": f["recent_grade"]}),
                       now_word(f),
                       f["darvas"].get("signal", f["darvas"].get("status", "")), short(f["mgmt"]["summary"], 90),
                       short(f["spin"]["summary"], 80)] for f in fs])
        A(LENS_NOTE)
        A("")
        syn = run.get("synthesis") or {}
        A("### The read across the category")
        A("")
        if syn.get("status") == "ok":
            A(f"*Written by the reading model from the records in this report only; it may name only the members and "
              f"quote only their ratings, and is discarded if it does otherwise.*")
            A("")
            A(f"**{syn['headline']}**")
            A("")
            for title, k in (("The strongest", "strongest"), ("The weakest", "weakest"),
                             ("How much of each business the category is", "exposure"),
                             ("Patterns they share", "shared_patterns"), ("Risks they share", "shared_risks"),
                             ("The last year and the tape", "momentum"), ("Events on record", "events")):
                A(f"- **{title}.** {syn[k]}")
            A("")
            A("**What to watch**")
            A("")
            for w in syn.get("watch") or []:
                A(f"- {w}")
            A("")
        else:
            A(f"*No written summary: {str(syn.get('status', 'omitted')).replace('omitted: ', '')}. The tables below "
              f"are the complete record.*")
            A("")
    # ---- 2
    A("## 2. Who is in the category, and why")
    A("")
    for tier, group in _member_groups(run):
        A(f"### {TIER_TITLE[tier]} ({len(group)})")
        A("")
        if tier in I.MEMBER_TIERS:
            A(f"*{I.TIER_WORDS[tier].capitalize()}.*")
            A("")
        for f in group:
            A(f"**{f['company']} ({f['symbol']})** — {f['what'] or 'not described'}")
            A("")
            if f["exchange"] != "NSE" or f["outside_constituents"]:
                A(f"- *Listing:* {EXCHANGE_WORDS.get(f['exchange'], f['exchange'])}"
                  + (" — outside the NiftyTotalMarket constituents; brought into the stores as a lead"
                     if f["outside_constituents"] else ""))
            A(f"- *Size of this business:* {f['share']}")
            A(f"- *Why it is placed here:* {f['why']}" + (f" *(confidence: {f['confidence']})*" if f["confidence"] else ""))
            for e in f["evidence"]:
                src = e["label"] + (f", page {e['page']}" if e.get("page") else "")
                A(f"- *In its own words:* \"{esc(e['quote'])}\" — {link(src, e.get('ref', ''), out_dir) if e.get('ref') else src}")
            A("")
    if fs:
        # ---- 3
        A("## 3. The members side by side")
        A("")
        rated = sorted(fs, key=lambda f: (-(f["score"] if f["score"] is not None else -1), f["symbol"]))
        A("### 3.1 The combined rating and its four pillars (AnalystSkill)")
        A("")
        A("*Business quality 40.5% + multibagger fit 27% + risk safety 22.5% + relative to the index 10%; a pillar "
          "that cannot be scored is left out and the rest re-weighted. Highest first.*")
        A("")
        L += table(["#", "Company", "Long-term rating", "Grade", "Business quality", "Multibagger fit", "Risk safety",
                    "Relative to index", "Evidence"],
                   [[i, f["symbol"], num(f["score"]), f["grade"] or "—", num(f["quality"]), num(f["fit"]),
                     num(f["safety"]), num(f["index_pts"]),
                     {"with_calls": "numbers + calls", "numbers_only": "numbers only",
                      "no_concalls": "numbers only — no calls on file"}.get(f["evidence_mode"], f["analyst_status"])]
                    for i, f in enumerate(rated, 1)], "rlrlrrrr")
        scored = [f["score"] for f in fs if f["score"] is not None]
        if scored:
            s2 = sorted(scored)
            med = s2[len(s2) // 2] if len(s2) % 2 else (s2[len(s2) // 2 - 1] + s2[len(s2) // 2]) / 2
            A(f"*Across the {len(scored)} rated members: highest {max(scored)}, median {med:g}, lowest {min(scored)}.*")
            A("")
        A("### 3.2 Then against now (ComparisonSkill: full history against the last one year)")
        A("")
        A(LENS_NOTE)
        A("")
        L += table(["Company", "Long-term rating", "Latest-year rating", "Latest minus long-term", "Latest year vs long-term",
                    "Quality", "Fit", "Safety", "Index"],
                   [[f["symbol"], num(f["score"]), num(f["recent_score"]), signed(f["delta"]),
                     NOW_WORDS.get(f["direction"], f["direction"]) or "—"]
                    + [signed(next((p.get("delta") for p in f["pillar_moves"] if p.get("pillar") == name), None))
                       for name in ("Business quality", "Multibagger fit", "Risk safety", "Relative to the index")]
                    for f in rated], "lrrrlrrrr")
        up = [f["symbol"] for f in fs if (f["delta"] or 0) > 0]
        down = [f["symbol"] for f in fs if (f["delta"] or 0) < 0]
        A(f"*Stronger now than their long-term record: {', '.join(up) if up else 'none'}. Weaker now: "
          f"{', '.join(down) if down else 'none'}. The last four columns are each pillar's latest-year points minus "
          f"its long-term points.*")
        A("")
        A("### 3.3 The numbers")
        A("")
        L += table(["Company", "Market cap ₹ cr", "P/E", "Sales ₹ cr", "Sales, on the year", "Operating margin %",
                    "Return on capital %", "Cash cycle, days"],
                   [[f["symbol"], num(f["mcap_cr"]), num(f["pe"], 1),
                     (f["numbers"].get("Sales") or {}).get("latest", "—"),
                     (f["numbers"].get("Sales") or {}).get("change", "—"),
                     (f["numbers"].get("Operating margin") or {}).get("latest", "—"),
                     (f["numbers"].get("Return on capital employed") or {}).get("latest", "—"),
                     (f["numbers"].get("Cash conversion cycle") or {}).get("latest", "—")] for f in rated],
                   "lrrrlrrr")
        A("*Whole-company figures from the stored statements — not the category's share of them; section 2 gives "
          "that share where the company states it. Market cap and P/E from the stored live file, where on file.*")
        A("")
        A("### 3.4 Quality, area by area (BusinessAnalysis, −2 poor … +2 excellent)")
        A("")
        area_names = []
        for f in fs:
            for a in f["areas"]:
                if a["area"] not in area_names:
                    area_names.append(a["area"])
        if area_names:
            L += table(["Company"] + area_names,
                       [[f["symbol"]] + [signed(next((a.get("full") for a in f["areas"] if a["area"] == n), None), 1)
                                         for n in area_names] for f in rated if f["areas"]],
                       "l" + "r" * len(area_names))
            avg = []
            for n in area_names:
                vals = [a["full"] for f in fs for a in f["areas"] if a["area"] == n and a.get("full") is not None]
                avg.append((sum(vals) / len(vals) if vals else None, n))
            avg = [a for a in avg if a[0] is not None]
            if avg:
                A(f"*The category's strongest area on average: {max(avg)[1]} ({max(avg)[0]:+.1f}); its weakest: "
                  f"{min(avg)[1]} ({min(avg)[0]:+.1f}).*")
                A("")
        A("### 3.5 The eleven multibagger patterns (MultibaggerPattern)")
        A("")
        A("*S strong fit · L likely fit · q numbers only · p partial · `·` no fit · – not assessed. Patterns ordered "
          "by how many members fit them.*")
        A("")
        L += _matrix(rated, "patterns", PATTERN_CODE)
        gates = [f"{f['symbol']} {f['gate']}" for f in rated if f["gate"]]
        if gates:
            A(f"*The foundation test (steady cash, high returns on capital, growth): {', '.join(gates)}.*")
            A("")
        A("### 3.6 The eight risk channels (QualityRisks)")
        A("")
        A("*H high risk · E elevated · w watch · q numbers only · l low (mitigation shown) · `·` no signal · – not "
          "assessed. Risks ordered by how many members carry them at H or E.*")
        A("")
        L += _matrix(rated, "risks", RISK_CODE)
        frag = [f"{f['symbol']} {f['fragility']}" for f in rated if f["fragility"]]
        if frag:
            A(f"*Financial resilience (could the balance sheet absorb a risk that bites): {', '.join(frag)}.*")
            A("")
        A("### 3.7 Against the Nifty 50 (StockToIndexPriceEarningsRatio)")
        A("")
        idx_rows = []
        for f in rated:
            w = {(x.get("measure"), x.get("window")): x for x in f["index_windows"]}

            def cell(m, y):
                x = w.get((m, y))
                return f"{x['pct']:+.0f}%" if x and x.get("pct") is not None else "—"
            idx_rows.append([f["symbol"], f["index_verdict"] or "—", f["index_1y_verdict"] or "—",
                             cell("Price ratio", 5), cell("PAT ratio", 5), cell("Operating-profit ratio", 5),
                             cell("PAT ratio", 1), cell("Operating-profit ratio", 1)])
        L += table(["Company", "Long-term view", "Latest-year view", "Price ÷ index, 5y", "PAT ÷ index, 5y", "Op. profit ÷ index, 5y",
                    "PAT ÷ index, 1y", "Op. profit ÷ index, 1y"], idx_rows, "lllrrrrr")
        A("*The change in the company-to-index ratio over the window: positive means the company outgrew the "
          "Nifty 50 on that measure. — where the stored history does not reach.*")
        A("")
        A("### 3.8 The tape (DarvasSkill)")
        A("")
        dm = run["skills"]["meta"]["darvas"]
        asof = sorted({f["darvas"].get("as_of", "") for f in fs if f["darvas"].get("status") == "ok"})
        A(f"*The DarvasSkill's own engine on each member's daily bars"
          + (f", to {asof[-1]}" if asof else "") + f" ({dm.get('fetched', 0)} fetched now"
          + (f", {len(dm.get('fetch_failed') or [])} from the stored archive or unread" if dm.get("fetch_failed") else "")
          + "). A Darvas signal needs all three gates: a weekly volume surge on a rising price, the month's volume "
            "against the year's, and a rising ladder of boxes.*")
        A("")
        L += table(["Company", "Close ₹", "1 year", "Off the high", "Week volume ×", "Month volume ×", "Ladder",
                    "Now", "Buy above ₹", "Stop ₹", "Earnings power", "Signal"],
                   [[f["symbol"], num(d.get("last_close"), 1), (signed(d.get("year_change_pct"), 1) + "%") if d.get("year_change_pct") is not None else "—",
                     (signed(d.get("off_high_pct"), 1) + "%") if d.get("off_high_pct") is not None else "—",
                     num(d.get("week_multiple"), 2) + ("" if not d.get("week_gate") else " ✓"),
                     num(d.get("month_multiple"), 2) + ("" if not d.get("month_gate") else " ✓"),
                     "rising ✓" if d.get("ladder_gate") else "not rising", d.get("position", ""),
                     num(d.get("buy_above") or (d.get("box_top") if d.get("box_state") == "IN_BOX" else None), 1),
                     num(d.get("stop_loss"), 1), d.get("earnings_power", "") or "—",
                     d.get("signal", "")] if d.get("status") == "ok" else
                    [f["symbol"], "—", "—", "—", "—", "—", "—", d.get("status", "not read"), "—", "—", "—", "—"]
                    for f in rated for d in [f["darvas"]]], "lrrrrrllrrll")
        held = [f"{f['symbol']} ({f['darvas']['in_ledger']})" for f in fs if f["darvas"].get("in_ledger")]
        watch = [f["symbol"] for f in fs if f["darvas"].get("ladder_watch")]
        A(f"*In the DarvasSkill's own ledger from its latest universe run ({dm.get('latest_run') or 'none on file'}): "
          f"{', '.join(held) if held else 'none of the members'}. On its ladder watch: "
          f"{', '.join(watch) if watch else 'none'}.*")
        A("")
        A("### 3.9 Management and ownership changes (ManagementChangeSkill)")
        A("")
        mm = run["skills"]["meta"]["management_change"]
        A(f"*{mm.get('status', '')}, {mm.get('run_date', '')}: filings of {mm.get('window_from', '')} to "
          f"{mm.get('window_to', '')}.*")
        A("")
        mrows = []
        for f in rated:
            m = f["mgmt"]
            for s in m["chief"] + m["cfo"]:
                mrows.append([f["symbol"], s.get("seat", ""), s.get("outgoing", "") or "—",
                              short(s.get("outgoing_reason", ""), 40) or "—", s.get("incoming", "") or "—",
                              s.get("incoming_from", "") or "—", s.get("incoming_effective", "") or "—",
                              s.get("status", "")])
        if mrows:
            L += table(["Company", "Seat", "Outgoing", "Why", "Incoming", "From", "Effective", "Status"], mrows)
        else:
            A("No CEO, MD or CFO change at any member in the window.")
            A("")
        orows = [[f["symbol"], OWN_WORDS.get(o["verdict"], o["verdict"]), o.get("status", ""),
                  short(o.get("what_happened", ""), 260)] for f in rated for o in f["mgmt"]["ownership"]]
        if orows:
            L += table(["Company", "Ownership", "Status", "What happened"], orows)
        else:
            A("No change in who the promoters are, and no promoter stake change, at any member in the window.")
            A("")
        hrows = [[f["symbol"], h.get("year_read", ""), OWN_WORDS.get(h.get("verdict", ""), h.get("verdict", "")),
                  short(h.get("what_happened", ""), 220)] for f in rated for h in f["mgmt"]["history"]]
        if hrows:
            A("**Promoter changes in the eight-year history:**")
            A("")
            L += table(["Company", "Year read", "Change", "What happened"], hrows)
        nocov = [f["symbol"] for f in fs if not f["mgmt"]["covered"]]
        if nocov:
            A(f"*Outside the skill's universe — its run reads the NiftyTotalMarket constituents' filings only: "
              f"{', '.join(nocov)}.*")
            A("")
        A("### 3.10 Spin-offs and restructurings (SpinOffSkill)")
        A("")
        sm = run["skills"]["meta"]["spin_off"]
        A(f"*{sm.get('status', '')}, {sm.get('run_date', '')}: filings of {sm.get('window_from', '')} to "
          f"{sm.get('window_to', '')}.*")
        A("")
        srows = [[f["symbol"], x.get("kind", "").replace("_", " "), x.get("confidence", ""),
                  x.get("stage", "").replace("_", " "), x.get("latest_filing", ""),
                  short(x.get("what_is_spun") or x.get("verdict", ""), 200), short(x.get("listing", ""), 60)]
                 for f in rated for x in f["spin"]["spin"]]
        if srows:
            L += table(["Company", "Kind", "Confidence", "Stage", "Latest filing", "What", "Listing"], srows)
        else:
            A("No spin-off, demerger or subsidiary listing — confirmed, probable or indicated — at any member.")
            A("")
        others = [f"{f['symbol']} {len(f['spin']['other'])}" for f in rated if f["spin"]["other"]]
        if others:
            A(f"*Other schemes and capital actions on file — mergers, slump sales, rights and preferential issues, "
              f"capital reductions; none of them a spin-off for the company's own holders — by number of situations: "
              f"{', '.join(others)}. Each is listed in the company's own file.*")
            A("")
        fw = [f"{f['symbol']} ({len(f['spin']['forward_mentions'])})" for f in rated if f["spin"]["forward_mentions"]]
        if fw:
            A(f"*Forward-looking restructuring language on the calls: {', '.join(fw)}.*")
            A("")
        for e in run["skills"]["meta"].get("extensions") or []:
            A(f"### {e['name']} ({e['skill']})")
            A("")
            A(f"*{e['status']}*")
            A("")
            for f in rated:
                x = f["extensions"].get(e["skill"])
                if x:
                    A(f"- **{f['symbol']}** — {x.get('summary', '')}")
            A("")
        # ---- 4
        A("## 4. Company by company")
        A("")
        A("*One page each; the complete record of every skill for a company is in its own file under "
          "`companies/`.*")
        A("")
        for f in rated:
            L += company_block(f, out_dir, brief=True)
    # ---- 5
    A("## 5. Read and set aside")
    A("")
    A("*So the list can be checked: every company the reading model read and did not list, with its reason.*")
    A("")
    per = sorted((r for r in rows.values() if r["tier"] == "peripheral"), key=lambda r: -r["score"])
    A(f"### Touches the category only at the edge ({len(per)})")
    A("")
    if per:
        L += table(["Company", "What it does there", "Why not a member"],
                   [[f"{r['symbol']} — {r['company']}", short(r.get("what_it_sells", ""), 220), short(r.get("why", ""), 260)]
                    for r in per])
    else:
        A("No company.")
        A("")
    non = sorted((r for r in rows.values() if r["tier"] == "not a member" and r.get("basis") == "judge"),
                 key=lambda r: -r["score"])
    A(f"### Read and found to be a buyer, a user or a victim ({len(non)})")
    A("")
    if non:
        L += table(["Company", "Why not a member"],
                   [[f"{r['symbol']} — {r['company']}", short(r.get("why", ""), 300)] for r in non])
    else:
        A("No company.")
        A("")
    unv = [r for r in rows.values() if r["tier"] == "unverified"]
    if unv:
        A(f"### Set aside — the model's quotes could not be found ({len(unv)})")
        A("")
        L += table(["Company", "Why"], [[f"{r['symbol']} — {r['company']}", r["set_aside"]] for r in unv])
    mech = [r for r in rows.values() if r["tier"] == "possible member (mechanical)"]
    if mech:
        A(f"### Possible members the model did not read ({len(mech)})")
        A("")
        L += table(["Company", "The documents' own score"],
                   [[f"{r['symbol']} — {r['company']}", short(r["score_derivation"], 240)] for r in mech])
    quiet = sorted(r["symbol"] for r in rows.values() if r["strong_hits"] and not r.get("shortlisted")
                   and r["tier"] == "not a member")
    A(f"### Mention it, never as a seller ({len(quiet)})")
    A("")
    A("*The category's terms occur in these companies' documents, but not in a seller's voice in any call, "
      "presentation or filing — typically an annual report's own risk section. Not read by the model.*")
    A("")
    A(", ".join(quiet) if quiet else "No company.")
    A("")
    if disc.get("ran"):
        leads = disc.get("rows") or {}
        beyond = sorted((r for r in leads.values() if r.get("onboarding") or not r.get("in_stores")),
                        key=lambda r: (r.get("tier") not in I.MEMBER_TIERS, r["symbol"]))
        A(f"### Leads from beyond the stores ({len(beyond)})")
        A("")
        A("*Companies with nothing on file before a category run fetched them: where the lead came from, what "
          "could be fetched, and where the company's own documents then placed it.*")
        A("")
        if beyond:
            def got(r):
                o = r.get("onboarding") or {}
                if not o:
                    return "not fetched"
                names = {"profit_loss": "statements", "concalls": "calls", "annual_reports": "annual reports",
                         "presentations": "presentations", "filings": "filings"}
                yes = [names[k] for k in names if str(o.get(k, "")).startswith(("ok", "on file"))]
                return ", ".join(yes) if yes else "nothing found"
            L += table(["Company", "Listed on", "Lead from", "Fetched into the stores", "Placed as"],
                       [[f"{r['symbol']} — {r['company'].title() if r['company'].isupper() else r['company']}",
                         EXCHANGE_WORDS.get(r.get("exchange", ""), r.get("exchange", "")),
                         ", ".join(ROUTE_WORDS.get(x, x) for x in r.get("routes", [])), got(r),
                         r.get("tier") or ("not in the stores" if not r.get("in_stores") else "not a member")]
                        for r in beyond])
        else:
            A("No company.")
            A("")
        if str(disc.get("onboard_status", "")).startswith("failed"):
            A(f"*The fetch did not complete: {disc['onboard_status']}.*")
            A("")
        if disc.get("deferred"):
            A(f"*Leads not fetched in this run: {', '.join(disc['deferred'])}.*")
            A("")
        if disc.get("not_listed"):
            A("**Put forward, but not on the NSE or BSE lists:** "
              + "; ".join(f"{r.get('name', '')} ({r.get('why', '')})" for r in disc["not_listed"]) + ".")
            A("")
    know = ident.get("knowledge") or {}
    named = know.get("named") or {}
    A("### The second route: the reading model's own knowledge")
    A("")
    if named:
        agree = sorted(s for s in named if rows.get(s, {}).get("tier") in I.MEMBER_TIERS)
        edge = sorted(s for s in named if rows.get(s, {}).get("tier") == "peripheral")
        contra = sorted(s for s in named if rows.get(s, {}).get("tier") == "not a member")
        unc = sorted(s for s in named if rows.get(s, {}).get("tier") == "known, unconfirmed")
        only_docs = sorted(f["symbol"] for f in fs if f["symbol"] not in named and f["tier"] in I.MEMBER_TIERS)
        A(f"Asked which companies it knows to sell in the category, from their names alone and without seeing any "
          f"document, the model named **{len(named)}**. The documents confirm {len(agree)} as members"
          + (f" ({', '.join(agree)})" if agree else "") + f", place {len(edge)} at the edge"
          + (f" ({', '.join(edge)})" if edge else "") + f", and do not support {len(contra)}"
          + (f" ({', '.join(contra)})" if contra else "") + ". "
          + (f"{len(unc)} have no business document on file and are listed in section 2 as unconfirmed "
             f"({', '.join(unc)}). " if unc else "")
          + (f"{len([s for s in named if s not in rows])} are not in the stores and were not read "
             f"({', '.join(sorted(s for s in named if s not in rows))}). " if any(s not in rows for s in named) else "")
          + (f"The documents found {len(only_docs)} member{'s' if len(only_docs) != 1 else ''} the model did not "
             f"name ({', '.join(only_docs)})." if only_docs else "The documents found no member it did not name."))
    else:
        A(f"Not available for this run ({know.get('status', 'not assessed')}); the list rests on the documents alone.")
    A("")
    nodoc = sorted(s for s, r in rows.items()
                   if not any(r["documents"].get(k) for k in ("overview", "calls", "presentations", "annual_reports")))
    A(f"### Companies with no business document on file ({len(nodoc)})")
    A("")
    A("*No call transcript, presentation, annual report or business description is stored for these, so the sweep "
      "could read only their name, industry tag and exchange filings. A member among them can be found only "
      "through those, or through the second route above.*")
    A("")
    A(", ".join(nodoc) if nodoc else "No company.")
    A("")
    # ---- 6
    A("## 6. How this report was built")
    A("")
    A(f"1. **The definition** ({cat['source']}): strong terms — {', '.join(cat['strong'])}"
      + (f"; supporting terms — {', '.join(cat['supporting'])}" if cat["supporting"] else "") + ".")
    if disc.get("ran"):
        A(f"   **Leads** from all {disc.get('listed', 0):,} listed companies (`ListedUniverse/listed_universe.csv`, built "
          f"from NSE's main-board and Emerge lists and BSE's daily bhavcopy); a lead with nothing on file is fetched "
          f"into the stores by `ListedUniverse/onboard_companies.py`, which calls each store's own fetcher.")
    st = meta.get("stores") or {}
    A("2. **The sweep**, mechanical and complete: " + "; ".join(
        f"{C.STORE_WORDS[s]} — {st[s]['documents']:,} documents of {st[s]['companies']:,} companies" for s in C.STORES
        if s in st and s != "name") + ".")
    unread = ident["queue"] - ident["judged"] - len(ident.get("judge_failed") or [])
    A(f"3. **The reading**: {ident['queue']} companies shortlisted for the reading model ({ident['judged']} read and "
      f"placed" + (f"; {unread} had no passage to read" if unread > 0 else "")
      + (f"; {len(ident['judge_failed'])} failed: {', '.join(ident['judge_failed'])}" if ident.get("judge_failed") else "")
      + "). A member's placement stands only on a verbatim quote found in the passages the model was given.")
    A("4. **Every sibling skill**, discovered from the skills folder:")
    A("")
    L += table(["Skill", "How it was used"], [[r["skill"], r["how"]] for r in run["skills"]["coverage"]])
    fail = [f"{f['symbol']}: AnalystSkill {f['analyst_status']}" for f in fs if not f["analyst_status"].startswith("ok")]
    fail += [f"{f['symbol']}: ComparisonSkill {f['comparison_status']}" for f in fs if f["comparison_status"] != "ok"]
    fail += [f"{f['symbol']}: DarvasSkill {f['darvas'].get('status')}" for f in fs if f["darvas"].get("status") != "ok"]
    A("**What could not be run:** " + ("; ".join(fail) if fail else "nothing — every skill ran for every member") + ".")
    A("")
    A("**The rules this report keeps.** A company is a member for what it SELLS, never for what it buys or "
      "suffers. No placement without a quote that is really in the documents. The model's own knowledge is a "
      "second route for finding names, never evidence: where no document is on file the company is listed apart "
      "as unconfirmed. Every number in sections 3 and 4 is a sibling skill's own record, unaltered; a skill that "
      "could not run is named above, not papered over.")
    A("")
    A("**Limits.** A company can be found only if it is in the stores already or a lead points to it: a small "
      "listed company whose name does not carry the category, that the model does not know and that nobody put "
      "forward stays unseen. A BSE-only company has no filings feed here (NSE's is the one this environment "
      "reaches), and the management-change and spin-off skills read only the constituents' filings, so a company "
      "from beyond them shows as outside those skills' universe. "
      "The category's share of a company's business is given only where the company states it. "
      "Ratings describe the whole company, not its category business — for a member for whom the category is one "
      "line among many, the rating is mostly about the rest. The stored filings reach back to "
      f"{meta.get('filings_from', 'the start of the store')}; statements and calls are as fresh as the stores.")
    A("")
    return "\n".join(L)


def company_block(f: dict, out_dir: Path, brief: bool) -> list[str]:
    """One company across every skill. `brief` for the main report."""
    L: list[str] = []
    A = L.append
    h = "###" if brief else "##"
    here = out_dir if brief else out_dir / "companies"
    if brief:
        A(f"### {f['company']} ({f['symbol']})")
        A("")
        A(f"*{f['tier'].capitalize()} · {f['industry'] or EXCHANGE_WORDS.get(f['exchange'], 'industry not tagged')}"
          + (f" · market cap ₹{num(f['mcap_cr'])} cr" if f["mcap_cr"] else "")
          + f" · full record: [companies/{f['symbol'].replace('&', '_')}.md](companies/{f['symbol'].replace('&', '_')}.md)*")
        A("")
        A(f"**In the category.** {f['what'] or 'Not described.'} *Size:* {f['share']}")
        A("")
    else:
        A(f"## In the category — {f['tier']}")
        A("")
        A(f"{f['what'] or 'Not described.'}")
        A("")
        A(f"- **Size of this business:** {f['share']}")
        A(f"- **Why it is placed here:** {f['why']}" + (f" *(confidence: {f['confidence']}; basis: {f['basis']})*"))
        for e in f["evidence"]:
            src = e["label"] + (f", page {e['page']}" if e.get("page") else "")
            A(f"- **In its own words:** \"{esc(e['quote'])}\" — {link(src, e.get('ref', ''), here) if e.get('ref') else src}")
        A("")
    for key, x in f["highlights"].items():
        if x.get("focus") in FOCUS_ORDER or (not brief and x.get("hits")):
            A(f"**{key.capitalize()}: {x.get('focus')} focus.** {x.get('what') or I.FOCUS_WORDS.get(x.get('focus'), '')}"
              + (f" *Made for:* {x['made_for']}." if x.get("made_for") else "")
              + (f" *Scale:* {x['scale']}" if x.get("scale") and x["scale"] != "not stated" else ""))
            A("")
            if not brief:
                for e in x.get("evidence") or []:
                    src = e["label"] + (f", page {e['page']}" if e.get("page") else "")
                    A(f"- **In its own words:** \"{esc(e['quote'])}\" — "
                      + (link(src, e.get("ref", ""), here) if e.get("ref") else src))
                if x.get("evidence"):
                    A("")
    # rating
    if f["score"] is None:
        A(f"**The rating.** Not rated — {f['analyst_status']}.")
        A("")
    else:
        A(f"**The rating: {f['grade']} — {f['score']} out of 100.** {f['derivation']}")
        A("")
        if not brief:
            for name, why in f["pillar_why"].items():
                if why:
                    A(f"- *{name}:* {why}")
            A("")
        best, worst = extremes(f, 3 if brief else 6)
        if best:
            A("**What the quality checks credit:** " + " ".join(f"*{n}* — {short(r, 190 if brief else 400)}" for _, n, r in best))
            A("")
        if worst:
            A("**What they mark down:** " + " ".join(f"*{n}* — {short(r, 190 if brief else 400)}" for _, n, r in worst))
            A("")
    if f["pattern_records"]:
        fits = [v for v in f["pattern_records"] if v["verdict"] in ("STRONG FIT", "LIKELY FIT")]
        if brief:
            A("**Patterns.** " + ("; ".join(f"{v['name']} — {v['verdict']}" for v in fits) if fits
                                  else "No pattern reaches likely or strong fit.")
              + ("." if fits else "") + (f" Foundation test: {f['gate']}." if f["gate"] else ""))
            A("")
        else:
            A(f"{h} The eleven patterns")
            A("")
            if f["gate_checks"]:
                A(f"**Foundation test: {f['gate']}.** " + " ".join(c.get("explanation", "") for c in f["gate_checks"]))
                A("")
            L += table(["Pattern", "Verdict", "Why"],
                       [[v["name"], v["verdict"], short(v.get("derivation", ""), 300)] for v in f["pattern_records"]])
    if f["risk_records"]:
        mat = [v for v in f["risk_records"] if v["verdict"] in ("HIGH RISK", "ELEVATED")]
        if brief:
            A("**Risks.** " + ("; ".join(f"{v['name']} — {v['verdict']}" for v in mat) if mat
                               else "No risk channel is elevated or high.")
              + ("." if mat else "") + (f" Financial resilience: {f['fragility']}." if f["fragility"] else ""))
            A("")
        else:
            A(f"{h} The eight risk channels")
            A("")
            A(f"**Financial resilience: {f['fragility']}** — {f['fragility_why']}")
            A("")
            L += table(["Risk", "Verdict", "Why"],
                       [[v["name"], v["verdict"], short(v.get("derivation", ""), 300)] for v in f["risk_records"]])
            for v in mat:
                q = (v.get("qual") or {})
                if q.get("rationale"):
                    A(f"- **{v['name']} ({v['verdict']}):** {q['rationale']}"
                      + (f" — \"{esc(q['quote'])}\"" if q.get("quote") else ""))
            if mat:
                A("")
    # then vs now
    if f["delta"] is not None or f["comparison_line"]:
        if brief:
            A(f"**Then against now.** {f['comparison_line']}")
            A("")
        else:
            A(f"{h} Then against now")
            A("")
            A(f"{f['comparison_line']}")
            A("")
            if f["pillar_moves"]:
                L += table(["Pillar", "Long-term", "Latest year", "Latest minus long-term"],
                           [[p.get("pillar", ""), num(p.get("full")), num(p.get("recent")), signed(p.get("delta"))]
                            for p in f["pillar_moves"]], "lrrr")
            if f["areas"]:
                L += table(["Quality area", "Long-term", "Latest year", "Latest minus long-term"],
                           [[a["area"], f"{signed(a.get('full'), 1)} ({a.get('full_word', '')})",
                             f"{signed(a.get('recent'), 1)} ({a.get('recent_word', '')})", signed(a.get("delta"), 1)]
                            for a in f["areas"]], "lllr")
            if f["business_moves"]:
                A(f["business_moves"])
                A("")
            for title, key in (("Improved", "improved"), ("Regressed", "regressed")):
                for x in f[key][:8]:
                    A(f"- **{title} — {x.get('check', '')}** ({x.get('full_word', '')} → {x.get('recent_word', '')}): "
                      f"{short(x.get('explanation', ''), 420)}")
            if f["improved"] or f["regressed"]:
                A("")
            for word, moves in (("Patterns", f["pattern_moves"]), ("Risks", f["risk_moves"])):
                if moves.get("overall"):
                    A(f"**{word}.** {moves['overall']}")
                    A("")
    if not brief and f["numbers"]:
        A(f"{h} The numbers")
        A("")
        L += table(["Measure", "Long-run average", "Year before", "Latest", "Change"],
                   [[n.get("measure", ""), n.get("long_avg", ""), n.get("prior", ""), n.get("latest", ""),
                     n.get("change", "")] for n in f["numbers"].values()], "lrrrl")
    # index
    if f["index_verdict"]:
        A(f"**Against the Nifty 50.** {f['index_verdict']} on the long view"
          + (f"; {f['index_1y_verdict']} over the last year" if f["index_1y_verdict"] else "") + "."
          + (f" {f['pillar_why']['Relative to the index']}" if not brief and f["pillar_why"]["Relative to the index"] else ""))
        A("")
    # darvas
    d = f["darvas"]
    if d.get("status") == "ok":
        line = (f"**The tape.** ₹{num(d['last_close'], 1)} on {d['as_of']} ({signed(d['year_change_pct'], 1)}% on the "
                f"year, {signed(d['off_high_pct'], 1)}% off the year's high); {d['position']}"
                + (f" ₹{num(d['box_bottom'], 1)}–{num(d['box_top'], 1)}" if d.get("box_top") else "")
                + (f", stop ₹{num(d['stop_loss'], 1)}" if d.get("stop_loss") else "")
                + f". Darvas reading: {d['signal']}"
                + (f" — not passed: {', '.join(d['gates_failed'])}" if d.get("gates_failed") else "")
                + f". Earnings power: {d['earnings_power'] or 'no data'}.")
        A(line)
        A("")
        if not brief:
            L += table(["Gate", "Reading", "Passed"],
                       [["Weekly volume surge on a rising price",
                         f"{num(d['week_multiple'], 2)}× the 12-week norm"
                         + (" (running week, pro-rated)" if d.get("partial_week") else "")
                         + f", price {signed(d['week_price_pct'], 1)}% on the week", "yes" if d["week_gate"] else "no"],
                        ["The month's volume against the year's", f"{num(d['month_multiple'], 2)}×",
                         "yes" if d["month_gate"] else "no"],
                        ["A rising ladder of boxes", d["ladder_why"], "yes" if d["ladder_gate"] else "no"]])
            A(f"- Monthly volume trend: {d['volume_trend'] or '—'}. Earnings power: {d['earnings_power']} — {d['earnings_why']}."
              f" New-age read of the calls: {d['new_age']}" + (f" ({d['new_age_theme']})" if d.get("new_age_theme") else "")
              + f". Bars: {d['source']}.")
            if d.get("ledger"):
                lg = d["ledger"]
                A(f"- In the DarvasSkill's ledger: {lg.get('action', '')} since {lg.get('first_flagged', '')}, stop "
                  f"₹{lg.get('stop_loss', '')} (as of {lg.get('updated', '')}).")
            if d.get("ladder_watch"):
                A(f"- On the ladder watch since {d['ladder_watch'].get('watched_since', '')}: "
                  f"{d['ladder_watch'].get('status', '')}.")
            for e in d.get("events") or []:
                A(f"- Trade trace {e.get('date', '')}: {e.get('event', '')} — {short(e.get('detail', ''), 160)}")
            A("")
    else:
        A(f"**The tape.** Not read — {d.get('status', 'no daily bars')}.")
        A("")
    m, s = f["mgmt"], f["spin"]
    A(f"**Management and ownership.** {m['summary'].capitalize()}."
      + ("" if brief or not m["history"] else " Eight-year history: "
         + "; ".join(f"{x.get('year_read', '')}: {OWN_WORDS.get(x.get('verdict', ''), x.get('verdict', ''))}" for x in m["history"]) + "."))
    A("")
    if not brief:
        for x in m["chief"] + m["cfo"]:
            A(f"- {x.get('seat', '')}: {x.get('outgoing') or 'vacant'} ({x.get('outgoing_reason') or 'reason not stated'}) → "
              f"{x.get('incoming') or 'no successor named'} ({x.get('incoming_from') or 'origin not stated'}), effective "
              f"{x.get('incoming_effective') or 'not stated'} — {x.get('status', '')}; announced {x.get('announced_on', '')}.")
        for o in m["ownership"]:
            A(f"- {OWN_WORDS.get(o['verdict'], o['verdict'])} ({o.get('status', '')}): {o.get('what_happened', '')}")
        if m["chief"] or m["cfo"] or m["ownership"]:
            A("")
    A(f"**Restructuring.** {s['summary'].capitalize()}.")
    A("")
    if not brief:
        for x in s["spin"] + s["other"]:
            A(f"- {x.get('kind', '').replace('_', ' ')} ({x.get('confidence', '')}, {x.get('stage', '').replace('_', ' ')}; "
              f"{x.get('n_filings', 0)} filings, latest {x.get('latest_filing', '')}): "
              f"{x.get('what_is_spun') or x.get('verdict', '')}" + (f" Listing: {x['listing']}." if x.get("listing") else ""))
        for o in s["offerings"]:
            A(f"- {o.get('kind', '').replace('_', ' ')}: {o.get('instrument', '')} {o.get('total_amount', '')} "
              f"({o.get('stage', '')}) — {short(o.get('purpose', ''), 200)}")
        for x in s["forward_mentions"][:5]:
            A(f"- On the {x.get('call', '')} call ({x.get('term', '')}): \"{short(x.get('quote', ''), 260)}\"")
        if s["spin"] or s["other"] or s["offerings"] or s["forward_mentions"]:
            A("")
    for skill, x in f["extensions"].items():
        A(f"**{skill}.** {x.get('summary', '')}")
        A("")
        if not brief and x.get("section_md"):
            A(x["section_md"])
            A("")
    names = {"analysis": "the analyst's report", "comparison": "then against now", "stock_to_index": "against the index",
             "management_change": "management change", "spin_off": "spin-off"}
    links = [link(names[k], p, here) for k, p in f["reports"].items() if k in names]
    if links:
        A(("*The sibling skills' full stored reports:* " if brief else "**The sibling skills' full stored reports:** ")
          + " · ".join(links))
        A("")
    return L


def render_company(f: dict, run: dict, out_dir: Path) -> str:
    cat, meta = run["category"], run["meta"]
    L = [f"# {f['company']} ({f['symbol']}) — in {cat['name']}", "",
         f"*Run {meta['run_date']} · part of [CATEGORY_REPORT.md](../CATEGORY_REPORT.md) · every sibling skill's record "
         f"for one company. {f['industry'] or 'Industry not tagged'}"
         + (f" · market cap ₹{num(f['mcap_cr'])} cr" if f["mcap_cr"] else "")
         + (f" · P/E {num(f['pe'], 1)}" if f["pe"] else "") + ". Research tooling — not investment advice.*", ""]
    L += company_block(f, out_dir, brief=False)
    return "\n".join(L)


# ------------------------------------------------------------------ writing

def write_all(run: dict, evidence: dict, out_dir: Path) -> dict:
    for f in run["facts"]:                         # a run saved before a field existed still renders
        f.setdefault("highlights", {})
        f.setdefault("exchange", "NSE")
        f.setdefault("outside_constituents", False)
    out_dir.mkdir(parents=True, exist_ok=True)
    comp = out_dir / "companies"
    comp.mkdir(exist_ok=True)
    for old in comp.glob("*.md"):
        old.unlink()
    fs = run["facts"]
    md = render_report(run, out_dir)
    (out_dir / "CATEGORY_REPORT.md").write_text(md)
    for f in fs:
        (comp / f"{f['symbol'].replace('&', '_')}.md").write_text(render_company(f, run, out_dir))
    rows = run["identification"]["rows"]
    with open(out_dir / "_members.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["symbol", "company", "exchange", "industry", "tier", "basis", "confidence", "what_it_sells", "share_of_business",
                    "long_term_rating", "grade", "business_quality", "multibagger_fit", "risk_safety", "relative_to_index",
                    "latest_year_rating", "latest_minus_long_term", "latest_year_vs_long_term", "strong_patterns", "likely_patterns", "high_risks",
                    "elevated_risks", "financial_resilience", "vs_index", "darvas_signal", "last_close", "price_as_of",
                    "management_change", "restructuring", "market_cap_cr", "pe"]
                   + [c for k in (run["category"].get("highlights") or {}) for c in (f"focus_{k}", f"focus_{k}_scale")])
        for f in fs:
            d = f["darvas"]
            w.writerow([f["symbol"], f["company"], f["exchange"], f["industry"], f["tier"], f["basis"], f["confidence"],
                        f["what"],
                        f["share"], f["score"], f["grade"], f["quality"], f["fit"], f["safety"], f["index_pts"],
                        f["recent_score"], f["delta"], NOW_WORDS.get(f["direction"], f["direction"]),
                        "; ".join(f["strong"]), "; ".join(f["likely"]),
                        "; ".join(f["high"]), "; ".join(f["elevated"]), f["fragility"], f["index_verdict"],
                        d.get("signal", d.get("status", "")), d.get("last_close", ""), d.get("as_of", ""),
                        f["mgmt"]["summary"], f["spin"]["summary"], f["mcap_cr"], f["pe"]]
                       + [v for k in (run["category"].get("highlights") or {})
                          for v in ((f["highlights"].get(k) or {}).get("focus", ""),
                                    (f["highlights"].get(k) or {}).get("scale", ""))])
    with open(out_dir / "_screen.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["symbol", "company", "industry", "tier", "basis", "read_by_model", "named_by_model", "score",
                    "strong_hits", *[f"hits_{s}" for s in C.STORES], *[f"docs_{s}" for s in C.STORES], "why"])
        for r in sorted(rows.values(), key=lambda r: (-r["score"], r["symbol"])):
            if not (r["strong_hits"] or r["named_by_model"]):
                continue
            w.writerow([r["symbol"], r["company"], r["industry"], r["tier"], r.get("basis", ""),
                        bool(r.get("shortlisted")), r["named_by_model"], r["score"], r["strong_hits"],
                        *[r["strong"].get(s, 0) for s in C.STORES], *[r["documents"].get(s, 0) for s in C.STORES],
                        r.get("set_aside") or r.get("why", "")])
    with open(out_dir / "_evidence.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["symbol", "tier", "store", "document", "page", "role", "terms", "reference", "passage"])
        for r in sorted(rows.values(), key=lambda r: r["symbol"]):
            if not r.get("shortlisted"):
                continue
            for p in (evidence.get(r["symbol"]) or {}).get("passages") or []:
                w.writerow([r["symbol"], r["tier"], p["store"], p["label"], p.get("page") or "", p["role"],
                            "; ".join(p.get("terms") or []), p.get("ref", ""), p["text"]])
    slim = {"meta": run["meta"], "category": run["category"],
            "identification": {k: v for k, v in run["identification"].items() if k != "rows"},
            "placements": {s: {k: v for k, v in r.items() if k not in ("documents", "strong")}
                           for s, r in rows.items() if r["strong_hits"] or r["named_by_model"]},
            "members": [f["symbol"] for f in fs], "synthesis": run.get("synthesis"),
            "skills_meta": run["skills"]["meta"], "skills_coverage": run["skills"]["coverage"],
            "facts": [{k: v for k, v in f.items() if k not in ("params", "pattern_records", "risk_records")}
                      for f in fs]}
    (out_dir / "category_latest.json").write_text(json.dumps(slim, indent=1, ensure_ascii=False, default=str))
    return {"report_lines": len(md.splitlines()), "companies": len(fs)}
