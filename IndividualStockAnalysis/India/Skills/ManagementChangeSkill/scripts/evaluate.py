"""
evaluate.py — does the skill miss anything, and is what it reports right?

Eight checks on a finished run, each against something the skill's own
detector did not decide:

  E1 coverage      every management / takeover filing of the window: read,
                   or why not — nothing dropped silently
  E2 ownership     NSE's shareholding register: every company whose promoter
                   holding moved five points or crossed 50% / 25% / nil must
                   carry a verdict; the ones read as "no change" are listed
  E3 open offers   every company with an open-offer filing must be read as a
                   change of control (completed or in progress)
  E4 rosters       the call transcripts' own list of management: an MD / CEO seat
                   whose holder differs between the first and last call of the
                   window must be a reported change
  E5 headlines     filings whose HEADLINE names a CEO / MD / CFO coming or
                   going (the exchange's label, independent of the text read):
                   the company must have a reported change or a recorded
                   reason why not
  E6 unreadable    management filings whose PDF gave no text (scans): listed,
                   with what their headlines say
  E7 labelled set  a hand-labelled sample of filings (`evals/labelled_filings.csv`):
                   precision and recall of the mechanical flag and of the
                   final list
  E11 holdings     the final holding of each side and the route of acquisition,
                   against the register and the open-offer filings
  E12 prices       the share price beside each timeline step: coverage, and the
                   closes against a second source
  E10 listing      every reported company still trades (price files); the
                   companies left out; filings that speak of delisting
  E8 quotes        every reported change: names and quote found in the documents

Writes MANAGEMENT_CHANGE_EVAL.md and _eval.json beside the report. Exit code
is non-zero when a hard check fails (E2/E3 without a verdict, E8 below 90%).

Usage:  python3 evaluate.py [--out DIR]
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import mgmt as M            # noqa: E402
import analyze as AZ        # noqa: E402

LABELS = HERE.parent / "evals" / "labelled_filings.csv"
REVIEWED = HERE.parent / "evals" / "reviewed_exceptions.csv"

HEAD_ROLE_RX = re.compile(r"chief\s+executive|\bc\.?e\.?o\b|managing\s+director|\bm\.?d\.?\s*(?:&|and)\s*c\.?e\.?o|\bcmd\b|chief\s+financ|\bc\.?f\.?o\b|director\s*\(?finance", re.I)
HEAD_EVENT_RX = re.compile(r"(?<!re-)(?<!re)appoint|resign|cessation|retire|superannuat|demise|step\w*\s+down|elevat|relinquish|takes?\s+(?:over|charge)|assum", re.I)
HEAD_NOT_RX = re.compile(r"re-?\s?appoint|independent\s+director|company\s+secretary|subsidiar|auditor|\bdeputy\b|\bdy\.|"
                         r"\bjoint\b|\bjt\.|business|division|operations\b|region", re.I)


# a delisting spoken of — not the bare name of the Delisting Regulations, which every offer letter and reclassification request cites
DELIST_RX = re.compile(r"delisting\s+offer|voluntary\s+delisting|delisting\s+of\s+(?:the\s+)?equity\s+shares(?!\s*\)\s*,?\s*reg)|"
                       r"stand\s+delisted|shall\s+be\s+delisted|will\s+be\s+delisted|delisted\s+from\s+the\s+(?:relevant\s+)?stock\s+exchange", re.I)


SECOND_PRICES = AZ.INDIA / "VolumeAndPricing" / "NiftyTotalMarket" / "_all_daily_long.csv"


def seat_of_headline(h: str) -> str:
    if not (HEAD_ROLE_RX.search(h) and HEAD_EVENT_RX.search(h)) or HEAD_NOT_RX.search(h):
        return ""
    m = HEAD_ROLE_RX.search(h)                        # the first seat the headline names
    return "CFO" if re.search(r"financ|c\.?f\.?o", m.group(0), re.I) else "CEO/MD"


def reviewed() -> dict[tuple[str, str], str]:
    """Exceptions a person has read and explained: {(check, symbol): note}."""
    out = {}
    if REVIEWED.exists():
        with open(REVIEWED, newline="") as fh:
            for r in csv.DictReader(fh):
                out[(r["check"], r["symbol"])] = r.get("note", "")
    return out


def evaluate(record: dict) -> dict:
    meta = record["meta"]
    today = dt.date.fromisoformat(meta["run_date"])
    start, end = meta["window_from"], meta["window_to"]
    days = (today - dt.date.fromisoformat(start)).days
    cos = {c["symbol"]: c for c in record["companies"]}
    scope = set(AZ.REPORT_SEAT_GROUPS)                 # the report lists the chief executive only; the checks follow it
    seat_groups = {s: {ch["group"] for ch in c.get("seat_changes", []) if not ch.get("dropped")} for s, c in cos.items()}
    seat_any = {s: [ch for ch in c.get("seat_changes", [])] for s, c in cos.items()}
    rev = reviewed()
    out: dict = {"run_date": meta["run_date"], "window": [start, end]}

    # ---- E1 coverage
    idx = [r for r in M.MF.read_csv(M.MF.FILINGS) if start <= r["date"] <= end and r["symbol"] in cos]
    by = Counter((r.get("read_status") or "unread").split(":")[0] for r in idx)
    cat = defaultdict(Counter)
    for r in idx:
        cat[r["category"]][(r.get("read_status") or "unread").split(":")[0]] += 1
    out["E1"] = {"filings": len(idx), "by_status": dict(by), "read_pct": round(100 * by.get("read", 0) / max(1, len(idx)), 1),
                 "by_category": {k: dict(v) for k, v in sorted(cat.items())},
                 "unread": [r for r in idx if not r.get("read_status")][:20]}

    # ---- E2 ownership vs the shareholding register
    moves = M.shareholding_moves(M.MF.read_csv(M.MF.SHP), today, days)
    major = {s: v for s, v in moves.items() if v["level"] == "major" and s in cos}
    rows, no_verdict, read_none = [], [], []
    for s, v in sorted(major.items(), key=lambda kv: -abs(kv[1]["change"])):
        o = cos[s].get("ownership") or {}
        row = {"symbol": s, "base": v["base"], "latest": v["latest"], "change": v["change"], "crossed": v["crossed"],
               "verdict": o.get("verdict", ""), "what": o.get("what_happened", ""), "reviewed": rev.get(("E2", s), "")}
        rows.append(row)
        if not o.get("verdict"):
            no_verdict.append(s)
        elif o["verdict"] == "none":
            read_none.append(s)
    out["E2"] = {"major_moves": len(major), "with_verdict": len(major) - len(no_verdict), "no_verdict": no_verdict,
                 "by_verdict": dict(Counter(r["verdict"] or "no verdict" for r in rows)),
                 "read_as_none": read_none, "read_as_none_unreviewed": [s for s in read_none if ("E2", s) not in rev], "rows": rows}

    # ---- E3 open offers
    store = M.load_filings(today, days)
    oo = defaultdict(list)
    for r in store:
        if r["category"] in AZ.OPEN_OFFER_CATEGORIES and r["symbol"] in cos:
            oo[r["symbol"]].append(r["date"])
    bad = []
    for s in sorted(oo):
        v = (cos[s].get("ownership") or {}).get("verdict", "")
        if v not in AZ.REPORT_OWNERSHIP + ("same_owner_different_vehicle",):
            bad.append({"symbol": s, "verdict": v or "no verdict", "what": (cos[s].get("ownership") or {}).get("what_happened", ""),
                        "reviewed": rev.get(("E3", s), "")})
    out["E3"] = {"companies_with_open_offer_filing": len(oo), "read_as_ownership_change": len(oo) - len(bad), "others": bad,
                 "unreviewed": [b["symbol"] for b in bad if not b["reviewed"]]}

    # ---- E4 rosters
    miss, n_rost, n_changed = [], 0, 0
    for s, c in cos.items():
        text = M.call_text(s)
        if not text:
            continue
        n_rost += 1
        for rc in M.roster_changes(s, today, text=text, company=c.get("company", "")):
            n_changed += 1
            group = "CFO" if rc["seat"] == "CFO" else "CEO/MD"
            if group not in scope:
                n_changed -= 1
                continue
            if group in seat_groups.get(s, set()):
                continue
            dropped = [ch for ch in seat_any.get(s, []) if ch.get("dropped") and ch["group"] == group]
            miss.append({"symbol": s, "seat": rc["seat"], "before": rc["before"], "after": rc["after"],
                         "from_call": rc["from_call"], "to_call": rc["to_call"],
                         "skill": ("dropped: " + dropped[0]["dropped"]) if dropped else (
                             "judge read, no change" if AZ.J.ok(c.get("seat_judge")) else "not a candidate"),
                         "reviewed": rev.get(("E4", s), "")})
    out["E4"] = {"companies_with_transcripts": n_rost, "seats_whose_roster_changed": n_changed,
                 "reported_by_skill": n_changed - len(miss), "not_reported": miss,
                 "unreviewed": [m["symbol"] for m in miss if not m["reviewed"]]}

    # ---- E5 headlines
    heads = defaultdict(lambda: defaultdict(list))
    for r in store:
        g = seat_of_headline(r["headline"])
        if g and r["symbol"] in cos:
            heads[r["symbol"]][g].append(r)
    for r in idx:                                   # also the filings that gave no text
        if r.get("read_status") != "read":
            g = seat_of_headline(r["headline"])
            if g:
                heads[r["symbol"]][g].append(r)
    hmiss, n_head = [], 0
    for s, gs in heads.items():
        for g, rs in gs.items():
            if g not in scope:
                continue
            n_head += 1
            if g in seat_groups.get(s, set()):
                continue
            dropped = [ch for ch in seat_any.get(s, []) if ch.get("dropped")]
            hmiss.append({"symbol": s, "group": g, "headline": rs[0]["headline"][:200], "date": rs[0]["date"],
                          "attachment": rs[0].get("attachment", ""),
                          "skill": ("; ".join(sorted({f"{ch['seat']}: {ch['dropped']}" for ch in dropped}))[:260] if dropped else (
                              "judge read, no change" if AZ.J.ok(cos[s].get("seat_judge")) else "not a candidate")),
                          "reviewed": rev.get(("E5", s), "")})
    out["E5"] = {"company_seats_named_in_headlines": n_head, "reported_by_skill": n_head - len(hmiss), "not_reported": hmiss,
                 "unreviewed": [m["symbol"] for m in hmiss if not m["reviewed"]]}

    # ---- E6 unreadable
    blind = [r for r in idx if (r.get("read_status") or "").startswith(("no-text", "failed", "skipped", "no-attachment"))
             and r["category"] != "Disclosure under SEBI Takeover Regulations"]
    out["E6"] = {"management_filings_without_text": len(blind), "companies": len({r["symbol"] for r in blind}),
                 "with_a_seat_in_the_headline": sum(1 for r in blind if seat_of_headline(r["headline"])),
                 "rows": [{k: r[k] for k in ("date", "symbol", "category", "headline", "read_status", "attachment")} for r in blind][:400]}

    # ---- E7 labelled set
    if LABELS.exists():
        with open(LABELS, newline="") as fh:
            labels = list(csv.DictReader(fh))
        by_id = {r["ann_id"]: r for r in store}
        tp = fp = fn = tn = 0
        ctp = cfp = cfn = ctn = 0
        wrong = []
        for lab in labels:
            want = lab["is_seat_change"].strip().lower() in ("1", "yes", "true", "y")
            r = by_id.get(lab["ann_id"])
            got = bool(r and M.scan_filing(r)["kmp_flags"])
            tp += want and got
            fp += (not want) and got
            fn += want and not got
            tn += (not want) and not got
            if want and not got:
                wrong.append({"ann_id": lab["ann_id"], "symbol": lab["symbol"], "kind": "mechanical miss", "note": lab.get("note", "")})
            g = lab.get("group", "").strip()
            if g and g not in scope:
                continue                              # a CFO change: read, not in the report's scope
            final = g in seat_groups.get(lab["symbol"], set()) if g else bool(seat_groups.get(lab["symbol"]))
            ctp += want and final
            cfn += want and not final
            if want and not final:
                wrong.append({"ann_id": lab["ann_id"], "symbol": lab["symbol"], "kind": "final miss", "note": lab.get("note", "")})
        pr = lambda a, b: round(100 * a / (a + b), 1) if (a + b) else None          # noqa: E731
        out["E7"] = {"labelled": len(labels), "mechanical": {"tp": tp, "fp": fp, "fn": fn, "tn": tn, "recall": pr(tp, fn), "precision": pr(tp, fp)},
                     "final_list": {"changes_labelled": ctp + cfn, "found": ctp, "missed": cfn, "recall": pr(ctp, cfn)}, "wrong": wrong}
    else:
        out["E7"] = {"labelled": 0}

    # ---- E8 quotes
    seat_kept = [(s, ch) for s, c in cos.items() for ch in AZ.seats_in_scope(c)]
    own_kept = [(s, c["ownership"]) for s, c in cos.items() if AZ.own_in_scope(c)]
    buyers = [(s, o.get("buyer") or {}) for s, o in own_kept]
    sv = sum(1 for _, ch in seat_kept if ch.get("verified"))
    ov = sum(1 for _, o in own_kept if o.get("verified"))
    out["E8"] = {"seat_changes": len(seat_kept), "seat_verified": sv, "ownership": len(own_kept), "ownership_verified": ov,
                 "verified_pct": round(100 * (sv + ov) / max(1, len(seat_kept) + len(own_kept)), 1),
                 "unverified": [{"symbol": s, "seat": ch["seat"], "checks": ch.get("checks"), "quote": ch.get("quote", "")[:160]}
                                for s, ch in seat_kept if not ch.get("verified")][:60]
                               + [{"symbol": s, "seat": "ownership", "checks": o.get("checks"), "quote": o.get("quote", "")[:160]}
                                  for s, o in own_kept if not o.get("verified")][:40],
                 "buyers_profiled": sum(1 for _, b in buyers if b.get("status") in ("judged", "cached")),
                 "buyers_quote_verified": sum(1 for _, b in buyers if b.get("verified")),
                 "judge_failures": sorted(s for s, c in cos.items()
                                          if str((c.get("seat_judge") or {}).get("status", "")).startswith("judge failed")
                                          or str((c.get("own_judge") or {}).get("status", "")).startswith("judge failed")
                                          or str(((c.get("ownership") or {}).get("buyer") or {}).get("status", "")).startswith("judge failed"))}
    # ---- E9 the ownership timelines against the exchange's register
    tl = []
    for s, o in own_kept:
        st = o.get("structure") or {}
        steps = st.get("timeline") or []
        mv = cos[s]["own"].get("shareholding") or {}
        said = next((AZ._pct_of(r.get("promoter_group_holds")) for r in reversed(steps)
                     if AZ._pct_of(r.get("promoter_group_holds")) is not None and r["date"] <= (mv.get("latest") or ["9999"])[0]), None)
        reg = mv["latest"][1] if mv.get("latest") else None
        gap = round(abs(said - reg), 2) if said is not None and reg is not None else None
        tl.append({"symbol": s, "read": st.get("status") in ("judged", "cached"), "legs": len(st.get("legs") or []), "steps": len(steps),
                   "shown": len(AZ.key_steps(steps)), "exchange_rows": len(o.get("exchange_events") or []),
                   "documents_say": said, "register_says": reg, "gap": gap, "reviewed": rev.get(("E9", s), "")})
    out["E9"] = {"timelines": len(tl), "read": sum(1 for x in tl if x["read"]), "with_steps": sum(1 for x in tl if x["steps"] >= 3),
                 "agree_with_register": sum(1 for x in tl if x["gap"] is not None and x["gap"] <= 2),
                 "differ": [x for x in tl if x["gap"] is not None and x["gap"] > 2], "rows": tl}
    # ---- E10 listed and trading: the report against the exchange's price files, and the filings' own delisting language
    reported = sorted(s for s, c in cos.items() if AZ.own_in_scope(c) or AZ.seats_in_scope(c))
    not_trading = [s for s in reported if (cos[s].get("listing") or {}).get("known") and not cos[s]["listing"].get("trading")]
    unknown = [s for s in reported if not (cos[s].get("listing") or {}).get("known")]
    left = [{"symbol": s, "company": c.get("company", ""), "why": AZ.left_out(c)} for s, c in sorted(cos.items()) if AZ.left_out(c)
            and ((c.get("ownership") or {}).get("verdict") in AZ.REPORT_OWNERSHIP
                 or any(not ch.get("dropped") and ch.get("group") in scope for ch in c.get("seat_changes", [])))]
    own_syms = {s for s, c in cos.items() if (c.get("ownership") or {}).get("verdict") in AZ.REPORT_OWNERSHIP}
    said = defaultdict(list)                              # filings of those companies that speak of delisting
    for r in M.load_filings(today, days + AZ.LEAD_DAYS):
        if r["symbol"] not in own_syms:
            continue
        try:
            text = Path(r["text_path"]).read_text(errors="replace")
        except OSError:
            continue
        m = DELIST_RX.search(r["headline"] + "\n" + text)
        if m:
            said[r["symbol"]].append({"date": r["date"], "ann_id": r["ann_id"],
                                      "passage": " ".join((r["headline"] + "\n" + text)[max(0, m.start() - 110):m.end() + 130].split())})
    delist = [{"symbol": s, "filings": len(v), "first": min(x["date"] for x in v), "passage": sorted(v, key=lambda x: x["date"])[-1]["passage"],
               "read_as": (cos[s].get("ownership") or {}).get("listing_after", "") or "not stated",
               "in_report": bool(AZ.own_in_scope(cos[s])), "reviewed": rev.get(("E10", s), "")} for s, v in sorted(said.items())]
    lst = next(((c.get("listing") or {}) for c in cos.values() if (c.get("listing") or {}).get("known")), {})
    out["E10"] = {"price_files_to": lst.get("as_of", ""), "sessions": lst.get("sessions", 0), "reported_companies": len(reported),
                  "reported_trading": len(reported) - len(not_trading) - len(unknown), "reported_not_trading": not_trading,
                  "listing_unknown": len(unknown), "left_out": left, "delisting_language": delist,
                  "unreviewed": [x["symbol"] for x in delist if x["in_report"] and x["read_as"] != "stays listed" and not x["reviewed"]]}
    # ---- E11 final holdings and the route of acquisition, against the register and the filing categories
    fin = []
    for s, o in own_kept:
        f = o.get("final") or {}
        mv = cos[s]["own"].get("shareholding") or {}
        reg = mv["latest"][1] if mv.get("latest") else None
        inc, sty, outg = ((f.get(k) or {}).get("pct") for k in ("incoming", "staying", "outgoing"))
        # what the promoter group should come to once it is done: the arriving and the staying promoters together
        parts = [v for v, xs in ((inc, o.get("arriving")), (sty, o.get("staying"))) if xs]
        total = round(sum(parts), 2) if parts and all(v is not None for v in parts) else None
        done = o.get("status") != "in progress"
        gap = round(abs(total - reg), 2) if done and total is not None and reg is not None else None
        routes = o.get("routes") or []
        fin.append({"symbol": s, "status": o.get("status", ""), "outgoing": outg if o.get("leaving") else "n/a", "incoming": inc if o.get("arriving") else "n/a",
                    "staying": sty if o.get("staying") else "n/a", "new_promoter_group": total, "register": reg, "register_date": (mv.get("latest") or [""])[0], "gap": gap,
                    "in_record": (o.get("checks") or {}).get("final_holdings_in_record"),
                    "routes": " + ".join(AZ.ROUTE_NAME[r] for r in routes), "says_open_offer": AZ.ROUTES[1] in routes, "open_offer_filing": s in oo,
                    "reviewed": rev.get(("E11", s), "")})
    need = [x for x in fin if x["outgoing"] is None or x["incoming"] is None]
    out["E11"] = {"changes": len(fin), "both_sides_stated": len(fin) - len(need), "not_stated": [x["symbol"] for x in need],
                  "figure_not_in_record": [x["symbol"] for x in fin if x["in_record"] is False],
                  "route_stated": sum(1 for x in fin if x["routes"]), "no_route": [x["symbol"] for x in fin if not x["routes"]],
                  "agree_with_register": sum(1 for x in fin if x["gap"] is not None and x["gap"] <= 2),
                  "differ_from_register": [x["symbol"] for x in fin if x["gap"] is not None and x["gap"] > 2],
                  "open_offer_mismatch": [x["symbol"] for x in fin if x["says_open_offer"] != x["open_offer_filing"]], "rows": fin}
    out["E11"]["unreviewed"] = sorted({s for k in ("not_stated", "figure_not_in_record", "no_route", "differ_from_register", "open_offer_mismatch")
                                       for s in out["E11"][k] if ("E11", s) not in rev})
    # ---- E12 the share prices beside the timelines, against a second source (the Yahoo daily file of the volume skill)
    second: dict[tuple[str, str], float] = {}
    if SECOND_PRICES.exists():
        with open(SECOND_PRICES, newline="") as fh:
            want = {s for s, _ in own_kept}
            for r in csv.DictReader(fh):
                if r["symbol"] in want and r.get("close"):
                    try:
                        second[(r["symbol"], r["date"])] = float(r["close"])
                    except ValueError:
                        pass
    pr, seen_px = [], set()
    n_rows = n_priced = n_future = 0
    last_file = AZ.T.latest_trading_day(dt.date.today())
    for s, _ in own_kept:
        for r in AZ.timeline_rows(cos[s], full=True):
            n_rows += 1
            px = r.get("px") or {}
            if not px:
                n_future += bool(last_file and r["date"] > last_file.isoformat())
                continue
            n_priced += 1
            other = second.get((s, px["session"]))
            if other and (s, px["session"]) not in seen_px:
                seen_px.add((s, px["session"]))
                pr.append({"symbol": s, "session": px["session"], "close": px["close"], "second_source": other,
                           "gap_pct": round(100 * abs(px["close"] / other - 1), 2), "reviewed": rev.get(("E12", s), "")})
    out["E12"] = {"timeline_rows": n_rows, "priced": n_priced, "future_dates": n_future, "no_price": n_rows - n_priced - n_future,
                  "compared": len(pr), "agree": sum(1 for x in pr if x["gap_pct"] <= 1), "differ": [x for x in pr if x["gap_pct"] > 1],
                  "second_source": SECOND_PRICES.name if second else ""}
    # every split and bonus the moves and returns allow for, against what the share did on its ex-date
    acts = [{"symbol": s, **a} for s, _ in own_kept for a in AZ.T.check_actions(s, start)]
    out["E12"]["actions"] = len(acts)
    out["E12"]["actions_borne_out"] = sum(1 for a in acts if a["agrees"])
    out["E12"]["actions_not_borne_out"] = [a for a in acts if a["agrees"] is False]
    got = [AZ.returns_of(cos[s]) for s, _ in own_kept]
    out["E12"]["returns"] = {"changes": len(got), "with_both_prices": sum(1 for r in got if r), "with_cagr": sum(1 for r in got if r and r.get("cagr_pct") is not None)}
    out["E12"]["unreviewed"] = sorted({x["symbol"] for x in out["E12"]["differ"] if not x["reviewed"]}
                                      | {a["symbol"] for a in out["E12"]["actions_not_borne_out"] if ("E12", a["symbol"]) not in rev})
    out["hard_failures"] = ([f"E2: {len(no_verdict)} major promoter moves without a verdict"] if no_verdict else []) \
        + ([f"E8: only {out['E8']['verified_pct']}% of reported changes verified"] if out["E8"]["verified_pct"] < 90 else []) \
        + ([f"E8: {len(out['E8']['judge_failures'])} judge failures"] if out["E8"]["judge_failures"] else []) \
        + ([f"E1: {len(out['E1']['unread'])}+ filings never attempted"] if out["E1"]["unread"] else []) \
        + ([f"E10: {len(not_trading)} reported companies are not trading"] if not_trading else [])
    return out


def render(ev: dict) -> str:
    A = ["# Management change — evaluation", "",
         f"*Run {ev['run_date']} · window {ev['window'][0]} → {ev['window'][1]}.* Each check compares the skill's list with something "
         f"its own detector did not decide. An exception a person has read and explained (`evals/reviewed_exceptions.csv`) is shown with the note.", "",
         "| Check | Result |", "|---|---|"]
    e = ev
    A += [f"| E1 Coverage — management / takeover filings read | {e['E1']['by_status'].get('read', 0):,} of {e['E1']['filings']:,} ({e['E1']['read_pct']}%) |",
          f"| E2 Ownership vs NSE shareholding register | {e['E2']['major_moves']} major promoter moves; {e['E2']['with_verdict']} carry a verdict; "
          f"{len(e['E2']['read_as_none'])} read as no change ({len(e['E2']['read_as_none_unreviewed'])} not yet reviewed) |",
          f"| E3 Open-offer filings | {e['E3']['companies_with_open_offer_filing']} companies; {e['E3']['read_as_ownership_change']} read as a change in the promoters (or the same owner changing vehicle); "
          f"{len(e['E3']['unreviewed'])} others not yet reviewed |",
          f"| E4 Call rosters | {e['E4']['seats_whose_roster_changed']} seats whose listed holder changed; {e['E4']['reported_by_skill']} reported; "
          f"{len(e['E4']['not_reported'])} not ({len(e['E4']['unreviewed'])} not yet reviewed) |",
          f"| E5 Headlines naming a CEO / MD / CFO | {e['E5']['company_seats_named_in_headlines']} company-seats; {e['E5']['reported_by_skill']} reported; "
          f"{len(e['E5']['not_reported'])} not ({len(e['E5']['unreviewed'])} not yet reviewed) |",
          f"| E6 Management filings whose PDF gave no text | {e['E6']['management_filings_without_text']} at {e['E6']['companies']} companies; "
          f"{e['E6']['with_a_seat_in_the_headline']} name a seat in the headline (covered by E5) |"]
    if e["E7"].get("labelled"):
        m, f = e["E7"]["mechanical"], e["E7"]["final_list"]
        A += [f"| E7 Hand-labelled filings ({e['E7']['labelled']}) | mechanical flag: recall {m['recall']}%, precision {m['precision']}% "
              f"(tp {m['tp']}, fp {m['fp']}, fn {m['fn']}, tn {m['tn']}); final list: {f['found']} of {f['changes_labelled']} labelled changes found |"]
    A += [f"| E8 Names and quotes found in the documents | {e['E8']['seat_verified']} of {e['E8']['seat_changes']} MD / CEO changes, "
          f"{e['E8']['ownership_verified']} of {e['E8']['ownership']} ownership changes ({e['E8']['verified_pct']}%); "
          f"{e['E8'].get('buyers_profiled', 0)} incoming owners profiled, {e['E8'].get('buyers_quote_verified', 0)} with the quote matched; "
          f"{len(e['E8']['judge_failures'])} judge failures |", ""]
    if e.get("E9"):
        n = e["E9"]
        A.insert(len(A) - 1, f"| E9 Ownership timelines vs NSE's register | {n['read']} of {n['timelines']} read step by step; {n['with_steps']} with three or more dated steps; "
                             f"the last promoter holding the documents state agrees with the register (within two points) at {n['agree_with_register']}, "
                             f"differs at {len(n['differ'])} |")
    if e.get("E10"):
        n = e["E10"]
        A.insert(len(A) - 1, f"| E10 Listed and trading | " + (f"{n['reported_trading']} of {n['reported_companies']} reported companies traded on NSE in the "
                             f"{n['sessions']} sessions to {n['price_files_to']}" if n["price_files_to"] else "no price files on hand — not checked")
                             + f"; {len(n['left_out'])} left out of the report as not listed; {len(n['delisting_language'])} companies with an ownership change "
                             f"have a filing that speaks of delisting ({len(n['unreviewed'])} not yet reviewed) |")
    if e.get("E11"):
        n = e["E11"]
        A.insert(len(A) - 1, f"| E11 Final holdings and the route of acquisition | {n['both_sides_stated']} of {n['changes']} ownership changes state the final holding of every side; "
                             f"{n['route_stated']} state the route; the new promoter group agrees with NSE's register (within two points) at {n['agree_with_register']}, "
                             f"differs at {len(n['differ_from_register'])}; a route of 'open offer' and an open-offer filing disagree at {len(n['open_offer_mismatch'])}; "
                             f"{len(n['unreviewed'])} companies not yet reviewed |")
    if e.get("E12"):
        n = e["E12"]
        A.insert(len(A) - 1, f"| E12 Share prices beside the timelines | {n['priced']} of {n['timeline_rows']} dated steps carry a price "
                             f"({n['future_dates']} are dates after the last price file, {n['no_price']} others have none); "
                             + (f"{n['compared']} session closes compared with a second source ({n['second_source']}): {n['agree']} agree within 1%, "
                                f"{len(n['differ'])} differ" if n["compared"] else "no second source to compare with")
                             + f"; {n.get('actions_borne_out', 0)} of {n.get('actions', 0)} splits and bonuses borne out by the price on the ex-date; "
                             f"{n.get('returns', {}).get('with_both_prices', 0)} of {n.get('returns', {}).get('changes', 0)} changes have the announcement and "
                             f"present price ({len(n['unreviewed'])} companies not yet reviewed) |")
    A += ["**Hard failures:** " + ("; ".join(e["hard_failures"]) if e["hard_failures"] else "none."), ""]

    A += ["## E1 — coverage by category", "", "| Category | Read | No text | Failed | Skipped (size) | Other |", "|---|---:|---:|---:|---:|---:|"]
    for c, v in e["E1"]["by_category"].items():
        other = sum(n for k, n in v.items() if k not in ("read", "no-text", "failed", "skipped"))
        A.append(f"| {c} | {v.get('read', 0)} | {v.get('no-text', 0)} | {v.get('failed', 0)} | {v.get('skipped', 0)} | {other} |")

    A += ["", "## E2 — every major move in the promoter holding", "",
          "| Company | Promoter holding | Change | Crossed | Verdict | What the skill read | Reviewed |", "|---|---|---:|---|---|---|---|"]
    for r in e["E2"]["rows"]:
        A.append(f"| **{r['symbol']}** | {r['base'][1]}% ({r['base'][0]}) → {r['latest'][1]}% ({r['latest'][0]}) | {r['change']:+.2f} | "
                 f"{', '.join(r['crossed']) or '—'} | {r['verdict'] or '**NO VERDICT**'} | {AZ._short(r['what'], 170)} | {r['reviewed'] or '—'} |")

    A += ["", "## E3 — open-offer filings not read as a change of control", ""]
    if e["E3"]["others"]:
        A += ["| Company | Verdict | What the skill read | Reviewed |", "|---|---|---|---|"]
        A += [f"| **{b['symbol']}** | {b['verdict']} | {AZ._short(b['what'], 200)} | {b['reviewed'] or '—'} |" for b in e["E3"]["others"]]
    else:
        A += ["None."]

    A += ["", "## E4 — a seat whose holder differs between the calls, not reported", ""]
    if e["E4"]["not_reported"]:
        A += ["| Company | Seat | Earlier call lists | Later call lists | Calls | The skill | Reviewed |", "|---|---|---|---|---|---|---|"]
        A += [f"| **{m['symbol']}** | {m['seat']} | {', '.join(m['before'])} | {', '.join(m['after'])} | {m['from_call']} → {m['to_call']} | {m['skill']} | {m['reviewed'] or '—'} |"
              for m in e["E4"]["not_reported"]]
    else:
        A += ["None."]

    A += ["", "## E5 — a headline names a seat, no change reported", ""]
    if e["E5"]["not_reported"]:
        A += ["| Company | Seat | Date | Headline | The skill | Reviewed |", "|---|---|---|---|---|---|"]
        A += [f"| **{m['symbol']}** | {m['group']} | {m['date']} | [{AZ._short(m['headline'], 120)}]({m['attachment']}) | {AZ._short(m['skill'], 150)} | {m['reviewed'] or '—'} |"
              for m in e["E5"]["not_reported"]]
    else:
        A += ["None."]

    A += ["", "## E8 — reported changes whose name or quote was not matched", ""]
    if e["E8"]["unverified"]:
        A += ["| Company | Seat | Names in documents | Quote in documents | Quote |", "|---|---|---|---|---|"]
        for u in e["E8"]["unverified"]:
            ck = u.get("checks") or {}
            A.append(f"| **{u['symbol']}** | {u['seat']} | {ck.get('names_in_documents', ck.get('names_in_record'))} | {ck.get('quote_in_documents')} | {AZ._short(u['quote'], 140)} |")
    else:
        A += ["None."]
    if e.get("E9"):
        A += ["", "## E9 — the ownership timelines", "",
              "The reading is shown the register's quarter-end figures, so agreement here confirms that each timeline arrives at the exchange's "
              "end point; it is not an independent proof of every step. The steps themselves carry their source filing.", "",
              "| Company | Legs | Dated steps read | Shown in the report | Exchange rows | Last promoter holding in the documents | NSE register (latest) | Gap | Reviewed |",
              "|---|---:|---:|---:|---:|---:|---:|---:|---|"]
        for x in e["E9"]["rows"]:
            f = lambda v: "—" if v is None else f"{v:g}%"                 # noqa: E731
            A.append(f"| **{x['symbol']}** | {x['legs']} | {x['steps']} | {x['shown']} | {x['exchange_rows']} | {f(x['documents_say'])} | {f(x['register_says'])} | "
                     f"{'—' if x['gap'] is None else x['gap']} | {x['reviewed'] or '—'} |")
    if e.get("E10"):
        n = e["E10"]
        A += ["", "## E10 — listed and trading", "",
              "The report lists only companies still listed and trading. The test is the exchange's own daily price files — a share with no trade in the "
              "last sessions (under its own symbol or the one its ISIN carries now) is left out — and the ownership documents, when the change itself "
              "takes the company off the exchange. Below, independently of that reading, every company with an ownership change whose filings speak of "
              "delisting: the passage is very often about ANOTHER company (a parent in insolvency, a subsidiary), which is why each is read.", ""]
        A += ["**Left out of the report:** " + ("; ".join(f"{x['symbol']} — {x['why']}" for x in n["left_out"]) if n["left_out"] else "none."), ""]
        if n["delisting_language"]:
            A += ["| Company | Filings | Read as | In the report | Latest passage | Reviewed |", "|---|---:|---|---|---|---|"]
            A += [f"| **{x['symbol']}** | {x['filings']} | {x['read_as']} | {'yes' if x['in_report'] else 'no'} | {x['passage'].replace('|', '/')} | {x['reviewed'] or '—'} |"
                  for x in n["delisting_language"]]
        else:
            A += ["No filing of a company with an ownership change speaks of delisting."]
    if e.get("E11"):
        A += ["", "## E11 — final holdings and the route of acquisition", "",
              "Each ownership change states what the outgoing and the new promoter hold at the end and how the stake was acquired. Checked here against "
              "two things the reading did not decide: NSE's shareholding register (the arriving and staying promoters together should come to the "
              "promoter-and-group figure of the latest quarter, once the change is completed) and the exchange's filing categories (a route of "
              "'open offer' should have an open-offer filing, and the reverse). A gap is expected where the latest quarter on file ends before completion.", "",
              "| Company | Status | Outgoing — final | New promoter — final | Staying — final | New promoter group | NSE register (quarter) | Gap | Figure in the record | Route | Open-offer filing | Reviewed |",
              "|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|"]
        f = lambda v: "not stated" if v is None else ("—" if v == "n/a" else f"{v:g}%")                 # noqa: E731
        for x in e["E11"]["rows"]:
            A.append(f"| **{x['symbol']}** | {x['status']} | {f(x['outgoing'])} | {f(x['incoming'])} | {f(x['staying'])} | {'—' if x['new_promoter_group'] is None else f(x['new_promoter_group'])} | "
                     f"{'—' if x['register'] is None else str(x['register']) + '% (' + x['register_date'] + ')'} | {'—' if x['gap'] is None else x['gap']} | "
                     f"{ {True: 'yes', False: '**no**', None: '—'}[x['in_record']] } | {x['routes'] or '**not stated**'} | "
                     f"{'yes' if x['open_offer_filing'] else 'no'}{' ≠ route' if x['says_open_offer'] != x['open_offer_filing'] else ''} | {x['reviewed'] or '—'} |")
    if e.get("E12"):
        n = e["E12"]
        A += ["", "## E12 — the share prices beside the timelines", "",
              "The price beside each step is the NSE close from the exchange's own daily price file, read under the symbol the company carried on "
              "that day. It is compared here with a second, independent source where that source has the same session — Yahoo's daily bars, "
              "fetched for the volume skill. A difference usually means a split or bonus after the second source was fetched (it restates "
              "earlier prices; the exchange file does not).", ""]
        if n["differ"]:
            A += ["| Company | Session | NSE close | Second source | Gap | Reviewed |", "|---|---|---:|---:|---:|---|"]
            A += [f"| **{x['symbol']}** | {x['session']} | {x['close']:,.2f} | {x['second_source']:,.2f} | {x['gap_pct']}% | {x['reviewed'] or '—'} |" for x in n["differ"]]
        else:
            A += ["No session differs by more than 1%." if n["compared"] else "Nothing to compare."]
        if n.get("actions_not_borne_out"):
            A += ["", "Splits and bonuses the price on the ex-date does not bear out (a return worked across one of these is suspect):", "",
                  "| Company | Ex-date | Action | Expected price ratio | Observed |", "|---|---|---|---:|---:|"]
            A += [f"| **{a['symbol']}** | {a['ex']} | {'; '.join(a['purposes'])} | {a['expected']} | {a['observed']} |" for a in n["actions_not_borne_out"]]
    if e["E7"].get("wrong"):
        A += ["", "## E7 — labelled changes missed", "", "| Filing | Company | Kind | Note |", "|---|---|---|---|"]
        A += [f"| {w['ann_id']} | {w['symbol']} | {w['kind']} | {w['note']} |" for w in e["E7"]["wrong"]]
    return "\n".join(A) + "\n"


def history(base: Path) -> int:
    """The ownership checks of every year of a multi-year run, in one page
    (`PROMOTER_CHANGE_<n>Y_EVAL.md`); each year's own evaluation is written
    beside its run. Returns the number of hard failures."""
    home = AZ.OUT_DIR
    rows, hard = [], 0
    try:
        for d in sorted((p for p in base.glob("year_to_*") if (p / "management_change_latest.json").exists()), reverse=True):
            AZ.set_out_dir(d)
            ev = evaluate(json.loads(AZ.LATEST.read_text()))
            # the seat is not read in a multi-year run: its checks do not apply
            ev["hard_failures"] = [h for h in ev["hard_failures"] if not h.startswith("E1")]
            (d / "MANAGEMENT_CHANGE_EVAL.md").write_text(render(ev))
            (d / "_eval.json").write_text(json.dumps(ev, indent=1, default=str))
            rows.append(ev)
            hard += len(ev["hard_failures"])
    finally:
        AZ.set_out_dir(home)
    A = [f"# Promoter change over {len(rows)} years — evaluation", "",
         "Each year of the multi-year run is checked like the one-year run, on the ownership side: against NSE's shareholding register, the "
         "open-offer filings, the documents themselves, and the price files. The MD / CEO checks (E4, E5, E7) do not apply — the seat is not "
         "read in this run. Each year's full evaluation is in its own folder (`year_to_<date>/MANAGEMENT_CHANGE_EVAL.md`).", "",
         "| Year read | E2 major promoter moves in the register: with a verdict | E3 companies with an open-offer filing: read as a change | "
         "E8 ownership changes with names and quotes found | E9 timelines read; agree with the register | "
         "E10 reported and trading | E11 both sides' final holding stated; route stated; group agrees with register | E12 timeline steps priced | Hard failures |",
         "|---|---|---|---|---|---|---|---|---|"]
    todo = []
    for e in rows:
        w = f"{e['window'][0]} → {e['window'][1]}"
        A.append(f"| {w} | {e['E2']['with_verdict']} of {e['E2']['major_moves']} ({len(e['E2']['read_as_none'])} read as no change) | "
                 f"{e['E3']['read_as_ownership_change']} of {e['E3']['companies_with_open_offer_filing']} | "
                 f"{e['E8']['ownership_verified']} of {e['E8']['ownership']} | {e['E9']['read']} of {e['E9']['timelines']}; {e['E9']['agree_with_register']} agree, "
                 f"{len(e['E9']['differ'])} differ | {e['E10']['reported_trading']} of {e['E10']['reported_companies']} | "
                 f"{e['E11']['both_sides_stated']} of {e['E11']['changes']}; {e['E11']['route_stated']}; {e['E11']['agree_with_register']} agree, "
                 f"{len(e['E11']['differ_from_register'])} differ | {e['E12']['priced']} of {e['E12']['timeline_rows']} | "
                 f"{'; '.join(e['hard_failures']) or 'none'} |")
        for chk, syms in (("E2 read as no change", e["E2"]["read_as_none_unreviewed"]), ("E3 open-offer filing not read as a change", e["E3"]["unreviewed"]),
                          ("E9 timeline differs from the register", [x["symbol"] for x in e["E9"]["differ"] if not x.get("reviewed")]),
                          ("E10 filing speaks of delisting", e["E10"]["unreviewed"]), ("E11 final holding or route", e["E11"]["unreviewed"]),
                          ("E12 price differs from the second source", e["E12"]["unreviewed"])):
            if syms:
                todo.append(f"| {w} | {chk} | {', '.join(sorted(syms))} |")
    A += ["", "## Listed for a person to read", ""]
    A += (["| Year read | Check | Companies |", "|---|---|---|"] + todo) if todo else ["Nothing is waiting for review."]
    (base / f"PROMOTER_CHANGE_{len(rows)}Y_EVAL.md").write_text("\n".join(A) + "\n")
    print(json.dumps({"years": len(rows), "hard_failures": hard, "waiting_for_review": len(todo)}))
    return hard


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None)
    ap.add_argument("--history", default=None, help="the folder of a multi-year run (analyze.py history): evaluate every year in it")
    args = ap.parse_args()
    if args.history:
        sys.exit(1 if history(Path(args.history)) else 0)
    if args.out:
        AZ.set_out_dir(Path(args.out))
    record = json.loads(AZ.LATEST.read_text())
    ev = evaluate(record)
    (AZ.OUT_DIR / "MANAGEMENT_CHANGE_EVAL.md").write_text(render(ev))
    (AZ.OUT_DIR / "_eval.json").write_text(json.dumps(ev, indent=1, default=str))
    print(json.dumps({k: (v if k in ("hard_failures",) else None) for k, v in ev.items() if k == "hard_failures"}
                     | {"E1_read_pct": ev["E1"]["read_pct"], "E2_no_verdict": len(ev["E2"]["no_verdict"]),
                        "E2_read_as_none": len(ev["E2"]["read_as_none"]), "E3_others": len(ev["E3"]["others"]),
                        "E4_not_reported": len(ev["E4"]["not_reported"]), "E5_not_reported": len(ev["E5"]["not_reported"]),
                        "E6_no_text": ev["E6"]["management_filings_without_text"], "E8_verified_pct": ev["E8"]["verified_pct"],
                        "E10_left_out": len(ev["E10"]["left_out"]), "E10_unreviewed": len(ev["E10"]["unreviewed"]),
                        "E11_unreviewed": len(ev["E11"]["unreviewed"]),
                        "E12_priced": f"{ev['E12']['priced']}/{ev['E12']['timeline_rows']}", "E12_differ": len(ev["E12"]["differ"])}))
    sys.exit(1 if ev["hard_failures"] else 0)


if __name__ == "__main__":
    main()
