"""
run_all.py — bring the data up to date, then run the technical skills on every company.

An analysis is only as current as the files it reads, so the refresh comes first, every time:

  1. prices       PriceVolume/fetch_price_volume.py — every trading day missing up to today (NSE and BSE daily files,
                  the indices, corporate actions)
  2. result dates QuarterlyResults/fetch_result_dates.py — NSE's announcements and board meetings since the last read
  3. financials   QuarterlyResults/fetch_financials.py — by default only the companies whose figures can have changed:
                  those with a results filing since the last read, those whose latest quarter is behind the latest
                  on file, and those with a split or bonus after their latest quarter (--financials all reads every
                  company again, about 2 hours; --financials none reads none)
  4. filings      ExchangeFilings/fetch_filings.py — every filing with NSE since the last read, and the documents
                  filed since: call transcripts, investor presentations, annual reports, and the first pages of
                  filings on launches and on who runs the company (--no-filings skips it and the NewSkill)
  5. ChartPattern scan + evaluate, EarningsGrowth scan + evaluate, TechnicalAnalysis analyse + verify,
     NewSkill: the reading model reads each company whose documents have changed (read.py), then scan + evaluate
     (it also reads the ChartPattern and EarningsGrowth scans of the same run, and the ManagementChange skill's last run)
  6. SupplyDemand, Leaders, InstitutionalSponsorship on the NewSkill's best rated (--sdl-top, 10 by default): their
     shareholding patterns (six quarters) and bulk and block deals are fetched first, and every company's latest
     shareholding quarter (for the ranks of supply and of institutional ownership); each skill asks the reading model
     (Opus 5.5) only what has changed (--no-sdl leaves them out)

  python3 run_all.py                     # refresh, then all four skills
  python3 run_all.py --no-refresh        # the skills only, on the data as it is
  python3 run_all.py --financials all    # refresh every company's financials too
  python3 run_all.py --no-filings        # leave the filings and the NewSkill out (the first three skills only)
  python3 run_all.py --no-reading        # the NewSkill from the readings already made (no questions to the reading model)

It stops at the first step that fails. The last line says how old the prices are: a run whose prices end before the
last trading day says so.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDIA = HERE.parents[1]
PV, QR, EF = INDIA / "PriceVolume", INDIA / "QuarterlyResults", INDIA / "ExchangeFilings"


def step(name: str, cwd: Path, *cmd: str) -> None:
    print(f"[run-all] {name} …", flush=True)
    r = subprocess.run([sys.executable, *cmd], cwd=cwd)
    if r.returncode:
        sys.exit(f"[run-all] {name} failed (exit {r.returncode}): stopped")


def read(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def last_price_day() -> str:
    days = [r["date"] for r in read(PV / "NiftyTotalMarket" / "_days.csv") if r.get("nse") == "ok"]
    return max(days) if days else ""


def changed_financials(since: str) -> list[str]:
    """The companies whose stored financials can be out of date: a results filing on or after a day; a latest quarter
    behind the latest one most companies have; a split or bonus after the latest quarter."""
    out = {r["symbol"] for r in read(QR / "NiftyTotalMarket" / "_result_dates.csv") if (r.get("announced") or "")[:10] >= since}
    sys.path.insert(0, str(HERE / "EarningsGrowth" / "scripts"))
    import data as D                                                     # noqa: PLC0415  (the EarningsGrowth skill's reader)
    cos = [D.load_prices(D.load(m["symbol"])) for m in D.universe()]
    latest = Counter(c.quarters[-1] for c in cos if c.quarters).most_common(1)
    for c in cos:
        if not c.quarters or (latest and c.quarters[-1] != latest[0][0]) or c.late_action:
            out.add(c.symbol)
    return sorted(out)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--no-refresh", action="store_true")
    ap.add_argument("--financials", choices=("changed", "all", "none"), default="changed")
    ap.add_argument("--no-filings", action="store_true")
    ap.add_argument("--no-reading", action="store_true")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--no-sdl", action="store_true", help="leave out SupplyDemand, Leaders and InstitutionalSponsorship")
    ap.add_argument("--sdl-top", type=int, default=10, help="run those three on the NewSkill's best rated N")
    args = ap.parse_args()
    if not args.no_refresh:
        fin = read(QR / "NiftyTotalMarket" / "_companies.csv")
        since = min((r.get("read_at") or "")[:10] for r in fin) if fin else "0000-00-00"      # the oldest read on file
        step("prices", PV, "fetch_price_volume.py")
        step("result dates", QR, "fetch_result_dates.py")
        if args.financials == "all":
            step("financials, every company", QR, "fetch_financials.py", "--again")
        elif args.financials == "changed":
            syms = changed_financials(since)
            if syms:
                step(f"financials of {len(syms)} companies that can have changed", QR, "fetch_financials.py", "--only", ",".join(syms))
        if not args.no_filings:
            step("exchange filings and the documents filed", EF, "fetch_filings.py", "--workers", str(2 * args.workers))
    w = str(args.workers)
    step("chart patterns", HERE / "ChartPattern" / "scripts", "scan.py", "--workers", w)
    step("chart patterns, evaluation", HERE / "ChartPattern" / "scripts", "evaluate.py")
    step("earnings growth", HERE / "EarningsGrowth" / "scripts", "scan.py")
    step("earnings growth, evaluation", HERE / "EarningsGrowth" / "scripts", "evaluate.py")
    step("technical analysis", HERE / "TechnicalAnalysis" / "scripts", "analyse.py", "--workers", w)
    step("technical analysis, evaluation", HERE / "TechnicalAnalysis" / "scripts", "verify.py")
    if not args.no_filings:
        new = HERE / "NewSkill" / "scripts"
        step("what is new: top seats from the filings", new, "extract.py")
        if not args.no_reading:
            # one question per company to the reading model, for the companies whose documents have changed; it
            # stops (status 3) when the model refuses for a usage limit — run again later to go on from there
            step("what is new: the reading model reads each company's year", new, "read.py", "--workers", str(2 * args.workers))
        step("what is new", new, "scan.py", "--workers", w)
        step("what is new, evaluation", new, "evaluate.py")
    if not args.no_filings and not args.no_sdl:
        sys.path.insert(0, str(HERE / "common"))
        import stocks as S                                               # noqa: PLC0415
        top = ",".join(S.new_top(args.sdl_top))
        shp, deals = INDIA / "ShareholdingPattern", INDIA / "BulkBlockDeals"
        if not args.no_refresh:
            step("shareholding patterns, every company's latest quarter", shp, "fetch_shareholding_nse.py", "--quarters", "1")
            step(f"shareholding patterns of the {args.sdl_top} best rated, six quarters", shp, "fetch_shareholding_nse.py", "--only", top, "--quarters", "6")
            step(f"bulk and block deals of the {args.sdl_top} best rated", deals, "fetch_deals_nse.py", "--only", top)
        n = str(args.sdl_top)
        for name in ("SupplyDemand", "Leaders", "InstitutionalSponsorship"):
            step(name, HERE / name / "scripts", "scan.py", "--new-top", n)
            step(f"{name}, evaluation", HERE / name / "scripts", "evaluate.py")
    day, today = last_price_day(), dt.date.today()
    age = (today - dt.date.fromisoformat(day)).days if day else None
    print(f"[run-all] done. Prices on file to {day or '—'}" + (f" ({age} day{'s' if age != 1 else ''} before today, {today})" if age is not None else "")
          + (" — NOT refreshed in this run" if args.no_refresh else ""))


if __name__ == "__main__":
    main()
