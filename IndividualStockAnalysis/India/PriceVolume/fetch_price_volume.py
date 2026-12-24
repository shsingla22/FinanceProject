"""
fetch_price_volume.py — daily price and volume of every NiftyTotalMarket
company, from the exchanges' own end-of-day files.

Sources (the exchanges' official daily "bhavcopy" files, from their archive
hosts — no API, no third party):

  NSE  https://nsearchives.nseindia.com/content/cm/BhavCopy_NSE_CM_0_0_0_<YYYYMMDD>_F_0000.csv.zip
       open, high, low, close, previous close, volume, traded value, trades
  BSE  https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_<YYYYMMDD>_F_0000.CSV
       the same fields for the company's BSE line
  NSE  https://nsearchives.nseindia.com/content/indices/ind_close_all_<DDMMYYYY>.csv
       the closing values of every NSE index (Nifty 500, Nifty 50, …)
  NSE  https://nsearchives.nseindia.com/archives/equities/bhavcopy/pr/PR<DDMMYY>.zip
       only its corporate-action file (Bc<DDMMYY>.csv): every split, bonus,
       consolidation and demerger with its ex-date, about a week ahead

Both bhavcopies are in the exchanges' common (UDiFF) layout, which began on
8 July 2024; that is the earliest day this collector reads.

What is stored, in `PriceVolume/NiftyTotalMarket/`:

  <SYMBOL>.csv      one row per trading day: date, open, high, low, close,
                    prev_close (NSE's own previous close), volume_nse,
                    value_nse, trades_nse, close_bse, volume_bse, value_bse,
                    volume_total (NSE + BSE), series, adj_factor
  _indices.csv      date, index, open, high, low, close, volume, turnover_cr — Nifty 50, Next 50,
                    100, 500, Total Market, Midcap 150 / 100, Smallcap 250 / 100, Microcap 250
  _corporate_actions.csv  every split, bonus, consolidation and demerger of a
                    company in NSE's corporate-action files, with its factor
                    and the price ratio actually seen on the ex-date
  _universe.csv     symbol, ISIN, BSE scrip code, first and last day on file
  _days.csv         every weekday asked for and what each source answered
  _fetched_at.txt   when the store was last refreshed

PRICES ARE STORED AS THEY TRADED. `adj_factor` is 1 except on the ex-date of
a split, bonus, consolidation or demerger: there it is what one old share's
price becomes — 0.1 for a 10-for-1 split, 0.5 for a 1:1 bonus — from the
purpose NSE states (a demerger states no ratio: its factor is the ex-date's
opening price over the last close, marked approximate). (NSE's own "previous
close" in this file is NOT restated for a split, so it cannot be used.)
Multiplying every earlier price by the product of the later factors, and
dividing earlier volumes by it, gives a series comparable across the action;
`adjusted()` below does exactly that.

Every calendar day is asked for, weekends included: the exchanges open on a
weekend for the Budget and for the Diwali (Muhurat) session.

A company is followed by its ISIN, then by its NSE symbol (which survives a
split, when the ISIN changes), then by the symbols it carried before (NSE's
list of symbol changes); on BSE by ISIN, then by its scrip code.

Refresh, independently of everything else:
  python3 fetch_price_volume.py                    # every day missing up to today
  python3 fetch_price_volume.py --start 2024-07-08 # the first run (the default start)
  python3 fetch_price_volume.py --rebuild          # forget the store, read every day again
  python3 fetch_price_volume.py --workers 6 --until 2026-12-04
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import re
import csv
import datetime as dt
import gzip
import io
import json
import sys
import threading
import time
import urllib.error
import urllib.request
import zipfile
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDIA = HERE.parent
OUT = HERE / "NiftyTotalMarket"
CONSTITUENTS = INDIA / "NiftyTotalMarket" / "niftytotalmarket_constituents.csv"
FIRST_DAY = dt.date(2024, 7, 8)                       # the common bhavcopy layout begins here

NSE_URL = "https://nsearchives.nseindia.com/content/cm/BhavCopy_NSE_CM_0_0_0_{ymd}_F_0000.csv.zip"
BSE_URL = "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_{ymd}_F_0000.CSV"
# before 2024-07-08 the exchanges published their earlier layouts (still served from their archives)
UDIFF_FROM = dt.date(2024, 7, 8)
EARLIEST = dt.date(2016, 1, 1)                         # the earliest day --start accepts (the earlier layouts)
NSE_OLD_URL = "https://nsearchives.nseindia.com/content/historical/EQUITIES/{y}/{mon}/cm{d}{mon}{y}bhav.csv.zip"
BSE_OLD_URL = "https://www.bseindia.com/download/BhavCopy/Equity/EQ_ISINCODE_{dmy}.zip"
IDX_URL = "https://nsearchives.nseindia.com/content/indices/ind_close_all_{dmy}.csv"
SYMBOL_CHANGES_URL = "https://nsearchives.nseindia.com/content/equities/symbolchange.csv"
PR_URL = "https://nsearchives.nseindia.com/archives/equities/bhavcopy/pr/PR{dmy}.zip"
EXTRA_MEMBERS = INDIA / "Announcements" / "NiftyTotalMarket" / "_extra_members.csv"
ADDED_MEMBERS = OUT / "_added_members.csv"             # companies added to this store by hand (--add), outside the index list
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
INDICES = ("Nifty 500", "Nifty 50", "Nifty Next 50", "Nifty 100", "Nifty Total Market", "Nifty Midcap 150", "Nifty Midcap 100",
           "Nifty Smallcap 250", "Nifty Smallcap 100", "Nifty Microcap 250")
INDEX_FIELDS = ["date", "index", "open", "high", "low", "close", "volume", "turnover_cr"]
NSE_SERIES = ("EQ", "BE", "BZ", "SM", "ST")           # equity series; EQ preferred where a company has two
FIELDS = ["date", "open", "high", "low", "close", "prev_close", "volume_nse", "value_nse", "trades_nse",
          "close_bse", "volume_bse", "value_bse", "volume_total", "series", "adj_factor"]
ACTION_FIELDS = ["symbol", "ex_date", "purpose", "kind", "factor", "factor_from", "observed", "agrees"]
_print = threading.Lock()
REREAD_PRICES = True                                  # False: a day whose prices are on file is not read again
MEMBERS_FILE: Path | None = None                      # --members: a store of exactly these companies (symbol, isin, company)
COMPRESS = False                                      # --compress: per-company files written as .csv.gz


def log(*a) -> None:
    with _print:
        print("[price-volume]", *a, file=sys.stderr, flush=True)


def get(url: str, referer: str, timeout: int = 90, tries: int = 4) -> tuple[int, bytes]:
    """(HTTP status, body); 404 is returned at once (a holiday), anything else is tried again."""
    last = 0
    for k in range(tries):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": referer, "Accept": "*/*"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            last = e.code
            if e.code in (404, 410):
                return e.code, b""
        except Exception:                                 # noqa: BLE001 — network: tried again
            last = 0
        time.sleep(2.0 * (k + 1))
    return last, b""


def _f(x) -> float | None:
    try:
        v = float(str(x).replace(",", "").strip())
        return v
    except (TypeError, ValueError):
        return None


def read_csv(path: Path) -> list[dict]:
    gz = path.with_name(path.name + ".gz")
    if not path.exists() and gz.exists():
        with gzip.open(gz, "rt", newline="", encoding="utf-8") as fh:
            return list(csv.DictReader(fh))
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if COMPRESS and not path.name.startswith("_"):        # a company's file, in a compressed store
        gz = path.with_name(path.name + ".gz")
        tmp = gz.with_suffix(".tmp")
        with gzip.open(tmp, "wt", newline="", encoding="utf-8", compresslevel=6) as fh:
            w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        tmp.replace(gz)
        return
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    tmp.replace(path)


# ------------------------------------------------------------- the universe

def universe() -> list[dict]:
    """[{'symbol', 'isin', 'company'}] — the NiftyTotalMarket members as every
    other skill reads them: the index list ('official' or 'both'; not the
    wider size list the Darvas screen adds), plus the extra members."""
    out, seen = [], set()
    if MEMBERS_FILE is not None:                          # a store of its own (a backtest): exactly these companies
        for r in read_csv(MEMBERS_FILE):
            s = (r.get("symbol") or "").strip()
            if s and s not in seen:
                out.append({"symbol": s, "isin": (r.get("isin") or "").strip(), "company": (r.get("company") or s).strip()})
                seen.add(s)
        return out
    for r in read_csv(CONSTITUENTS):
        if r.get("nse_symbol") and (r.get("source") or "official") in ("official", "both"):
            out.append({"symbol": r["nse_symbol"].strip(), "isin": (r.get("isin") or "").strip(), "company": r.get("company_name", "").strip()})
            seen.add(out[-1]["symbol"])
    for r in read_csv(EXTRA_MEMBERS):
        s = (r.get("symbol") or "").strip()
        if s and s not in seen:
            out.append({"symbol": s, "isin": (r.get("isin") or "").strip(), "company": (r.get("company") or s).strip()})
            seen.add(s)
    for r in read_csv(ADDED_MEMBERS):
        s = (r.get("symbol") or "").strip()
        if s and s not in seen:
            out.append({"symbol": s, "isin": (r.get("isin") or "").strip(), "company": (r.get("company") or s).strip()})
            seen.add(s)
    return out


def add_members(symbols: list[str]) -> list[str]:
    """Record symbols outside the index list in this store's own list of added companies;
    the company name comes from the constituents file where it is there. Returns those new to the list."""
    have = {r["symbol"]: r for r in read_csv(ADDED_MEMBERS)}
    known = {(r.get("nse_symbol") or "").strip(): r for r in read_csv(CONSTITUENTS)}
    want = [x.strip().upper() for x in symbols if x.strip()]
    # outside the constituents file: the ISIN and name from NSE's list of equities. With the ISIN, the run finds the
    # BSE scrip code, so a company that traded on BSE before it listed on NSE gets that history in the same pass
    eq = equity_list() if any(s not in have and not (known.get(s) or {}).get("isin") for s in want) else {}
    new = []
    for s in want:
        if s in have:
            continue
        k, e = known.get(s, {}), eq.get(s, {})
        have[s] = {"symbol": s, "isin": ((k.get("isin") or "").strip() or e.get("isin", "")),
                   "company": ((k.get("company_name") or "").strip() or e.get("company") or s),
                   "added_at": dt.date.today().isoformat(), "formerly": ""}
        new.append(s)
    OUT.mkdir(parents=True, exist_ok=True)
    # 'formerly': the symbol it was added under, when NSE has renamed it since (its rank and group are found by that)
    write_csv(ADDED_MEMBERS, list(have.values()), ["symbol", "isin", "company", "added_at", "formerly"])
    return new


def symbol_history() -> dict[str, list[tuple[str, str]]]:
    """{today's symbol: [(effective date, older symbol), …]} from NSE's list of symbol changes."""
    code, body = get(SYMBOL_CHANGES_URL, "https://www.nseindia.com/")
    by_new: dict[str, list[tuple[str, str]]] = defaultdict(list)
    if code != 200:
        log(f"symbol changes: HTTP {code} — renamed companies are followed by ISIN only")
        return {}
    for r in csv.reader(io.StringIO(body.decode("utf-8", "replace"))):
        if len(r) < 4 or r[1].strip().upper() == "OLD SYMBOL":
            continue
        try:
            eff = dt.datetime.strptime(r[3].strip().title(), "%d-%b-%Y").date().isoformat()
        except ValueError:
            continue
        by_new[r[2].strip()].append((eff, r[1].strip()))
    out = {}
    for new in list(by_new):                          # walk each chain back: C was B was A
        chain, cur, seen = [], new, set()
        while cur in by_new and cur not in seen:
            seen.add(cur)
            eff, old = max(by_new[cur])
            chain.append((eff, old))
            cur = old
        out[new] = chain
    return out


def symbol_then(symbol: str, day: str, history: dict) -> list[str]:
    """The NSE symbols the company may have carried on `day`: today's, then each older one in force then."""
    out = [symbol]
    for eff, old in history.get(symbol, []):
        if day < eff:
            out.append(old)
    return out


# ---------------------------------------------------------------- one day

def nse_day(day: dt.date) -> tuple[str, dict, dict]:
    """('ok' | 'holiday' | 'failed:<code>', {isin: row}, {symbol: row}) — NSE's equity lines of the day."""
    if day < UDIFF_FROM:
        return nse_day_old(day)
    code, body = get(NSE_URL.format(ymd=day.strftime("%Y%m%d")), "https://www.nseindia.com/")
    if code == 404:
        return "holiday", {}, {}
    if code != 200 or body[:2] != b"PK":
        return f"failed:{code}", {}, {}
    with zipfile.ZipFile(io.BytesIO(body)) as z:
        text = z.read(z.namelist()[0]).decode("utf-8", "replace")
    by_isin, by_sym = {}, {}
    for r in csv.DictReader(io.StringIO(text)):
        if (r.get("SctySrs") or "").strip() not in NSE_SERIES:
            continue
        row = {"isin": r["ISIN"].strip(), "symbol": r["TckrSymb"].strip(), "series": r["SctySrs"].strip(),
               "open": _f(r["OpnPric"]), "high": _f(r["HghPric"]), "low": _f(r["LwPric"]), "close": _f(r["ClsPric"]),
               "prev_close": _f(r["PrvsClsgPric"]), "volume": _f(r["TtlTradgVol"]) or 0, "value": _f(r["TtlTrfVal"]) or 0,
               "trades": _f(r.get("TtlNbOfTxsExctd")) or 0}
        for key, store in ((row["isin"], by_isin), (row["symbol"], by_sym)):
            old = store.get(key)
            if old is None or (row["series"] == "EQ" and old["series"] != "EQ"):
                store[key] = row
    return "ok", by_isin, by_sym


def nse_day_old(day: dt.date) -> tuple[str, dict, dict]:
    """nse_day for a day before 2024-07-08: NSE's earlier bhavcopy (SYMBOL, SERIES, OPEN … ISIN)."""
    mon = day.strftime("%b").upper()
    code, body = get(NSE_OLD_URL.format(y=day.year, mon=mon, d=day.strftime("%d")), "https://www.nseindia.com/")
    if code == 404:
        return "holiday", {}, {}
    if code != 200 or body[:2] != b"PK":
        return f"failed:{code}", {}, {}
    with zipfile.ZipFile(io.BytesIO(body)) as z:
        text = z.read(z.namelist()[0]).decode("utf-8", "replace")
    by_isin, by_sym = {}, {}
    for r in csv.DictReader(io.StringIO(text)):
        r = {(k or "").strip(): (v or "").strip() for k, v in r.items() if k}
        if r.get("SERIES") not in NSE_SERIES:
            continue
        row = {"isin": r.get("ISIN", ""), "symbol": r["SYMBOL"], "series": r["SERIES"], "open": _f(r["OPEN"]), "high": _f(r["HIGH"]),
               "low": _f(r["LOW"]), "close": _f(r["CLOSE"]), "prev_close": _f(r["PREVCLOSE"]), "volume": _f(r["TOTTRDQTY"]) or 0,
               "value": _f(r["TOTTRDVAL"]) or 0, "trades": _f(r.get("TOTALTRADES")) or 0}
        for key, store in ((row["isin"], by_isin), (row["symbol"], by_sym)):
            old = store.get(key)
            if key and (old is None or (row["series"] == "EQ" and old["series"] != "EQ")):
                store[key] = row
    return "ok", by_isin, by_sym


def bse_day_old(day: dt.date) -> tuple[str, dict, dict]:
    """bse_day for a day before 2024-07-08: BSE's earlier equity bhavcopy with ISINs (SC_CODE … ISIN_CODE)."""
    code, body = get(BSE_OLD_URL.format(dmy=day.strftime("%d%m%y")), "https://www.bseindia.com/")
    if code == 404 or (code == 200 and body[:2] != b"PK"):   # BSE answers a day without a session with a web page
        return "holiday", {}, {}
    if code != 200:
        return f"failed:{code}", {}, {}
    with zipfile.ZipFile(io.BytesIO(body)) as z:
        text = z.read(z.namelist()[0]).decode("utf-8", "replace")
    by_isin, by_code = {}, {}
    for r in csv.DictReader(io.StringIO(text)):
        r = {(k or "").strip(): (v or "").strip() for k, v in r.items() if k}
        if r.get("SC_TYPE", "Q") != "Q":                   # Q: equity
            continue
        row = {"isin": r.get("ISIN_CODE", ""), "code": r.get("SC_CODE", ""), "open": _f(r.get("OPEN")), "high": _f(r.get("HIGH")),
               "low": _f(r.get("LOW")), "close": _f(r["CLOSE"]), "prev_close": _f(r["PREVCLOSE"]),
               "volume": _f(r["NO_OF_SHRS"]) or 0, "value": _f(r["NET_TURNOV"]) or 0}
        for key, store in ((row["isin"], by_isin), (row["code"], by_code)):
            if key and (key not in store or row["volume"] > store[key]["volume"]):
                store[key] = row
    return "ok", by_isin, by_code


def bse_day(day: dt.date) -> tuple[str, dict, dict]:
    """('ok' | 'holiday' | 'failed:<code>', {isin: row}, {scrip code: row}) — BSE's equity lines of the day."""
    if day < UDIFF_FROM:
        return bse_day_old(day)
    code, body = get(BSE_URL.format(ymd=day.strftime("%Y%m%d")), "https://www.bseindia.com/")
    if code == 404:
        return "holiday", {}, {}
    if code != 200 or not body or body[:7] != b"TradDt,":
        return f"failed:{code}", {}, {}
    by_isin, by_code = {}, {}
    for r in csv.DictReader(io.StringIO(body.decode("utf-8", "replace"))):
        if (r.get("FinInstrmTp") or "STK").strip() not in ("STK", ""):
            continue
        row = {"isin": (r.get("ISIN") or "").strip(), "code": (r.get("FinInstrmId") or "").strip(), "open": _f(r.get("OpnPric")),
               "high": _f(r.get("HghPric")), "low": _f(r.get("LwPric")), "close": _f(r["ClsPric"]),
               "prev_close": _f(r["PrvsClsgPric"]), "volume": _f(r["TtlTradgVol"]) or 0, "value": _f(r["TtlTrfVal"]) or 0}
        for key, store in ((row["isin"], by_isin), (row["code"], by_code)):
            if key and (key not in store or row["volume"] > store[key]["volume"]):
                store[key] = row
    return "ok", by_isin, by_code


def action_factor(purpose: str) -> tuple[str, float | None]:
    """(kind, what one old share's price becomes) from NSE's statement of
    the purpose. 'BONUS 1:1' → ('bonus', 0.5); 'FV SPLT FRM RS 10 TO RE 1'
    → ('split', 0.1); a consolidation → above 1; a demerger → ('demerger',
    None): the ratio is not stated. Anything else → ('', None)."""
    p = " ".join((purpose or "").upper().split())
    m = re.search(r"\bBONUS\s*(\d+)\s*:\s*(\d+)", p)
    if m and int(m.group(2)):
        a, b = int(m.group(1)), int(m.group(2))
        return "bonus", b / (a + b)
    m = re.search(r"F\.?\s*V\.?\s*(?:SPL\w*|SPLIT|CONS\w*)\s*(?:FRM|FROM)\s*R[SE]\.?\s*([\d.]+)\s*(?:/-)?\s*TO\s*(?:R[SE]\.?\s*)?([\d.]+)", p)
    if m:
        frm, to = float(m.group(1)), float(m.group(2))
        if frm > 0 and to > 0 and frm != to:
            return ("split" if to < frm else "consolidation"), to / frm
    m = re.search(r"CNSLDATN\s*R[SE]\.?\s*([\d.]+)\s*TO\s*R[SE]\.?\s*([\d.]+)", p)     # NSE's short form: 'CNSLDATNRE1 TO RS10'
    if m:
        frm, to = float(m.group(1)), float(m.group(2))
        if frm > 0 and to > 0 and frm != to:
            return ("split" if to < frm else "consolidation"), to / frm
    if re.search(r"CONSOLIDAT", p):
        return "consolidation", None
    if re.search(r"DEMERG|SCH(?:EME)?\s*(?:OF\s*)?ARR|ARRANGEMENT", p):
        return "demerger", None
    return "", None


def _iso(s: str) -> str:
    s = (s or "").strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%b-%Y", "%d-%m-%Y", "%d-%b-%y"):
        try:
            return dt.datetime.strptime(s, fmt).date().isoformat()
        except ValueError:
            pass
    return ""


def actions_day(day: dt.date) -> tuple[str, list[dict]]:
    """('ok' | 'holiday' | 'failed:<code>', [{'symbol', 'isin', 'ex_date', 'purpose'}]) from the
    corporate-action file in NSE's daily bundle: splits, bonuses, consolidations, demergers."""
    code, body = get(PR_URL.format(dmy=day.strftime("%d%m%y")), "https://www.nseindia.com/", timeout=120)
    if code == 404:
        return "holiday", []
    if code != 200 or body[:2] != b"PK":
        return f"failed:{code}", []
    out = []
    try:
        with zipfile.ZipFile(io.BytesIO(body)) as z:
            name = next((n for n in z.namelist() if n.lower().startswith("bc") and n.lower().endswith(".csv")), None)
            text = z.read(name).decode("utf-8", "replace") if name else ""
    except (zipfile.BadZipFile, KeyError):
        return "failed:zip", []
    for r in csv.DictReader(io.StringIO(text)):
        r = {(k or "").strip(): (v if isinstance(v, str) else "").strip() for k, v in r.items() if k}
        if r.get("SERIES") not in NSE_SERIES:
            continue
        kind, _ = action_factor(r.get("PURPOSE", ""))
        ex = _iso(r.get("EX_DT", "")) or _iso(r.get("RECORD_DT", ""))
        if kind:                                          # kept even without a date: the price places it (with_factors)
            out.append({"symbol": r.get("SYMBOL", ""), "ex_date": ex, "purpose": " ".join(r.get("PURPOSE", "").split())})
    return "ok", out


def index_day(day: dt.date) -> tuple[str, list[dict]]:
    code, body = get(IDX_URL.format(dmy=day.strftime("%d%m%Y")), "https://www.nseindia.com/")
    if code == 404:
        return "holiday", []
    if code != 200 or not body:
        return f"failed:{code}", []
    out = []
    for r in csv.DictReader(io.StringIO(body.decode("utf-8", "replace"))):
        name = (r.get("Index Name") or "").strip()
        if name in INDICES:
            out.append({"date": day.isoformat(), "index": name, "open": _f(r.get("Open Index Value")), "high": _f(r.get("High Index Value")),
                        "low": _f(r.get("Low Index Value")), "close": _f(r.get("Closing Index Value")),
                        "volume": _f(r.get("Volume")), "turnover_cr": _f(r.get("Turnover (Rs. Cr.)"))})
    return "ok", out


# ---------------------------------------------------------------- the store

def load_store(members: list[dict]) -> dict[str, dict[str, dict]]:
    """{symbol: {date: row}} from the per-company files on disk."""
    out = {}
    for m in members:
        out[m["symbol"]] = {r["date"]: r for r in read_csv(OUT / f"{fname(m['symbol'])}.csv")}
    return out


def fname(symbol: str) -> str:
    return symbol.replace("&", "_").replace("/", "_")


# the ratios a split, bonus or consolidation produces (one old share's price becomes …)
CLEAN_RATIOS = sorted({1 / k for k in (2, 3, 4, 5, 6, 8, 10, 20, 25, 50)} | {2 / 3, 0.6, 0.4, 0.375} | {float(k) for k in (2, 3, 4, 5, 10, 20)})
INFER_BELOW, INFER_ABOVE, INFER_TOL = 0.70, 1.40, 0.04


def clean_ratio(r: float) -> float | None:
    """The split / bonus / consolidation ratio r is within 4% of, or None."""
    best = min(CLEAN_RATIOS, key=lambda x: abs(r / x - 1))
    return best if abs(r / best - 1) <= INFER_TOL else None


def with_factors(rows: list[dict], actions: list[dict]) -> tuple[list[dict], list[dict]]:
    """Each day's adj_factor. First from NSE's corporate-action file: the
    stated ratio of a split, bonus or consolidation (several on one day
    multiply); for a demerger, which states none, the ex-date's open over the
    last close. A stated action is applied only where the price bears it out
    — NSE lists a revised ex-date beside the first one. Then from the price,
    where NSE's file is silent or undated: an overnight move beyond 0.7x /
    1.4x that is a clean split or bonus ratio and that BSE's prices show too.
    Returns (rows, the actions as applied or set aside)."""
    rows = sorted(rows, key=lambda r: r["date"])
    pending = sorted((a for a in actions if a.get("ex_date")), key=lambda a: a["ex_date"])
    undated = [a for a in actions if not a.get("ex_date")]
    applied, last, pi = [], None, 0
    for r in rows:
        r["adj_factor"] = "1"
        acts = []
        # the actions due by this day: on it, or on a day the company did not trade (a suspension around a consolidation)
        while pi < len(pending) and pending[pi]["ex_date"] <= r["date"]:
            if last is not None:
                acts.append(pending[pi])
            else:
                applied.append({"symbol": pending[pi]["symbol"], "ex_date": pending[pi]["ex_date"], "purpose": pending[pi]["purpose"],
                                "kind": action_factor(pending[pi]["purpose"])[0], "factor": "", "observed": "", "agrees": "",
                                "factor_from": "before the first day on file"})
            pi += 1
        c0, o1, c1 = (_f(last.get("close")) if last else None), _f(r.get("open")), _f(r.get("close"))
        seen = round(o1 / c0, 4) if c0 and o1 else None
        if acts and last:
            factor, stated = 1.0, True
            for a in acts:
                kind, f = action_factor(a["purpose"])
                if f is None:
                    stated = False
                else:
                    factor *= f
            if not stated:                                # a demerger: the market's own first price, as near as the file allows
                factor = seen or 1.0
            agrees = None if seen is None else abs(seen / factor - 1) <= 0.15
            moved = seen is not None and abs(seen - 1) > 0.15
            use = agrees is not False or moved            # a stated ratio the price ignores (a superseded date) is not applied
            if use:
                r["adj_factor"] = f"{factor:.6g}"
            for a in acts:
                applied.append({"symbol": a["symbol"], "ex_date": r["date"], "purpose": a["purpose"] + ("" if a["ex_date"] == r["date"] else
                                f" (stated ex-date {a['ex_date']}; first trade after it)"), "kind": action_factor(a["purpose"])[0],
                                "factor": round(factor, 6) if use else "", "observed": seen if seen is not None else "",
                                "factor_from": ("stated ratio" if stated else "ex-date open / last close (approximate)") if use
                                else "NOT APPLIED: the price did not move — a superseded ex-date",
                                "agrees": "" if agrees is None else ("yes" if agrees else "NO")})
        elif last and c0 and (o1 or c1):
            # NSE's file says nothing for the day: a clean ratio that both exchanges show is an action all the same
            ro, rc = (o1 / c0 if o1 else None), (c1 / c0 if c1 else None)
            b0, b1 = _f(last.get("close_bse")), _f(r.get("close_bse"))
            # BSE must show the same move as NSE's close (the day's own trading is in both)
            bse_same = bool(b0 and b1 and rc and abs((b1 / b0) / rc - 1) <= 0.03)
            for rr in (ro, rc):
                if rr is None or INFER_BELOW <= rr <= INFER_ABOVE:
                    continue
                cr = clean_ratio(rr)
                bse_ok = bool(cr) and bse_same
                if cr and bse_ok:
                    note = next((a["purpose"] for a in undated if action_factor(a["purpose"])[1] and abs(action_factor(a["purpose"])[1] / cr - 1) < 0.02), "")
                    r["adj_factor"] = f"{cr:.6g}"
                    applied.append({"symbol": r.get("symbol", ""), "ex_date": r["date"], "purpose": note or "not in NSE's file",
                                    "kind": "split" if cr < 1 else "consolidation", "factor": round(cr, 6), "observed": round(rr, 4),
                                    "factor_from": "inferred from the price: a clean ratio on NSE and BSE alike"
                                    + (" (NSE's file states it without a date)" if note else ""), "agrees": "yes"})
                    break
        last = r
    for a in pending[pi:]:                                # an action whose ex-date is after the last day on file
        applied.append({"symbol": a["symbol"], "ex_date": a["ex_date"], "purpose": a["purpose"], "kind": action_factor(a["purpose"])[0],
                        "factor": "", "factor_from": "ex-date after the last day on file", "observed": "", "agrees": ""})
    return rows, applied


def adjusted(rows: list[dict]) -> list[dict]:
    """The rows with prices and volumes made comparable across every adjustment: each
    earlier price multiplied by the product of the later factors, each earlier volume divided by it."""
    rows = sorted(rows, key=lambda r: r["date"])
    out, k = [], 1.0
    for r in reversed(rows):
        x = dict(r)
        for f in ("open", "high", "low", "close", "prev_close", "close_bse"):
            v = _f(r.get(f))
            x[f] = v * k if v is not None else None
        for f in ("volume_nse", "volume_bse", "volume_total"):
            v = _f(r.get(f))
            x[f] = v / k if v is not None else None
        out.append(x)
        k *= _f(r.get("adj_factor")) or 1.0
    return list(reversed(out))


# ---------------------------------------------------------------- scrip codes for a store without ISINs

def find_codes(workers: int = 6) -> dict:
    """For each company in _universe.csv without a BSE scrip code: its ISIN from NSE's file of a day it traded on
    NSE (its last, else its first), and BSE's scrip code for that ISIN from BSE's file of the same day. The code
    survives a split (the ISIN does not), so BSE's prices can be followed on the days NSE has none."""
    members = universe()
    uni = {r["symbol"]: r for r in read_csv(OUT / "_universe.csv")}
    history = symbol_history()
    todo = [m for m in members if not (uni.get(m["symbol"]) or {}).get("bse_code")]
    by_day: dict[str, list[str]] = defaultdict(list)
    for m in todo:
        rows = read_csv(OUT / f"{fname(m['symbol'])}.csv")
        nse_days = [r["date"] for r in rows if (r.get("series") or "") != "BSE only" and _f(r.get("volume_nse"))]
        for d in ([nse_days[-1], nse_days[0]] if nse_days else []):
            by_day[d].append(m["symbol"])
    found: dict[str, dict] = {}
    lock = threading.Lock()

    def one(day: str) -> None:
        d = dt.date.fromisoformat(day)
        _, n_isin, n_sym = nse_day(d)
        _, b_isin, _ = bse_day(d)
        with lock:
            for sym in by_day[day]:
                if sym in found and found[sym].get("bse_code"):
                    continue
                n = next((n_sym[s] for s in symbol_then(sym, day, history) if s in n_sym), None)
                if n:
                    b = b_isin.get(n["isin"])
                    found[sym] = {"isin": n["isin"], "bse_code": b["code"] if b else ""}

    with cf.ThreadPoolExecutor(max_workers=max(1, workers)) as ex:
        list(ex.map(one, sorted(by_day)))
    rows = [{**u, **({k: v for k, v in found.get(s, {}).items() if v})} for s, u in uni.items()]
    write_csv(OUT / "_universe.csv", rows, ["symbol", "isin", "bse_code", "company", "first_day", "last_day", "days"])
    return {"without_code": len(todo), "found_isin": sum(1 for f in found.values() if f.get("isin")),
            "found_code": sum(1 for f in found.values() if f.get("bse_code"))}


# ---------------------------------------------------------------- the run

LISTINGS_URL = "https://nsearchives.nseindia.com/content/equities/EQUITY_L.csv"


def equity_list() -> dict[str, dict]:
    """NSE's list of the equities it lists: {symbol: {symbol, isin, company, series, listed}}."""
    st, body = get(LISTINGS_URL, "https://www.nseindia.com/")
    if st != 200 or not body:
        raise SystemExit(f"[price-volume] NSE's list of equities could not be read (HTTP {st})")
    norm = lambda r: {k.strip().upper(): (v or "").strip() for k, v in r.items() if k}       # noqa: E731
    out = {}
    for r in map(norm, csv.DictReader(io.StringIO(body.decode("utf-8", "replace")))):
        try:
            listed = dt.datetime.strptime(r.get("DATE OF LISTING", ""), "%d-%b-%Y").date().isoformat()
        except ValueError:
            continue
        out[r.get("SYMBOL", "")] = {"symbol": r.get("SYMBOL", ""), "isin": r.get("ISIN NUMBER", ""),
                                    "company": r.get("NAME OF COMPANY", ""), "series": r.get("SERIES", ""), "listed": listed}
    return out


def listings() -> dict:
    """NSE's list of the equities it lists, with each one's date of listing on NSE, written to
    _listings.csv (symbol, isin, company, series, listed) for the companies of this store."""
    by_sym = equity_list()
    by_isin = {r["isin"]: r for r in by_sym.values()}
    rows = by_sym
    out, missing = [], []
    for m in universe():
        rec = by_sym.get(m["symbol"]) or (by_isin.get(m["isin"]) if m["isin"] else None)
        if rec:
            out.append({**rec, "symbol": m["symbol"]})
        else:
            missing.append(m["symbol"])
    write_csv(OUT / "_listings.csv", out, ["symbol", "isin", "company", "series", "listed"])
    return {"listed_on_nse": len(rows), "companies_matched": len(out), "not_found": missing}


def run(start: dt.date, until: dt.date, workers: int, rebuild: bool) -> dict:
    members = universe()
    OUT.mkdir(parents=True, exist_ok=True)
    days_log = {r["date"]: r for r in ([] if rebuild else read_csv(OUT / "_days.csv"))}
    store = {m["symbol"]: {} for m in members} if rebuild else load_store(members)
    idx_rows = {} if rebuild else {(r["date"], r["index"]): r for r in read_csv(OUT / "_indices.csv")}
    history = symbol_history()
    uni = {r["symbol"]: r for r in read_csv(OUT / "_universe.csv")} if not rebuild else {}
    codes = {s: (uni.get(s) or {}).get("bse_code", "") for s in (m["symbol"] for m in members)}

    # a company with nothing on file (just added) needs every day's prices read again
    empty = [] if rebuild else [m["symbol"] for m in members if not store[m["symbol"]] and m["symbol"] not in uni]
    reread_all = bool(empty)
    if empty:
        log(f"no prices on file for {', '.join(empty)}: every day's NSE and BSE files are read again")
    want = []
    d = start
    while d <= until:
        k = d.isoformat()
        done = days_log.get(k, {})
        if reread_all or not all(done.get(s) in ("ok", "holiday") for s in ("nse", "bse", "index", "actions")):
            want.append(d)
        d += dt.timedelta(days=1)
    log(f"{len(members)} companies; {len(want)} days to read ({start} → {until}; weekends too, for the special sessions)")
    acts_rows = {} if rebuild else {(r["symbol"], r["ex_date"], r["purpose"]): r for r in read_csv(OUT / "_corporate_actions_raw.csv")}

    # BSE scrip codes first, from the newest day: the code survives a split, the ISIN does not
    if any(not c for c in codes.values()):
        for back in range(0, 15):
            day = until - dt.timedelta(days=back)
            if day.weekday() >= 5:
                continue
            st, by_isin, _ = bse_day(day)
            if st == "ok":
                for m in members:
                    if not codes.get(m["symbol"]) and m["isin"] in by_isin:
                        codes[m["symbol"]] = by_isin[m["isin"]]["code"]
                break

    lock = threading.Lock()
    counts = defaultdict(int)

    def one(day: dt.date) -> None:
        k = day.isoformat()
        prev = days_log.get(k, {})
        keep = lambda s: prev.get(s) in ("ok", "holiday")                       # noqa: E731
        if keep("nse") and keep("bse") and not REREAD_PRICES and not reread_all:
            nst, bst, n_isin, n_sym, b_isin, b_code = prev["nse"], prev["bse"], {}, {}, {}, {}
        else:
            nst, n_isin, n_sym = nse_day(day)
            bst, b_isin, b_code = bse_day(day) if nst != "holiday" else ("holiday", {}, {})
        ist, irows = (prev["index"], []) if keep("index") else (index_day(day) if nst != "holiday" else ("holiday", []))
        ast, arows = (prev["actions"], []) if keep("actions") else (actions_day(day) if nst != "holiday" else ("holiday", []))
        # a weekday read on the day itself (India time), before the exchanges publish its files, is not a holiday:
        # it is marked 'pending' and read again next time
        ist_today = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=5, minutes=30)).date()
        if day.weekday() < 5 and day >= ist_today:
            nst, bst = ("pending" if nst == "holiday" else nst), ("pending" if bst == "holiday" else bst)
            ist, ast = ("pending" if ist == "holiday" else ist), ("pending" if ast == "holiday" else ast)
        if nst == "ok":                                   # prices on file but the index or action file not yet out
            ist = "pending" if ist == "holiday" else ist
            ast = "pending" if ast == "holiday" else ast
        got = 0
        with lock:
            for m in (members if n_isin else []):
                sym = m["symbol"]
                n = (n_isin.get(m["isin"]) if m["isin"] else None) or next((n_sym[s] for s in symbol_then(sym, k, history) if s in n_sym), None)
                if not n:
                    # no trade on NSE that day (a BSE-listed company NSE carries only at times, a suspension on one exchange):
                    # BSE's own prices, by the company's scrip code
                    b = b_code.get(codes[sym]) if codes.get(sym) else None
                    if b and b.get("close") and b.get("volume"):
                        store[sym][k] = {"date": k, "open": b.get("open") or b["close"], "high": b.get("high") or b["close"],
                                         "low": b.get("low") or b["close"], "close": b["close"], "prev_close": b.get("prev_close") or "",
                                         "volume_nse": 0, "value_nse": 0, "trades_nse": 0, "close_bse": b["close"], "volume_bse": int(b["volume"]),
                                         "value_bse": round(b["value"], 2), "volume_total": int(b["volume"]), "series": "BSE only",
                                         "bse_prev_close": b.get("prev_close") or ""}
                        got += 1
                    continue
                # BSE by the ISIN NSE gives that day (it changes with a split), then today's, then the scrip code
                b = b_isin.get(n["isin"]) or b_isin.get(m["isin"]) or (b_code.get(codes[sym]) if codes.get(sym) else None)
                vb = b["volume"] if b else 0
                store[sym][k] = {"date": k, "open": n["open"], "high": n["high"], "low": n["low"], "close": n["close"],
                                 "prev_close": n["prev_close"], "volume_nse": int(n["volume"]), "value_nse": round(n["value"], 2),
                                 "trades_nse": int(n["trades"]), "close_bse": b["close"] if b else "", "volume_bse": int(vb),
                                 "value_bse": round(b["value"], 2) if b else 0, "volume_total": int(n["volume"] + vb),
                                 "series": n["series"], "bse_prev_close": b["prev_close"] if b else ""}
                got += 1
            for r in irows:
                idx_rows[(r["date"], r["index"])] = r
            for a in arows:
                acts_rows[(a["symbol"], a["ex_date"], a["purpose"])] = a
            days_log[k] = {"date": k, "nse": nst, "bse": bst, "index": ist, "actions": ast, "companies": got or prev.get("companies", 0),
                           "read_at": dt.datetime.now().isoformat(timespec="seconds")}
            counts[nst.split(":")[0]] += 1
            n_done = sum(counts.values())
        if n_done % 50 == 0:
            log(f"{n_done}/{len(want)} days read")
        del prev

    with cf.ThreadPoolExecutor(max_workers=max(1, workers)) as ex:
        list(ex.map(one, want))

    write_csv(OUT / "_corporate_actions_raw.csv", sorted(acts_rows.values(), key=lambda a: (a["ex_date"], a["symbol"])),
              ["symbol", "ex_date", "purpose"])
    # the per-company files, with each day's adjustment factor
    by_sym = defaultdict(list)
    for a in acts_rows.values():
        by_sym[a["symbol"]].append(a)
    all_events, uni_rows = [], []
    # symbol, ex_date, purpose, factor, note — a corporate action confirmed by reading the day's prices (REVIEWED_ACTIONS)
    reviewed = {(r["symbol"], r["ex_date"]): r for r in read_csv(OUT / "_actions_reviewed.csv")}
    for m in members:
        mine = [a for s in symbol_then(m["symbol"], "0000", history) for a in by_sym.get(s, [])]
        mine = list({(a["ex_date"], a["purpose"]): a for a in mine}.values())
        rows, events = with_factors([{**r, "symbol": m["symbol"]} for r in store[m["symbol"]].values()],
                                    [{**a, "symbol": m["symbol"]} for a in mine])
        for r in rows:                                    # an action read by hand where the files are silent or ambiguous
            rv = reviewed.get((m["symbol"], r["date"]))
            if rv:
                r["adj_factor"] = f"{float(rv['factor']):.6g}"
                events = [e for e in events if e["ex_date"] != r["date"]]
                events.append({"symbol": m["symbol"], "ex_date": r["date"], "purpose": rv["purpose"], "kind": action_factor(rv["purpose"])[0],
                               "factor": float(rv["factor"]), "factor_from": "reviewed by hand: " + rv["note"], "observed": "", "agrees": ""})
        write_csv(OUT / f"{fname(m['symbol'])}.csv", rows, FIELDS + ["bse_prev_close"])
        all_events += [{"symbol": m["symbol"], **e} for e in events]
        uni_rows.append({"symbol": m["symbol"], "isin": m["isin"] or (uni.get(m["symbol"]) or {}).get("isin", ""), "bse_code": codes.get(m["symbol"], ""), "company": m["company"],
                         "first_day": rows[0]["date"] if rows else "", "last_day": rows[-1]["date"] if rows else "", "days": len(rows)})
    write_csv(OUT / "_corporate_actions.csv", sorted(all_events, key=lambda e: (e["ex_date"], e["symbol"])), ACTION_FIELDS)
    write_csv(OUT / "_universe.csv", uni_rows, ["symbol", "isin", "bse_code", "company", "first_day", "last_day", "days"])
    write_csv(OUT / "_indices.csv", sorted(idx_rows.values(), key=lambda r: (r["date"], r["index"])), INDEX_FIELDS)
    write_csv(OUT / "_days.csv", sorted(days_log.values(), key=lambda r: r["date"]), ["date", "nse", "bse", "index", "actions", "companies", "read_at"])
    (OUT / "_fetched_at.txt").write_text(dt.datetime.now().isoformat(timespec="seconds") + "\n")
    trading = [r for r in days_log.values() if r.get("nse") == "ok"]
    summary = {"companies": len(members), "with_data": sum(1 for u in uni_rows if u["days"]), "trading_days": len(trading),
               "first": min((r["date"] for r in trading), default=""), "last": max((r["date"] for r in trading), default=""),
               "read_now": dict(counts), "corporate_actions": len(all_events),
               "actions_not_applied": [f"{e['symbol']} {e['ex_date']} {e['purpose']}" for e in all_events if str(e["factor_from"]).startswith("NOT")],
               "actions_inferred_from_price": [f"{e['symbol']} {e['ex_date']} x{e['factor']}" for e in all_events if str(e["factor_from"]).startswith("inferred")],
               "failed_days": sorted(k for k, r in days_log.items() if "failed" in f"{r.get('nse')}{r.get('bse')}{r.get('index')}{r.get('actions')}")}
    return summary


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--start", default=FIRST_DAY.isoformat(), help="first day to read (the store's default 2024-07-08; "
                    "the exchanges' earlier layouts are read back to 2016)")
    ap.add_argument("--store", default="", help="a store of its own in this folder (e.g. a backtest's), instead of NiftyTotalMarket/")
    ap.add_argument("--members", default="", help="with --store: a CSV of the companies to keep (symbol, isin, company)")
    ap.add_argument("--compress", action="store_true", help="write the per-company files gzipped (.csv.gz)")
    ap.add_argument("--until", default=None, help="last day to read (default: today)")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--rebuild", action="store_true", help="forget what is stored and read every day again")
    ap.add_argument("--reread-actions", action="store_true", help="read NSE's corporate-action files again (prices on file are kept)")
    ap.add_argument("--reread-indices", action="store_true", help="read NSE's index files again (prices on file are kept)")
    ap.add_argument("--reread-from", default="", help="read the exchanges' price files again from this day (YYYY-MM-DD; "
                    "earlier prices on file are kept) — e.g. after a company on file is renamed")
    ap.add_argument("--find-codes", action="store_true", help="look up the ISIN and BSE scrip code of companies without one, "
                    "then stop (a store built from a list of symbols; run --reread-from next to fill BSE-only days)")
    ap.add_argument("--listings", action="store_true", help="read NSE's list of equities (each one's date of listing) "
                    "into _listings.csv, then stop")
    ap.add_argument("--add", default="", help="comma-separated NSE symbols outside the index list to keep in this store too "
                    "(recorded in _added_members.csv; their history is read from --start)")
    args = ap.parse_args()
    global OUT, ADDED_MEMBERS, MEMBERS_FILE, COMPRESS
    if args.store:
        OUT = HERE / args.store
        ADDED_MEMBERS = OUT / "_added_members.csv"
        MEMBERS_FILE = Path(args.members).resolve() if args.members else OUT / "_members.csv"
    COMPRESS = args.compress
    if args.listings:
        print(json.dumps(listings(), indent=1))
        return
    if args.find_codes:
        print(json.dumps(find_codes(args.workers), indent=1))
        return
    if args.add:
        added = add_members(args.add.split(","))
        log(f"added to the store: {', '.join(added) or 'nothing new'}")
        if added:                                        # the skills read each company's listing date from _listings.csv
            listings()
    global REREAD_PRICES
    REREAD_PRICES = False
    if args.reread_indices:
        rows = read_csv(OUT / "_days.csv")
        for r in rows:
            r["index"] = ""
        write_csv(OUT / "_days.csv", rows, ["date", "nse", "bse", "index", "actions", "companies", "read_at"])
        (OUT / "_indices.csv").unlink(missing_ok=True)
    if args.reread_from:
        rows = read_csv(OUT / "_days.csv")
        for r in rows:
            if r["date"] >= args.reread_from:
                r["nse"] = r["bse"] = ""
        write_csv(OUT / "_days.csv", rows, ["date", "nse", "bse", "index", "actions", "companies", "read_at"])
    if args.reread_actions:
        rows = read_csv(OUT / "_days.csv")
        for r in rows:
            r["actions"] = ""
        write_csv(OUT / "_days.csv", rows, ["date", "nse", "bse", "index", "actions", "companies", "read_at"])
        (OUT / "_corporate_actions_raw.csv").unlink(missing_ok=True)
    start = max(dt.date.fromisoformat(args.start), EARLIEST)
    until = dt.date.fromisoformat(args.until) if args.until else dt.date.today()
    print(json.dumps(run(start, until, args.workers, args.rebuild), indent=1))


if __name__ == "__main__":
    main()
