"""
onboard_companies.py — bring a company outside the stores INTO the stores.

The statement, call, report and filing stores were built for the
NiftyTotalMarket constituents. A company outside them — a small-cap, an
SME-board listing, a BSE-only name, or a universe member nobody had
fetched — has nothing on file, so no skill can read it. This script
fetches such a company from the same sources, with the stores' OWN
fetchers, and writes it where every skill already looks:

  ProfitStatement / BalanceSheet / CashFlow / WorkingCapital
        NiftyTotalMarket/{SYMBOL}.csv, and its rows in _all_*_long.csv
  StockInfo/Nifty500/{SYMBOL}.csv, and its rows in _all_stock_info_long.csv
  ConferenceCalls/NiftyTotalMarket/{SYMBOL}.pdf
  AnnualReports/NiftyTotalMarket/{SYMBOL}/ · InvestorPresentations/NiftyTotalMarket/{SYMBOL}/
  ManagementInfo/NiftyTotalMarket/{SYMBOL}.csv
  Announcements/NiftyTotalMarket/_all_filings.csv.gz and text/first/
        (NSE's corporate-announcements feed for the one company)

Nothing is re-implemented: each store's fetch script is loaded and its
own per-company function is called, so a company onboarded here is
byte-for-byte what a full run of that script would have written. Every
store's _fetch_log.csv gets the company's row.

The company must be on the exchange lists (listed_universe.csv); its key
is its NSE symbol, or its BSE scrip code when it is listed only on BSE —
the key screener.in uses. What was found for it is recorded in
onboarded_companies.csv; a store that has nothing for the company (an
SME with no conference calls) says so there and is not an error.

  python3 onboard_companies.py --only QUICKHEAL,TAC --reason "cyber security candidates"
  python3 onboard_companies.py --only QUICKHEAL --force          # fetch again
  python3 onboard_companies.py --only TAC --skip filings,management_info
  python3 onboard_companies.py --rebuild-long                    # re-add onboarded rows to the _all_*_long.csv files
  python3 onboard_companies.py --relabel                         # clean the year labels of companies already onboarded
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import importlib.util
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
INDIA = HERE.parent
UNIVERSE = "NiftyTotalMarket"
LISTED = HERE / "listed_universe.csv"
REGISTRY = HERE / "onboarded_companies.csv"
ONBOARD_LOG = HERE / "_onboard_log.csv"
CONSTITUENTS = INDIA / UNIVERSE / "niftytotalmarket_constituents.csv"
FILINGS_FROM = dt.date(2024, 4, 1)          # where the stored filings begin
STEPS = ("profit_loss", "balance_sheet", "cash_flow", "working_capital", "stock_info", "concalls", "documents",
         "management_info", "filings")
REG_FIELDS = ["symbol", "company_name", "exchange", "isin", "bse_code", "ticker", "in_constituents", "reason",
              "onboarded_on", "profit_loss", "balance_sheet", "cash_flow", "working_capital", "stock_info",
              "concalls", "annual_reports", "presentations", "management_info", "filings"]

# store -> (fetch script, per-company function, output folder, long file)
STATEMENTS = {
    "profit_loss": ("ProfitStatement/fetch_profit_loss.py", "fetch_company_detailed",
                    INDIA / "ProfitStatement" / UNIVERSE, "_all_profit_loss_long.csv"),
    "balance_sheet": ("BalanceSheet/fetch_balance_sheets.py", "fetch_company_detailed",
                      INDIA / "BalanceSheet" / UNIVERSE, "_all_balance_sheets_long.csv"),
    "cash_flow": ("CashFlow/fetch_cash_flow.py", "fetch_company_detailed",
                  INDIA / "CashFlow" / UNIVERSE, "_all_cash_flow_long.csv"),
    "working_capital": ("WorkingCapital/fetch_working_capital.py", "fetch_company",
                        INDIA / "WorkingCapital" / UNIVERSE, "_all_working_capital_long.csv"),
}
STOCKINFO_DIR = INDIA / "StockInfo" / "Nifty500"
CALLS_DIR = INDIA / "ConferenceCalls" / UNIVERSE
REPORTS_DIR = INDIA / "AnnualReports" / UNIVERSE
DECKS_DIR = INDIA / "InvestorPresentations" / UNIVERSE
MGMT_DIR = INDIA / "ManagementInfo" / UNIVERSE

_MODULES: dict[str, object] = {}


def fetcher(rel: str):
    """A store's own fetch script, loaded once under a private name."""
    if rel not in _MODULES:
        path = INDIA / rel
        name = "_store_" + path.stem
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        sys.modules[name] = mod
        sys.path.insert(0, str(path.parent))          # a fetch script may import its neighbours
        try:
            spec.loader.exec_module(mod)
        finally:
            sys.path.remove(str(path.parent))
        _MODULES[rel] = mod
    return _MODULES[rel]


def safe(sym: str) -> str:
    return sym.replace("&", "_AND_")


# ------------------------------------------------------------ small stores

def read_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    tmp.replace(path)


def listed() -> dict[str, dict]:
    return {r["symbol"]: r for r in read_csv(LISTED)}


def constituents() -> dict[str, dict]:
    return {r["nse_symbol"]: r for r in read_csv(CONSTITUENTS)}


def registry() -> dict[str, dict]:
    return {r["symbol"]: r for r in read_csv(REGISTRY)}


def upsert_log(path: Path, sym: str, status: str, key: str = "nse_symbol") -> None:
    """The company's row in a store's _fetch_log.csv, replaced or added
    at the end. Done on the text: every other row stays as the store's
    own fetcher wrote it, line endings included."""
    import io                                               # noqa: PLC0415
    raw = path.read_bytes().decode("utf-8", "replace") if path.exists() else ""
    eol = "\r\n" if "\r\n" in raw else "\n"
    lines = raw.splitlines()
    head = lines[0] if lines else f"{key},status"
    cols = next(csv.reader([head]))
    k = cols.index(key) if key in cols else 0
    kept = [ln for ln in lines[1:] if ln.strip() and (next(csv.reader([ln]), [""]) + [""] * (k + 1))[k] != sym]
    buf = io.StringIO()
    csv.writer(buf, lineterminator="").writerow([sym if c == key else status if c == "status" else "" for c in cols])
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_bytes((eol.join([head] + kept + [buf.getvalue()]) + eol).encode("utf-8"))
    tmp.replace(path)


def upsert_long(path: Path, sym: str, long_rows: list[dict]) -> int:
    """The company's rows in a store's long file: its old rows out, the
    new ones appended. Done on the text, so every other company's rows
    stay exactly as the store's own fetcher wrote them."""
    head = ""
    kept: list[str] = []
    if path.exists():
        with open(path, newline="") as fh:
            head = fh.readline()
            prefix = sym + ","
            # a RECORD can span lines (a quoted value with a line break in it): it goes or stays whole
            drop = inside = False
            for ln in fh:
                if not inside:
                    drop = ln.startswith(prefix)
                if ln.count('"') % 2:
                    inside = not inside
                if not drop:
                    kept.append(ln)
    if not head:
        if not long_rows:
            return 0
        head = ",".join(long_rows[0].keys()) + "\n"
    cols = [c.strip() for c in head.strip().split(",")]
    add = ""
    if long_rows:
        df = pd.DataFrame(long_rows)
        # the stores name the value column differently (value / value_rs_cr): follow the file
        for c in cols:
            if c not in df.columns:
                alt = next((x for x in df.columns if x not in cols), None)
                if alt is None:
                    df[c] = ""
                else:
                    df = df.rename(columns={alt: c})
        add = df[cols].to_csv(index=False, header=False, lineterminator="\n")
    if kept and not kept[-1].endswith("\n"):
        kept[-1] += "\n"
    tmp = path.with_suffix(".csv.tmp")
    with open(tmp, "w", newline="") as fh:
        fh.write(head if head.endswith("\n") else head + "\n")
        fh.writelines(kept)
        fh.write(add)
    tmp.replace(path)
    return len(long_rows)


# ---------------------------------------------------------------- the steps

def clean_label(label) -> tuple[str, bool]:
    """A statement column label as the stores key it: 'Mar 2022'.
    screener.in marks a year whose figures are standalone (the years
    before a company published consolidated accounts) as
    'Mar 2022 <newline> (S)'; the mark is taken off the label — and
    reported — because every skill looks a year up by 'Mar 2022'."""
    text = " ".join(str(label).split())
    marked = text.endswith("(S)")
    return (text[:-3].strip() if marked else text), marked


def clean_statement(df, long_rows: list[dict]) -> tuple[object, list[dict], int]:
    """(df, long rows, number of standalone-marked years) with clean labels."""
    marks = 0
    cols = []
    for c in df.columns:
        label, marked = clean_label(c)
        marks += marked
        cols.append(label)
    df = df.copy()
    df.columns = cols
    df = df.loc[:, ~df.columns.duplicated()]
    out = []
    for r in long_rows:
        r = dict(r)
        if "year" in r:
            r["year"] = clean_label(r["year"])[0]
        out.append(r)
    return df, out, marks


def step_statement(sym: str, store: str, force: bool) -> str:
    rel, fn, out_dir, long_name = STATEMENTS[store]
    path = out_dir / f"{safe(sym)}.csv"
    if path.exists() and not force:
        return "on file"
    mod = fetcher(rel)
    df, long_rows, status = getattr(mod, fn)(sym)
    if df is None:
        upsert_log(out_dir / "_fetch_log.csv", sym, status)
        return f"none: {status}"
    df, long_rows, marks = clean_statement(df, long_rows)
    if marks:
        status += f":standalone_years={marks}"
    df.to_csv(path)
    upsert_long(out_dir / long_name, sym, long_rows)
    upsert_log(out_dir / "_fetch_log.csv", sym, status)
    return f"ok: {status}"[:160]


YAHOO_UA = "Mozilla/5.0 (X11; Linux x86_64)"     # the agent the price store's other fetcher uses; Yahoo refuses longer ones


def _yahoo_get(url: str) -> tuple[int, str | None]:
    import urllib.error                                     # noqa: PLC0415
    import urllib.request                                   # noqa: PLC0415
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": YAHOO_UA})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.status, resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 404, None
        except Exception:                                   # noqa: BLE001 — retried
            pass
        time.sleep(1.5 * (attempt + 1))
    return 0, None


def relabel(note=print) -> dict[str, int]:
    """Give every onboarded company's statement files clean year labels
    (see clean_label) and rewrite its rows in the long files to match —
    for companies fetched before the labels were cleaned on the way in."""
    fixed: dict[str, int] = {}
    for sym in registry():
        for store, (rel, _fn, out_dir, long_name) in STATEMENTS.items():
            path = out_dir / f"{safe(sym)}.csv"
            if not path.exists():
                continue
            df = pd.read_csv(path, index_col=0)
            if not any(clean_label(c)[1] or clean_label(c)[0] != str(c) for c in df.columns):
                continue
            df, _rows, _marks = clean_statement(df, [])
            df.to_csv(path)
            upsert_long(out_dir / long_name, sym, fetcher(rel).reload_csv_to_long(out_dir, sym))
            fixed[store] = fixed.get(store, 0) + 1
            note(f"[{sym}] {store}: year labels cleaned")
    return fixed


def step_stock_info(sym: str, force: bool, yahoo_ticker: str = "") -> str:
    """`yahoo_ticker` is the company's Yahoo ticker when it is not
    SYMBOL.NS — a BSE-only company trades there as TICKER.BO."""
    path = STOCKINFO_DIR / f"{safe(sym)}.csv"
    if path.exists() and not force:
        return "on file"
    mod = fetcher("StockInfo/fetch_stock_info.py")
    plain = mod._http_get

    def get(url, accept="text/html"):
        if "finance.yahoo.com" not in url:
            return plain(url, accept)
        if yahoo_ticker:
            url = url.replace(f"/{sym.replace('&', '%26')}.NS?", f"/{yahoo_ticker}?")
        return _yahoo_get(url)
    mod._http_get = get
    try:
        df, status = mod.fetch_company(sym)
    finally:
        mod._http_get = plain
    if df is None:
        upsert_log(STOCKINFO_DIR / "_fetch_log.csv", sym, status)
        return f"none: {status}"
    df.to_csv(path)
    rows = [{"nse_symbol": sym, "year": y, "metric": m, "value": v} for m, row in df.iterrows() for y, v in row.items()]
    upsert_long(STOCKINFO_DIR / "_all_stock_info_long.csv", sym, rows)
    upsert_log(STOCKINFO_DIR / "_fetch_log.csv", sym, status)
    return f"ok: {status}"[:160]


def step_concalls(sym: str, name: str, force: bool, years: int = 3) -> str:
    path = CALLS_DIR / f"{safe(sym)}.pdf"
    if path.exists() and not force:
        return "on file"
    mod = fetcher("ConferenceCalls/fetch_concalls.py")
    status = mod.process_company(sym, name, CALLS_DIR, years)
    upsert_log(CALLS_DIR / "_fetch_log.csv", sym, status)
    return status if status.startswith("ok") else f"none: {status}"


def step_documents(sym: str, force: bool) -> tuple[str, str]:
    """Annual reports and presentations, by the presentations store's own fetcher."""
    have_ar = any((REPORTS_DIR / sym).glob("*.txt")) if (REPORTS_DIR / sym).is_dir() else False
    have_ppt = any((DECKS_DIR / sym).glob("*.txt")) if (DECKS_DIR / sym).is_dir() else False
    if (have_ar or have_ppt) and not force:
        return ("on file" if have_ar else "none"), ("on file" if have_ppt else "none")
    mod = fetcher("InvestorPresentations/fetch_presentations.py")
    res = mod.run([sym])[0]
    if res.get("status") != "ok":
        return f"none: {res.get('status')}", f"none: {res.get('status')}"
    return (f"ok: {res.get('annual', 0)} report(s)" if res.get("annual") else "none listed",
            f"ok: {res.get('ppt', 0)} presentation(s)" if res.get("ppt") else "none listed")


def step_management_info(sym: str, force: bool) -> str:
    path = MGMT_DIR / f"{safe(sym)}.csv"
    if path.exists() and not force:
        return "on file"
    mod = fetcher("ManagementInfo/fetch_management_info.py")
    mod.CACHE_DIR.mkdir(parents=True, exist_ok=True)
    status = mod.process_company(sym, MGMT_DIR)
    upsert_log(MGMT_DIR / "_fetch_log.csv", sym, status)
    return status if status.startswith("ok") else f"none: {status}"


def nse_filings(sym: str, exchange: str, frm: dt.date, to: dt.date, get=None) -> list[dict]:
    """NSE's corporate-announcements feed for one company, a year at a time."""
    fa = fetcher("Announcements/fetch_announcements.py")
    get = get or fa._get
    index = "sme" if exchange == "NSE-SME" else "equities"
    feed, a = [], frm
    while a <= to:
        b = min(a + dt.timedelta(days=364), to)
        url = (f"https://www.nseindia.com/api/corporate-announcements?index={index}&symbol={sym}"
               f"&from_date={a:%d-%m-%Y}&to_date={b:%d-%m-%Y}")
        code, body = get(url, timeout=90, headers={
            "Accept": "application/json",
            "Referer": "https://www.nseindia.com/companies-listing/corporate-filings-announcements"})
        if code != 200:
            raise RuntimeError(f"NSE feed for {sym}: HTTP {code}")
        try:
            data = json.loads(body) if body else []
        except json.JSONDecodeError:
            raise RuntimeError(f"NSE feed for {sym}: not JSON") from None
        feed += data if isinstance(data, list) else []
        a = b + dt.timedelta(days=1)
        time.sleep(0.4)
    return feed


def step_filings(todo: dict[str, dict], force: bool, workers: int = 4, note=print) -> dict[str, str]:
    """Every company's filings into the filings store, in one write.
    {symbol: status}."""
    out: dict[str, str] = {}
    if not todo:
        return out
    dr = fetcher("Announcements/deep_read.py")
    store = dr.load_all()
    have: dict[str, int] = {}
    for r in store.values():
        have[r["symbol"]] = have.get(r["symbol"], 0) + 1
    new_rows: list[dict] = []
    today = dt.date.today()
    for sym, c in todo.items():
        if c["exchange"] not in ("NSE", "NSE-SME"):
            out[sym] = "none: no NSE feed for a BSE-only company"
            continue
        if have.get(sym) and not force:
            out[sym] = "on file"
            continue
        try:
            feed = nse_filings(sym, c["exchange"], FILINGS_FROM, today)
        except Exception as e:                              # noqa: BLE001
            out[sym] = f"none: {str(e)[:100]}"
            continue
        rows = [r for r in dr.feed_to_all(feed, {sym: c["company_name"]}) if r["ann_id"] not in store or force]
        new_rows += rows
        out[sym] = f"ok: {len(rows)} filing(s)" if rows else "none listed"
        note(f"[filings] {sym}: {len(rows)} filings listed")

    def read(r):
        why = dr.eligible(r)
        return {**r, "read_status": why} if why else dr.read_one(r)

    if new_rows:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            for i, r in enumerate(pool.map(read, new_rows), 1):
                store[r["ann_id"]] = r
                if i % 200 == 0:
                    note(f"[filings] read {i}/{len(new_rows)} attachments")
        dr.save_all(store)
    return out


# ---------------------------------------------------------------- the whole

def resolve(symbols: list[str]) -> tuple[dict[str, dict], list[str]]:
    """Symbols → their exchange-list rows. A universe member that is on
    no exchange list today still resolves, from the constituents file."""
    lst, const = listed(), constituents()
    found, missing = {}, []
    for s in symbols:
        if s in lst:
            found[s] = dict(lst[s])
        elif s in const:
            found[s] = {"symbol": s, "company_name": const[s].get("company_name", s), "exchange": "NSE",
                        "isin": const[s].get("isin", ""), "bse_code": "", "ticker": s}
        else:
            missing.append(s)
    return found, missing


def onboard(symbols: list[str], reason: str = "", force: bool = False, skip: tuple[str, ...] = (),
            note=print) -> list[dict]:
    """Bring each company into the stores. Returns its registry rows."""
    found, missing = resolve(symbols)
    for s in missing:
        note(f"[{s}] not on the NSE or BSE lists (listed_universe.csv) — not onboarded")
    const, reg = constituents(), registry()
    today = dt.date.today().isoformat()
    done: list[dict] = []
    for sym, c in found.items():
        row = {**{f: "" for f in REG_FIELDS}, **reg.get(sym, {}),
               "symbol": sym, "company_name": c.get("company_name", sym), "exchange": c.get("exchange", ""),
               "isin": c.get("isin", ""), "bse_code": c.get("bse_code", ""), "ticker": c.get("ticker", sym),
               "in_constituents": "yes" if sym in const else "no", "onboarded_on": today}
        if reason:
            row["reason"] = reason
        yahoo = f"{c.get('ticker') or sym}.BO" if c.get("exchange", "").startswith("BSE") else ""
        for store in STATEMENTS:
            if store not in skip:
                row[store] = _guard(step_statement, sym, store, force)
                time.sleep(0.5)
        if "stock_info" not in skip:
            row["stock_info"] = _guard(step_stock_info, sym, force, yahoo)
        if "concalls" not in skip:
            row["concalls"] = _guard(step_concalls, sym, row["company_name"], force)
        if "documents" not in skip:
            res = _guard(step_documents, sym, force)
            row["annual_reports"], row["presentations"] = res if isinstance(res, tuple) else (res, res)
        if "management_info" not in skip:
            row["management_info"] = _guard(step_management_info, sym, force)
        reg[sym] = row
        write_csv(REGISTRY, sorted(reg.values(), key=lambda r: r["symbol"]), REG_FIELDS)
        note(f"[{sym}] " + "; ".join(f"{k}={row[k][:40]}" for k in REG_FIELDS[9:18] if row[k]))
        done.append(row)
    if "filings" not in skip:
        res = step_filings(found, force, note=note)
        for sym, status in res.items():
            reg[sym]["filings"] = status
        write_csv(REGISTRY, sorted(reg.values(), key=lambda r: r["symbol"]), REG_FIELDS)
    log = read_csv(ONBOARD_LOG)
    stamp = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    log += [{"at": stamp, "symbol": s, "status": "onboarded", "note": reason} for s in found]
    log += [{"at": stamp, "symbol": s, "status": "not on the exchange lists", "note": reason} for s in missing]
    write_csv(ONBOARD_LOG, log, ["at", "symbol", "status", "note"])
    return [reg[s] for s in found]


def _guard(fn, *args):
    """A store that fails for one company is that company's status, not the run's end."""
    try:
        return fn(*args)
    except Exception as e:                                  # noqa: BLE001
        return f"failed: {type(e).__name__}: {str(e)[:90]}"


def has_business_documents(sym: str) -> bool:
    """A call transcript, an annual report or a presentation is on file."""
    return bool((CALLS_DIR / f"{safe(sym)}.pdf").exists()
                or any((REPORTS_DIR / sym).glob("*.txt") if (REPORTS_DIR / sym).is_dir() else [])
                or any((DECKS_DIR / sym).glob("*.txt") if (DECKS_DIR / sym).is_dir() else []))


def rebuild_long(note=print) -> dict[str, int]:
    """Put every onboarded company's rows back into the _all_*_long.csv
    files from its own per-company CSV — for after a store's full re-fetch,
    which rebuilds its long file from the constituents alone."""
    counts: dict[str, int] = {}
    for sym in registry():
        for store, (rel, _fn, out_dir, long_name) in STATEMENTS.items():
            if (out_dir / f"{safe(sym)}.csv").exists():
                rows = fetcher(rel).reload_csv_to_long(out_dir, sym)
                counts[store] = counts.get(store, 0) + upsert_long(out_dir / long_name, sym, rows)
        p = STOCKINFO_DIR / f"{safe(sym)}.csv"
        if p.exists():
            df = pd.read_csv(p, index_col=0)
            rows = [{"nse_symbol": sym, "year": y, "metric": m, "value": v} for m, r in df.iterrows()
                    for y, v in r.items()]
            counts["stock_info"] = counts.get("stock_info", 0) + upsert_long(
                STOCKINFO_DIR / "_all_stock_info_long.csv", sym, rows)
    note(f"rebuilt: {counts}")
    return counts


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", default="", help="comma-separated symbols (NSE symbol, or BSE code for a BSE-only company)")
    ap.add_argument("--reason", default="")
    ap.add_argument("--force", action="store_true", help="fetch again what is already on file")
    ap.add_argument("--skip", default="", help=f"comma-separated steps to skip: {', '.join(STEPS)}")
    ap.add_argument("--rebuild-long", action="store_true")
    ap.add_argument("--relabel", action="store_true", help="clean the year labels of companies already onboarded")
    a = ap.parse_args()
    if a.rebuild_long:
        rebuild_long()
        return
    if a.relabel:
        print(f"cleaned: {relabel()}")
        return
    syms = [s.strip().upper() for s in a.only.split(",") if s.strip()]
    if not syms:
        ap.error("--only is required")
    rows = onboard(syms, reason=a.reason, force=a.force, skip=tuple(s.strip() for s in a.skip.split(",") if s.strip()),
                   note=lambda m: print(m, file=sys.stderr))
    print(f"onboarded {len(rows)} of {len(syms)}: {', '.join(r['symbol'] for r in rows)}")


if __name__ == "__main__":
    main()
