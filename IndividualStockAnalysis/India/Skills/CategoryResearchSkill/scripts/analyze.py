"""
analyze.py — run the CategoryResearchSkill.

  python3 analyze.py run "Cyber security"            the whole thing: sweep, identify, every skill, report
  python3 analyze.py run "Cyber security" --quick    no reading model: mechanical placement, numbers-only skills
  python3 analyze.py identify "Cyber security"       the members only (no sibling skill is run)
  python3 analyze.py render "Cyber security"         re-render the report from the saved run
  python3 analyze.py list                            the categories with a definition on file

Options of `run` / `identify`:
  --only SYM,SYM        sweep these companies only
  --include-peripheral  analyse the companies at the category's edge too
  --no-fetch            Darvas reading on the stored price archive, no fetch
  --fresh-scans         re-run ManagementChangeSkill and SpinOffSkill for the members (slow; default reads their latest run)
  --workers N           parallel questions to the reading model (default 6)
  --resweep             ignore the saved sweep
  --out DIR             write under DIR instead of Analysis/…/CategoryResearch/<category>/
"""

from __future__ import annotations

import argparse
import datetime as dt
import gzip
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import bridge as B          # noqa: E402
import category as CAT      # noqa: E402
import corpus as C          # noqa: E402
import identify as I        # noqa: E402
import judge as J           # noqa: E402
import report as R          # noqa: E402


def say(*a) -> None:
    print(*a, file=sys.stderr, flush=True)


def _definition(name: str, allow_ai: bool, runner=None) -> CAT.Category:
    def ask(prompt: str):
        res = J.ask(f"{CAT.slug(name)}::definition", J.stamp_of("define", CAT.DEFINITION_VERSION, name.lower()),
                    prompt, allow_ai=allow_ai, runner=runner, require=("strong",))
        return res if J.ok(res) else None
    return CAT.load(name, ask=ask if (allow_ai or runner is not None) else None)


def load_sweep(cat, out_dir: Path, symbols: list[str] | None, resweep: bool, workers: int = 4) -> dict:
    """The sweep, from the saved one when neither the definition nor the
    stores have changed."""
    path = out_dir / "_sweep.json.gz"
    stamp = f"{cat.stamp()}|{C.corpus_stamp()}|{','.join(sorted(symbols)) if symbols else 'all'}"
    if path.exists() and not resweep:
        try:
            with gzip.open(path, "rt") as fh:
                saved = json.load(fh)
            if saved.get("stamp") == stamp:
                say(f"[sweep] reusing the saved sweep ({len(saved['evidence'])} companies)")
                return saved["evidence"]
        except (OSError, json.JSONDecodeError):
            pass
    say(f"[sweep] reading every stored document of {len(symbols) if symbols else len(C.universe())} companies "
        f"for '{cat.name}' …")
    ev = C.sweep(cat, symbols=symbols, workers=workers, progress=lambda i, n: say(f"[sweep] {i}/{n}"))
    out_dir.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt") as fh:
        json.dump({"stamp": stamp, "evidence": ev}, fh)
    return ev


def store_stats(evidence: dict) -> dict:
    return {s: {"documents": sum(e["documents"].get(s, 0) for e in evidence.values()),
                "companies": sum(1 for e in evidence.values() if e["documents"].get(s, 0))} for s in C.STORES}


def identify_stage(name: str, out_dir: Path | None, quick: bool, symbols: list[str] | None, resweep: bool,
                   workers: int, runner=None, knowledge_runner=None):
    allow_ai = (not quick) and (J.available() or runner is not None)
    cat = _definition(name, allow_ai, runner=runner)
    out_dir = out_dir or (R.OUT_ROOT / cat.slug)
    say(f"[category] '{cat.name}' — definition: {cat.source}, {len(cat.strong)} strong terms")
    evidence = load_sweep(cat, out_dir, symbols, resweep)
    say(f"[identify] placing the companies ({'with the reading model ' + J.MODEL if allow_ai else 'mechanical only'}) …")
    ident = I.identify(cat, evidence, allow_ai=allow_ai, workers=workers, runner=runner,
                       knowledge_runner=knowledge_runner,
                       progress=lambda i, n: say(f"[identify] read {i}/{n}"))
    return cat, out_dir, evidence, ident, allow_ai


def cmd_identify(args) -> None:
    cat, out_dir, evidence, ident, _ = identify_stage(args.category, Path(args.out) if args.out else None, args.quick,
                                                      _only(args), args.resweep, args.workers)
    rows = ident["rows"]
    for tier in list(I.MEMBER_TIERS) + ["known, unconfirmed", "likely member (mechanical)", "peripheral"]:
        got = sorted((r for r in rows.values() if r["tier"] == tier), key=lambda r: -r["score"])
        if got:
            print(f"\n{tier.upper()} ({len(got)})")
            for r in got:
                print(f"  {r['symbol']:<12} {r['company'][:44]:<44} {R.short(r.get('what_it_sells', ''), 110)}")
    print(f"\n{len(I.members(ident))} members of '{cat.name}'; {ident['queue']} companies read; counts: {ident['counts']}")


def _only(args) -> list[str] | None:
    return [s.strip().upper() for s in args.only.split(",") if s.strip()] if args.only else None


def build_run(cat, evidence: dict, ident: dict, skills: dict, allow_ai: bool, runner=None) -> dict:
    uni = C.universe()
    order = I.members(ident, include_peripheral=True)
    fs = [R.facts(s, ident["rows"][s], skills["companies"][s], uni) for s in order if s in skills["companies"]]
    dates = [r.get("date", "") for rows in C.filings_by_symbol().values() for r in rows[:1]]
    run = {"meta": {"run_date": dt.date.today().isoformat(), "universe": len(evidence),
                    "stores": store_stats(evidence), "filings_from": min((d for d in dates if d), default="")},
           "category": cat.as_dict(), "identification": ident, "skills": skills, "facts": fs}
    run["synthesis"] = R.synthesize(run["category"], fs, allow_ai=allow_ai, runner=runner)
    return run


def cmd_run(args, runner=None, knowledge_runner=None) -> dict:
    cat, out_dir, evidence, ident, allow_ai = identify_stage(
        args.category, Path(args.out) if args.out else None, args.quick, _only(args), args.resweep, args.workers,
        runner=runner, knowledge_runner=knowledge_runner)
    syms = I.members(ident, include_peripheral=args.include_peripheral)
    say(f"[identify] {len(syms)} companies to analyse: {', '.join(syms) if syms else 'none'}")
    say(f"[skills] running every sibling skill on {len(syms)} companies …")
    skills = B.run_all(syms, quick=not allow_ai, fetch_prices=not args.no_fetch, fresh_scans=args.fresh_scans,
                       out_dir=out_dir, progress=lambda i, n, s: say(f"[skills] {i}/{n} {s}"))
    run = build_run(cat, evidence, ident, skills, allow_ai, runner=runner)
    with gzip.open(out_dir / "category_run.json.gz", "wt") as fh:
        json.dump({"run": run, "evidence": {s: evidence[s] for s, r in ident["rows"].items() if r.get("shortlisted")}},
                  fh, default=str)
    res = R.write_all(run, evidence, out_dir)
    print(f"wrote {out_dir / 'CATEGORY_REPORT.md'} ({res['report_lines']} lines) and {res['companies']} company "
          f"files; members: {', '.join(f['symbol'] for f in run['facts']) or 'none'}")
    return run


def cmd_render(args) -> None:
    out_dir = Path(args.out) if args.out else R.OUT_ROOT / CAT.slug(args.category)
    path = out_dir / "category_run.json.gz"
    if not path.exists():
        sys.exit(f"no saved run at {path} — run the category first")
    with gzip.open(path, "rt") as fh:
        saved = json.load(fh)
    res = R.write_all(saved["run"], saved["evidence"], out_dir)
    print(f"re-rendered {out_dir / 'CATEGORY_REPORT.md'} ({res['report_lines']} lines), {res['companies']} company files")


def cmd_list(_args) -> None:
    for key, d in CAT._curated().items():
        print(f"{key}  (curated; {len((d or {}).get('strong') or [])} strong terms)")
    for p in sorted(CAT.LEARNED.glob("*.yaml")):
        print(f"{p.stem.replace('_', ' ')}  (learned — {p.relative_to(CAT.HERE.parent)})")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("run", "identify"):
        p = sub.add_parser(name)
        p.add_argument("category")
        p.add_argument("--quick", action="store_true", help="no reading model")
        p.add_argument("--only", default="")
        p.add_argument("--workers", type=int, default=6)
        p.add_argument("--resweep", action="store_true")
        p.add_argument("--out", default=None)
        if name == "run":
            p.add_argument("--include-peripheral", action="store_true")
            p.add_argument("--no-fetch", action="store_true")
            p.add_argument("--fresh-scans", action="store_true")
    r = sub.add_parser("render")
    r.add_argument("category")
    r.add_argument("--out", default=None)
    sub.add_parser("list")
    args = ap.parse_args()
    {"run": cmd_run, "identify": cmd_identify, "render": cmd_render, "list": cmd_list}[args.cmd](args)


if __name__ == "__main__":
    main()
