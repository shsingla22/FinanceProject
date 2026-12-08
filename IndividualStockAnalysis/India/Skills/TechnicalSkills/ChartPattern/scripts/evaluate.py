"""
evaluate.py — checks of the price data and of the last scan against things
the detector itself did not decide.

  E1 coverage      every company has prices for the trading days on file
  E2 NSE vs BSE    the two exchanges' closes of the same day agree
  E3 actions       every split / bonus / consolidation / demerger applied is
                   borne out by the price on its ex-date; no large overnight
                   move is left without one
  E4 second source the adjusted closes against an independent daily series
                   (Yahoo Finance, fetched for the Darvas skill into
                   VolumeAndPricing/) — this checks the split adjustment
  E5 no lookahead  every breakout found, re-run on the bars as they stood the
                   day before: the same cup, its handle forming, the same pivot
  E6 outcomes      what the breakouts of the year did afterwards — those that
                   pass every core rule against those that do not

  python3 evaluate.py                → CHART_PATTERN_EVAL.md beside the report
Exit code 1 when a hard check fails (E1 gaps, E3 unexplained moves, E5).
"""

from __future__ import annotations

import csv
import json
import statistics as st
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import data as D                                   # noqa: E402
import scan as S                                   # noqa: E402
import market as MK                                # noqa: E402

YAHOO = D.INDIA / "VolumeAndPricing" / "NiftyTotalMarket" / "_all_daily_long.csv"
REVIEWED = HERE.parent / "evals" / "reviewed_exceptions.csv"


def reviewed() -> dict[tuple[str, str], str]:
    """{(check, symbol): note} — exceptions a person has read and explained."""
    if not REVIEWED.exists():
        return {}
    with open(REVIEWED, newline="") as fh:
        return {(r["check"], r["symbol"]): r["note"] for r in csv.DictReader(fh)}


def pct(x: float | None, signed: bool = True) -> str:
    return "—" if x is None else (f"{x * 100:+.1f}%" if signed else f"{x * 100:.1f}%")


def _day_before(job: tuple) -> bool:
    """The same pattern, forming with the same pivot and the same start, on the bars of the day before its breakout.
    Bases of one kind forming under one pivot are listed once (scan.detect_all), naming the others' starts: the
    breakout is found when its start is the one listed or one of those named."""
    sym, key, start, pivot, bo_date, as_of, since = job
    global _MKT_E
    if _MKT_E is None:
        _MKT_E = MK.Market()
    b = D.load(sym, as_of)
    i = b.dates.index(bo_date)
    cut = b.upto(i - 1)
    return any(q.key == key and q.stage == "forming" and q.pivot is not None and abs(q.pivot - pivot) < 0.01
               and (cut.dates[q.lip] == start or start in q.extra.get("nested", []))
               for q in S.detect_all(cut, _MKT_E, since))


_MKT_E = None


def evaluate(record: dict) -> dict:
    FP = D.FP
    cos = {c["symbol"]: c for c in record["companies"]}
    days = [r["date"] for r in FP.read_csv(D.STORE / "_days.csv") if r.get("nse") == "ok"]
    out: dict = {}
    # ---- E1 coverage
    uni = {r["symbol"]: r for r in FP.read_csv(D.STORE / "_universe.csv")}
    gaps, suspended = [], []
    for s, u in uni.items():
        if not u.get("first_day"):
            gaps.append({"symbol": s, "why": "no prices at all"})
            continue
        span = [d for d in days if u["first_day"] <= d <= u["last_day"]]
        have = {r["date"] for r in FP.read_csv(D.STORE / f"{FP.fname(s)}.csv")}
        miss = [d for d in span if d not in have]
        # one or two unbroken runs of trading days are a suspension or a stretch with no trades (a merger, a consolidation, a
        # stock locked at its price band), not lost data; scattered missing days are
        idx = [span.index(d) for d in miss]
        runs = 1 + sum(1 for a, b2 in zip(idx, idx[1:]) if b2 != a + 1) if idx else 0
        if miss and runs <= 2 and u["last_day"] >= days[-1]:
            suspended.append({"symbol": s, "from": miss[0], "to": miss[-1], "days": len(miss), "runs": runs})
        elif len(miss) > 5 or u["last_day"] < days[-1]:
            gaps.append({"symbol": s, "why": f"{len(miss)} trading days missing between {u['first_day']} and {u['last_day']}"
                         + ("" if u["last_day"] >= days[-1] else f"; nothing after {u['last_day']}")})
    late = sum(1 for u in uni.values() if u.get("first_day", "") > days[0])
    out["E1"] = {"companies": len(uni), "trading_days": len(days), "first": days[0], "last": days[-1],
                 "listed_later": late, "gaps": gaps, "suspended": suspended}
    # ---- E2 and E3 from the stored files
    agree = total = 0
    far = []
    unexplained = []
    acts = {(a["symbol"], a["ex_date"]) for a in FP.read_csv(D.STORE / "_corporate_actions.csv") if a.get("factor")}
    for s in uni:
        rows = FP.read_csv(D.STORE / f"{FP.fname(s)}.csv")
        for a, b in zip(rows, rows[1:]):
            c0, o1 = FP._f(a["close"]), FP._f(b["open"]) or FP._f(b["close"])
            if c0 and o1 and not (0.65 <= o1 / c0 <= 1.5) and (s, b["date"]) not in acts:
                unexplained.append({"symbol": s, "date": b["date"], "move": round(o1 / c0, 3)})
        for r in rows:
            n, bse = FP._f(r["close"]), FP._f(r.get("close_bse"))
            if n and bse:
                total += 1
                if abs(bse / n - 1) <= 0.01:
                    agree += 1
                elif abs(bse / n - 1) > 0.05:
                    far.append({"symbol": s, "date": r["date"], "nse": n, "bse": bse})
    out["E2"] = {"pairs": total, "within_1pct": agree, "share": round(agree / max(1, total), 4), "beyond_5pct": far[:25], "beyond_5pct_count": len(far)}
    ca = FP.read_csv(D.STORE / "_corporate_actions.csv")
    out["E3"] = {"actions": len(ca), "applied": sum(1 for a in ca if a.get("factor")),
                 "borne_out": sum(1 for a in ca if a.get("agrees") == "yes"),
                 "approximate": [f"{a['symbol']} {a['ex_date']} {a['purpose']}" for a in ca if "approximate" in a.get("factor_from", "")],
                 "set_aside": [f"{a['symbol']} {a['ex_date']} {a['purpose']} — {a['factor_from']}" for a in ca if a.get("factor_from", "").startswith(("NOT", "no trading", "ex-date after", "before"))],
                 "inferred": [f"{a['symbol']} {a['ex_date']} x{a['factor']}" for a in ca if a.get("factor_from", "").startswith("inferred")],
                 "unexplained_moves": unexplained}
    # ---- E4 a second source: Yahoo's split-adjusted daily closes
    yahoo = defaultdict(dict)
    if YAHOO.exists():
        with open(YAHOO, newline="") as fh:
            for r in csv.DictReader(fh):
                try:
                    yahoo[r["symbol"]][r["date"]] = float(r["close"])
                except (ValueError, KeyError):
                    pass
    # Yahoo adjusts for splits and bonuses it knew of when fetched, and not for demergers: take those out of this store's
    # adjusted price before comparing (a demerger at any time; any action after Yahoo's last day)
    by_sym = defaultdict(list)
    for a in ca:
        if a.get("factor"):
            by_sym[a["symbol"]].append((a["ex_date"], float(a["factor"]), a.get("kind", "")))
    compared = within = 0
    worst = []
    for s in uni:
        if s not in yahoo:
            continue
        b = D.load(s)
        if b is None:
            continue
        fetched = max(yahoo[s])
        def own(d: str) -> float:
            k = 1.0
            for ex, f, kind in by_sym.get(s, []):
                if ex > d and (kind == "demerger" or ex > fetched):
                    k *= f
            return k
        errs = [abs(yahoo[s][d] / (c / own(d)) - 1) for d, c in zip(b.dates, b.c) if d in yahoo[s] and c]
        if not errs:
            continue
        med = st.median(errs)
        compared += 1
        within += med <= 0.01
        if med > 0.01:
            worst.append({"symbol": s, "median_gap": round(med, 4), "days": len(errs)})
    out["E4"] = {"source": YAHOO.name if YAHOO.exists() else "", "fetched_to": max((max(v) for v in yahoo.values()), default=""),
                 "companies_compared": compared, "median_within_1pct": within,
                 "differ": sorted(worst, key=lambda x: -x["median_gap"])[:25], "differ_count": len(worst)}
    # ---- E5 no lookahead: re-run every breakout on the bars of the day before
    jobs = [(s, p["key"], p["start_date"], p["pivot"], p["breakout_date"], record["meta"]["as_of"], record["meta"]["since"])
            for s, c in cos.items() for p in c.get("patterns", []) if p["stage"] == "breakout"]
    import concurrent.futures as cf                                 # noqa: PLC0415
    with cf.ProcessPoolExecutor(max_workers=4) as ex:
        res = list(ex.map(_day_before, jobs, chunksize=16))
    bad = [f"{j[0]} {j[1]} breakout {j[4]} pivot {j[3]}" for j, ok in zip(jobs, res) if not ok]
    by_key = defaultdict(lambda: [0, 0])
    for j, ok in zip(jobs, res):
        by_key[j[1]][0] += 1
        by_key[j[1]][1] += ok
    out["E5"] = {"breakouts": len(jobs), "found_the_day_before": sum(res), "not_found": bad[:40], "not_found_count": len(bad),
                 "by_pattern": {k: {"breakouts": v[0], "found": v[1]} for k, v in by_key.items()}}
    # ---- E6 what the breakouts did afterwards, by pattern
    groups = defaultdict(list)
    for c in cos.values():
        for p in c.get("patterns", []):
            if p["stage"] != "breakout" or p["outcome"]["sessions_since"] < 21:
                continue
            k = "qualifies" if p["qualifies"] else "fails one core rule" if len(p["failed_core"]) == 1 else "fails two or more"
            groups[(p["pattern"], k)].append(p["outcome"])
    out["E6"] = {f"{pat} · {k}": {"breakouts": len(v), "median_now_vs_pivot": round(st.median(x["now_vs_pivot"] for x in v), 4) if v else None,
                                  "share_above_pivot": round(sum(1 for x in v if x["now_vs_pivot"] > 0) / len(v), 3) if v else None,
                                  "share_up_20pct": round(sum(1 for x in v if x["best_close_vs_pivot"] >= 0.2) / len(v), 3) if v else None,
                                  "share_down_8pct": round(sum(1 for x in v if x["worst_close_vs_pivot"] <= -0.08) / len(v), 3) if v else None}
                 for (pat, k), v in sorted(groups.items())}
    rev = reviewed()
    for g in gaps:
        g["reviewed"] = rev.get(("E1", g["symbol"]), "")
    open_gaps = [g for g in gaps if not g["reviewed"]]
    out["hard_failures"] = ([f"E1: {len(open_gaps)} companies with gaps not yet reviewed"] if open_gaps else []) \
        + ([f"E3: {len(unexplained)} large overnight moves with no corporate action"] if unexplained else []) \
        + ([f"E5: {len(bad)} breakouts not found the day before"] if bad else [])
    return out


def render(ev: dict, meta: dict) -> str:
    e1, e2, e3, e4, e5, e6 = (ev[k] for k in ("E1", "E2", "E3", "E4", "E5", "E6"))
    A = ["# Chart patterns — evaluation", "", f"*The scan of {meta['as_of']} and the price store behind it.*", "",
         "| Check | Result |", "|---|---|",
         f"| E1 Coverage | {e1['companies']} companies; {e1['trading_days']} trading days ({e1['first']} → {e1['last']}); "
         f"{e1['listed_later']} listed after the first day; {len(e1.get('suspended', []))} with a suspension or no-trade stretch; {len(e1['gaps'])} with gaps |",
         f"| E2 NSE vs BSE closes | {e2['within_1pct']:,} of {e2['pairs']:,} same-day pairs within 1% ({e2['share'] * 100:.2f}%); "
         f"{e2['beyond_5pct_count']} more than 5% apart |",
         f"| E3 Corporate actions | {e3['actions']} in NSE's files or read from the price; {e3['applied']} applied, {e3['borne_out']} borne out by the "
         f"ex-date's price; {len(e3['approximate'])} demergers at the market's own ratio; {len(e3['inferred'])} read from the price; "
         f"{len(e3['set_aside'])} set aside; {len(e3['unexplained_moves'])} large overnight moves with no action |",
         f"| E4 Second source (Yahoo, fetched to {e4.get('fetched_to', '')}) | {e4['median_within_1pct']} of {e4['companies_compared']} companies' "
         f"adjusted closes within 1% of it (median of the common days; Yahoo does not adjust for demergers or for actions after it was fetched, "
         f"so those are taken out first); {e4['differ_count']} differ |",
         f"| E5 No lookahead | {e5['found_the_day_before']} of {e5['breakouts']} breakouts, every pattern, found forming with the same start and pivot "
         f"on the bars of the day before (" + "; ".join(f"{k.replace('_', ' ')} {v['found']}/{v['breakouts']}" for k, v in e5.get("by_pattern", {}).items()) + ") |",
         "", "**Hard failures:** " + ("; ".join(ev["hard_failures"]) if ev["hard_failures"] else "none."), "",
         "## E6 — what the breakouts of the year did afterwards", "",
         "Every breakout of the year at least a month old, by pattern and by whether it passes every core rule. "
         "Descriptive only — a year of one market is a small sample.", "",
         "| Pattern · breakouts | Count | Median last close vs pivot | Above the pivot today | Rose 20%+ above it | Fell 8%+ below it |",
         "|---|---:|---:|---:|---:|---:|"]
    for k, v in e6.items():
        A.append(f"| {k} | {v['breakouts']} | {pct(v['median_now_vs_pivot'])} | {pct(v['share_above_pivot'], False)} | "
                 f"{pct(v['share_up_20pct'], False)} | {pct(v['share_down_8pct'], False)} |")
    A += ["", "## E3 — corporate actions", ""]
    for title, xs in (("Read from the price (NSE's file silent; BSE showed the same move)", e3["inferred"]),
                      ("Demergers, applied at the ex-date's open over the last close (NSE states no ratio)", e3["approximate"]),
                      ("Set aside", e3["set_aside"]),
                      ("Large overnight moves (beyond 0.65x / 1.5x) with no action", [f"{x['symbol']} {x['date']} x{x['move']}" for x in e3["unexplained_moves"]])):
        A += [f"**{title}:** " + ("; ".join(xs) if xs else "none."), ""]
    if e4["differ"]:
        A += ["## E4 — companies whose adjusted closes differ from the second source", "",
              "Yahoo restates earlier prices for later splits as it learns of them; a difference usually means a split Yahoo had not "
              "applied when it was fetched, or one this store does not know.", "",
              "| Company | Median gap | Days compared | Reviewed |", "|---|---:|---:|---|"]
        rev = reviewed()
        A += [f"| {x['symbol']} | {pct(x['median_gap'], False)} | {x['days']} | {rev.get(('E4', x['symbol']), '—')} |" for x in e4["differ"]]
    if e1.get("suspended"):
        A += ["", "## E1 — suspensions and stretches with no trades (one or two unbroken runs of days, not lost data)", ""] + [
            f"- {x['symbol']}: {x['days']} sessions in {x['runs']} run(s), {x['from']} → {x['to']}" for x in e1["suspended"]]
    if e1["gaps"]:
        A += ["", "## E1 — gaps", ""] + [f"- {g['symbol']}: {g['why']}" + (f" — *reviewed:* {g['reviewed']}" if g.get("reviewed") else "")
                                         for g in e1["gaps"]]
    if e5["not_found"]:
        A += ["", "## E5 — breakouts not found the day before", ""] + [f"- {x}" for x in e5["not_found"]]
    return "\n".join(A) + "\n"


def main() -> None:
    import gzip                                                     # noqa: PLC0415
    with gzip.open(S.OUT / "chart_pattern_latest.json.gz", "rt", encoding="utf-8") as fh:
        record = json.load(fh)
    ev = evaluate(record)
    (S.OUT / "CHART_PATTERN_EVAL.md").write_text(render(ev, record["meta"]))
    (S.OUT / "_eval.json").write_text(json.dumps(ev, indent=1, default=str))
    print(json.dumps({"hard_failures": ev["hard_failures"], "E2_share": ev["E2"]["share"], "E3_unexplained": len(ev["E3"]["unexplained_moves"]),
                      "E4": f"{ev['E4']['median_within_1pct']}/{ev['E4']['companies_compared']}", "E5": f"{ev['E5']['found_the_day_before']}/{ev['E5']['breakouts']}",
                      "E6": ev["E6"]}, indent=1))
    sys.exit(1 if ev["hard_failures"] else 0)


if __name__ == "__main__":
    main()
