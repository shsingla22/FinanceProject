"""
evaluate.py — check the last scan against the files it was made from, by other routes than the scan's own.

    python3 evaluate.py          # writes NEW_EVAL.md and _eval.json beside the results; exit 1 on a hard failure

  N1  every company of the universe is in the results and has a page
  N2  each rating is the arithmetic the method states, done again from the record's parts
  N3  every quote in the results is in the documents the reading was given (each stored reading is held to its
      documents again, and every item the results carry must be one that survived)
  N4  every graded value is one of the values allowed; the sizes set against sales are the figures divided
  N5  management: for a company the ManagementChange skill follows, the result is that skill's files read again
  N6  listing dates and first days of trading are the price store's
  N7  the chart facts are the ChartPattern scan's own, and each chart state holds by its definition
  N8  the scans leaned on are of the same day
  N12 the top 50 by new business and products and by new management: read back from the files written, each holds
      the 50 highest of its part with the record's own score, in falling order, and its pages file holds their pages
      in that order
  N9  (information) how many companies were read, failed or not reached; readings older than their documents
  N10 (information) the reading's own judgements against its own figures: a stated share of sales outside the band
      it was graded into
  N11 (information) the cases the skill was rebuilt for: robotics at Sona BLW, the new brands at Parag Milk Foods,
      and the companies whose calls dwell on peptides
"""
from __future__ import annotations

import datetime as dt
import gzip
import json
import re
import sys

import check as C
import config as K
import data as D
import pack as P
import reader as RD
import rules as R
import scan as SC

TOL = 1e-6
BANDS = {"under_2": (0, 2), "2_to_5": (2, 5), "5_to_10": (5, 10), "10_to_25": (10, 25), "over_25": (25, 1000)}
PEPTIDE = re.compile(r"peptide|glp[- ]?1|semaglutide|tirzepatide|liraglutide", re.I)
PEPTIDE_MENTIONS = 20          # a company's calls "dwell on" peptides at 20 mentions in the year


def load() -> tuple[dict, list[dict], list[dict]]:
    with gzip.open(D.OUT / "new_latest.json.gz", "rt", encoding="utf-8") as f:
        d = json.load(f)
    return d["meta"], d["companies"], d.get("themes", [])


def n1(recs, universe) -> dict:
    want, got = {u["symbol"] for u in universe}, {r["symbol"] for r in recs}
    pages = {p.stem for p in (D.OUT / "companies").glob("*.md")}
    bad = sorted(want ^ got) + sorted(got ^ pages)
    return {"companies": len(got), "pages": len(pages), "faults": bad[:10], "ok": not bad}


def arithmetic(r: dict) -> list[str]:
    """What is wrong with one record's rating, done again from its parts."""
    out = []
    # 1a: each new thing's points, and their sum
    pts = []
    for t in r["new_things"]:
        p = K.POTENTIAL[t["potential"]] * K.STAGE[t["stage"]] * K.NEWNESS[t["newness"]]
        if abs(p - t["points"]) > TOL:
            out.append(f"the points of '{t['name'][:30]}' are {t['points']}, not {p}")
        pts.append(p)
    if pts != sorted(pts, reverse=True):
        out.append("the new things are not in order of points")
    business = None if not r["read"] else min(100.0, sum(p * w for p, w in zip(sorted(pts, reverse=True), K.ITEM_WEIGHTS)))
    if (business is None) != (r["business"] is None) or (business is not None and abs(business - r["business"]) > TOL):
        out.append(f"new business {r['business']} is not {business}")
    # 1b
    want = float(K.RATE_MANAGEMENT[r["management_kind"]]) if r["management_kind"] else 0.0
    if abs(want - r["management"]) > TOL:
        out.append(f"management {r['management']} is not {want}")
    if r["management_kind"] and r["management_kind"] != max(r["management_found"], key=lambda k: K.RATE_MANAGEMENT[k]):
        out.append("the management kind is not the best found")
    # 1c
    own = None
    if r["read"]:
        order = {"strong": 3, "moderate": 2, "weak": 1}
        tails = [c for c in r["industry_conditions"] if c["effect"] == "tailwind"]
        heads = [c for c in r["industry_conditions"] if c["effect"] == "headwind"]
        best = max((order[c["strength"]] for c in tails), default=0)
        worst = max((order[c["strength"]] for c in heads), default=0)
        own = float({3: K.TAILWIND["strong"], 2: K.TAILWIND["moderate"], 1: K.TAILWIND["weak"], 0: 0}[best])
        if best and worst >= best:
            own *= K.HEADWIND_FACTOR
    wide = R.scale(r["breadth"]["share"], K.RATE_BREADTH) if r["breadth"] else None
    known = [(v, w) for v, w in ((own, K.CONDITION_WEIGHTS[0]), (wide, K.CONDITION_WEIGHTS[1])) if v is not None]
    cond = sum(v * w for v, w in known) / sum(w for _, w in known) if known else None
    if (cond is None) != (r["conditions"] is None) or (cond is not None and abs(cond - r["conditions"]) > TOL):
        out.append(f"conditions {r['conditions']} is not {cond}")
    # the rating
    three = sorted(((business or 0.0), r["management"] or 0.0, (cond or 0.0)), reverse=True)
    new = sum(v * w for v, w in zip(three, K.NEW_WEIGHTS))
    if abs(new - r["new"]) > TOL:
        out.append(f"something new {r['new']:.3f} is not {new:.3f}")
    want = 0.0 if r["long_traded"] else R.scale(r["years_listed"], K.RATE_NEWER)
    if (want is None) != (r["newer"] is None) or (want is not None and abs(want - r["newer"]) > TOL):
        out.append("the newer-company score is off its line")
    parts = {"new": new, "high": r["high"] or 0.0, "newer": r["newer"] or 0.0}
    total = sum(parts[k] * w for k, _, w in K.WEIGHTS) / sum(w for _, _, w in K.WEIGHTS)
    if abs(total - r["score"]) > TOL:
        out.append(f"score {r['score']:.3f} is not {total:.3f}")
    if next(g for floor, g in K.GRADES if total >= floor) != r["grade"]:
        out.append(f"grade {r['grade']} is not the score's")
    # sizes against sales and the order book
    for o in r["orders"]:
        v, s, b = o["value_cr"], r["sales_ttm_cr"], r["order_book_cr"]
        if (o["of_sales"] is None) != (v is None or not s) or (o["of_sales"] is not None and abs(o["of_sales"] - v / s) > TOL):
            out.append("an order's share of sales is not its value over sales")
        if (o["of_book"] is None) != (v is None or not b) or (o["of_book"] is not None and abs(o["of_book"] - v / b) > TOL):
            out.append("an order's share of the order book is not its value over the book")
        if o["large"] != bool(o["of_sales"] is not None and o["of_sales"] >= K.BIG_ORDER):
            out.append("an order is marked large against the rule")
    if r["order_book_cr"] and r["sales_ttm_cr"] and abs(r["order_book_of_sales"] - r["order_book_cr"] / r["sales_ttm_cr"]) > TOL:
        out.append("the order book against sales is not the one over the other")
    return out


def n2(recs) -> dict:
    bad = [(r["symbol"], f) for r in recs for f in arithmetic(r)]
    return {"checked": len(recs), "faults": bad[:10], "n_faults": len(bad), "ok": not bad}


def quotes_of(rec: dict) -> list[tuple[str, str]]:
    qs = [(e["doc"], e["quote"]) for t in rec["new_things"] for e in t["evidence"] if e.get("found") != C.MISSING]
    for key in ("orders", "partnerships", "industry_conditions"):
        qs += [(q["doc"], q["quote"]) for q in rec[key]]
    if rec["order_book_cr"]:
        qs.append((rec["order_book"].get("doc"), rec["order_book"].get("quote")))
    return qs


def n3(recs, universe, documents) -> dict:
    """Each stored reading is held to its documents again; every quote the results carry must be found in the pack
    it was given — in the document named, or word for word in another of the pack."""
    names = {u["symbol"]: u["company"] for u in universe}
    missing, quotes, items_extra, stale_pages = [], 0, [], 0
    for r in recs:
        if not r["read"]:
            continue
        stored = json.loads(RD.path_of(r["symbol"]).read_text(encoding="utf-8"))
        pk = P.restore(r["symbol"], names[r["symbol"]], stored.get("given") or {"as_of": "2000-01-01"}, documents.get(r["symbol"], []))
        whole = C.squash("\n".join(s.title + "\n" + s.text for s in pk.sections))
        for doc, q in quotes_of(r):
            quotes += 1
            if C.locate(q or "", doc or "", pk) == C.MISSING:
                missing.append((r["symbol"], doc, (q or "")[:80]))
        # … and nothing is in the results that the reading did not say
        said = {t.get("name") for t in stored["answer"].get("new") or [] if isinstance(t, dict)}
        items_extra += [(r["symbol"], t["name"]) for t in r["new_things"] if t["name"] not in said]
        del whole
    return {"quotes": quotes, "not_found": missing[:10], "n_not_found": len(missing), "not_in_reading": items_extra[:10],
            "ok": not missing and not items_extra}


def n4(recs) -> dict:
    bad, unmatched = [], 0
    for r in recs:
        for t in r["new_things"]:
            for key, field in (("kind", "kind"), ("newness", "newness"), ("stage", "stage"), ("potential_share_of_sales", "potential")):
                if t[field] not in C.ENUMS[key]:
                    bad.append((r["symbol"], field, t[field]))
        for c in r["industry_conditions"]:
            if c["effect"] not in C.EFFECTS or c["strength"] not in C.STRENGTHS:
                bad.append((r["symbol"], "condition", c["effect"], c["strength"]))
        unmatched += sum(1 for o in r["orders"] if o.get("figure_found") is False)
        unmatched += 1 if (r["order_book"] or {}).get("figure_found") is False else 0
    return {"faults": bad[:10], "figures_not_matched": unmatched, "ok": not bad}


def n5(recs) -> dict:
    """The ManagementChange skill's files, read again by another route."""
    skill = D.management_skill()
    owner = {"change_of_control": "control", "new_co_promoter": "co_promoter", "within_promoter_family": "family", "promoter_exit": "promoter_exit"}
    bad, covered = [], 0
    for r in recs:
        if r["symbol"] not in skill["covered"]:
            if r["management_source"] != "filings":
                bad.append((r["symbol"], "said to be from the skill"))
            continue
        covered += 1
        first = (R.day(load.as_of) - dt.timedelta(days=K.WINDOW_DAYS)).isoformat()
        kinds = set()
        for c in skill["ownership"].get(r["symbol"], []):
            if owner.get(c["verdict"]) and first <= c["announced_on"][:10] <= load.as_of:
                kinds.add(owner[c["verdict"]])
        for c in skill["seats"].get(r["symbol"], []):
            if c["incoming"] and first <= c["announced_on"][:10] <= load.as_of:
                kinds.add("cfo" if c["group"] == "CFO" else "chief_outside" if c["incoming_from"] in K.OUTSIDE else "chief_inside")
        best = max(kinds, key=lambda k: K.RATE_MANAGEMENT[k], default=None)
        if r["management_source"] != "ManagementChange skill" or set(r["management_found"]) != kinds or r["management_kind"] != best:
            bad.append((r["symbol"], sorted(kinds), r["management_kind"]))
    return {"covered": covered, "with_a_change": sum(1 for r in recs if r["management_source"] == "ManagementChange skill" and r["management_kind"]),
            "skill_run": skill["meta"].get("run_date"), "faults": bad[:10], "ok": not bad}


def n6(recs, as_of) -> dict:
    listed, traded = D.listings(), D.first_traded()
    start = min(traded.values())
    bad, earlier, older = [], 0, 0
    for r in recs:
        d = listed.get(r["symbol"])
        if d is None:
            continue
        t = traded.get(r["symbol"])
        if t is not None and t < d and t <= start + dt.timedelta(days=K.HISTORY_EDGE_DAYS):
            older += 1
            ok = r["long_traded"] and r["years_listed"] is None and r["newer"] == 0
        else:
            first = t if (t is not None and t < d) else d
            earlier += first != d
            ok = not r["long_traded"] and r["first_traded"] == first.isoformat() and abs((as_of - first).days / 365.25 - r["years_listed"]) < 1e-9
        if r["listed"] != d.isoformat() or not ok:
            bad.append(r["symbol"])
    return {"with_listing_date": sum(1 for r in recs if r["listed"]), "counted_from_an_earlier_first_day": earlier,
            "older_than_the_price_history": older, "faults": bad[:10], "ok": not bad}


def n7(recs, charts) -> dict:
    bad = []
    for r in recs:
        c = charts.get(r["symbol"]) or {}
        snap = c.get("snapshot") or {}
        if not snap:
            if r["high_state"] is not None:
                bad.append((r["symbol"], "a state without a price history"))
            continue
        if snap.get("close") != r["close"] or snap.get("below_high") != r["below_high"]:
            bad.append((r["symbol"], "close or distance from the high differs"))
        at_high = r["below_high"] is not None and r["below_high"] <= K.NEAR_HIGH
        st = r["high_state"]
        pats = [p for p in c.get("patterns") or [] if p.get("pattern") == r["pattern"] and p.get("pivot") == r["pivot"] and p.get("stage") == r["pattern_stage"]]
        if st in ("breakout", "breakout_flawed", "forming", "forming_flawed", "extended") and not pats:
            bad.append((r["symbol"], "the base is not in the chart scan"))
            continue
        if st == "breakout" and not (r["pattern_qualifies"] and r["sessions_since"] <= K.BREAKOUT_SESSIONS and r["now_vs_pivot"] >= 0):
            bad.append((r["symbol"], "a breakout that does not hold by its definition"))
        if st == "breakout" and abs(r["high"] - K.RATE_HIGH["breakout"] * (1.0 if at_high else K.NOT_AT_HIGH)) > TOL:
            bad.append((r["symbol"], "a breakout's score"))
        if st == "forming" and not (r["pattern_qualifies"] and r["close"] >= r["pivot"] * (1 - K.PIVOT_REACH)):
            bad.append((r["symbol"], "a forming base out of reach of its pivot"))
        if st in ("extended", "high_no_base") and not at_high:
            bad.append((r["symbol"], "not at a new high"))
        if st == "none" and (r["high"] or 0) != 0:
            bad.append((r["symbol"], "a score with no state"))
    return {"checked": len(recs), "faults": bad[:10], "n_faults": len(bad), "ok": not bad}


def n8(meta, chart_meta, earnings) -> dict:
    days = {e.get("price_day") for e in earnings.values() if e.get("price_day")}
    ok = chart_meta["meta"]["as_of"] == meta["as_of"] and max(days, default="") == meta["as_of"]
    return {"as_of": meta["as_of"], "chart_scan": chart_meta["meta"]["as_of"], "earnings_scan_price_day": max(days, default=""), "ok": ok}


def n9(recs) -> dict:
    """Information: who was read. A reading is 'older than its documents' when its pack was built before the last day
    of prices of this scan (new filings or a new call may have arrived since)."""
    log = D.rows(D.OUT / "_reading_log.csv")
    last = {}
    for row in log:
        last[row["symbol"]] = row
    failed = sorted(s for s, row in last.items() if row["status"].startswith("failed"))
    read = [r for r in recs if r["read"]]
    older = sum(1 for r in read if (json.loads(RD.path_of(r["symbol"]).read_text()).get("given") or {}).get("as_of", "") < load.as_of)
    usage = [json.loads(RD.path_of(r["symbol"]).read_text()).get("usage") or {} for r in read]
    return {"read": len(read), "not_read": len(recs) - len(read), "failed_last_try": [s for s in failed if s not in {r['symbol'] for r in read}][:20],
            "older_than_their_documents": older, "input_tokens_millions": round(sum(u.get("input", 0) for u in usage) / 1e6, 1),
            "output_tokens_millions": round(sum(u.get("output", 0) for u in usage) / 1e6, 1)}


def n10(recs) -> dict:
    """Information: where the reading's own figure for a thing's share of sales today already sits above the band it
    graded the thing into for three years out (it can only be read as a slip of the model's)."""
    slips, graded = [], 0
    for r in recs:
        for t in r["new_things"]:
            share, band = t.get("share_of_sales_pct"), BANDS.get(t["potential"])
            if isinstance(share, (int, float)) and band:
                graded += 1
                if share > band[1] * 1.5:
                    slips.append((r["symbol"], t["name"][:50], share, t["potential"]))
    return {"things_with_a_stated_share": graded, "above_their_band": len(slips), "examples": slips[:10]}


def n11(recs, themes) -> dict:
    """Information: the cases the skill was rebuilt for."""
    by = {r["symbol"]: r for r in recs}
    has = lambda sym, rx: bool(by.get(sym)) and any(re.search(rx, json.dumps(t, ensure_ascii=False), re.I) for t in by[sym]["new_things"])   # noqa: E731
    out = {"sona_blw_robotics": has("SONACOMS", r"robot"), "parag_milk_avvatar_pride_of_cows": has("PARAGMILK", r"avvatar|pride of cows")}
    # the companies whose calls of the year dwell on peptides: how many have a peptide thing among their new things
    dwell = []
    for sym, docs in D.by_symbol([d for d in D.documents() if d["kind"] == "transcript" and d["status"] == "read"]).items():
        first = (R.day(load.as_of) - dt.timedelta(days=K.READ_DAYS)).isoformat()
        n = sum(len(PEPTIDE.findall(D.text_of(d))) for d in docs if d["date"] >= first)
        if n >= PEPTIDE_MENTIONS:
            dwell.append(sym)
    read = [s for s in dwell if by.get(s, {}).get("read")]
    found = [s for s in read if has(s, PEPTIDE.pattern)]
    theme = next((t for t in themes if PEPTIDE.search(t["theme"] + " " + t.get("what", ""))), None)
    out.update({"calls_dwell_on_peptides": len(dwell), "of_them_read": len(read), "with_a_peptide_thing": len(found),
                "read_without_one": sorted(set(read) - set(found)), "peptide_theme_companies": len({m["symbol"] for m in theme["members"]}) if theme else 0})
    return out


LIST_ROW = re.compile(r"^\| (\d+) \| \[[^\]]*\]\(companies/([^)]+)\.md\) \| [^|]+ \| ([\d.]+) \|", re.M)


def n12(recs) -> dict:
    """The two lists by one part, read back from the files written: each has min(50, companies scoring above 0)
    companies, its score column is the record's, scores fall down the list, no company left out scores above the
    last, and its pages file holds the pages in the same order."""
    by = {r["symbol"]: r for r in recs}
    out, faults = {}, []
    for name, part in (("TOP_50_NEW_BUSINESS", "business"), ("TOP_50_NEW_MANAGEMENT", "management")):
        rows = LIST_ROW.findall((D.OUT / f"{name}.md").read_text(encoding="utf-8"))
        syms = [s for _, s, _ in rows]
        scores = [(by[s][part] or 0.0) if s in by else None for s in syms]
        eligible = [r for r in recs if r.get(part) and (part != "business" or r["read"])]
        if len(syms) != min(K.TOP, len(eligible)) or [int(i) for i, _, _ in rows] != list(range(1, len(syms) + 1)):
            faults.append(f"{name}: {len(syms)} rows")
        for (_, s, shown), sc in zip(rows, scores):
            if sc is None or abs(float(shown) - round(sc)) > 0.5:
                faults.append(f"{name}: {s} shows {shown}, record {sc}")
        if any(a < b for a, b in zip(scores, scores[1:]) if a is not None and b is not None):
            faults.append(f"{name}: scores do not fall")
        last = min((x for x in scores if x is not None), default=0.0)
        above = [r["symbol"] for r in eligible if r["symbol"] not in syms and r[part] > last + 1e-9]
        if above:
            faults.append(f"{name}: left out though scoring above the last: {above[:5]}")
        text = (D.OUT / f"{name}_PAGES.md").read_text(encoding="utf-8")
        at = [text.find(f"({s}) — what is new") for s in syms]
        if any(a < 0 for a in at) or at != sorted(at):
            faults.append(f"{name}_PAGES: pages missing or out of order")
        out[name] = {"companies": len(syms), "lowest": last}
    return dict(out, faults=faults, ok=not faults)


def run() -> dict:
    meta, recs, themes = load()
    load.as_of = meta["as_of"]
    as_of = R.day(meta["as_of"])
    universe, documents = D.universe(), D.by_symbol(D.documents())
    charts, chart_meta = D.scan_of(D.CHARTS)
    earnings, _ = D.scan_of(D.EARNINGS)
    res = {"as_of": meta["as_of"], "N1": n1(recs, universe), "N2": n2(recs), "N3": n3(recs, universe, documents), "N4": n4(recs),
           "N5": n5(recs), "N6": n6(recs, as_of), "N7": n7(recs, charts), "N8": n8(meta, chart_meta, earnings),
           "N9": n9(recs), "N10": n10(recs), "N11": n11(recs, themes), "N12": n12(recs), "tally": meta.get("tally", {})}
    res["hard_failures"] = [k for k in ("N1", "N2", "N3", "N4", "N5", "N6", "N7", "N8", "N12") if not res[k]["ok"]]
    return res


def write(res: dict) -> None:
    t = res["tally"]
    L = ["# NewSkill — evaluation of the last scan", "", f"Scan of {res['as_of']}. Each check goes back to the files by a route other than the scan's own.", ""]
    rows = [
        ("N1", "every company is in the results and has a page", f"{res['N1']['companies']:,} companies, {res['N1']['pages']:,} pages"),
        ("N2", "each rating is the stated arithmetic, done again from its parts", f"{res['N2']['checked']:,} ratings, {res['N2']['n_faults']} faults"),
        ("N3", "every quote in the results is in the documents the reading was given; nothing is in the results that the reading did not say",
         f"{res['N3']['quotes']:,} quotes, {res['N3']['n_not_found']} not found"),
        ("N4", "every graded value is one of the values allowed", f"{res['N4']['figures_not_matched']} order figures could not be matched to a figure in their document (left out of the sums)"),
        ("N5", "management is the ManagementChange skill's files, read again", f"{res['N5']['covered']:,} companies that skill follows (its run of {res['N5']['skill_run']}); {res['N5']['with_a_change']} with a change"),
        ("N6", "listing dates and first days of trading are the price store's", f"{res['N6']['with_listing_date']:,} companies"),
        ("N7", "chart facts are the ChartPattern scan's; each state holds by its definition", f"{res['N7']['checked']:,} companies, {res['N7']['n_faults']} faults"),
        ("N8", "the scans leaned on are of the same day", f"charts {res['N8']['chart_scan']}, earnings {res['N8']['earnings_scan_price_day']}"),
        ("N12", "the top 50 by new business and by new management hold the 50 highest of their part, in order, with their pages",
         f"new business {res['N12']['TOP_50_NEW_BUSINESS']['companies']} (lowest {res['N12']['TOP_50_NEW_BUSINESS']['lowest']:.0f}); new management "
         f"{res['N12']['TOP_50_NEW_MANAGEMENT']['companies']} (lowest {res['N12']['TOP_50_NEW_MANAGEMENT']['lowest']:.0f})" + (f"; {res['N12']['faults'][:3]}" if res['N12']['faults'] else ""))]
    L += ["| Check | What | Result | |", "|---|---|---|---|"] + [f"| {k} | {w} | {r} | {'pass' if res[k]['ok'] else '**FAIL**'} |" for k, w, r in rows]
    q = sum(t.get(k, 0) for k in (C.EXACT, C.CLOSE, C.ELSEWHERE, C.MISSING))
    c9, c10, c11 = res["N9"], res["N10"], res["N11"]
    L += ["", "## What the reading model was held to", "",
          f"Of the {q:,} quotes the readings gave, {t.get(C.EXACT, 0):,} were found word for word in the document named, {t.get(C.CLOSE, 0):,} with small differences, "
          f"{t.get(C.ELSEWHERE, 0):,} in another of the company's documents, and {t.get(C.MISSING, 0):,} were not found. "
          f"{sum(v for k, v in t.items() if k.startswith('dropped_'))} items had no quote that was found and were dropped before anything was scored or printed.", "",
          "## N9 — who was read (information)", "",
          f"{c9['read']:,} companies read; {c9['not_read']:,} not read" + (f" (the last try failed for: {', '.join(c9['failed_last_try'])})" if c9["failed_last_try"] else "") + ". "
          f"{c9['older_than_their_documents']} readings were made on documents as of an earlier day than this scan's. "
          f"The readings took {c9['input_tokens_millions']} million tokens in and {c9['output_tokens_millions']} million out.", "",
          "## N10 — the reading against its own figures (information)", "",
          f"Of {c10['things_with_a_stated_share']:,} new things for which the reading gives today's share of sales, {c10['above_their_band']} are graded into a band below "
          "what they already are" + (": " + "; ".join(f"{s} — {n} ({sh:g}% today, graded {b})" for s, n, sh, b in c10["examples"]) if c10["examples"] else "") + ".", "",
          "## N11 — the cases the skill was rebuilt for (information)", "",
          f"- Robotics among Sona BLW's new things: **{'found' if c11['sona_blw_robotics'] else 'NOT found'}**.",
          f"- Avvatar and Pride of Cows among Parag Milk Foods' new things: **{'found' if c11['parag_milk_avvatar_pride_of_cows'] else 'NOT found'}**.",
          f"- Peptides: {c11['calls_dwell_on_peptides']} companies' calls of the year mention peptides or GLP-1 drugs {PEPTIDE_MENTIONS} times or more; {c11['of_them_read']} of them were read, and "
          f"**{c11['with_a_peptide_thing']}** have a peptide or GLP-1 thing among their new things"
          + (f" (read, without one: {', '.join(c11['read_without_one'])} — for these the reading judged it not new, or not theirs)" if c11["read_without_one"] else "")
          + f". The peptide theme in the report names {c11['peptide_theme_companies']} companies."]
    for k in res["hard_failures"]:
        L += ["", f"### {k} — faults", "", "```", json.dumps(res[k], indent=1, default=str, ensure_ascii=False)[:3000], "```"]
    L += ["", "**All hard checks pass.**" if not res["hard_failures"] else f"**Hard failures: {', '.join(res['hard_failures'])}.**"]
    (D.OUT / "NEW_EVAL.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    (D.OUT / "_eval.json").write_text(json.dumps(res, indent=1, default=str, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    result = run()
    write(result)
    print(f"wrote {D.OUT / 'NEW_EVAL.md'}; " + ("all hard checks pass" if not result["hard_failures"] else f"HARD FAILURES: {result['hard_failures']}"))
    sys.exit(1 if result["hard_failures"] else 0)
