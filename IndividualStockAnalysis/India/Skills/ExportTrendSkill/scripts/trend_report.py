"""
trend_report.py — the export-trend report, written from a finished run.

EXPORT_TREND_REPORT.md lists every company of the universe, best
export-trend rating first, with the figures the rating was built from;
then the same companies cut by agreement, by sector, by what management
has already reported, and by who is hurt. _export_trend.csv is the list
as data; _export_evidence.csv holds the company's own words behind each
figure. Everything is assembled from the run — no model writes here.
"""

from __future__ import annotations

import csv
from pathlib import Path

import score as S

BANDS = ((60, "Rating 60 and above"), (50, "Rating 50 to 59"), (40, "Rating 40 to 49"), (30, "Rating 30 to 39"),
         (0, "Rating below 30"))
MARKET_ORDER = ("uk", "eu", "us", "gulf", "anz", "efta", "canada")
FOCUSED = 25.0          # an 'export-focused' company sells at least this share of revenue abroad from India


def esc(s) -> str:
    return str(s if s is not None else "").replace("|", "/").replace("\n", " ").strip()


def short(s: str, n: int) -> str:
    s = esc(s)
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"


def num(v, digits: int = 0) -> str:
    if v is None:
        return "—"
    return f"{v:.{digits}f}" if digits else f"{round(v):d}"


def share_cell(r: dict) -> str:
    e = r["export"]
    if e["share"] is None:
        return "not known"
    if e["share"] == 0:
        return "none"
    basis = e["share_basis"]
    if basis == "stated by the company":
        period = r["record"].get("export_share_period")
        return f"{num(e['share'])}%" + (f" ({esc(period)})" if period else "")
    band = r["record"].get("export_share_band", "")
    return f"{band} ~" + (" ᵐ" if r["record"].get("route") == "memory" else "")


def quality_cell(r: dict) -> str:
    q = r["quality"]
    if q.get("score") is None:
        return "not rated ‡"
    return f"{q['score']}" + (" †" if q.get("basis") == "numbers only" else "")


def markets_cell(r: dict, tmap: dict) -> str:
    adv = r["export"].get("advantage") or {}
    rows = [m for m in adv.get("by_market", []) if m["share"] >= 8][:4]
    if not rows:
        return ""
    names = {"uk": "UK", "eu": "EU", "us": "US", "gulf": "UAE/Oman", "anz": "Australia/NZ", "efta": "EFTA",
             "canada": "Canada", "other": "others"}
    text = ", ".join(f"{names[m['market']]} {num(m['share'])}%" for m in rows)
    return text + (" (typical for the sector)" if adv.get("assumed") else "")


def showing_cell(r: dict) -> str:
    rec = r["record"]
    bits = []
    if rec.get("trend") in ("growing", "steady", "falling"):
        bits.append(f"exports {rec['trend']}")
    if rec.get("trade_action") == "concrete":
        bits.append("gain reported")
    elif rec.get("trade_action") == "talk":
        bits.append("gain expected")
    return "; ".join(bits)


def caution_cell(r: dict) -> str:
    rec = r["record"]
    bits = []
    if rec.get("tariff_hurt"):
        bits.append("hurt by tariffs abroad")
    if rec.get("import_risk") in ("medium", "high"):
        bits.append(f"{rec['import_risk']} import competition")
    return "; ".join(bits)


def company(r: dict) -> str:
    return f"**{esc(r['symbol'])}** {esc(r['company'])}"


def exporters(run: dict) -> list[dict]:
    return [r for r in run["rows"] if (r["export"]["share"] or 0) > 0]


def market_points(r: dict, market: str) -> float:
    adv = r["export"].get("advantage") or {}
    e = r["export"]["share"] or 0
    row = next((m for m in adv.get("by_market", []) if m["market"] == market), None)
    if not row:
        return 0.0
    return min(float(S.ADVANTAGE), S.ADVANTAGE * min(1.0, e / S.FULL_EXPOSURE) * row["counts"] / 0.5)


def render(run: dict, tmap: dict) -> str:
    rows = run["rows"]
    exp = exporters(run)
    read = [r for r in rows if r["record"].get("status") == "read"]
    by_route = {k: sum(1 for r in read if r["record"].get("route") == k) for k in ("documents", "memory", "no evidence")}
    unread = len(rows) - len(read)
    focused = [r for r in exp if r["export"]["share"] >= FOCUSED]
    stated = [r for r in exp if r["export"]["share_basis"] == "stated by the company"]
    L: list[str] = []
    A = L.append
    A("# India's export trend and trade agreements — every company rated")
    A("")
    A(f"*{len(rows)} companies: the Nifty Total Market and the 1,250 largest listed companies. Made {run['made']}; "
      f"the map of trade agreements is as of {run['map_as_of']}.*")
    A("")
    A("## 1. In short")
    A("")
    A(f"- **{len(exp)} of {len(rows)} companies export** something from India; **{len(focused)} are export-focused** "
      f"(a quarter or more of revenue). For {len(stated)} the share is in the company's own words; for the rest it is "
      f"read as a range.")
    tiers = {name: sum(1 for r in read if r["export"]["tier"] == name) for _f, name in S.TIERS}
    A("- Export and trade-agreement score: " + ", ".join(f"**{n}** {name.lower()}" for name, n in tiers.items()) + ".")
    gains = {w: sum(1 for r in exp if S.gain_word(r["export"]["parts"].get("advantage", 0)) == w) for _f, w in S.GAIN}
    A(f"- Advantage from the agreements: **{gains['large']}** companies large, **{gains['meaningful']}** meaningful, "
      f"**{gains['small']}** small, {gains['little']} little — most exporters sell mainly to markets the new "
      f"agreements do not cover, or in sectors where duties were already low.")
    concrete = [r for r in exp if r["record"].get("trade_action") == "concrete"]
    talk = [r for r in exp if r["record"].get("trade_action") == "talk"]
    hurt = [r for r in exp if r["record"].get("tariff_hurt")]
    A(f"- **{len(concrete)} companies report a gain already** that management ties to an agreement or duty cut; "
      f"{len(talk)} more say they expect one. **{len(hurt)} say foreign tariffs have hurt them** — mostly the US "
      f"duties of 2025–26.")
    A(f"- How each company was read: {by_route['documents']} from its own documents; {by_route['no evidence']} have "
      f"documents that barely mention exports and are read as serving India; {by_route['memory']} have nothing on "
      f"file and were read from the model's memory (marked ᵐ)"
      + (f". {unread} are not read yet and are unrated." if unread else "."))
    A("")
    A("**The top 25**")
    A("")
    A("| # | Company | Export-trend rating | Export and agreements score | Quality | Exports, share of revenue | Sells abroad |")
    A("|---:|---|---:|---:|---:|---|---|")
    for r in rows[:25]:
        A(f"| {r['rank']} | {company(r)} | **{num(r['rating'])}** | {num(r['export']['score'])} | {quality_cell(r)} | "
          f"{share_cell(r)} | {short(r['record'].get('what_it_exports', ''), 110)} |")
    A("")
    A("## 2. How to read the ratings")
    A("")
    A("**Export-trend rating (0–100)** = 65% export and trade-agreement score + 35% quality rating. It answers: "
      "is this a good company that also stands to gain from India's export push?")
    A("")
    A("**Export and trade-agreement score (0–100)** has three parts and one deduction:")
    A("")
    A("| Part | Points | What earns them |")
    A("|---|---:|---|")
    A(f"| Export intensity | 0–{S.INTENSITY} | The share of revenue exported from India; {num(S.FULL_INTENSITY)}% or more earns all of it. Sales by plants abroad do not count |")
    A(f"| Advantage from the agreements | 0–{S.ADVANTAGE} | For each market the company ships to: its share of exports × the size of the duty advantage for that sector × how far the agreement has got (section 3) |")
    A(f"| Already showing | 0–{S.SHOWING} | Exports growing ({S.TREND['growing']}) or steady ({S.TREND['steady']}); management reports a gain from an agreement ({S.ACTION['concrete']}) or expects one ({S.ACTION['talk']}). In full once exports are {num(S.SHOWING_FULL)}% of revenue |")
    A(f"| Import competition | −{S.RISK['high']} to 0 | India's own duty cuts letting foreign rivals into the company's home market |")
    A("")
    A("**Quality rating (0–100)** is the AnalystSkill's combined rating — business quality, multibagger fit, risk "
      "safety and standing against the Nifty 50.")
    A("")
    A("| Mark | Meaning |")
    A("|---|---|")
    A("| † | Quality rated from the financial numbers only (no stored full analysis) |")
    A(f"| ‡ | No quality rating; the middle rating of rated companies ({num(run['middle_quality'])}) is used in the blend |")
    A("| ~ | Export share read as a range — the documents give no figure |")
    A("| ᵐ | Nothing on file: read from the model's memory, unconfirmed |")
    A("")
    A("## 3. The agreements, and how much of each is counted")
    A("")
    A("| Market | Agreement | Where it stands | Counted at | What it does |")
    A("|---|---|---|---:|---|")
    for k in MARKET_ORDER:
        m = tmap["markets"][k]
        A(f"| {esc(m['name'])} | {esc(m['agreement'])} | {esc(m['status'])} | {num(float(m['weight']) * 100)}% | {esc(m.get('summary', ''))} |")
    A("")
    A("**The duty advantage by sector** (none · small · meaningful · large):")
    A("")
    A("| Sector | " + " | ".join(esc(tmap["markets"][k]["name"]) for k in MARKET_ORDER) + " | Note |")
    A("|---|" + "---|" * len(MARKET_ORDER) + "---|")
    from trade_map import BENEFIT_WORDS
    for key, s in tmap["sectors"].items():
        if key == "none":
            continue
        cells = " | ".join(BENEFIT_WORDS[(s.get("benefit") or {}).get(k, 0)] for k in MARKET_ORDER)
        A(f"| {esc(s['name'])} | {cells} | {esc(s.get('note') or s.get('watch') or '')} |")
    A("")
    A("**What India gave in return** — lower duties on imports:")
    A("")
    A("| Import | Change | Who is affected |")
    A("|---|---|---|")
    for c in tmap["concessions"]:
        A(f"| {esc(c['what'])} | {esc(c['change'])} | {esc(c['who'])} |")
    A("")
    A("## 4. Every company, best rating first")
    A("")
    A("Companies that export are listed in full; companies that serve India are listed compactly at the end of each band.")
    A("")
    for i, (floor, title) in enumerate(BANDS):
        ceiling = BANDS[i - 1][0] if i else 101
        band = [r for r in rows if r["rating"] is not None and floor <= r["rating"] < ceiling]
        if not band:
            continue
        A(f"### {title} ({len(band)})")
        A("")
        out_band = [r for r in band if (r["export"]["share"] or 0) > 0]
        home = [r for r in band if not (r["export"]["share"] or 0) > 0]
        if out_band:
            A("| # | Company | Rating | Export score | Quality | Exports, share of revenue | Sells abroad | Main markets | Advantage from agreements | Already showing | Caution |")
            A("|---:|---|---:|---:|---:|---|---|---|---|---|---|")
            for r in out_band:
                A(f"| {r['rank']} | {company(r)} | **{num(r['rating'])}** | {num(r['export']['score'])} | {quality_cell(r)} | "
                  f"{share_cell(r)} | {short(r['record'].get('what_it_exports', ''), 90)} | {markets_cell(r, tmap)} | "
                  f"{S.gain_word(r['export']['parts'].get('advantage', 0))} | {showing_cell(r)} | {caution_cell(r)} |")
            A("")
        if home:
            A(f"*Serving India, or exports not known ({len(home)}):*")
            A("")
            A("| # | Company | Rating | Quality | Caution |")
            A("|---:|---|---:|---:|---|")
            for r in home:
                A(f"| {r['rank']} | {company(r)} | {num(r['rating'])} | {quality_cell(r)} | {caution_cell(r)} |")
            A("")
    none = [r for r in rows if r["rating"] is None]
    if none:
        A(f"### Not rated ({len(none)})")
        A("")
        A("| Company | Why |")
        A("|---|---|")
        for r in none:
            A(f"| {company(r)} | {esc(r['record'].get('status', 'not read'))} |")
        A("")
    A("## 5. Who gains most from each agreement")
    A("")
    A("Ranked by the points each market adds to the company's score — the share of its business going there, times the duty advantage.")
    A("")
    for k in MARKET_ORDER:
        m = tmap["markets"][k]
        top = sorted(((market_points(r, k), r) for r in exp), key=lambda t: -t[0])
        top = [(p, r) for p, r in top if p >= 2][:20]
        if not top:
            continue
        A(f"### {esc(m['name'])} — {esc(m['status'])}")
        A("")
        A("| Company | Points from this market | Share of exports going there | Exports, share of revenue | Rating | Sells abroad |")
        A("|---|---:|---|---|---:|---|")
        for p, r in top:
            adv = r["export"]["advantage"]
            row = next(x for x in adv["by_market"] if x["market"] == k)
            A(f"| {company(r)} | {num(p, 1)} | {num(row['share'])}%{' (typical for the sector)' if adv['assumed'] else ''} | "
              f"{share_cell(r)} | {num(r['rating'])} | {short(r['record'].get('what_it_exports', ''), 80)} |")
        A("")
    A("## 6. By sector")
    A("")
    A("| Sector | Companies exporting | Typical export share | Best rated |")
    A("|---|---:|---:|---|")
    import statistics
    for key, s in tmap["sectors"].items():
        if key == "none":
            continue
        mine = [r for r in exp if r["record"].get("sector") == key]
        if not mine:
            continue
        best = sorted(mine, key=lambda r: -(r["rating"] or 0))[:6]
        A(f"| {esc(s['name'])} | {len(mine)} | {num(statistics.median(r['export']['share'] for r in mine))}% | "
          + ", ".join(f"{esc(r['symbol'])} ({num(r['rating'])})" for r in best) + " |")
    A("")
    A("## 7. The most export-focused companies")
    A("")
    A("Share of revenue exported from India, in the company's own words, highest first.")
    A("")
    A("| Company | Exports, share of revenue | In its own words | Sector | Rating |")
    A("|---|---|---|---|---:|")
    for r in sorted(stated, key=lambda r: -r["export"]["share"])[:60]:
        A(f"| {company(r)} | {share_cell(r)} | \"{short(r['record'].get('export_share_quote', ''), 170)}\" | "
          f"{esc(tmap['sectors'][r['record']['sector']]['name'])} | {num(r['rating'])} |")
    A("")
    A("## 8. Already benefiting")
    A("")
    if concrete:
        A("**A gain, or a step already taken — orders, customers, capacity, a new office — that management ties to an agreement or a duty cut:**")
        A("")
        A("| Company | Market | What management says | In its own words | Rating |")
        A("|---|---|---|---|---:|")
        for r in sorted(concrete, key=lambda r: -(r["rating"] or 0)):
            for t in [t for t in r["record"]["trade"] if t["effect"] == "helps"][:2]:
                A(f"| {company(r)} | {esc(tmap['markets'][t['market']]['name'])} | {short(t['says'], 150)} | "
                  f"\"{short(t['quote'], 170)}\" | {num(r['rating'])} |")
        A("")
    if talk:
        A(f"**A gain expected ({len(talk)} companies), best rated first:**")
        A("")
        A("| Company | Market | What management says | Rating |")
        A("|---|---|---|---:|")
        for r in sorted(talk, key=lambda r: -(r["rating"] or 0))[:60]:
            t = next(t for t in r["record"]["trade"] if t["effect"] == "helps")
            A(f"| {company(r)} | {esc(tmap['markets'][t['market']]['name'])} | {short(t['says'], 170)} | {num(r['rating'])} |")
        A("")
    A("## 9. Who is hurt")
    A("")
    if hurt:
        A(f"**By tariffs abroad ({len(hurt)} companies), largest export share first:**")
        A("")
        A("| Company | Exports, share of revenue | What happened | Rating |")
        A("|---|---|---|---:|")
        for r in sorted(hurt, key=lambda r: -(r["export"]["share"] or 0))[:60]:
            A(f"| {company(r)} | {share_cell(r)} | {short(r['record']['tariff_hurt'], 170)} | {num(r['rating'])} |")
        A("")
    risky = [r for r in rows if r["record"].get("import_risk") in ("medium", "high")]
    if risky:
        A(f"**By India's own duty cuts ({len(risky)} companies):**")
        A("")
        A("| Company | Risk | Why | Rating |")
        A("|---|---|---|---:|")
        for r in sorted(risky, key=lambda r: (r["record"]["import_risk"] != "high", -(r["rating"] or 0))):
            A(f"| {company(r)} | {r['record']['import_risk']} | {short(r['record'].get('import_risk_why', ''), 170)} | {num(r['rating'])} |")
        A("")
    A("## 10. What this list cannot tell you")
    A("")
    A("- **An export share is only as good as what the company says.** Where no figure is stated the share is a range "
      "read from the documents (~), and a company's score moves with it.")
    A("- **Destinations are often not stated.** Where they are not, the sector's typical destinations are used "
      "(marked in the tables); a company that sells mostly to one market will be mis-scored.")
    A("- **The duty advantage is set by sector, not by product.** Two chemical exporters can face different duties.")
    A("- **Agreements not yet in force are counted in part** (section 3). If the EU agreement slips, or the US terms "
      "change, the scores of companies leaning on them are too high.")
    A("- **A duty cut is an opening, not an order.** Capacity, price and customers decide who uses it.")
    A("- **Companies read from memory (ᵐ) or rated from numbers only (†) are less certain.** Documents for them "
      "were not on file when this was made.")
    A("- **The quality rating is a rating of the business, not of its share price.**")
    A("")
    return "\n".join(L) + "\n"


def write_all(run: dict, ev: dict, tmap: dict, out: Path) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    (out / "EXPORT_TREND_REPORT.md").write_text(render(run, tmap), encoding="utf-8")
    with open(out / "_export_trend.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["rank", "symbol", "company", "industry", "export_trend_rating", "export_score", "export_tier",
                    "quality_rating", "quality_basis", "quality_grade", "quality_one_year", "exports", "sector",
                    "export_share_pct", "export_share_basis", "export_share_period", "made_abroad_pct",
                    "what_it_exports", "destinations", "destinations_basis", "points_intensity", "points_advantage",
                    "points_showing", "points_import_competition", "advantage_word", "trend", "trade_action",
                    "tariff_hurt", "import_risk", "import_risk_why", "read_from", "confidence", "documents", "notes"])
        for r in run["rows"]:
            rec, e, q = r["record"], r["export"], r["quality"]
            adv = e.get("advantage") or {}
            dest = "; ".join(f"{m['market']} {m['share']:g}%" for m in adv.get("by_market", []))
            p = e.get("parts") or {}
            w.writerow([r["rank"], r["symbol"], r["company"], r["industry"], r["rating"], e["score"], e["tier"],
                        q.get("score"), q.get("basis"), q.get("grade"), q.get("direction"), rec.get("exports"),
                        rec.get("sector"), e["share"], e["share_basis"], rec.get("export_share_period"),
                        rec.get("made_abroad_pct"), rec.get("what_it_exports"), dest,
                        "typical for the sector" if adv.get("assumed") else rec.get("destinations_basis"),
                        p.get("intensity"), p.get("advantage"), p.get("showing"), p.get("import_competition"),
                        S.gain_word(p.get("advantage", 0)) if p else "", rec.get("trend"), rec.get("trade_action"),
                        rec.get("tariff_hurt"), rec.get("import_risk"), rec.get("import_risk_why"), rec.get("route"),
                        rec.get("confidence"), r.get("documents"), " | ".join(rec.get("notes") or [])])
    with open(out / "_export_evidence.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["symbol", "company", "about", "market", "effect", "what_it_says", "in_its_own_words"])
        for r in run["rows"]:
            rec = r["record"]
            if rec.get("export_share_quote"):
                w.writerow([r["symbol"], r["company"], "export share", "", "", f"{rec.get('export_share_pct')}% {rec.get('export_share_period', '')}".strip(), rec["export_share_quote"]])
            if rec.get("trend_quote"):
                w.writerow([r["symbol"], r["company"], "export trend", "", "", rec.get("trend"), rec["trend_quote"]])
            for t in rec.get("trade") or []:
                w.writerow([r["symbol"], r["company"], "trade agreement or tariff", t["market"], t["effect"], t["says"], t["quote"]])
    return {"companies": len(run["rows"]), "exporters": len(exporters(run))}
