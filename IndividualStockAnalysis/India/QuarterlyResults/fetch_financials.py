"""
Refresh the company financials of every company in the price store
(PriceVolume/NiftyTotalMarket/_universe.csv: the Nifty Total Market members, the
rest of the 1,250 largest companies and any company added by hand), from the same
source and in the same formats as ../ProfitStatement/fetch_profit_loss.py and
../BalanceSheet/fetch_balance_sheets.py, and add what those leave out:

  QuarterlyResults/NiftyTotalMarket/{SYMBOL}.csv   the Quarterly Results table (13 quarters: Sales, Expenses,
                                                   Operating Profit, OPM %, Other Income, Interest, Depreciation,
                                                   Profit before tax, Tax %, Net Profit, EPS) and its breakdowns
                                                   (Expenses, Other Income, Net Profit: exceptional items …)
  QuarterlyResults/NiftyTotalMarket/_companies.csv one row per company: the basis (consolidated / standalone) of
                                                   each table, its broad industry and industry, when it was read
  ProfitStatement/NiftyTotalMarket/{SYMBOL}.csv    annual profit and loss, with its breakdowns (refreshed)
  BalanceSheet/NiftyTotalMarket/{SYMBOL}.csv       annual balance sheet, with its breakdowns (refreshed)
  …/_all_*_long.csv, …/_fetch_log.csv              rebuilt at the end from the per-company files

Each company's page is read once: consolidated figures, and the standalone page as well when the consolidated one has
under 8 quarters or 4 years, or its latest quarter is over 200 days old; of the two, each table keeps the view with the
newest results (then the longer history; consolidated on a tie). The breakdowns come from the page's schedules
endpoint, as in the two earlier fetchers. A company whose page cannot be read keeps the files it had.

  python3 fetch_financials.py                  # every company (resumes: one read today is not read again)
  python3 fetch_financials.py --only CENTUM    # some companies
  python3 fetch_financials.py --again          # read every company again, even those read today
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import csv
import datetime as dt
import html as H
import json
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDIA = HERE.parent
UNIVERSE = INDIA / "PriceVolume" / "NiftyTotalMarket" / "_universe.csv"
OUT_Q = HERE / "NiftyTotalMarket"
OUT_PL = INDIA / "ProfitStatement" / "NiftyTotalMarket"
OUT_BS = INDIA / "BalanceSheet" / "NiftyTotalMarket"

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
DELAY = 0.4                 # seconds between one worker's requests, as in the earlier fetchers
TIMEOUT = 30
SECTIONS = {                # section id → the expandable parents whose breakdowns are read
    "quarters": ["Expenses", "Other Income", "Net Profit"],        # the page offers no Sales breakdown (now)
    "profit-loss": ["Expenses", "Other Income", "Net Profit"],
    "balance-sheet": ["Fixed Assets", "Borrowings", "Other Liabilities", "Other Assets"],
}
PERIOD = re.compile(r"^(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{4}$")
_lock = threading.Lock()


def log(msg: str) -> None:
    print(f"[financials] {msg}", flush=True)


def get(url: str, json_endpoint: bool = False) -> tuple[int, str | None]:
    """GET with the earlier fetchers' headers; on 429/5xx it waits and tries again (up to 5 times)."""
    headers = {"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9", "Referer": "https://www.screener.in/",
               "Accept": "*/*" if json_endpoint else "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"}
    if json_endpoint:
        headers["X-Requested-With"] = "XMLHttpRequest"
    wait = 5.0
    for _ in range(5):
        time.sleep(DELAY)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=TIMEOUT) as r:
                return r.status, r.read().decode("utf-8", errors="ignore")
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504):
                ra = e.headers.get("Retry-After") if e.headers else None
                time.sleep(float(ra) if ra and ra.isdigit() else wait)
                wait *= 2
                continue
            return e.code, None
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            time.sleep(wait)
            wait *= 2
    return 0, None


def _num(s: str) -> float | None:
    s = H.unescape(str(s)).replace(",", "").replace("%", "").strip()
    try:
        return float(s)
    except ValueError:
        return None


def parse_section(page: str, sid: str) -> tuple[list[str], dict[str, list[float | None]]] | None:
    """The table of one section: (period columns, {line item: values}). Trailing summary columns are dropped."""
    m = re.search(rf'<section[^>]*id="{sid}"[^>]*>(.*?)</section>', page, re.S)
    if not m:
        return None
    block = m.group(1)
    heads = [H.unescape(t).strip() for t in re.findall(r"<th[^>]*>\s*([^<]*?)\s*</th>", block, re.S)]
    idx = [i for i, h in enumerate(heads) if PERIOD.match(h)]
    if not idx:
        return None
    cols = [heads[i] for i in idx]
    data: dict[str, list[float | None]] = {}
    for label_cell, rest in re.findall(r'<tr[^>]*>\s*<td[^>]*class="text"[^>]*>(.*?)</td>(.*?)</tr>', block, re.S):
        label = H.unescape(re.sub(r"<[^>]+>", "", label_cell)).replace("\xa0", " ").strip()
        label = re.sub(r"\s*\+\s*$", "", label).strip()
        if not label:
            continue
        vals = [_num(v) for v in re.findall(r"<td[^>]*>\s*([^<]*?)\s*</td>", rest, re.S)]
        # the first cell is the label column; values follow in header order (header 0 is the label header)
        data[label] = [vals[i - 1] if 0 <= i - 1 < len(vals) else None for i in idx]
    return (cols, data) if data else None


def parse_schedule(body: str, cols: list[str]) -> dict[str, list[float | None]]:
    try:
        obj = json.loads(body)
    except json.JSONDecodeError:
        return {}
    out = {}
    for label, by_col in (obj or {}).items():
        if isinstance(by_col, dict):
            out[label.strip()] = [_num(by_col.get(c, "")) for c in cols]
    return out


def industry(page: str) -> dict[str, str]:
    out = {}
    for href, title, name in re.findall(r'<a href="(/market/[^"]+)"[^>]*title="([^"]+)"[^>]*>\s*([^<]+?)\s*</a>', page):
        key = {"Broad Industry": "broad_industry", "Industry": "industry", "Sector": "sector",
               "Broad Sector": "broad_sector"}.get(title.strip())
        if key:
            out[key] = H.unescape(name).strip()
            out[key + "_code"] = href.strip("/").split("/")[-1]
    return out


def n_results(sec) -> int:
    """How many quarters (or years) carry a Sales or Revenue figure."""
    if not sec:
        return 0
    cols, data = sec
    row = data.get("Sales") or data.get("Revenue") or next(iter(data.values()))
    return sum(1 for v in row if v is not None)


def last_result(sec) -> dt.date | None:
    """The end of the latest period that carries a Sales or Revenue figure."""
    if not sec:
        return None
    cols, data = sec
    row = data.get("Sales") or data.get("Revenue") or next(iter(data.values()))
    ends = [period_end(c) for c, v in zip(cols, row) if v is not None]
    return max(ends) if ends else None


def period_end(label: str) -> dt.date:
    import calendar
    mon, yr = label.split()
    m = list(calendar.month_abbr).index(mon)
    return dt.date(int(yr), m, calendar.monthrange(int(yr), m)[1])


STALE_DAYS = 200            # a consolidated table whose latest quarter is older than this: read the standalone page too


BSE_CODE: dict[str, str] = {}      # symbol → BSE code, from the universe (for a page found under another name)


def renamed_page(symbol: str) -> str | None:
    """The page's name when the source has renamed the company (ICICIPRULI → ICICILIFE): its search by the company's
    BSE code, when that gives exactly one company."""
    code = BSE_CODE.get(symbol)
    if not code:
        return None
    status, body = get(f"https://www.screener.in/api/company/search/?{urllib.parse.urlencode({'q': code})}", True)
    if status != 200 or not body:
        return None
    try:
        hits = [h for h in json.loads(body) if h.get("id")]
    except ValueError:
        return None
    m = re.match(r"^/company/([^/]+)/", hits[0].get("url", "")) if len(hits) == 1 else None
    return urllib.parse.unquote(m.group(1)) if m and m.group(1) != symbol else None


def page_for(symbol: str, slug: str | None = None) -> dict:
    """Both views of the company's page as needed: {'consolidated': html, 'standalone': html} (and 'renamed': the
    page's name when it is not the symbol)."""
    enc = urllib.parse.quote(slug or symbol, safe="")
    out = {}
    code, html = get(f"https://www.screener.in/company/{enc}/consolidated/")
    if code == 200 and html and 'id="quarters"' in html:
        out["consolidated"] = html
    cq = n_results(parse_section(out["consolidated"], "quarters")) if out else 0
    cp = n_results(parse_section(out["consolidated"], "profit-loss")) if out else 0
    cl = last_result(parse_section(out["consolidated"], "quarters")) if out else None
    stale = cl is None or (dt.date.today() - cl).days > STALE_DAYS
    if cq < 8 or cp < 4 or stale:
        code, html = get(f"https://www.screener.in/company/{enc}/")
        if code == 200 and html and 'id="quarters"' in html:
            out["standalone"] = html
    if not out and slug is None and (other := renamed_page(symbol)):
        out = page_for(symbol, other)
        if out:
            out["renamed"] = other
    return out


def pick(pages: dict, sid: str):
    """The view whose latest result is the newest, then the one with the most results (consolidated on a tie): a
    company that stopped filing consolidated results is read from its standalone ones."""
    best, best_key = None, None
    for view in ("consolidated", "standalone"):
        if view in pages:
            sec = parse_section(pages[view], sid)
            if not sec:
                continue
            key = (last_result(sec) or dt.date.min, n_results(sec))
            if best is None or key > best_key:
                best, best_key = (view, sec), key
    return best


def write_wide(path: Path, cols: list[str], rows: list[tuple[str, str, list]]) -> None:
    tmp = path.with_suffix(".tmp")
    with open(tmp, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["", "parent_line_item"] + cols)
        for label, parent, vals in rows:
            w.writerow([label, parent] + ["" if v is None else v for v in vals])
    tmp.replace(path)


def fname(symbol: str) -> str:
    return symbol.replace("&", "_AND_")


def one(symbol: str) -> dict:
    pages = page_for(symbol)
    if not pages:
        return {"symbol": symbol, "status": "no_page"}
    renamed = pages.pop("renamed", "")
    # the industry: a stub consolidated page (a company with little or nothing consolidated) carries none, so the
    # standalone page's is used, read for the purpose if need be
    ind = industry(pages.get("consolidated", "")) or industry(pages.get("standalone", ""))
    if not ind and "standalone" not in pages:
        code, html = get(f"https://www.screener.in/company/{urllib.parse.quote(renamed or symbol, safe='')}/")
        ind = industry(html) if code == 200 and html else {}
    rec = {"symbol": symbol, "status": "ok", "read_at": dt.datetime.now().isoformat(timespec="seconds"),
           "source_page": renamed, **ind}
    for sid, outdir in (("quarters", OUT_Q), ("profit-loss", OUT_PL), ("balance-sheet", OUT_BS)):
        got = pick(pages, sid)
        key = {"quarters": "quarters", "profit-loss": "annual_pl", "balance-sheet": "balance_sheet"}[sid]
        if not got:
            rec[key] = "none"
            continue
        view, (cols, data) = got
        cid = re.search(r'data-company-id="(\d+)"', pages[view])
        rows = [(k, "", v) for k, v in data.items()]
        sched = []
        for parent in SECTIONS[sid]:
            if parent not in data or not cid:
                continue
            q = {"parent": parent, "section": sid}
            if view == "consolidated":
                q["consolidated"] = ""
            code, body = get(f"https://www.screener.in/api/company/{cid.group(1)}/schedules/?{urllib.parse.urlencode(q)}", True)
            sub = parse_schedule(body, cols) if code == 200 and body else {}
            rows += [(k, parent, v) for k, v in sub.items()]
            sched.append(f"{parent}={len(sub) if code == 200 else 'HTTP' + str(code)}")
        outdir.mkdir(parents=True, exist_ok=True)
        write_wide(outdir / f"{fname(symbol)}.csv", cols, rows)
        rec[key] = f"{view}:{len(cols)}:{cols[0]}..{cols[-1]}"
        rec[key + "_schedules"] = ",".join(sched)
    return rec


def read_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


COMPANY_FIELDS = ["symbol", "status", "read_at", "source_page", "quarters", "annual_pl", "balance_sheet", "broad_industry",
                  "broad_industry_code", "industry", "industry_code", "sector", "sector_code", "broad_sector",
                  "broad_sector_code", "quarters_schedules", "annual_pl_schedules", "balance_sheet_schedules"]


def save_companies(recs: dict) -> None:
    with open(OUT_Q / "_companies.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, COMPANY_FIELDS, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for s in sorted(recs):
            w.writerow(recs[s])


def rebuild_long(outdir: Path, long_name: str, symbols: list[str], value_col: str = "value") -> int:
    """Every company file in the folder: the universe's, and those kept from earlier index lists."""
    have = {p.stem.replace("_AND_", "&") for p in outdir.glob("*.csv") if not p.stem.startswith("_")}
    symbols = sorted(set(symbols) | have)
    n = 0
    with open(outdir / long_name, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["nse_symbol", "year", "line_item", "parent_line_item", value_col])
        for s in symbols:
            p = outdir / f"{fname(s)}.csv"
            if not p.exists():
                continue
            with open(p, newline="") as f:
                r = csv.reader(f)
                head = next(r)
                for row in r:
                    for col, v in zip(head[2:], row[2:]):
                        w.writerow([s, col, row[0], row[1], v])
                        n += 1
    return n


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--only", default="")
    ap.add_argument("--again", action="store_true")
    ap.add_argument("--workers", type=int, default=3)
    args = ap.parse_args()
    uni = read_csv(UNIVERSE)
    symbols = [r["symbol"] for r in uni]
    BSE_CODE.update({r["symbol"]: (r.get("bse_code") or "").strip() for r in uni})
    OUT_Q.mkdir(parents=True, exist_ok=True)
    recs = {r["symbol"]: r for r in read_csv(OUT_Q / "_companies.csv")}
    today = dt.date.today().isoformat()
    todo = [s.strip().upper() for s in args.only.split(",") if s.strip()] or [
        s for s in symbols if args.again or not (recs.get(s, {}).get("status") == "ok" and recs[s].get("read_at", "")[:10] == today)]
    log(f"{len(symbols)} companies; {len(todo)} to read ({args.workers} at a time)")
    done = 0

    def run(sym: str) -> None:
        nonlocal done
        try:
            rec = one(sym)
        except Exception as e:                      # one company's failure never stops the run
            rec = {"symbol": sym, "status": f"error:{type(e).__name__}:{e}"[:200]}
        with _lock:
            if rec["status"] == "ok" or sym not in recs:
                recs[sym] = rec
            else:
                recs[sym] = {**recs[sym], "status": rec["status"]}
            done += 1
            if done % 25 == 0 or done == len(todo):
                save_companies(recs)
                log(f"{done}/{len(todo)} read; {sum(1 for r in recs.values() if r.get('status') == 'ok')} ok on file")

    with cf.ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        list(ex.map(run, todo))
    save_companies(recs)
    # the long files and fetch logs, over every company of the universe
    # (the column names the two earlier fetchers' long files used)
    for outdir, long_name, key, col in ((OUT_Q, "_all_quarterly_results_long.csv", "quarters", "value"),
                                        (OUT_PL, "_all_profit_loss_long.csv", "annual_pl", "value"),
                                        (OUT_BS, "_all_balance_sheets_long.csv", "balance_sheet", "value_rs_cr")):
        n = rebuild_long(outdir, long_name, symbols, col)
        with open(outdir / "_fetch_log.csv", "w", newline="") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(["nse_symbol", "status", "read_at"])
            for s in symbols:
                r = recs.get(s, {})
                w.writerow([s, (r.get("status") or "not_read") + (":" + r.get(key, "") if r.get(key) else ""), r.get("read_at", "")])
        log(f"{outdir.relative_to(INDIA)}: {n:,} long rows")
    bad = [s for s in symbols if recs.get(s, {}).get("status") != "ok"]
    log(f"done; {len(symbols) - len(bad)} ok, {len(bad)} not: {', '.join(bad[:30])}")


if __name__ == "__main__":
    main()
