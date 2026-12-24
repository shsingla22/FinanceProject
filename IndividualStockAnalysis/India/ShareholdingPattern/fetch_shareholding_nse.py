"""
fetch_shareholding_nse.py — each company's quarterly shareholding pattern as filed with NSE, category by category,
and the named shareholders the filing lists (those holding more than 1% of the shares, by SEBI's rules).

    python3 fetch_shareholding_nse.py --only SONACOMS,ETERNAL --quarters 6   # these companies, their last 6 quarters
    python3 fetch_shareholding_nse.py --quarters 1                           # every company of the universe, the latest quarter
    python3 fetch_shareholding_nse.py --parse                                # the tables again from the XBRL on file (no network)

The universe is the price store's (PriceVolume/NiftyTotalMarket/_universe.csv). NSE's list of a company's shareholding
filings (corporate-share-holdings-master) names, for each quarter, the XBRL file of the filing; that file is read and
kept (gzipped) and parsed. Only quarter-end filings are used (a filing for another date — an allotment — is listed but
skipped), and for a quarter filed more than once the latest submission is the one read.

Writes to ShareholdingPattern/NSE/:
  xbrl/{SYMBOL}/{quarter_end}.xml.gz   the filing as NSE serves it
  _index.csv          symbol, quarter_end, record_id, submitted, revised, promoter_pct, public_pct, xbrl, status
  _categories.csv.gz  symbol, quarter_end, category, shares, pct, holders — every category the filing totals
                      (promoter group, mutual funds, insurance, foreign portfolio investors, individuals …), pct as a
                      share of all shares (0.3774 = 37.74%)
  _holders.csv.gz     symbol, quarter_end, category, name, shares, pct — the named shareholders of each category
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import csv
import datetime as dt
import gzip
import html
import json
import re
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDIA = HERE.parent
sys.path.insert(0, str(INDIA / "ExchangeFilings"))
import fetch_filings as F                     # noqa: E402  (NSE's session, headers and retries)

OUT = HERE / "NSE"
XBRL = OUT / "xbrl"
INDEX = OUT / "_index.csv"
CATEGORIES = OUT / "_categories.csv.gz"
HOLDERS = OUT / "_holders.csv.gz"
UNIVERSE = INDIA / "PriceVolume" / "NiftyTotalMarket" / "_universe.csv"
MASTER = "https://www.nseindia.com/api/corporate-share-holdings-master?index=equities&symbol={symbol}"
HEADERS = {"Accept": "application/json", "Referer": "https://www.nseindia.com/companies-listing/corporate-filings-shareholding-pattern"}
INDEX_FIELDS = ["symbol", "quarter_end", "record_id", "submitted", "revised", "promoter_pct", "public_pct", "xbrl", "status"]
CATEGORY_FIELDS = ["symbol", "quarter_end", "category", "shares", "pct", "holders"]
HOLDER_FIELDS = ["symbol", "quarter_end", "category", "name", "shares", "pct"]
QUARTER_ENDS = {(3, 31), (6, 30), (9, 30), (12, 31)}
FACT = re.compile(r'<in-bse-shp:([A-Za-z]+)[^>]*contextRef="([^"]+)"[^>]*>([^<]*)<')
_lock = threading.Lock()


def nse_day(s: str) -> str:
    try:
        return dt.datetime.strptime(s.strip()[:11], "%d-%b-%Y").date().isoformat()
    except ValueError:
        return ""


def quarter_rows(master: list[dict]) -> list[dict]:
    """The quarter-end filings of a company, newest first; one per quarter (the latest submission)."""
    by: dict[str, dict] = {}
    for r in master:
        day = nse_day(r.get("date") or "")
        if not day or (int(day[5:7]), int(day[8:10])) not in QUARTER_ENDS or not r.get("xbrl"):
            continue
        sub = r.get("systemDate") or r.get("submissionDate") or ""
        key = (nse_day(sub), sub)
        if day not in by or key > by[day]["_key"]:
            by[day] = dict(r, _key=key, _day=day)
    return [by[d] for d in sorted(by, reverse=True)]


def parse(xml: str) -> tuple[list[dict], list[dict]]:
    """(categories, holders) of one filing. A category's totals are in context '{Category}_ContextI'; a named holder's
    name is in context 'D_{Category}_ContextN' and its holding in '{Category}_ContextN'."""
    facts: dict[str, dict[str, str]] = {}
    for tag, ctx, val in FACT.findall(xml):
        facts.setdefault(ctx, {})[tag] = html.unescape(val).strip()

    def num(d: dict, *keys) -> float | None:
        for k in keys:
            try:
                return float(d[k])
            except (KeyError, ValueError):
                continue
        return None

    cats, holders = [], []
    for ctx, d in facts.items():
        if ctx.endswith("_ContextI") and ("NumberOfShares" in d or "NumberOfFullyPaidUpEquityShares" in d):
            cats.append({"category": ctx[:-len("_ContextI")], "shares": num(d, "NumberOfShares", "NumberOfFullyPaidUpEquityShares"),
                         "pct": num(d, "ShareholdingAsAPercentageOfTotalNumberOfShares"), "holders": num(d, "NumberOfShareholders")})
        elif ctx.startswith("D_") and d.get("NameOfTheShareholder"):
            m = re.match(r"D_(.+)_Context\d+$", ctx)
            vals = facts.get(ctx[2:], {})
            if m:
                holders.append({"category": m.group(1), "name": re.sub(r"\s+", " ", d["NameOfTheShareholder"]),
                                "shares": num(vals, "NumberOfShares", "NumberOfFullyPaidUpEquityShares"),
                                "pct": num(vals, "ShareholdingAsAPercentageOfTotalNumberOfShares")})
    # some filings state percentages as fractions (the whole is 1), older ones as percents (the whole is 100): all are
    # kept as fractions
    whole = next((c["pct"] for c in cats if c["category"] == "ShareholdingPattern"), None)
    scale = 100.0 if whole is not None and whole > 1.5 else 1.0
    for x in cats + holders:
        if x["pct"] is not None:
            x["pct"] = round(x["pct"] / scale, 6)
    return sorted(cats, key=lambda c: c["category"]), holders


def read(path: Path) -> list[dict]:
    return F.read_rows(path)


def one(symbol: str, quarters: int) -> list[dict]:
    """Fetch a company's last `quarters` quarter-end filings (those not on file); returns its index rows."""
    code, body = F.get(MASTER.format(symbol=symbol), timeout=120, headers=HEADERS)
    try:
        master = json.loads(body) if code == 200 and body else None
    except ValueError:
        master = None
    if not isinstance(master, list):
        return [{"symbol": symbol, "status": f"master:http{code}"}]
    out = []
    for r in quarter_rows(master)[:quarters]:
        path = XBRL / symbol / f"{r['_day']}.xml.gz"
        status = "on file"
        if not path.exists():
            code, xml = F.get(r["xbrl"], timeout=180, headers={"Referer": "https://www.nseindia.com/"})
            if code != 200 or b"in-bse-shp" not in (xml or b""):
                status = f"xbrl:http{code}"
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                with gzip.open(path, "wb") as f:
                    f.write(xml)
                status = "read"
            time.sleep(0.4)
        out.append({"symbol": symbol, "quarter_end": r["_day"], "record_id": r.get("recordId", ""), "submitted": nse_day(r.get("submissionDate") or ""),
                    "revised": r.get("revisedData") or "", "promoter_pct": r.get("pr_and_prgrp", ""), "public_pct": r.get("public_val", ""),
                    "xbrl": r["xbrl"], "status": status})
    return out or [{"symbol": symbol, "status": "no quarter-end filing"}]


def tables() -> tuple[int, int]:
    """_categories and _holders again from every XBRL on file."""
    cats, holders = [], []
    for path in sorted(XBRL.glob("*/*.xml.gz")):
        sym, q = path.parent.name, path.name[:10]
        with gzip.open(path, "rt", encoding="utf-8", errors="replace") as f:
            c, h = parse(f.read())
        cats += [dict(x, symbol=sym, quarter_end=q) for x in c]
        holders += [dict(x, symbol=sym, quarter_end=q) for x in h]
    F.write_rows(CATEGORIES, cats, CATEGORY_FIELDS)
    F.write_rows(HOLDERS, holders, HOLDER_FIELDS)
    return len(cats), len(holders)


def run(symbols: list[str], quarters: int, workers: int) -> None:
    index = {(r["symbol"], r.get("quarter_end", "")): r for r in read(INDEX)}
    done = 0

    def job(sym: str) -> None:
        nonlocal done
        rows = one(sym, quarters)
        with _lock:
            for r in rows:
                index[(r["symbol"], r.get("quarter_end", ""))] = r
            done += 1
            if done % 50 == 0 or done == len(symbols):
                F.write_rows(INDEX, sorted(index.values(), key=lambda r: (r["symbol"], r.get("quarter_end", ""))), INDEX_FIELDS)
                print(f"[shareholding] {done}/{len(symbols)} companies", flush=True)

    with cf.ThreadPoolExecutor(max_workers=max(1, workers)) as ex:
        list(ex.map(job, symbols))
    F.write_rows(INDEX, sorted(index.values(), key=lambda r: (r["symbol"], r.get("quarter_end", ""))), INDEX_FIELDS)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--only", default="")
    ap.add_argument("--quarters", type=int, default=6)
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--parse", action="store_true", help="only build the tables again from the XBRL on file")
    a = ap.parse_args()
    if not a.parse:
        with open(UNIVERSE, newline="") as f:
            universe = [r["symbol"] for r in csv.DictReader(f)]
        symbols = [s.strip().upper() for s in a.only.split(",") if s.strip()] or universe
        run(symbols, a.quarters, a.workers)
    n_c, n_h = tables()
    print(f"[shareholding] {n_c:,} category rows and {n_h:,} named holders from {len(list(XBRL.glob('*/*.xml.gz'))):,} filings", flush=True)


if __name__ == "__main__":
    main()
