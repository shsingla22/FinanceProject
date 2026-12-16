"""
analyze.py — run the ExportTrendSkill.

  python3 analyze.py run                 every company of the universe
  python3 analyze.py run --only A,B,C    a few companies (testing)
  python3 analyze.py run --quick         no reading model: evidence counts only
  python3 analyze.py render              rebuild the report from the saved run

Four stages, each resumable:
  1. EVIDENCE   every company's stored documents are searched for what
                they say about exports and trade agreements (evidence.py)
  2. READING    the passages are read into a record — what is exported,
                what share of revenue, to where, what management says of
                the agreements — every figure quoted (reader.py)
  3. QUALITY    the AnalystSkill's rating of each company (quality.py)
  4. SCORING    the export and trade-agreement score, and the
                export-trend rating that blends it with quality
                (score.py), then the report (trend_report.py)
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import json
import statistics
import sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import evidence as E        # noqa: E402
import quality as Q         # noqa: E402
import reader as RD         # noqa: E402
import trend_report as RP  # noqa: E402
import score as S           # noqa: E402
import trade_map as TM      # noqa: E402

INDIA = HERE.parent.parent.parent
CONSTITUENTS = INDIA / "NiftyTotalMarket" / "niftytotalmarket_constituents.csv"
OUT = INDIA / "Analysis" / "NiftyTotalMarketAnalysis" / "ExportTrend"


def universe() -> dict[str, dict]:
    with open(CONSTITUENTS, newline="") as fh:
        return {r["nse_symbol"].strip(): {"symbol": r["nse_symbol"].strip(), "company": r["company_name"].strip(),
                                          "industry": (r.get("industry") or "").strip(),
                                          "mcap_rank": int(r["mcap_rank"]) if (r.get("mcap_rank") or "").isdigit() else None}
                for r in csv.DictReader(fh) if r.get("nse_symbol", "").strip()}


def _gather(sym: str) -> dict:
    try:
        return E.gather(sym)
    except Exception as e:                                    # noqa: BLE001
        return {"symbol": sym, "documents": 0, "stores": [], "hits": {}, "export_hits": 0, "trade_hits": 0,
                "passages": [], "trade_passages": [], "stamp": "", "error": str(e)[:120]}


def stage_evidence(symbols: list[str], workers: int, note=print) -> dict[str, dict]:
    note(f"[evidence] searching the documents of {len(symbols)} companies")
    if workers <= 1 or len(symbols) < 8:
        return {s: _gather(s) for s in symbols}
    with ProcessPoolExecutor(max_workers=workers) as pool:
        return dict(zip(symbols, pool.map(_gather, symbols, chunksize=8)))


def stage_reading(uni: dict, ev: dict, tmap: dict, allow_ai: bool, workers: int, runner=None, note=print,
                  memory: bool = True) -> dict[str, dict]:
    routes = {s: E.route(ev[s]) for s in ev}
    counts = {r: sum(1 for v in routes.values() if v == r) for r in ("documents", "memory", "no evidence")}
    note(f"[reading] {counts['documents']} companies read from their documents, {counts['memory']} from memory "
         f"(nothing on file), {counts['no evidence']} with documents that barely mention exports")
    done = [0]

    def one(s):
        if routes[s] == "memory" and not memory:
            return s, {"symbol": s, "route": "memory", "status": "nothing on file yet", "export_hits": 0, "trade_hits": 0}
        rec = RD.read(s, uni[s], ev[s], routes[s], tmap, allow_ai=allow_ai, runner=runner)
        done[0] += 1
        if done[0] % 50 == 0:
            note(f"[reading] {done[0]} of {len(ev)}")
        return s, rec

    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        return dict(pool.map(one, sorted(ev)))


def build(uni: dict, ev: dict, records: dict, qual: dict, tmap: dict) -> dict:
    rated = [q["score"] for q in qual.values() if q.get("score") is not None]
    middle = float(statistics.median(rated)) if rated else 50.0
    rows = []
    for s in sorted(uni):
        rec, q = records[s], qual.get(s) or {"score": None, "grade": "Not rated", "basis": "not rated", "direction": ""}
        sc = S.export_score(rec, tmap)
        rating, assumed = S.rating(sc["score"], q.get("score"), middle)
        rows.append({**uni[s], "record": rec, "export": sc, "quality": q, "rating": rating, "quality_assumed": assumed,
                     "documents": ev[s]["documents"], "stores": ev[s]["stores"]})
    rows.sort(key=lambda r: (-(r["rating"] if r["rating"] is not None else -1), -(r["export"]["score"] or 0), r["symbol"]))
    for i, r in enumerate(rows, 1):
        r["rank"] = i
    return {"made": dt.date.today().isoformat(), "map_as_of": tmap["as_of"], "middle_quality": middle, "rows": rows}


def cmd_run(args, runner=None) -> dict:
    out = Path(args.out) if args.out else OUT
    out.mkdir(parents=True, exist_ok=True)
    note = lambda m: print(m, file=sys.stderr, flush=True)    # noqa: E731
    tmap = TM.load()
    uni = universe()
    if args.only:
        want = [s.strip().upper() for s in args.only.split(",") if s.strip()]
        uni = {s: uni[s] for s in want if s in uni}
    RD.use_own_cache()
    ev = stage_evidence(sorted(uni), args.workers, note)
    records = stage_reading(uni, ev, tmap, allow_ai=not args.quick, workers=args.readers, runner=runner, note=note,
                            memory=not args.no_memory)
    kept_path = out / "_numbers_only_ratings.json"
    kept = json.loads(kept_path.read_text()) if kept_path.exists() else {}
    qual = Q.collect(sorted(uni), kept=kept, workers=args.workers, note=note)
    if not args.only:
        kept_path.write_text(json.dumps({s: q for s, q in qual.items() if q.get("basis") != "full analysis"}, indent=1,
                                        sort_keys=True))
    run = build(uni, ev, records, qual, tmap)
    if not args.only:
        with gzip.open(out / "export_trend_run.json.gz", "wt") as fh:
            json.dump({"run": run, "evidence": {s: {k: v for k, v in e.items() if k != "stamp"} for s, e in ev.items()}}, fh)
    res = RP.write_all(run, ev, tmap, out)
    unread = sum(1 for r in run["rows"] if r["record"].get("status") != "read")
    print(f"wrote {out / 'EXPORT_TREND_REPORT.md'} — {len(run['rows'])} companies, {res['exporters']} with exports, "
          f"{unread} not read")
    return run


def cmd_render(args) -> None:
    out = Path(args.out) if args.out else OUT
    path = out / "export_trend_run.json.gz"
    if not path.exists():
        sys.exit(f"no saved run at {path} — run the skill first")
    with gzip.open(path, "rt") as fh:
        saved = json.load(fh)
    res = RP.write_all(saved["run"], saved["evidence"], TM.load(), out)
    print(f"re-rendered {out / 'EXPORT_TREND_REPORT.md'} — {res['companies']} companies")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--only", default="")
    r.add_argument("--quick", action="store_true", help="no reading model")
    r.add_argument("--workers", type=int, default=6, help="processes searching documents and rating from numbers")
    r.add_argument("--readers", type=int, default=6, help="companies read by the model at once")
    r.add_argument("--out", default=None)
    r.add_argument("--no-memory", action="store_true",
                   help="leave companies with nothing on file unread instead of reading them from the model's memory")
    d = sub.add_parser("render")
    d.add_argument("--out", default=None)
    args = ap.parse_args()
    {"run": cmd_run, "render": cmd_render}[args.cmd](args)


if __name__ == "__main__":
    main()
