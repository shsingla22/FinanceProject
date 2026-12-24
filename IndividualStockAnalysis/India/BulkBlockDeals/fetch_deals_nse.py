"""
fetch_deals_nse.py — NSE's bulk deals and block deals, for the whole exchange, day by day.

    python3 fetch_deals_nse.py --only SONACOMS,ETERNAL      # these companies, the last 760 days
    python3 fetch_deals_nse.py --only SONACOMS --days 400

A bulk deal is a trade (or the day's trades) of one client in one stock adding up to more than 0.5% of the company's
shares; NSE publishes the client's name each day. A block deal is a single trade of at least ₹10 crore done in the
special block window. Both name the buyer or seller, so they show who the big buyers were on a day of heavy volume.

NSE's historical-deals service answers at most 70 rows a request, so the whole exchange cannot be read day by day (a
busy day has more than 170 bulk deals). It is asked company by company instead, in windows of half a year; a window
that comes back full (70 rows) is split in two and asked again. A company asked again replaces its rows on file.

Writes to BulkBlockDeals/NSE/:
  _bulk.csv.gz, _block.csv.gz   date, symbol, security, client, side, quantity, price, remarks
  _fetch_log.csv                each window read: kind, symbol, from, to, rows, read_at
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDIA = HERE.parent
sys.path.insert(0, str(INDIA / "ExchangeFilings"))
import fetch_filings as F                     # noqa: E402  (NSE's session, headers and retries)

OUT = HERE / "NSE"
FILES = {"bulk": OUT / "_bulk.csv.gz", "block": OUT / "_block.csv.gz"}
LOG = OUT / "_fetch_log.csv"
API = "https://www.nseindia.com/api/historicalOR/bulk-block-short-deals?optionType={kind}_deals&from={frm}&to={to}"
HEADERS = {"Accept": "application/json", "Referer": "https://www.nseindia.com/report-detail/display-bulk-and-block-deals"}
FIELDS = ["date", "symbol", "security", "client", "side", "quantity", "price", "remarks"]
DAYS = 760


def day(s: str) -> str:
    try:
        return dt.datetime.strptime(s.strip()[:11], "%d-%b-%Y").date().isoformat()
    except ValueError:
        return ""


def rows_of(data: list[dict]) -> list[dict]:
    return [{"date": day(r.get("BD_DT_DATE") or ""), "symbol": (r.get("BD_SYMBOL") or "").strip(), "security": (r.get("BD_SCRIP_NAME") or "").strip(),
             "client": " ".join((r.get("BD_CLIENT_NAME") or "").split()), "side": (r.get("BD_BUY_SELL") or "").strip().upper(),
             "quantity": r.get("BD_QTY_TRD"), "price": r.get("BD_TP_WATP"), "remarks": "" if r.get("BD_REMARKS") in (None, "-") else r["BD_REMARKS"]}
            for r in data]


PAGE = 70                      # the most rows NSE answers to one request
WINDOW = 180                   # days asked at once


def window(kind: str, symbol: str, a: dt.date, b: dt.date) -> list[dict]:
    """The deals of one company in [a, b]; a window that comes back full is split and asked again."""
    code, body = F.get(API.format(kind=kind, frm=a.strftime("%d-%m-%Y"), to=b.strftime("%d-%m-%Y")) + "&symbol=" + symbol, timeout=180, headers=HEADERS)
    try:
        data = json.loads(body).get("data") if code == 200 and body else None
    except (ValueError, AttributeError):
        data = None
    if not isinstance(data, list):
        raise RuntimeError(f"the {kind} deals of {symbol} could not be read for {a}→{b} (http {code})")
    time.sleep(0.5)
    if len(data) >= PAGE and a < b:
        mid = a + (b - a) // 2
        return window(kind, symbol, a, mid) + window(kind, symbol, mid + dt.timedelta(days=1), b)
    with open(LOG, "a", newline="") as f:
        csv.writer(f).writerow([kind, symbol, a, b, len(data), dt.datetime.now().isoformat(timespec="seconds")])
    return [r for r in rows_of(data) if r["symbol"] == symbol]


def run(symbols: list[str], days: int, end: dt.date) -> None:
    for kind, path in FILES.items():
        keep = [r for r in F.read_rows(path) if r["symbol"] not in set(symbols)]
        new = []
        for sym in symbols:
            a = end - dt.timedelta(days=days)
            while a <= end:
                b = min(end, a + dt.timedelta(days=WINDOW - 1))
                new += window(kind, sym, a, b)
                a = b + dt.timedelta(days=1)
        rows = sorted(keep + new, key=lambda r: (r["date"], r["symbol"], r["client"], r["side"]))
        F.write_rows(path, rows, FIELDS)
        print(f"[deals] {kind}: {len(new):,} rows for {len(symbols)} companies; {len(rows):,} on file", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--only", required=True, help="comma-separated NSE symbols")
    ap.add_argument("--days", type=int, default=DAYS)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    run([s.strip().upper() for s in a.only.split(",") if s.strip()], a.days, dt.date.today())


if __name__ == "__main__":
    main()
