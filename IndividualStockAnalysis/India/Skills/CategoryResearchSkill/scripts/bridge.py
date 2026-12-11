"""
bridge.py — every sibling skill, run for the category's companies.

The skills folder is DISCOVERED, never listed by hand: each folder with a
SKILL.md is a skill, and each must be accounted for — used through one of
the routes below, or named in the report as not used and why.

  AnalystSkill          executed: its CLI, one company at a time. That
                        one run executes BusinessAnalysis (34 checks),
                        MultibaggerPattern (11 patterns), QualityRisks
                        (8 risk channels) and, through the extension
                        contract, StockToIndexPriceEarningsRatio.
  ComparisonSkill       executed: its CLI, which itself runs the
                        AnalystSkill and the RecentAnalystSkill (one-year
                        lens) in separate processes and compares them.
  DarvasSkill           executed: its own engine functions on each
                        company's daily bars (darvas_probe.py), on bars
                        fetched now when the price source answers (a
                        BSE-only company under its BSE ticker); and
                        the company's place in the skill's latest
                        universe run (ledger, ladder watch, trade trace).
  ManagementChangeSkill the company's rows in the skill's latest
  SpinOffSkill          universe run — or, with fresh=True, the skill's
                        own CLI re-run for these companies into the
                        category's folder (`run --only … --out …`).
  a future skill        joins by shipping `category_interface.py` with
                        `run(symbols: list[str]) -> dict`: {"name",
                        "status", "companies": {symbol: {"summary",
                        "section_md"}}}.

Each sibling runs in its OWN process: several of them window or patch
their engines in-process and must not share an interpreter, and their
module names (analyze, judge…) would meet this skill's.
"""

from __future__ import annotations

import csv
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SELF = HERE.parent
SKILLS = SELF.parent
INDIA = SKILLS.parent
ANALYSIS = INDIA / "Analysis" / "NiftyTotalMarketAnalysis"
QUALITY = ANALYSIS / "QualityAnalysis"
DARVAS_OUT = ANALYSIS / "DarvasAnalysis"
MGMT_OUT = ANALYSIS / "ManagementChangeAnalysis"
SPIN_OUT = ANALYSIS / "SpinOffAnalysis"
STOCKINFO = INDIA / "StockInfo" / "Nifty500"

# How each known sibling is used. A skill folder that is not here and
# ships no category_interface.py is reported as not used.
ROUTES = {
    "AnalystSkill": "executed — its own CLI, per company",
    "BusinessAnalysis": "executed inside the AnalystSkill run (the 34-check quality framework)",
    "MultibaggerPattern": "executed inside the AnalystSkill run (the 11 patterns)",
    "QualityRisks": "executed inside the AnalystSkill run (the 8 risk channels)",
    "StockToIndexPriceEarningsRatio": "executed inside the AnalystSkill run, through its extension contract",
    "RecentAnalystSkill": "executed inside the ComparisonSkill run (the one-year lens)",
    "ComparisonSkill": "executed — its own CLI, per company",
    "DarvasSkill": "executed — its engine on each company's daily bars; plus its latest universe run",
    "ManagementChangeSkill": "the company's rows in its latest universe run (re-run with --fresh-scans)",
    "SpinOffSkill": "the company's rows in its latest universe run (re-run with --fresh-scans)",
}


def discover() -> list[str]:
    """Every sibling skill folder (a folder with a SKILL.md), this one apart."""
    return sorted(p.name for p in SKILLS.iterdir()
                  if p.is_dir() and (p / "SKILL.md").exists() and p.resolve() != SELF.resolve())


def coverage() -> list[dict]:
    """One row per sibling skill: how this skill uses it."""
    rows = []
    for name in discover():
        if name in ROUTES:
            rows.append({"skill": name, "used": True, "how": ROUTES[name]})
        elif (SKILLS / name / "category_interface.py").exists():
            rows.append({"skill": name, "used": True, "how": "executed — its category_interface.py"})
        else:
            rows.append({"skill": name, "used": False,
                         "how": "NOT USED — no route in bridge.py and no category_interface.py in its folder"})
    return rows


def _variants(sym: str) -> list[str]:
    return list(dict.fromkeys([sym, sym.replace("&", "_AND_"), sym.replace("&", "_")]))


def _run_json(skill: str, argv: list[str], timeout: int = 3600) -> tuple[dict | list | None, str]:
    """A sibling's CLI in its own process: (parsed stdout, error text)."""
    script = SKILLS / skill / "scripts" / "analyze.py"
    if not script.exists():
        return None, f"{skill}/scripts/analyze.py is missing"
    try:
        proc = subprocess.run([sys.executable, str(script), *argv], capture_output=True, text=True,
                              timeout=timeout, cwd=str(script.parent))
    except subprocess.TimeoutExpired:
        return None, f"timed out after {timeout}s"
    if proc.returncode != 0:
        return None, (proc.stderr or proc.stdout or "").strip()[-300:]
    try:
        return json.loads(proc.stdout), ""
    except json.JSONDecodeError:
        return None, "its output was not JSON: " + proc.stdout.strip()[:160]


# -------------------------------------------------------- the analyst family

def analyst(sym: str, quick: bool = False) -> dict:
    """AnalystSkill on one company: the combined record, plus `status`."""
    rec, err = _run_json("AnalystSkill", ["company", sym] + (["--quick"] if quick else []))
    if rec is None:
        return {"status": f"failed: {err}"}
    rec["status"] = "ok" if (rec.get("rating") or {}).get("score") is not None else "no rating: too little stored data"
    return rec


def comparison(sym: str, quick: bool = False) -> dict:
    """ComparisonSkill on one company (it runs the full-history and the
    one-year analyses itself): the comparison record, plus `status`."""
    rec, err = _run_json("ComparisonSkill", ["company", sym] + (["--quick"] if quick else []))
    if rec is None:
        return {"status": f"failed: {err}"}
    rec["status"] = "ok"
    return rec


def stored_reports(sym: str) -> dict:
    """The sibling skills' full stored reports for a company, where on file."""
    out = {}
    for key, suffix in (("analysis", "_analysis.md"), ("comparison", "_comparison.md"),
                        ("stock_to_index", "_stock_to_index.md")):
        for v in _variants(sym):
            p = QUALITY / f"{v}{suffix}"
            if p.exists():
                out[key] = p
                break
    for key, base in (("management_change", MGMT_OUT / "companies"), ("spin_off", SPIN_OUT / "companies")):
        for v in _variants(sym):
            p = base / f"{v}.md"
            if p.exists():
                out[key] = p
                break
    return out


def ensure_reports(sym: str) -> dict[str, str]:
    """The sibling skills' own full reports for a company, written where
    the others are stored (Analysis/…/QualityAnalysis/) when they are not
    there yet — a company new to the stores has none. Each is the
    sibling's own `report` command; what it wrote, or why not."""
    have = stored_reports(sym)
    out = {}
    QUALITY.mkdir(parents=True, exist_ok=True)
    stem = sym                                      # the stored reports are named by the symbol as it is written
    for key, skill, suffix in (("analysis", "AnalystSkill", "_analysis.md"),
                               ("comparison", "ComparisonSkill", "_comparison.md"),
                               ("stock_to_index", "StockToIndexPriceEarningsRatio", "_stock_to_index.md")):
        if key in have:
            continue
        script = SKILLS / skill / "scripts" / "analyze.py"
        target = QUALITY / f"{stem}{suffix}"
        try:
            proc = subprocess.run([sys.executable, str(script), "report", sym, str(target)], capture_output=True,
                                  text=True, timeout=3600, cwd=str(script.parent))
            out[key] = "written" if proc.returncode == 0 and target.exists() else \
                "failed: " + (proc.stderr or proc.stdout or "").strip()[-160:]
        except subprocess.TimeoutExpired:
            out[key] = "failed: timed out"
    return out


def market(sym: str) -> dict:
    """Market cap and trailing P/E from the stored live file, where on file."""
    for v in _variants(sym):
        p = STOCKINFO / f"{v}.csv"
        if not p.exists():
            continue
        out = {}
        with open(p, newline="") as fh:
            for row in csv.reader(fh):
                if not row:
                    continue
                vals = [x for x in row[1:] if x.strip()]
                live = row[-1].strip() if len(row) > 1 else ""
                pick = live or (vals[-1] if vals else "")
                key = {"Market Cap (Rs Cr)": "mcap_cr", "P/E ratio": "pe", "Stock Price (Rs)": "price"}.get(row[0])
                if key and pick:
                    try:
                        out[key] = float(pick)
                    except ValueError:
                        pass
        return out
    return {}


# ------------------------------------------------------------------- darvas

def _csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def darvas(symbols: list[str], fetch: bool = True, bars_out: Path | None = None,
           tickers: dict[str, str] | None = None) -> dict:
    """{'meta': {...}, 'companies': {symbol: record}} — the engine's
    reading per company, joined with its place in the latest universe run."""
    out = {"meta": {"status": "ok"}, "companies": {}}
    if not symbols:
        return out
    argv = [sys.executable, str(HERE / "darvas_probe.py"), "--symbols", ",".join(symbols)]
    if fetch:
        argv.append("--fetch")
        if bars_out:
            argv += ["--bars-out", str(bars_out)]
        pairs = [f"{s}={t}" for s, t in (tickers or {}).items() if s in symbols]
        if pairs:
            argv += ["--tickers", ",".join(pairs)]
    try:
        proc = subprocess.run(argv, capture_output=True, text=True, timeout=1800)
        data = json.loads(proc.stdout) if proc.returncode == 0 else None
        err = (proc.stderr or "").strip()[-300:]
    except (subprocess.TimeoutExpired, json.JSONDecodeError) as e:
        data, err = None, str(e)[:200]
    if data is None:
        out["meta"]["status"] = f"failed: {err}"
        data = {"meta": {}, "records": []}
    out["meta"].update(data.get("meta") or {})
    latest = {}
    p = DARVAS_OUT / "darvas_latest.json"
    if p.exists():
        try:
            latest = json.loads(p.read_text())
        except json.JSONDecodeError:
            latest = {}
    out["meta"]["latest_run"] = latest.get("run_date", "")
    picks = {r["symbol"]: r for r in latest.get("recommendations") or []}
    ledger = {r["symbol"]: r for r in _csv(DARVAS_OUT / "_positions.csv")}
    watch = {r["symbol"]: r for r in _csv(DARVAS_OUT / "_ladder_watch.csv")}
    events: dict[str, list] = {}
    for r in _csv(DARVAS_OUT / "_events.csv"):
        events.setdefault(r["symbol"], []).append({k: r.get(k, "") for k in ("date", "event", "stop_loss", "detail")})
    for rec in data.get("records") or []:
        s = rec["symbol"]
        w = watch.get(s)
        rec["latest_run"] = {"pick": picks.get(s), "ledger": ledger.get(s),
                             "ladder_watch": ({k: w.get(k, "") for k in
                                               ("surge_week", "watched_since", "expires", "status", "ladder_why")}
                                              if w else None),
                             "events": events.get(s, [])}
        out["companies"][s] = rec
    return out


# -------------------------------------------- management change and spin-offs

def _fresh(skill: str, symbols: list[str], out_dir: Path, quick: bool) -> str:
    """The sibling's own `run --only … --out …`, into the category's folder."""
    out_dir.mkdir(parents=True, exist_ok=True)
    script = SKILLS / skill / "scripts" / "analyze.py"
    argv = [sys.executable, str(script), "run", "--only", ",".join(symbols), "--out", str(out_dir)]
    if quick:
        argv.append("--quick")
    try:
        proc = subprocess.run(argv, capture_output=True, text=True, timeout=6 * 3600, cwd=str(script.parent))
    except subprocess.TimeoutExpired:
        return "failed: timed out"
    return "ok" if proc.returncode == 0 else "failed: " + (proc.stderr or proc.stdout or "").strip()[-240:]


def management_change(symbols: list[str], fresh: bool = False, out_dir: Path | None = None,
                      quick: bool = False) -> dict:
    """{'meta', 'companies': {symbol: {covered, seat_changes, ownership,
    history, first_announced, price}}} from the skill's run."""
    base, status = MGMT_OUT, "latest universe run"
    if fresh and out_dir is not None:
        res = _fresh("ManagementChangeSkill", symbols, out_dir, quick)
        if res == "ok":
            base, status = out_dir, "re-run now for these companies"
        else:
            status = f"latest universe run (the fresh run {res})"
    run = {}
    p = base / "management_change_latest.json"
    if p.exists():
        try:
            run = json.loads(p.read_text())
        except json.JSONDecodeError:
            run = {}
    meta = run.get("meta") or {}
    out = {"meta": {"status": status if run else "no run on file", "run_date": meta.get("run_date", ""),
                    "window_from": meta.get("window_from", ""), "window_to": meta.get("window_to", ""),
                    "judge": meta.get("judge", "")}, "companies": {}}
    by = {c.get("symbol"): c for c in run.get("companies") or []}
    seats: dict[str, list] = {}
    for r in _csv(base / "_seat_changes.csv"):
        seats.setdefault(r["symbol"], []).append(r)
    owns: dict[str, list] = {}
    for r in _csv(base / "_ownership_changes.csv"):
        owns.setdefault(r["symbol"], []).append(r)
    hist: dict[str, list] = {}
    for r in _csv(MGMT_OUT / "PromoterChange8Y" / "_promoter_changes.csv"):
        hist.setdefault(r["symbol"], []).append(r)
    for s in symbols:
        c = by.get(s)
        out["companies"][s] = {
            "covered": c is not None,
            "has_change": bool(c and c.get("has_change")),
            "left_out": (c or {}).get("left_out", ""),
            "first_announced": (c or {}).get("first_announced", ""),
            "price": (c or {}).get("price") or {},
            "seat_changes": [{k: r.get(k, "") for k in ("group", "seat", "designation", "outgoing", "outgoing_reason",
                                                         "outgoing_last_day", "incoming", "incoming_effective",
                                                         "incoming_from", "interim", "status", "announced_on")}
                             for r in seats.get(s, [])],
            "ownership": [{k: r.get(k, "") for k in ("verdict", "status", "what_happened", "outgoing_owner",
                                                      "incoming_owner", "how_acquired", "announced_on",
                                                      "total_return_pct", "left_out_of_report")}
                          for r in owns.get(s, [])],
            "history": [{k: r.get(k, "") for k in ("year_read", "verdict", "status", "what_happened", "outgoing_owner",
                                                    "incoming_owner", "announced_on", "cagr_pct")}
                        for r in hist.get(s, [])],
        }
    return out


def spin_off(symbols: list[str], fresh: bool = False, out_dir: Path | None = None, quick: bool = False) -> dict:
    """{'meta', 'companies': {symbol: {situations, call_mentions, offerings}}}."""
    base, status = SPIN_OUT, "latest universe run"
    if fresh and out_dir is not None:
        res = _fresh("SpinOffSkill", symbols, out_dir, quick)
        if res == "ok":
            base, status = out_dir, "re-run now for these companies"
        else:
            status = f"latest universe run (the fresh run {res})"
    run = {}
    p = base / "spinoff_latest.json"
    if p.exists():
        try:
            run = json.loads(p.read_text())
        except json.JSONDecodeError:
            run = {}
    meta = run.get("meta") or {}
    out = {"meta": {"status": status if run else "no run on file", "run_date": meta.get("run_date", ""),
                    "window_from": meta.get("window_from", ""), "window_to": meta.get("window_to", ""),
                    "judge": meta.get("judge", "")}, "companies": {}}
    sits: dict[str, list] = {}
    for s in run.get("situations") or []:
        conf = s.get("confidence") or ["", ""]
        judge = s.get("judge") or {}
        sits.setdefault(s.get("symbol"), []).append({
            "kind": s.get("kind", ""), "family": s.get("family", ""), "stage": s.get("stage", ""),
            "confidence": conf[0] if conf else "", "confidence_why": conf[1] if len(conf) > 1 else "",
            "first_filing": s.get("first_filing", ""), "latest_filing": s.get("latest_filing", ""),
            "n_filings": s.get("n_filings", 0), "verdict": (s.get("verdict") or {}).get("label", ""),
            "score": (s.get("verdict") or {}).get("score"), "what_is_spun": judge.get("what_is_spun", ""),
            "listing": (s.get("listing") or {}).get("short", ""),
            "headline": ((s.get("headlines") or [{}])[-1] or {}).get("headline", "")
            if isinstance((s.get("headlines") or [None])[-1], dict) else ""})
    calls = {c.get("symbol"): c for c in run.get("call_only") or []}
    mentions: dict[str, list] = {}
    for r in _csv(base / "_concall_mentions.csv"):
        mentions.setdefault(r["symbol"], []).append({k: r.get(k, "") for k in ("call", "term", "tone", "quote")})
    offers: dict[str, list] = {}
    for r in _csv(base / "_offerings.csv"):
        offers.setdefault(r["symbol"], []).append({k: r.get(k, "") for k in
                                                   ("kind", "instrument", "total_amount", "issue_price", "purpose",
                                                    "stage", "promoter_intent", "first_filing", "latest_filing")})
    for s in symbols:
        out["companies"][s] = {"situations": sits.get(s, []), "call_only": calls.get(s),
                               "call_mentions": mentions.get(s, []), "offerings": offers.get(s, [])}
    return out


# ------------------------------------------------------------ future skills

def extensions(symbols: list[str]) -> list[dict]:
    """Sibling skills this file has no route for but that ship a
    category_interface.py. A broken one is reported, never fatal."""
    out = []
    for name in discover():
        if name in ROUTES:
            continue
        p = SKILLS / name / "category_interface.py"
        if not p.exists():
            continue
        try:
            spec = importlib.util.spec_from_file_location(f"_category_ext_{name}", p)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            res = mod.run(list(symbols))
            if not isinstance(res, dict) or not isinstance(res.get("companies"), dict):
                raise ValueError("run() must return {'name', 'status', 'companies': {symbol: {...}}}")
            out.append({"skill": name, "name": res.get("name", name), "status": res.get("status", "ok"),
                        "companies": res["companies"]})
        except Exception as e:                              # noqa: BLE001
            out.append({"skill": name, "name": name, "status": f"failed: {str(e)[:160]}", "companies": {}})
    return out


# --------------------------------------------------------------- everything

def run_all(symbols: list[str], quick: bool = False, fetch_prices: bool = True, fresh_scans: bool = False,
            out_dir: Path | None = None, progress=None, tickers: dict[str, str] | None = None,
            write_reports: bool = True) -> dict:
    """Every sibling skill over the category's companies. `tickers` maps
    a company that is not SYMBOL.NS on the price source to its ticker
    there. With the reading model on, a rated company that has no stored
    sibling reports gets them written (`write_reports`)."""
    companies: dict[str, dict] = {s: {} for s in symbols}
    for i, s in enumerate(symbols, 1):
        companies[s]["analyst"] = analyst(s, quick=quick)
        companies[s]["comparison"] = comparison(s, quick=quick)
        companies[s]["reports_written"] = {}
        if write_reports and not quick and companies[s]["analyst"].get("status") == "ok":
            companies[s]["reports_written"] = ensure_reports(s)
        companies[s]["reports"] = {k: str(v.relative_to(INDIA)) for k, v in stored_reports(s).items()}
        companies[s]["market"] = market(s)
        if progress:
            progress(i, len(symbols), s)
    dv = darvas(symbols, fetch=fetch_prices, bars_out=(out_dir / "_daily_bars.csv") if out_dir else None,
                tickers=tickers)
    mc = management_change(symbols, fresh=fresh_scans, out_dir=(out_dir / "management_change") if out_dir else None,
                           quick=quick)
    so = spin_off(symbols, fresh=fresh_scans, out_dir=(out_dir / "spin_off") if out_dir else None, quick=quick)
    ext = extensions(symbols)
    for s in symbols:
        companies[s]["darvas"] = dv["companies"].get(s, {"status": "not read"})
        companies[s]["management_change"] = mc["companies"].get(s, {})
        companies[s]["spin_off"] = so["companies"].get(s, {})
        companies[s]["extensions"] = {e["skill"]: e["companies"].get(s) for e in ext if e["companies"].get(s)}
    return {"companies": companies, "coverage": coverage(),
            "meta": {"darvas": dv["meta"], "management_change": mc["meta"], "spin_off": so["meta"],
                     "extensions": [{"skill": e["skill"], "name": e["name"], "status": e["status"]} for e in ext],
                     "mode": "numbers only (--quick)" if quick else "with the reading model"}}
