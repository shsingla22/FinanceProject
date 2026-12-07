"""
track.py — the numbers: three years of financials, and the track record of
the people going out and coming in. Everything here is computed from the
stored statements (screener.in, consolidated) — never read from a model.

A track record is the company's results while a person held the seat:
sales, profit, margin and return on capital at the start and the end of
the tenure, and the growth in between. It is the record of the company
under them, not a claim about what one person caused.

For an incoming person the documents' own profile gives the earlier
employers; where an earlier employer is itself a company in the universe
(or the annual reports on file show the person in a seat there), the same
record is computed for that company over those years.
"""

from __future__ import annotations

import csv
import datetime as dt
import io
import re
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDIA = HERE.parent.parent.parent
PNL = INDIA / "ProfitStatement" / "NiftyTotalMarket"
BS = INDIA / "BalanceSheet" / "NiftyTotalMarket"
CASH = INDIA / "CashFlow" / "NiftyTotalMarket"
WC = INDIA / "WorkingCapital" / "NiftyTotalMarket"
MGMT_INFO = INDIA / "ManagementInfo" / "NiftyTotalMarket"
BUNDLES = INDIA / "Announcements" / "_bhav_bundles"
YEARS = 3


# ----------------------------------------------------------- statements

def table(path: Path) -> tuple[list[str], dict[str, list[float | None]]]:
    """(year labels, {line item: values}) from a stored statement CSV. The
    P&L, balance sheet and cash flow carry a parent-line-item column; the
    working-capital file does not."""
    if not path.exists():
        return [], {}
    with open(path, newline="") as fh:
        rows = list(csv.reader(fh))
    if not rows:
        return [], {}
    off = 2 if len(rows[0]) > 1 and rows[0][1] == "parent_line_item" else 1
    years = [re.sub(r"\s+", " ", y).strip() for y in rows[0][off:]]
    out = {}
    for r in rows[1:]:
        if not r or not r[0]:
            continue
        vals = []
        for v in r[off:off + len(years)]:
            try:
                vals.append(float(v))
            except ValueError:
                vals.append(None)
        out[r[0]] = vals + [None] * (len(years) - len(vals))
    return years, out


def _fy(label: str) -> int | None:
    """'Mar 2026' → 2026 (the fiscal year it closes); 'Dec 2025' → 2025."""
    m = re.search(r"(\d{4})", label or "")
    return int(m.group(1)) if m else None


def growth(cur, prev):
    if cur is None or prev is None or prev == 0:
        return None
    return round((cur - prev) / abs(prev) * 100, 1)


def ratio(num, den, pct=True):
    if num is None or den in (None, 0):
        return None
    return round(num / den * (100 if pct else 1), 1 if pct else 2)


def cagr(first, last, years: int):
    if first is None or last is None or first <= 0 or last <= 0 or years <= 0:
        return None
    return round(((last / first) ** (1 / years) - 1) * 100, 1)


def series(symbol: str) -> dict:
    """Every year on file for one company, the lines a reader needs, under
    common names whether it is a company (Sales / Operating Profit) or a
    lender (Revenue / Financing Profit): {'years': [...], 'fy': [...],
    'revenue', 'operating_profit', 'pat', 'eps', 'cfo', 'fcf', 'equity',
    'borrowings', 'roce', 'wc_days', 'debtor_days', 'lender': bool}."""
    years, p = table(PNL / f"{symbol}.csv")
    if not years:
        return {"available": False}
    lender = "Sales" not in p and "Revenue" in p
    rev = p.get("Sales") or p.get("Revenue") or [None] * len(years)
    op = p.get("Operating Profit") or p.get("Financing Profit") or [None] * len(years)
    out = {"available": True, "years": years, "fy": [_fy(y) for y in years], "lender": lender,
           "revenue": rev, "operating_profit": op, "pat": p.get("Net Profit") or [None] * len(years),
           "eps": p.get("EPS in Rs") or [None] * len(years)}

    def align(path: Path, items: dict[str, str]) -> None:
        ys, t = table(path)
        pos = {y: i for i, y in enumerate(ys)}
        for name, item in items.items():
            vals = t.get(item) or []
            out[name] = [vals[pos[y]] if y in pos and pos[y] < len(vals) else None for y in years]
    align(CASH / f"{symbol}.csv", {"cfo": "Cash from Operating Activity", "fcf": "Free Cash Flow"})
    align(BS / f"{symbol}.csv", {"equity_capital": "Equity Capital", "reserves": "Reserves", "borrowings": "Borrowings"})
    align(WC / f"{symbol}.csv", {"roce": "ROCE %", "wc_days": "Working Capital Days", "debtor_days": "Debtor Days",
                                 "ccc": "Cash Conversion Cycle"})
    out["equity"] = [(a or 0) + (b or 0) if (a is not None or b is not None) else None
                     for a, b in zip(out["equity_capital"], out["reserves"])]
    return out


def financials(symbol: str, n: int = YEARS) -> dict:
    """The last `n` fiscal years: revenue, operating profit, PAT with growth
    and margins, cash flow, return on capital and equity, debt, working
    capital — one table."""
    s = series(symbol)
    if not s.get("available"):
        return {"available": False}
    idx = [i for i, v in enumerate(s["revenue"]) if v is not None]
    if not idx:
        return {"available": False}
    show = idx[-n:]
    prev = {i: (idx[idx.index(i) - 1] if idx.index(i) > 0 else None) for i in show}
    g = lambda k, i: s[k][i] if i is not None and i < len(s[k]) else None      # noqa: E731
    rev_name = "Revenue" if s["lender"] else "Sales"
    op_name = "Financing profit" if s["lender"] else "Operating profit"
    rows = [
        (f"{rev_name} (₹ cr)", [g("revenue", i) for i in show]),
        (f"{rev_name} growth (%)", [growth(g("revenue", i), g("revenue", prev[i])) for i in show]),
        (f"{op_name} (₹ cr)", [g("operating_profit", i) for i in show]),
        (f"{op_name} margin (%)", [ratio(g("operating_profit", i), g("revenue", i)) for i in show]),
        ("PAT (₹ cr)", [g("pat", i) for i in show]),
        ("PAT growth (%)", [growth(g("pat", i), g("pat", prev[i])) for i in show]),
        ("PAT margin (%)", [ratio(g("pat", i), g("revenue", i)) for i in show]),
        ("EPS (₹)", [g("eps", i) for i in show]),
        ("Cash from operations (₹ cr)", [g("cfo", i) for i in show]),
        ("Free cash flow (₹ cr)", [g("fcf", i) for i in show]),
        ("ROCE (%)", [g("roce", i) for i in show]),
        ("ROE (%)", [ratio(g("pat", i), g("equity", i)) for i in show]),
        ("Borrowings (₹ cr)", [g("borrowings", i) for i in show]),
        ("Debt / equity (x)", [ratio(g("borrowings", i), g("equity", i), pct=False) for i in show]),
        ("Working-capital days", [g("wc_days", i) for i in show]),
    ]
    rows = [{"metric": m, "values": v} for m, v in rows if any(x is not None for x in v)]
    return {"available": True, "years": [s["years"][i] for i in show], "rows": rows, "lender": s["lender"],
            "source": f"ProfitStatement, BalanceSheet, CashFlow and WorkingCapital /NiftyTotalMarket/{symbol}.csv "
                      f"(consolidated, screener.in); growth, margins and ratios computed here"}


# ---------------------------------------------------------- track record

def fy_of(date_or_year: str | int | None) -> int | None:
    """The fiscal year (April–March, named by its closing year) a date falls
    in: '2019-07-01' → 2020, '2019-02' → 2019, '2019' → 2020 (a bare year is
    read as the fiscal year that began in it), 'FY2021' → 2021."""
    s = str(date_or_year or "").strip()
    m = re.search(r"FY\s*'?(\d{2,4})", s, re.I)
    if m:
        y = int(m.group(1))
        return y + 2000 if y < 100 else y
    m = re.search(r"(\d{4})-(\d{1,2})", s)
    if m:
        y, mo = int(m.group(1)), int(m.group(2))
        return y + 1 if mo >= 4 else y
    m = re.search(r"\b(19|20)\d{2}\b", s)
    if m:
        mon = re.search(r"\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)", s, re.I)
        y = int(m.group(0))
        if mon:
            return y + 1 if "jan feb mar".find(mon.group(1).lower()) == -1 else y
        return y + 1
    return None


def tenure_record(symbol: str, start_fy: int | None, end_fy: int | None) -> dict:
    """The company's results over a tenure: the fiscal year BEFORE the
    person took the seat (the base they inherited) to the last full fiscal
    year they held it. {'available', 'from', 'to', 'years', 'rows':
    [{metric, start, end, change}]} — CAGR for sales and profit, start → end
    for margin, ROCE, ROE, borrowings."""
    s = series(symbol)
    if not s.get("available") or not start_fy:
        return {"available": False, "why": "no statements on file" if not s.get("available") else "tenure start not known"}
    have = {fy: i for i, fy in enumerate(s["fy"]) if fy is not None and s["revenue"][i] is not None}
    if not have:
        return {"available": False, "why": "no statements on file"}
    last = max(have)
    end = min(end_fy or last, last)
    base = start_fy - 1
    clipped = False
    if base < min(have):
        base, clipped = min(have), True
    if end not in have:
        end = max((fy for fy in have if fy <= end), default=None)
    if end is None or base not in have or end <= base:
        return {"available": False, "why": "the tenure is shorter than one full fiscal year on file"}
    a, b, n = have[base], have[end], end - base
    g = lambda k, i: s[k][i] if i < len(s[k]) else None      # noqa: E731
    rev_name = "Revenue" if s["lender"] else "Sales"
    op_name = "Financing profit" if s["lender"] else "Operating profit"
    rows = [
        {"metric": f"{rev_name} (₹ cr)", "start": g("revenue", a), "end": g("revenue", b),
         "change": _cagr_text(g("revenue", a), g("revenue", b), n)},
        {"metric": f"{op_name} (₹ cr)", "start": g("operating_profit", a), "end": g("operating_profit", b),
         "change": _cagr_text(g("operating_profit", a), g("operating_profit", b), n)},
        {"metric": "PAT (₹ cr)", "start": g("pat", a), "end": g("pat", b), "change": _cagr_text(g("pat", a), g("pat", b), n)},
        {"metric": f"{op_name} margin (%)", "start": ratio(g("operating_profit", a), g("revenue", a)),
         "end": ratio(g("operating_profit", b), g("revenue", b)), "change": "points"},
        {"metric": "ROCE (%)", "start": g("roce", a), "end": g("roce", b), "change": "points"},
        {"metric": "ROE (%)", "start": ratio(g("pat", a), g("equity", a)), "end": ratio(g("pat", b), g("equity", b)), "change": "points"},
        {"metric": "Borrowings (₹ cr)", "start": g("borrowings", a), "end": g("borrowings", b), "change": "abs"},
    ]
    for r in rows:
        if r["change"] in ("points", "abs"):
            d = (r["end"] - r["start"]) if r["start"] is not None and r["end"] is not None else None
            r["change"] = "—" if d is None else (f"{d:+.1f} pts" if r["change"] == "points" else f"{d:+,.0f}")
    rows = [r for r in rows if r["start"] is not None or r["end"] is not None]
    return {"available": True, "symbol": symbol, "from": s["years"][a], "to": s["years"][b], "years": n,
            "clipped": clipped, "rows": rows}


def _cagr_text(first, last, n: int) -> str:
    c = cagr(first, last, n)
    if c is not None:
        return f"{c:+.1f}% a year over {n} year{'s' if n != 1 else ''}"
    if first is not None and last is not None:
        if first <= 0 < last:
            return "loss to profit"
        if last <= 0 < first:
            return "profit to loss"
    return "—"


# ------------------------------------------------- people on file

_INFO: list[dict] | None = None


def _norm(name: str) -> str:
    n = re.sub(r"\b(?:Mr|Ms|Mrs|Shri|Smt|Dr|Sri|Prof|CA|CS)\.?\s+", "", name or "", flags=re.I)
    return re.sub(r"\s+", " ", re.sub(r"[^A-Za-z ]", " ", n).lower()).strip()


def same_person(a: str, b: str) -> bool:
    """Two spellings of one person: every word of the shorter name appears
    in the longer (in full, or as an initial), and the surnames agree. A
    single shared word is never enough."""
    x, y = _norm(a).split(), _norm(b).split()
    if len(x) < 2 or len(y) < 2 or x[-1] != y[-1]:
        return False
    short, long_ = (x, y) if len(x) <= len(y) else (y, x)
    for w in short[:-1]:
        if not any(w == v or (len(w) == 1 and v.startswith(w)) or (len(v) == 1 and w.startswith(v)) for v in long_[:-1]):
            return False
    return True


def people_on_file() -> list[dict]:
    """Every (company, seat, person, years) the annual-report read has on
    file (`ManagementInfo/`), with the first and last fiscal year seen."""
    global _INFO
    if _INFO is None:
        _INFO = []
        for p in sorted(MGMT_INFO.glob("*.csv")):
            try:
                with open(p, newline="") as fh:
                    rows = list(csv.DictReader(fh))
            except OSError:
                continue
            for r in rows:
                name = re.sub(r"\s+", " ", (r.get("name") or "")).strip(" -")
                yrs = [int(x) for x in re.findall(r"FY(\d{4})", r.get("years_present") or "")]
                if len(_norm(name).split()) < 2 or not yrs:
                    continue
                _INFO.append({"symbol": p.stem, "role": r.get("role") or "", "name": name,
                              "first_fy": min(yrs), "last_fy": max(yrs), "status": r.get("status") or ""})
    return _INFO


def seats_held(name: str, exclude_symbol: str = "") -> list[dict]:
    """Seats the annual reports on file show this person in — at this or
    any other company of the universe."""
    out, seen = [], set()
    for r in people_on_file():
        if r["symbol"] == exclude_symbol or not same_person(name, r["name"]):
            continue
        key = (r["symbol"], r["role"])
        if key in seen:
            for o in out:
                if (o["symbol"], o["role"]) == key:
                    o["first_fy"], o["last_fy"] = min(o["first_fy"], r["first_fy"]), max(o["last_fy"], r["last_fy"])
            continue
        seen.add(key)
        out.append(dict(r))
    return out


def seat_since(symbol: str, name: str, seat: str) -> int | None:
    """The first fiscal year the annual reports on file show this person in
    this seat at this company (a floor: the reports on file go back about
    five years)."""
    want = {"CFO": ("cfo",), "CEO": ("ceo", "managing director", "chairman"),
            "MD": ("managing director", "ceo", "chairman")}.get(seat, (seat.lower(),))
    hits = [r["first_fy"] for r in people_on_file()
            if r["symbol"] == symbol and same_person(name, r["name"]) and any(w in r["role"].lower() for w in want)]
    return min(hits) if hits else None


def reports_floor(symbol: str) -> int | None:
    """The earliest fiscal year the annual reports on file cover for a
    company: a person first seen in that year may have held the seat for
    years before it."""
    fys = [r["first_fy"] for r in people_on_file() if r["symbol"] == symbol]
    return min(fys) if fys else None


# -------------------------------------------------------------- prices

_PX: dict[str, dict[str, float]] = {}


def _bundle(d: dt.date) -> Path:
    return BUNDLES / f"PR{d.day:02d}{d.month:02d}{d.year % 100:02d}.zip"


def closes_on(d: dt.date) -> dict[str, float]:
    """{symbol: close} from the bhavcopy bundle of one trading day ({} when
    there is none)."""
    key = d.isoformat()
    if key in _PX:
        return _PX[key]
    out: dict[str, float] = {}
    p = _bundle(d)
    if p.exists():
        try:
            with zipfile.ZipFile(p) as z:
                name = next((n for n in z.namelist() if n.lower().startswith("pd") and n.lower().endswith(".csv")), None)
                if name:
                    for r in csv.DictReader(io.StringIO(z.read(name).decode("utf-8", "replace"))):
                        sym = (r.get("SYMBOL") or "").strip()
                        if sym and (r.get("SERIES") or "").strip() in ("EQ", "BE", "BZ"):
                            try:
                                out[sym] = float(r["CLOSE_PRICE"])
                            except (ValueError, KeyError, TypeError):
                                pass
                        elif not sym and (r.get("SECURITY") or "").strip() == "Nifty 500":
                            try:
                                out["^NIFTY500"] = float(r["CLOSE_PRICE"])
                            except (ValueError, KeyError, TypeError):
                                pass
        except (zipfile.BadZipFile, OSError, StopIteration):
            pass
    _PX[key] = out
    return out


def close_near(symbol: str, d: dt.date, direction: int, reach: int = 10) -> tuple[str, float] | None:
    """The close on the nearest trading day at or before (direction -1) or
    at or after (+1) `d`, within `reach` days."""
    for k in range(reach + 1):
        day = d + dt.timedelta(days=direction * k)
        px = closes_on(day).get(symbol)
        if px:
            return day.isoformat(), px
    return None


def latest_trading_day(today: dt.date, reach: int = 30) -> dt.date | None:
    for k in range(reach + 1):
        d = today - dt.timedelta(days=k)
        if _bundle(d).exists():
            return d
    return None


def trading_statuses(today: dt.date, sessions: int = 5, reach: int = 45) -> dict:
    """Is each share still trading? From the exchange's own daily price files
    (the bhavcopy bundles): the last `sessions` trading days on file at or
    before `today`. {'as_of': the newest day read, 'days': [...], 'symbols':
    {symbol: {'trading': bool, 'last_traded': date, 'close': price, 'series':
    …, 'days_traded': n}}}. A symbol absent from every one of those days, or
    present with no shares traded, is not trading. With no price files on
    hand the answer is {} — unknown, and nothing is left out on a guess."""
    days = []
    for k in range(reach + 1):
        d = today - dt.timedelta(days=k)
        if _bundle(d).exists():
            days.append(d)
            if len(days) >= sessions:
                break
    if not days:
        return {}
    out: dict[str, dict] = {}
    for d in days:                                    # newest first
        try:
            with zipfile.ZipFile(_bundle(d)) as z:
                name = next((n for n in z.namelist() if n.lower().startswith("pd") and n.lower().endswith(".csv")), None)
                if not name:
                    continue
                for r in csv.DictReader(io.StringIO(z.read(name).decode("utf-8", "replace"))):
                    sym, series = (r.get("SYMBOL") or "").strip(), (r.get("SERIES") or "").strip()
                    if not sym or series not in ("EQ", "BE", "BZ", "SM", "ST"):
                        continue
                    try:
                        qty, px = float(r.get("NET_TRDQTY") or 0), float(r.get("CLOSE_PRICE") or 0)
                    except ValueError:
                        continue
                    s = out.setdefault(sym, {"trading": False, "last_traded": "", "close": None, "series": series, "days_traded": 0})
                    if qty > 0:
                        s["days_traded"] += 1
                        if not s["last_traded"]:
                            s.update({"trading": True, "last_traded": d.isoformat(), "close": px, "series": series})
        except (zipfile.BadZipFile, OSError, StopIteration):
            continue
    return {"as_of": days[0].isoformat(), "days": [d.isoformat() for d in sorted(days)], "symbols": out}


def price_since(symbol: str, announced: str, today: dt.date) -> dict:
    """The share price from the last close BEFORE the announcement to the
    latest close on file, beside the Nifty 500 over the same days."""
    try:
        d = dt.date.fromisoformat(announced[:10])
    except ValueError:
        return {"available": False}
    last = latest_trading_day(today)
    if not last or last <= d:
        return {"available": False}
    before = close_near(symbol, d - dt.timedelta(days=1), -1)
    after = close_near(symbol, last, -1)
    if not before or not after:
        return {"available": False}
    out = {"available": True, "before": before, "latest": after, "change_pct": growth(after[1], before[1])}
    ib, ia = close_near("^NIFTY500", dt.date.fromisoformat(before[0]), -1), close_near("^NIFTY500", dt.date.fromisoformat(after[0]), -1)
    if ib and ia:
        out["index_change_pct"] = growth(ia[1], ib[1])
    return out


# ------------------------------------------------- the share price on a date

SYMBOL_CHANGES = INDIA / "Announcements" / "NiftyTotalMarket" / "_nse_symbol_changes.csv"
_CHANGES: dict[str, list[tuple[str, str]]] | None = None       # {new symbol: [(effective date, old symbol)]}
_ACTIONS: dict[str, list[dict]] | None = None                  # {symbol: [{'ex', 'purpose', 'factor' | None}]}
_BONUS_RX = re.compile(r"\bBONUS\s*(\d+)\s*:\s*(\d+)", re.I)
_SPLIT_RX = re.compile(r"FV\s*SPL\w*\s*FRM\s*R[SE]\.?\s*([\d.]+)\D+?TO\s*(?:R[SE]\.?)?\s*([\d.]+)", re.I)
_BREAK_RX = re.compile(r"DEMERG|CONSOLIDAT|CAPITAL\s*RED|SCH(?:EME)?\s*(?:OF\s*)?A", re.I)


def reset_price_caches() -> None:
    global _CHANGES, _ACTIONS
    _PX.clear()
    _CHANGES = _ACTIONS = None


def _iso_day(s: str) -> str:
    s = (s or "").strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%b-%Y", "%d-%m-%Y"):
        try:
            return dt.datetime.strptime(s, fmt).date().isoformat()
        except ValueError:
            pass
    return ""


def symbol_on(symbol: str, day: str) -> str:
    """The symbol the company traded under on `day`: NSE's own list of symbol
    changes is walked back from today's symbol (JSWDULUX was AKZOINDIA until
    15 April 2026)."""
    global _CHANGES
    if _CHANGES is None:
        _CHANGES = {}
        if SYMBOL_CHANGES.exists():
            with open(SYMBOL_CHANGES, newline="") as fh:
                for r in csv.DictReader(fh):
                    if r.get("new_symbol") and r.get("old_symbol") and r.get("effective_date"):
                        _CHANGES.setdefault(r["new_symbol"], []).append((r["effective_date"], r["old_symbol"]))
    cur = symbol
    for _ in range(4):                                   # a universe symbol that has since been changed: forward to today's first
        nxt = sorted((eff, new) for new, xs in _CHANGES.items() for eff, old in xs if old == cur and eff >= "2024-01-01")
        if not nxt:
            break
        cur = nxt[0][1]
    for _ in range(6):
        later = sorted((eff, old) for eff, old in _CHANGES.get(cur, []) if eff > day)
        if not later:
            break
        cur = later[0][1]
    return cur


def action_factor(purpose: str) -> tuple[float | None, bool]:
    """(what one old share's price is multiplied by across the ex-date, is it
    a break). A 1:1 bonus → 0.5; a split of Rs 10 into Rs 2 → 0.2; a demerger,
    consolidation or capital reduction → (None, True): the prices on either
    side are not comparable. Dividends and rights → (None, False)."""
    m = _BONUS_RX.search(purpose or "")
    if m and int(m.group(2)):
        a, b = int(m.group(1)), int(m.group(2))
        return b / (a + b), False
    m = _SPLIT_RX.search(purpose or "")
    if m:
        try:
            frm, to = float(m.group(1)), float(m.group(2))
            if frm > 0 and 0 < to < frm:
                return to / frm, False
        except ValueError:
            pass
    return None, bool(_BREAK_RX.search(purpose or ""))


def corporate_actions() -> dict[str, list[dict]]:
    """{symbol: [{'ex', 'purpose', 'factor'}]} — every bonus, split, demerger,
    consolidation and capital reduction in the exchange's own corporate-action
    file of each day's price bundle, once each."""
    global _ACTIONS
    if _ACTIONS is not None:
        return _ACTIONS
    seen, out = set(), {}
    for p in sorted(BUNDLES.glob("PR*.zip")):
        try:
            with zipfile.ZipFile(p) as z:
                name = next((n for n in z.namelist() if n.lower().startswith("bc") and n.lower().endswith(".csv")), None)
                if not name:
                    continue
                for r in csv.DictReader(io.StringIO(z.read(name).decode("utf-8", "replace"))):
                    r = {(k or "").strip(): (v if isinstance(v, str) else "").strip() for k, v in r.items() if k}
                    if r.get("SERIES") not in ("EQ", "BE", "BZ"):
                        continue
                    factor, brk = action_factor(r.get("PURPOSE", ""))
                    ex = _iso_day(r.get("EX_DT", ""))
                    key = (r.get("SYMBOL", ""), ex, r.get("PURPOSE", ""))
                    if not ex or not key[0] or (factor is None and not brk) or key in seen:
                        continue
                    seen.add(key)
                    out.setdefault(key[0], []).append({"ex": ex, "purpose": " ".join(r["PURPOSE"].split()), "factor": factor})
        except (zipfile.BadZipFile, OSError):
            continue
    _ACTIONS = out
    return out


def adjustment(symbol: str, after: str, upto: str) -> dict:
    """What happened to one share between two days (ex-date in (after, upto]):
    {'factor': the product of the splits' and bonuses' factors, 'notes':
    ['BONUS 1:1 on 2026-03-02'], 'breaks': ['DEMERGER on …']}."""
    acts = corporate_actions()
    names = {symbol, symbol_on(symbol, after), symbol_on(symbol, upto)}
    factor, notes, breaks, done = 1.0, [], [], set()
    for n in names:
        for a in acts.get(n, []):
            if after < a["ex"] <= upto and (a["ex"], a["purpose"]) not in done:
                done.add((a["ex"], a["purpose"]))
                if a["factor"]:
                    factor *= a["factor"]
                    notes.append(f"{a['purpose']} on {a['ex']}")
                else:
                    breaks.append(f"{a['purpose']} on {a['ex']}")
    return {"factor": factor, "notes": sorted(notes), "breaks": sorted(breaks)}


def close_at(symbol: str, day: str, direction: int = 1, reach: int = 7, include: bool = True) -> tuple[str, float] | None:
    """(session, close): the company's close on `day`, else on the nearest
    session after it (direction +1) or before it (-1) within `reach` days —
    under whatever symbol it carried then."""
    try:
        d = dt.date.fromisoformat(day[:10])
    except ValueError:
        return None
    for k in range(0 if include else 1, reach + 1):
        x = d + dt.timedelta(days=direction * k)
        px = closes_on(x).get(symbol_on(symbol, x.isoformat()))
        if px:
            return x.isoformat(), px
    return None


def step_prices(symbol: str, dates: list[str]) -> list[dict]:
    """The share price beside each dated step of a timeline, in the order
    given. For each date: {'session': the trading day used, 'close',
    'shifted': True when the market was shut on the date and the NEXT
    session's close is given, 'day_pct': against the previous session's
    close, 'since_prev_pct': against the previous step's close, 'adjusted':
    the splits and bonuses allowed for, 'breaks': a demerger or the like
    between the two prices, which makes them not comparable}; {} when the
    price files do not cover the date."""
    out, last = [], None
    for day in dates:
        hit = close_at(symbol, day, +1)
        if not hit:
            out.append({})
            continue
        session, close = hit
        row = {"session": session, "close": close, "shifted": session != day[:10], "day_pct": None, "since_prev_pct": None, "adjusted": [], "breaks": []}
        prev = close_at(symbol, session, -1, reach=10, include=False)
        if prev:
            adj = adjustment(symbol, prev[0], session)
            row["day_pct"] = round(100 * (close / (prev[1] * adj["factor"]) - 1), 2)
            row["adjusted"] += adj["notes"]
            row["breaks"] += adj["breaks"]
        if last and last["session"] == session:              # several steps on one day share the day's figures
            row["since_prev_pct"] = last["since_prev_pct"]
        elif last:
            adj = adjustment(symbol, last["session"], session)
            row["since_prev_pct"] = round(100 * (close / (last["close"] * adj["factor"]) - 1), 2)
            row["adjusted"] = sorted(set(row["adjusted"]) | set(adj["notes"]))
            row["breaks"] = sorted(set(row["breaks"]) | set(adj["breaks"]))
        out.append(row)
        last = row
    return out


def price_span(symbol: str, first_day: str, last_day: str) -> dict:
    """From the close BEFORE the first step to the latest close on file at or
    before `last_day`, allowing for splits and bonuses, beside the Nifty 500
    over the same days. {} when either price is missing."""
    start = close_at(symbol, first_day, -1, reach=10, include=False)
    end = close_at(symbol, last_day, -1, reach=10)
    if not start or not end or end[0] <= start[0]:
        return {}
    adj = adjustment(symbol, start[0], end[0])
    out = {"from": start, "to": end, "change_pct": round(100 * (end[1] / (start[1] * adj["factor"]) - 1), 2), "adjusted": adj["notes"], "breaks": adj["breaks"]}
    ia, ib = close_at("^NIFTY500", start[0], -1), close_at("^NIFTY500", end[0], -1)
    if ia and ib:
        out["index_change_pct"] = round(100 * (ib[1] / ia[1] - 1), 2)
    return out


def returns_since(symbol: str, announced: str, upto: str) -> dict:
    """The share from the day a change was announced to the latest close:
    {'then': (session, close as it traded), 'then_today': the same price in
    today's shares (after the splits and bonuses since), 'now': (session,
    close), 'total_pct', 'years', 'cagr_pct' (None under a year: a few
    months' move is not annualised), 'index_total_pct', 'index_cagr_pct',
    'adjusted', 'breaks'}. The announcement price is the close of that day —
    of the next session when the market was shut. Price only: dividends are
    not included. {} when the price files do not cover either day."""
    then = close_at(symbol, announced, +1)
    now = close_at(symbol, upto, -1, reach=10)
    if not then or not now or now[0] <= then[0]:
        return {}
    adj = adjustment(symbol, then[0], now[0])
    base = then[1] * adj["factor"]
    years = (dt.date.fromisoformat(now[0]) - dt.date.fromisoformat(then[0])).days / 365.25
    grow = now[1] / base
    out = {"then": then, "then_today": round(base, 2), "now": now, "total_pct": round(100 * (grow - 1), 1), "years": round(years, 2),
           "cagr_pct": round(100 * (grow ** (1 / years) - 1), 1) if years >= 1 else None,
           "adjusted": adj["notes"], "breaks": adj["breaks"], "index_total_pct": None, "index_cagr_pct": None}
    ia, ib = close_at("^NIFTY500", then[0], -1), close_at("^NIFTY500", now[0], -1)
    if ia and ib:
        g = ib[1] / ia[1]
        out["index_total_pct"] = round(100 * (g - 1), 1)
        out["index_cagr_pct"] = round(100 * (g ** (1 / years) - 1), 1) if years >= 1 else None
    return out


def check_actions(symbol: str, since: str) -> list[dict]:
    """Each split and bonus of a company since `since`, set against what the
    share did on the ex-date: [{'ex', 'purposes', 'expected', 'observed',
    'agrees'}]. Actions on one day are taken together. An action the price
    does not bear out would distort every return worked across it."""
    acts = corporate_actions()
    by_day: dict[str, dict] = {}
    for n in {symbol, symbol_on(symbol, since)}:
        for a in acts.get(n, []):
            if a["factor"] and a["ex"] >= since:
                d = by_day.setdefault(a["ex"], {"ex": a["ex"], "purposes": [], "expected": 1.0})
                if a["purpose"] not in d["purposes"]:
                    d["purposes"].append(a["purpose"])
                    d["expected"] *= a["factor"]
    out = []
    for ex, d in sorted(by_day.items()):
        cur, prev = close_at(symbol, ex, +1, reach=4), close_at(symbol, ex, -1, reach=10, include=False)
        obs = round(cur[1] / prev[1], 3) if cur and prev else None
        out.append({**d, "expected": round(d["expected"], 3), "observed": obs, "agrees": None if obs is None else 0.6 <= obs / d["expected"] <= 1.67})
    return out
