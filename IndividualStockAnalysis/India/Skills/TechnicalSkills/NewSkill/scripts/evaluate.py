"""
evaluate.py — check the last scan against the files it was made from, by other routes than the scan's own.

    python3 evaluate.py          # writes NEW_EVAL.md and _eval.json beside the results; exit 1 on a hard failure

  N1  every company of the universe is rated and has a page
  N2  each rating is the arithmetic the method states, done again from the record's parts
  N3  the launches counted are in the filings file under the subjects and titles the method names
  N4  every sentence kept as evidence is in the document it is said to come from
  N5  each document's counts equal its sentences kept, and the "speaks of new products" figure is their average
  N6  every move of a top seat is in the headline or the letter it is said to come from; each new chief executive
      rests on such a move, with someone else leaving (or a succession by the letter)
  N7  listing dates are the price store's; years listed are counted from them
  N8  the chart facts are the ChartPattern scan's own, and each chart state holds by its definition
  N9  the scans this one leans on are of the same day
  N10 (information) the new chief executives against the ManagementChange skill's own list
  N11 (information) how often the patterns are right: the sentences labelled by hand in evals/labels.csv
"""
from __future__ import annotations

import csv
import gzip
import json
import re
import sys
from pathlib import Path

import config as K
import data as D
import rules as R
import seats as S
import text as T

LABELS = Path(__file__).resolve().parents[1] / "evals" / "labels.csv"
TOL = 1e-6


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s or "").strip()


def load() -> tuple[dict, list[dict]]:
    with gzip.open(D.OUT / "new_latest.json.gz", "rt", encoding="utf-8") as f:
        d = json.load(f)
    return d["meta"], d["companies"]


def n1(recs, universe) -> dict:
    want, got = {u["symbol"] for u in universe}, {r["symbol"] for r in recs}
    pages = {p.stem for p in (D.OUT / "companies").glob("*.md")}
    bad = sorted(want ^ got) + sorted(got ^ pages)
    return {"companies": len(got), "pages": len(pages), "faults": bad[:10], "ok": not bad}


def arithmetic(r: dict) -> list[str]:
    """What is wrong with one record's rating, done again from its parts."""
    out = []
    three = sorted((r[k] or 0.0 for k in ("product", "management", "conditions")), reverse=True)
    new = sum(v * w for v, w in zip(three, K.NEW_WEIGHTS))
    if abs(new - r["new"]) > TOL:
        out.append(f"something new {r['new']:.3f} is not {new:.3f}")
    parts = {"new": new, "high": r["high"] or 0.0, "newer": r["newer"] or 0.0}
    total = sum(parts[k] * w for k, _, w in K.WEIGHTS) / sum(w for _, _, w in K.WEIGHTS)
    if abs(total - r["score"]) > TOL:
        out.append(f"score {r['score']:.3f} is not {total:.3f}")
    grade = next(g for floor, g in K.GRADES if total >= floor)
    if grade != r["grade"]:
        out.append(f"grade {r['grade']} is not {grade}")
    # the product part: evidence × sells × the mammoth factor
    said = 0.0 if r["said"] is None else r["said"]
    ev = max(r["filed"], said)
    sells = K.SELLS_UNKNOWN if r["sales_growth"] is None else R.scale(r["sales_growth"], K.SELLS)
    prod = ev * sells * (K.MAMMOTH_FACTOR if r["mammoth_older"] else 1.0)
    if abs(prod - (r["product"] or 0.0)) > TOL:
        out.append(f"product {r['product']:.3f} is not {prod:.3f}")
    if abs(R.scale(r["launches"], K.RATE_LAUNCHES) - r["filed"]) > TOL:
        out.append("the launches' score is off its line")
    want = float(K.RATE_MANAGEMENT[r["management_kind"]]) if r["management_kind"] else 0.0
    if abs(want - r["management"]) > TOL:
        out.append(f"management {r['management']} is not {want}")
    if r["management_kind"] and r["management_kind"] != max(r["management_found"], key=lambda k: K.RATE_MANAGEMENT[k]):
        out.append("the management kind is not the best found")
    want = 0.0 if r["long_traded"] else R.scale(r["years_listed"], K.RATE_NEWER)
    if (want is None) != (r["newer"] is None) or (want is not None and abs(want - r["newer"]) > TOL):
        out.append("the newer-company score is off its line")
    big = r["rank"] is not None and r["rank"] <= K.MAMMOTH_RANK and (r["long_traded"] or (r["years_listed"] is not None and r["years_listed"] > K.OLDER_YEARS))
    if big != r["mammoth_older"]:
        out.append("mammoth older is not rank and years")
    # the conditions part
    own = None
    if r["condition_counts"] is not None:
        own = R.scale(max(r["condition_counts"].values()), K.RATE_CONDITION_REPORT if r["condition_kind"] == "report" else K.RATE_CONDITION)
        lower = r["opm"] is not None and r["opm_year_ago"] is not None and r["opm"] < r["opm_year_ago"] - K.MARGIN_TOLERANCE
        own *= K.MARGIN_DROP_FACTOR if lower else 1.0
    wide = R.scale(max(r["breadth"][t] for t in K.CONDITIONS), K.RATE_BREADTH) if r["breadth"] else None
    known = [(v, w) for v, w in ((own, K.CONDITION_WEIGHTS[0]), (wide, K.CONDITION_WEIGHTS[1])) if v is not None]
    cond = sum(v * w for v, w in known) / sum(w for _, w in known) if known else None
    if (cond is None) != (r["conditions"] is None) or (cond is not None and abs(cond - r["conditions"]) > TOL):
        out.append(f"conditions {r['conditions']} is not {cond}")
    return out


def n2(recs) -> dict:
    bad = [(r["symbol"], f) for r in recs for f in arithmetic(r)]
    return {"checked": len(recs), "faults": bad[:10], "n_faults": len(bad), "ok": not bad}


def n3(recs, filings, as_of) -> dict:
    """Launches: counted again, straight from the filings file."""
    import datetime as dt
    first = (as_of - dt.timedelta(days=K.WINDOW_DAYS)).isoformat()
    bad, total = [], 0
    for r in recs:
        days = set()
        for f in filings.get(r["symbol"], []):
            if not (first <= f["date"] <= as_of.isoformat()):
                continue
            if f["category"] in K.LAUNCH_SUBJECTS or (f["category"] in K.LAUNCH_TITLES and T.launch_title(f["headline"])):
                days.add(f["date"])
        total += len(days)
        if len(days) != r["launches"]:
            bad.append((r["symbol"], r["launches"], len(days)))
    return {"launches": total, "faults": bad[:10], "ok": not bad}


def n4(evidence, docs) -> dict:
    """Every sentence kept is in its document, word for word once the white space is evened out."""
    by = {}
    for e in evidence:
        by.setdefault((e["symbol"], e["kind"], e["id"]), []).append(e)
    files = {(d["symbol"], d["kind"], d["id"]): d for d in docs if d["status"] == "read"}
    missing, no_file, checked = [], [], 0
    for key, es in by.items():
        d = files.get(key)
        if d is None:
            no_file.append(key)
            continue
        raw = D.text_of(d)
        # a word broken over a line is joined when sentences are cut ("-\n" dropped inside a paragraph, kept at its end)
        joined, plain = norm(re.sub(r"-\n(?!\s*\n)", "", raw)), norm(raw)
        for e in es:
            checked += 1
            if norm(e["sentence"]) not in joined and norm(e["sentence"]) not in plain:
                missing.append((key, e["sentence"][:80]))
    return {"sentences": checked, "documents": len(by), "not_in_document": missing[:10], "n_missing": len(missing),
            "no_document": no_file[:10], "ok": not missing and not no_file}


def n5(recs, read, evidence, as_of) -> dict:
    count = {}
    for e in evidence:
        k = (e["symbol"], e["kind"], e["id"], e["topic"])
        count[k] = count.get(k, 0) + 1
    bad = [(r["symbol"], r["id"], t) for r in read if r["kind"] != "filing" for t in T.TOPICS
           if int(r[t]) != count.get((r["symbol"], r["kind"], r["id"], t), 0)]
    import datetime as dt
    by = D.by_symbol(read)
    off = []
    for r in recs:
        mine = None
        for kind in K.TALK_KINDS:
            rs = [x for x in by.get(r["symbol"], []) if x["kind"] == kind]
            if kind == "report":
                rs = sorted((x for x in rs if (as_of - dt.timedelta(days=K.WINDOW_DAYS)).isoformat() <= x["date"] <= as_of.isoformat()), key=lambda x: x["date"])[-1:]
            else:
                rs = [x for x in rs if (as_of - dt.timedelta(days=K.TALK_DAYS)).isoformat() <= x["date"] <= as_of.isoformat()]
            if rs:
                mine = (kind, sum(int(x["product"]) for x in rs) / len(rs), len(rs))
                break
        got = None if r["talk_kind"] is None else (r["talk_kind"], r["talk"], r["talk_documents"])
        if (mine is None) != (got is None) or (mine and (mine[0] != got[0] or abs(mine[1] - got[1]) > TOL or mine[2] != got[2])):
            off.append((r["symbol"], got, mine))
    return {"documents": len(read), "count_faults": bad[:10], "talk_faults": off[:10], "ok": not bad and not off}


def n6(recs, moves, filings, docs) -> dict:
    heads = {(f["symbol"], f["ann_id"]): f["headline"] for fs in filings.values() for f in fs}
    files = {(d["symbol"], d["id"]): d for d in docs if d["kind"] == "filing" and d["status"] == "read"}
    bad = []
    for m in moves:
        key = (m["symbol"], m["id"])
        where = norm(heads.get(key, "")) if m["source"] == "headline" else norm(D.text_of(files[key])) if key in files else ""
        if norm(m["quote"]) not in where:
            bad.append((m["symbol"], m["id"], m["source"]))
    by = D.by_symbol(moves)
    loose = []
    for r in recs:
        c = r["management_found"].get("chief")
        if not c:
            continue
        ms = by.get(r["symbol"], [])
        took = [m for m in ms if m["move"] == "in" and m["seat"] == S.CHIEF and m["date"] == c["date"] and S.same_person(m["name"], c["name"])]
        left = [m for m in ms if m["move"] == "out" and m["seat"] == S.CHIEF and not S.same_person(m["name"], c["name"])]
        if not took or not (left or any(m["succession"] == "1" for m in took)):
            loose.append(r["symbol"])
    return {"moves": len(moves), "quote_faults": bad[:10], "n_quote_faults": len(bad),
            "new_chiefs": sum(1 for r in recs if "chief" in r["management_found"]), "unsupported": loose[:10],
            "ok": not bad and not loose}


def n7(recs, as_of) -> dict:
    """Listing dates are the price store's; years are counted from the listing date, or from the first day of prices
    where that is earlier; shares trading when the history begins are an older listing."""
    import datetime as dt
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


def n8(recs, charts) -> dict:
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
        pats = [p for p in c.get("patterns") or [] if p.get("pattern") == r["pattern"] and p.get("pivot") == r["pivot"]
                and p.get("stage") == r["pattern_stage"]]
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


def n9(meta, chart_meta, earnings) -> dict:
    days = {e.get("price_day") for e in earnings.values() if e.get("price_day")}
    ok = chart_meta["meta"]["as_of"] == meta["as_of"] and max(days, default="") == meta["as_of"] and meta["filings_to"] >= meta["as_of"]
    return {"as_of": meta["as_of"], "chart_scan": chart_meta["meta"]["as_of"], "earnings_scan_price_day": max(days, default=""),
            "filings_to": meta["filings_to"], "ok": ok}


def n10(recs) -> dict:
    """Information: of the chief-executive changes the ManagementChange skill lists (the Nifty Total Market, mostly
    the last year), how many this skill finds — as a new chief, as an appointment with nobody seen leaving, or not."""
    by = {r["symbol"]: r for r in recs}
    theirs = [s for s in D.seats() if s.get("incoming") and s["symbol"] in by]
    out = {"listed_by_them": len(theirs), "found_as_new_chief": 0, "found_as_appointment": 0, "found_other_person": 0, "not_found": 0}
    for s in theirs:
        f = by[s["symbol"]]["management_found"]
        k = "chief" if "chief" in f else "chief_unconfirmed" if "chief_unconfirmed" in f else None
        if k is None:
            out["not_found"] += 1
        elif not S.same_person(f[k]["name"], s["incoming"]):
            out["found_other_person"] += 1
        else:
            out["found_as_new_chief" if k == "chief" else "found_as_appointment"] += 1
    return out


def n11() -> dict:
    """Information: the share of hand-labelled sentences (a random draw of those kept from calls and presentations)
    that are what the pattern means. evals/labels.csv: topic, label (1 right, 0 wrong), symbol, sentence. A
    sentence the patterns no longer keep (they were narrowed after the draw) is left out of the share."""
    if not LABELS.exists():
        return {}
    out = {}
    with open(LABELS, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            t = out.setdefault(r["topic"], {"labelled": 0, "still_kept": 0, "right": 0})
            t["labelled"] += 1
            if r["topic"] in T.topics(r["sentence"]):
                t["still_kept"] += 1
                t["right"] += int(r["label"])
    for t in out.values():
        t["precision"] = round(t["right"] / t["still_kept"], 3) if t["still_kept"] else None
    return out


def run() -> dict:
    meta, recs = load()
    as_of = R.day(meta["as_of"])
    filings, docs = D.filings(), D.documents()
    evidence, read, moves = D.rows(D.EVIDENCE), D.rows(D.READ), D.rows(D.MOVES)
    charts, chart_meta = D.scan_of(D.CHARTS)
    earnings, _ = D.scan_of(D.EARNINGS)
    res = {"as_of": meta["as_of"],
           "N1": n1(recs, D.universe()), "N2": n2(recs), "N3": n3(recs, filings, as_of), "N4": n4(evidence, docs),
           "N5": n5(recs, read, evidence, as_of), "N6": n6(recs, moves, filings, docs), "N7": n7(recs, as_of),
           "N8": n8(recs, charts), "N9": n9(meta, chart_meta, earnings), "N10": n10(recs), "N11": n11()}
    res["hard_failures"] = [k for k in ("N1", "N2", "N3", "N4", "N5", "N6", "N7", "N8", "N9") if not res[k]["ok"]]
    return res


def write(res: dict) -> None:
    L = ["# NewSkill — evaluation of the last scan", "", f"Scan of {res['as_of']}. Each check goes back to the files by a route other than the scan's own.", ""]
    rows = [
        ("N1", "every company is rated and has a page", f"{res['N1']['companies']:,} rated, {res['N1']['pages']:,} pages"),
        ("N2", "each rating is the stated arithmetic, done again from its parts", f"{res['N2']['checked']:,} ratings, {res['N2']['n_faults']} faults"),
        ("N3", "launches counted again from the filings file", f"{res['N3']['launches']:,} launches"),
        ("N4", "every sentence kept is in its document", f"{res['N4']['sentences']:,} sentences in {res['N4']['documents']:,} documents, {res['N4']['n_missing']} missing"),
        ("N5", "each document's counts equal its sentences kept; the averages are theirs", f"{res['N5']['documents']:,} documents"),
        ("N6", "every move of a top seat is in its headline or letter; each new chief rests on one", f"{res['N6']['moves']:,} moves, {res['N6']['n_quote_faults']} not found; {res['N6']['new_chiefs']} new chiefs"),
        ("N7", "listing dates are the price store's; first days of trading are its prices'", f"{res['N7']['with_listing_date']:,} companies; {res['N7']['counted_from_an_earlier_first_day']} counted from an earlier first day of prices, {res['N7']['older_than_the_price_history']} older than the price history"),
        ("N8", "chart facts are the ChartPattern scan's; each state holds by its definition", f"{res['N8']['checked']:,} companies, {res['N8']['n_faults']} faults"),
        ("N9", "the scans leaned on are of the same day", f"charts {res['N9']['chart_scan']}, earnings {res['N9']['earnings_scan_price_day']}, filings to {res['N9']['filings_to']}")]
    L += ["| Check | What | Result | |", "|---|---|---|---|"] + [f"| {k} | {w} | {r} | {'pass' if res[k]['ok'] else '**FAIL**'} |" for k, w, r in rows]
    t = res["N10"]
    if t.get("listed_by_them"):
        L += ["", "## N10 — against the ManagementChange skill (information)", "",
              f"That skill lists {t['listed_by_them']} changes of chief executive with a named successor (the Nifty Total Market only, mostly the last year, "
              f"each verified against its filing). Of them this skill finds {t['found_as_new_chief']} as a new chief executive, {t['found_as_appointment']} as an "
              f"appointment with nobody seen leaving (counted half), {t['found_other_person']} with a different person in the seat (a later or an earlier change), "
              f"and misses {t['not_found']}."]
    if res["N11"]:
        L += ["", "## N11 — how often the patterns are right (information)", "",
              "A random draw of the sentences kept, read and labelled by hand (`evals/labels.csv`): right when the sentence says what the topic means.", "",
              "| Topic | Labelled | Still kept by the patterns | Of those, right | Share right |", "|---|---:|---:|---:|---:|"]
        L += [f"| {k} | {v['labelled']} | {v['still_kept']} | {v['right']} | {v['precision'] * 100:.0f}% |" for k, v in res["N11"].items()]
        L += ["", "A sentence is *right* when it speaks of the company's own new product (not a customer's, a competitor's, a store or a "
              "project); of selling prices or realisations going up (not costs); of what the company sells being scarce (not what it buys); "
              "of the share of sales new products make; of a new or disruptive technology. Roughly one sentence in four is not what the "
              "pattern means, so a score that rests on a few sentences should be read with the sentences."]
    for k in res["hard_failures"]:
        L += ["", f"### {k} — faults", "", "```", json.dumps(res[k], indent=1, default=str)[:3000], "```"]
    L += ["", "**All hard checks pass.**" if not res["hard_failures"] else f"**Hard failures: {', '.join(res['hard_failures'])}.**"]
    (D.OUT / "NEW_EVAL.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    (D.OUT / "_eval.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")


if __name__ == "__main__":
    result = run()
    write(result)
    print(f"wrote {D.OUT / 'NEW_EVAL.md'}; " + ("all hard checks pass" if not result["hard_failures"] else f"HARD FAILURES: {result['hard_failures']}"))
    sys.exit(1 if result["hard_failures"] else 0)
