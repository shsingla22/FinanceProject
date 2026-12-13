"""
analyze.py — run the CategoryResearchSkill.

  python3 analyze.py run "Cyber security"            the whole thing: sweep, identify, every skill, report
  python3 analyze.py run "Cyber security" --quick    no reading model: mechanical placement, numbers-only skills
  python3 analyze.py identify "Cyber security"       the members only (no sibling skill is run)
  python3 analyze.py render "Cyber security"         re-render the report from the saved run
  python3 analyze.py list                            the categories with a definition on file

Options of `run` / `identify`:
  --only SYM,SYM        confine the run to these companies (no search for leads beyond the stores)
  --no-onboard          find leads among every listed company, but fetch nothing into the stores
  --max-onboard N       the most companies to fetch into the stores in one run (default 60)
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
import discover as D        # noqa: E402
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
    """The sweep of every company the stores hold (or `symbols`). A saved
    sweep is reused company by company: only a company whose documents
    changed since — or that is new to the stores — is read again."""
    path = out_dir / "_sweep.json.gz"
    base = f"{cat.stamp()}|{C.SWEEP_VERSION}" + (f"|{cat.highlight_stamp()}" if cat.highlights else "")
    uni = C.universe()
    want = [s for s in (symbols or list(uni)) if s in uni]
    prints = C.fingerprints(want)
    saved = {}
    if path.exists() and not resweep:
        try:
            with gzip.open(path, "rt") as fh:
                saved = json.load(fh)
        except (OSError, json.JSONDecodeError):
            saved = {}
    if saved.get("base") != base:
        saved = {}
    old_ev, old_prints = saved.get("evidence") or {}, saved.get("prints") or {}
    stale = [s for s in want if s not in old_ev or old_prints.get(s) != prints[s]]
    evidence = {s: old_ev[s] for s in want if s not in stale}
    if stale:
        say(f"[sweep] reading the stored documents of {len(stale)} companies for '{cat.name}'"
            + (f" ({len(evidence)} unchanged since the saved sweep)" if evidence else "") + " …")
        evidence.update(C.sweep(cat, symbols=stale, workers=workers, progress=lambda i, n: say(f"[sweep] {i}/{n}")))
        out_dir.mkdir(parents=True, exist_ok=True)
        keep_ev = {**old_ev, **evidence}
        keep_prints = {**old_prints, **prints}
        with gzip.open(path, "wt") as fh:
            json.dump({"base": base, "prints": keep_prints, "evidence": keep_ev}, fh)
    else:
        say(f"[sweep] reusing the saved sweep ({len(evidence)} companies, nothing changed)")
    for s in want:                                 # names as the universe has them now, not as when swept
        evidence[s]["company"] = uni[s]["company"]
        evidence[s]["industry"] = uni[s]["industry"]
    return {s: evidence[s] for s in want}


def store_stats(evidence: dict) -> dict:
    return {s: {"documents": sum(e["documents"].get(s, 0) for e in evidence.values()),
                "companies": sum(1 for e in evidence.values() if e["documents"].get(s, 0))} for s in C.STORES}


def identify_stage(name: str, out_dir: Path | None, quick: bool, symbols: list[str] | None, resweep: bool,
                   workers: int, runner=None, knowledge_runner=None, discover: bool = True, onboard: bool = True,
                   max_onboard: int = D.MAX_ONBOARD):
    """Definition → leads from every listed company → onboarding of the
    leads with nothing on file → sweep → placement.
    `symbols` (--only) confines the run to those companies: no discovery."""
    allow_ai = (not quick) and (J.available() or runner is not None)
    cat = _definition(name, allow_ai, runner=runner)
    out_dir = out_dir or (R.OUT_ROOT / cat.slug)
    say(f"[category] '{cat.name}' — definition: {cat.source}, {len(cat.strong)} strong terms")
    disc = {"ran": False, "rows": {}, "not_listed": [], "listed": 0, "onboarded": [], "deferred": [],
            "onboard_status": "not run", "knowledge": None}
    if discover and not symbols:
        say("[discover] looking for leads among every listed company (NSE, NSE Emerge, BSE) …")
        found = D.leads(cat, allow_ai=allow_ai, runner=knowledge_runner if knowledge_runner is not None else runner)
        disc.update(ran=True, rows=found["rows"], not_listed=found["not_listed"], listed=found["listed"],
                    knowledge=found["knowledge"] if found["knowledge"]["status"] != "not assessed" else None)
        now, later = D.to_onboard(found["rows"], limit=max_onboard)
        disc["deferred"] = later
        say(f"[discover] {found['listed']:,} listed companies; {len(found['rows'])} leads; "
            f"{len(now) + len(later)} with no document on file")
        if now and onboard:
            say(f"[onboard] fetching {len(now)} companies into the stores: {', '.join(now)}")
            disc["onboard_status"] = D.onboard(now, f"category lead: {cat.name}", note=say)
            disc["onboarded"] = now
        elif now:
            disc["onboard_status"] = "skipped (--no-onboard)"
            disc["deferred"] = now + later
    evidence = load_sweep(cat, out_dir, symbols, resweep)
    say(f"[identify] placing the companies ({'with the reading model ' + J.MODEL if allow_ai else 'mechanical only'}) …")
    ident = I.identify(cat, evidence, allow_ai=allow_ai, workers=workers, runner=runner,
                       knowledge_runner=knowledge_runner, knowledge=disc["knowledge"],
                       leads={s for s in disc["rows"] if s in evidence},
                       progress=lambda i, n: say(f"[identify] read {i}/{n}"))
    reg = D.registry()
    for s, row in disc["rows"].items():
        row["in_stores"] = s in evidence
        row["tier"] = (ident["rows"].get(s) or {}).get("tier", "")
        row["onboarding"] = {k: reg[s].get(k, "") for k in ("profit_loss", "concalls", "annual_reports",
                                                           "presentations", "filings")} if s in reg else {}
    ident["discovery"] = {k: v for k, v in disc.items() if k != "knowledge"}
    return cat, out_dir, evidence, ident, allow_ai


def cmd_identify(args) -> None:
    cat, out_dir, evidence, ident, _ = identify_stage(args.category, Path(args.out) if args.out else None, args.quick,
                                                      _only(args), args.resweep, args.workers,
                                                      onboard=not args.no_onboard, max_onboard=args.max_onboard)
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
        runner=runner, knowledge_runner=knowledge_runner, onboard=not getattr(args, "no_onboard", False),
        max_onboard=getattr(args, "max_onboard", D.MAX_ONBOARD))
    syms = I.members(ident, include_peripheral=args.include_peripheral)
    say(f"[identify] {len(syms)} companies to analyse: {', '.join(syms) if syms else 'none'}")
    say(f"[skills] running every sibling skill on {len(syms)} companies …")
    uni = C.universe()
    tickers = {s: f"{uni[s]['ticker']}.BO" for s in syms if (uni.get(s) or {}).get("exchange", "").startswith("BSE")}
    skills = B.run_all(syms, quick=not allow_ai, fetch_prices=not args.no_fetch, fresh_scans=args.fresh_scans,
                       out_dir=out_dir, progress=lambda i, n, s: say(f"[skills] {i}/{n} {s}"), tickers=tickers,
                       write_reports=not getattr(args, "no_reports", False))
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


def cmd_explain(args) -> None:
    import technology as T
    out_dir = Path(args.out) if args.out else R.OUT_ROOT / CAT.slug(args.category)
    try:
        res = T.explain(args.category, out_dir, resweep=not args.no_sweep, video=args.video, voice=not args.no_voice,
                        note=lambda m: print(m, file=sys.stderr))
    except FileNotFoundError as e:
        sys.exit(str(e))
    if res["video"]:
        print(f"video: {res['video']['video']} — {res['video']['minutes']} minutes, {res['video']['scenes']} scenes")
    if res["owed"]:
        print(f"{res['folder']} still owes:")
        for o in res["owed"]:
            print(f"  - {o}")
        sys.exit(1)
    print(f"{res['folder']} is complete: chapters, concept files and video all present and in keeping with the contract")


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
        p.add_argument("--no-onboard", action="store_true", help="find leads but fetch nothing into the stores")
        p.add_argument("--max-onboard", type=int, default=D.MAX_ONBOARD)
        if name == "run":
            p.add_argument("--include-peripheral", action="store_true")
            p.add_argument("--no-fetch", action="store_true")
            p.add_argument("--fresh-scans", action="store_true")
            p.add_argument("--no-reports", action="store_true",
                           help="do not write the sibling skills' stored reports for companies that have none")
    r = sub.add_parser("render")
    r.add_argument("category")
    r.add_argument("--out", default=None)
    e = sub.add_parser("explain", help="the category's technology folder: concept sweep, contract check, video")
    e.add_argument("category")
    e.add_argument("--out", default=None)
    e.add_argument("--no-sweep", action="store_true", help="keep the stored concept files; only check (and render)")
    e.add_argument("--video", action="store_true", help="render video/storyboard.json into the narrated video")
    e.add_argument("--no-voice", action="store_true", help="captions only")
    sub.add_parser("list")
    args = ap.parse_args()
    {"run": cmd_run, "identify": cmd_identify, "render": cmd_render, "list": cmd_list,
     "explain": cmd_explain}[args.cmd](args)


if __name__ == "__main__":
    main()
