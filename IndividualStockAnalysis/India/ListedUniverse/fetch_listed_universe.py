"""
fetch_listed_universe.py — every listed Indian company, from the exchanges.

The other stores cover the NiftyTotalMarket constituents and the 1,250
largest companies. Some questions — which companies belong to a theme —
need every listed name, down to the SME boards, because a theme's
specialists are often its smallest members. This script builds that
list from the exchanges' own files:

  1. NSE main board   nsearchives.nseindia.com/content/equities/EQUITY_L.csv
  2. NSE Emerge (SME) nsearchives.nseindia.com/emerge/corporates/content/SME_EQUITY_L.csv
  3. BSE              the daily equity bhavcopy, bseindia.com/download/BhavCopy/Equity/
                      (BSE's scrip-list API refuses scripted clients; the
                      bhavcopy lists every equity that traded that day)

One row per company (per ISIN). A company on both exchanges keeps its
NSE symbol and carries its BSE code alongside; a company listed only on
BSE is keyed by its BSE scrip code — the key screener.in and BSE's own
URLs use for it — with its BSE ticker in `ticker`.

Outputs (this folder):
  listed_universe.csv   symbol, company_name, exchange, series, isin,
                        bse_code, ticker, listing_date
  _fetch_log.csv        one row per source: status, rows, url, fetched at
  _README.md            what is here and how it was built

Usage:
  python3 fetch_listed_universe.py
"""

from __future__ import annotations

import csv
import datetime as dt
import io
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_CSV = HERE / "listed_universe.csv"
LOG_CSV = HERE / "_fetch_log.csv"
README = HERE / "_README.md"

NSE_MAIN = "https://nsearchives.nseindia.com/content/equities/EQUITY_L.csv"
NSE_SME = "https://nsearchives.nseindia.com/emerge/corporates/content/SME_EQUITY_L.csv"
BSE_BHAV = "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_{ymd}_F_0000.CSV"
BSE_LOOKBACK_DAYS = 10
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
FIELDS = ["symbol", "company_name", "exchange", "series", "isin", "bse_code", "ticker", "listing_date"]
# BSE series that are company equity. Left out: E and F (exchange-traded
# funds), G (government securities and gold bonds), IF (investment trusts).
BSE_EQUITY_SERIES = {"A", "B", "T", "X", "XT", "Z", "ZP", "M", "MT", "MS", "P", "R"}
BSE_SME_SERIES = {"M", "MT", "MS"}


def _get(url: str, referer: str, timeout: int = 60, retries: int = 3) -> tuple[int, bytes]:
    last = 0
    for attempt in range(retries):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": referer, "Accept": "*/*"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, resp.read()
        except urllib.error.HTTPError as e:
            last = e.code
            if e.code in (403, 404):
                return e.code, b""
        except Exception:                                   # noqa: BLE001 — retried
            last = 0
        time.sleep(1.5 * (attempt + 1))
    return last, b""


def _date(s: str) -> str:
    """'06-OCT-2008' / '05-Apr-24' -> ISO; '' when unreadable."""
    s = (s or "").strip()
    for fmt in ("%d-%b-%Y", "%d-%b-%y"):
        try:
            return dt.datetime.strptime(s.title(), fmt).date().isoformat()
        except ValueError:
            continue
    return ""


def _rows(text: str) -> list[dict]:
    """A CSV whose headers carry stray spaces, as NSE's do."""
    rd = csv.reader(io.StringIO(text))
    head = [h.strip().upper().replace(" ", "_") for h in next(rd, [])]
    return [dict(zip(head, [c.strip() for c in r])) for r in rd if any(c.strip() for c in r)]


def parse_nse_main(text: str) -> list[dict]:
    out = []
    for r in _rows(text):
        sym, isin = r.get("SYMBOL", ""), r.get("ISIN_NUMBER", "")
        if not sym or not isin.startswith("INE"):
            continue
        out.append({"symbol": sym, "company_name": r.get("NAME_OF_COMPANY", ""), "exchange": "NSE",
                    "series": r.get("SERIES", ""), "isin": isin, "bse_code": "", "ticker": sym,
                    "listing_date": _date(r.get("DATE_OF_LISTING", ""))})
    return out


def parse_nse_sme(text: str) -> list[dict]:
    out = []
    for r in _rows(text):
        sym, isin = r.get("SYMBOL", ""), r.get("ISIN_NUMBER", "")
        if not sym or not isin.startswith("INE"):
            continue
        out.append({"symbol": sym, "company_name": r.get("NAME_OF_COMPANY", ""), "exchange": "NSE-SME",
                    "series": r.get("SERIES", ""), "isin": isin, "bse_code": "", "ticker": sym,
                    "listing_date": _date(r.get("DATE_OF_LISTING", ""))})
    return out


def parse_bse_bhav(text: str) -> list[dict]:
    out = []
    for r in csv.DictReader(io.StringIO(text)):
        isin, series = (r.get("ISIN") or "").strip(), (r.get("SctySrs") or "").strip()
        code = (r.get("FinInstrmId") or "").strip()
        if (r.get("FinInstrmTp") or "").strip() != "STK" or series not in BSE_EQUITY_SERIES:
            continue
        if not isin.startswith("INE") or not code.isdigit():
            continue
        out.append({"symbol": code, "company_name": " ".join((r.get("FinInstrmNm") or "").split()),
                    "exchange": "BSE-SME" if series in BSE_SME_SERIES else "BSE", "series": series, "isin": isin,
                    "bse_code": code, "ticker": (r.get("TckrSymb") or "").strip(), "listing_date": ""})
    return out


def merge(nse_main: list[dict], nse_sme: list[dict], bse: list[dict]) -> list[dict]:
    """One row per ISIN: NSE main board first, then NSE Emerge, then BSE.
    A row that also trades on BSE carries its BSE code."""
    by_isin: dict[str, dict] = {}
    for r in nse_main + nse_sme:
        by_isin.setdefault(r["isin"], dict(r))
    taken = {r["symbol"] for r in by_isin.values()}
    for r in bse:
        hit = by_isin.get(r["isin"])
        if hit is not None:
            hit["bse_code"] = hit["bse_code"] or r["bse_code"]
        elif r["symbol"] not in taken:
            by_isin[r["isin"]] = dict(r)
            taken.add(r["symbol"])
    return sorted(by_isin.values(), key=lambda r: (r["exchange"], r["symbol"]))


def latest_bse_bhav(today: dt.date | None = None, get=_get) -> tuple[str, str, str]:
    """(text, url, status) of the newest bhavcopy within the look-back."""
    today = today or dt.date.today()
    for back in range(BSE_LOOKBACK_DAYS + 1):
        d = today - dt.timedelta(days=back)
        if d.weekday() >= 5:
            continue
        url = BSE_BHAV.format(ymd=d.strftime("%Y%m%d"))
        code, body = get(url, "https://www.bseindia.com/")
        if code == 200 and body[:6] == b"TradDt":
            return body.decode("utf-8", "replace"), url, "ok"
    return "", "", f"no bhavcopy in the last {BSE_LOOKBACK_DAYS} days"


def read_stored(path: Path | None = None) -> list[dict]:
    path = path or OUT_CSV
    if not path.exists():
        return []
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def run(get=_get, today: dt.date | None = None) -> dict:
    """Pull the three lists and rewrite the store. A source that fails
    keeps its stored rows, and the log says so — a partial pull never
    shrinks the list silently."""
    stamp = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    stored = read_stored()
    log, parts = [], {}
    for key, url, parse, ref, exchanges in (
            ("nse_main", NSE_MAIN, parse_nse_main, "https://www.nseindia.com/", {"NSE"}),
            ("nse_sme", NSE_SME, parse_nse_sme, "https://www.nseindia.com/", {"NSE-SME"})):
        code, body = get(url, ref)
        rows = parse(body.decode("utf-8", "replace")) if code == 200 and body else []
        if rows:
            status = "ok"
        else:
            rows = [r for r in stored if r["exchange"] in exchanges]
            status = f"failed:http{code} — kept {len(rows)} stored rows"
        parts[key] = rows
        log.append({"source": key, "status": status, "rows": len(rows), "url": url, "fetched": stamp})
    text, url, status = latest_bse_bhav(today, get)
    bse = parse_bse_bhav(text) if text else []
    if not bse:
        bse = [{**r, "symbol": r["bse_code"] or r["symbol"]} for r in stored if r.get("bse_code")]
        status = f"failed: {status} — kept {len(bse)} stored rows"
    log.append({"source": "bse_bhavcopy", "status": status, "rows": len(bse), "url": url, "fetched": stamp})
    rows = merge(parts["nse_main"], parts["nse_sme"], bse)
    with open(OUT_CSV, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    with open(LOG_CSV, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["source", "status", "rows", "url", "fetched"])
        w.writeheader()
        w.writerows(log)
    counts: dict[str, int] = {}
    for r in rows:
        counts[r["exchange"]] = counts.get(r["exchange"], 0) + 1
    README.write_text(_readme(stamp, rows, counts, log))
    return {"rows": len(rows), "by_exchange": counts, "log": log}


def _readme(stamp: str, rows: list[dict], counts: dict, log: list[dict]) -> str:
    return f"""# Listed universe — every listed Indian company

**Generated:** {stamp}
**Rows:** {len(rows):,} companies — {', '.join(f'{k} {v:,}' for k, v in sorted(counts.items()))}

## What is here
- `listed_universe.csv` — `{', '.join(FIELDS)}`. One row per company
  (per ISIN). `exchange` is where the row's `symbol` trades: `NSE` (main
  board), `NSE-SME` (Emerge), `BSE`, `BSE-SME`. A company on both
  exchanges keeps its NSE symbol and carries `bse_code`; a BSE-only
  company is keyed by its BSE scrip code, with its BSE ticker in `ticker`.
- `onboarded_companies.csv` — the companies outside the NiftyTotalMarket
  stores whose statements, calls, reports and filings have been brought
  INTO those stores by `onboard_companies.py`, with what was found for each.
- `_fetch_log.csv`, `_onboard_log.csv` — what each run did.

## Sources
{chr(10).join(f"- `{r['source']}`: {r['status']}, {r['rows']:,} rows — {r['url'] or 'no file'}" for r in log)}

BSE's scrip-list API refuses scripted clients, so BSE is read from its
daily equity bhavcopy: every equity that traded that day. A BSE company
that did not trade that day is absent until a later run. Exchange-traded
funds, government securities and investment trusts are left out.

## Reproducibility
`python3 fetch_listed_universe.py` · `python3 onboard_companies.py --only QUICKHEAL,TAC`
"""


def main() -> None:
    res = run()
    for r in res["log"]:
        print(f"[{r['source']}] {r['status']} ({r['rows']} rows)", file=sys.stderr)
    print(f"wrote {OUT_CSV} ({res['rows']:,} companies: {res['by_exchange']})")


if __name__ == "__main__":
    main()
