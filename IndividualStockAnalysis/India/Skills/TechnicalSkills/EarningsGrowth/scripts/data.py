"""The financials of one company, as the rules read them.

Sources (refreshed by QuarterlyResults/fetch_financials.py):
  QuarterlyResults/NiftyTotalMarket/{SYMBOL}.csv   13 quarters: Sales, Operating Profit, OPM %, Other Income, Profit
                                                   before tax, Net Profit, EPS in Rs, and Net Profit's breakdown
                                                   (Exceptional items AT, Profit excl Excep, Profit for EPS)
  ProfitStatement/NiftyTotalMarket/{SYMBOL}.csv    the same lines, by year (12 years)
  BalanceSheet/NiftyTotalMarket/{SYMBOL}.csv       Equity Capital and Reserves, by year (for return on equity)
  QuarterlyResults/NiftyTotalMarket/_companies.csv the basis of each table and the company's industry
  PriceVolume/NiftyTotalMarket/_corporate_actions.csv  splits and bonuses (to check that EPS is restated for them)
  PriceVolume/NiftyTotalMarket/{SYMBOL}.csv        the daily closes (for the P/E: the last close ÷ four quarters' EPS)
  PriceVolume/…/_indices.csv                       the Nifty 500's closes (to date its bull and bear markets)
  PriceVolume/NiftyTotalMarket/_listings.csv       NSE's listing date of each company
Figures are in ₹ crore, EPS in ₹, margins in percent (as the source gives them).
"""
from __future__ import annotations

import calendar
import csv
import datetime as dt
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

import config as K

HERE = Path(__file__).resolve().parent
INDIA = HERE.parents[3]
QR = INDIA / "QuarterlyResults" / "NiftyTotalMarket"
PL = INDIA / "ProfitStatement" / "NiftyTotalMarket"
BS = INDIA / "BalanceSheet" / "NiftyTotalMarket"
PV = INDIA / "PriceVolume"
STORE = PV / "NiftyTotalMarket"
MONTHS = {m: i for i, m in enumerate(calendar.month_abbr) if m}


def period_end(label: str) -> dt.date:
    """'Sep 2026' → 2026-09-30."""
    mon, yr = label.split()
    m, y = MONTHS[mon], int(yr)
    return dt.date(y, m, calendar.monthrange(y, m)[1])


def year_before(label: str) -> str:
    mon, yr = label.split()
    return f"{mon} {int(yr) - 1}"


def read_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def _f(x) -> float | None:
    try:
        return float(x) if x not in (None, "") else None
    except ValueError:
        return None


def read_wide(path: Path) -> tuple[list[str], dict[str, list[float | None]]]:
    """(period columns, {line item: values}); a breakdown's item is keyed 'Parent › item' and also by its own name."""
    if not path.exists():
        return [], {}
    with open(path, newline="") as fh:
        r = csv.reader(fh)
        head = next(r, [])
        cols = head[2:]
        rows: dict[str, list[float | None]] = {}
        for row in r:
            if not row:
                continue
            vals = [_f(v) for v in row[2:]]
            if row[1]:
                rows[f"{row[1]} › {row[0]}"] = vals
                rows.setdefault(row[0], vals)
            else:
                rows[row[0]] = vals
    return cols, rows


@dataclass
class Series:
    """One table: its periods (oldest first) and its lines by name."""
    periods: list[str]
    lines: dict[str, list[float | None]]

    def get(self, name: str, period: str) -> float | None:
        xs = self.lines.get(name)
        if xs is None or period not in self.periods:
            return None
        i = self.periods.index(period)
        return xs[i] if i < len(xs) else None

    def row(self, name: str) -> list[float | None]:
        return self.lines.get(name) or [None] * len(self.periods)


@dataclass
class Company:
    symbol: str
    company: str = ""
    group: str = ""
    rank: int | None = None
    industry: str = ""
    broad_industry: str = ""
    basis: dict = field(default_factory=dict)          # {'quarters': 'consolidated', …}
    q: Series = field(default_factory=lambda: Series([], {}))
    a: Series = field(default_factory=lambda: Series([], {}))
    bs: Series = field(default_factory=lambda: Series([], {}))
    eps_q: dict[str, float | None] = field(default_factory=dict)   # EPS by quarter, restated for splits where needed
    eps_a: dict[str, float | None] = field(default_factory=dict)   # EPS by year, likewise
    restated: list[str] = field(default_factory=list)              # notes on EPS this skill restated
    listed_shares: float | None = None   # crore shares on the first two listed quarters (when they agree), for the
                                         # restatement of EPS from before the listing
    lender: bool = False             # a bank or finance company: Revenue / Financing Profit / Financing Margin % read as
                                     # Sales / Operating Profit / OPM %
    closes: list = field(default_factory=list)     # [(day, close adjusted for splits and bonuses)], oldest first
    listed: dt.date | None = None    # NSE's listing date
    late_action: str = ""            # a split or bonus after the latest quarter on file (the P/E cannot be relied on)

    # --- quarters
    @property
    def quarters(self) -> list[str]:
        """Quarters with results (Sales or Net Profit given), oldest first."""
        out = []
        for p in self.q.periods:
            if self.q.get("Sales", p) is not None or self.q.get("Net Profit", p) is not None:
                out.append(p)
        return out

    def profit_for_eps(self, s: Series, p: str) -> float | None:
        v = s.get("Net Profit › Profit for EPS", p)
        return v if v is not None else s.get("Net Profit", p)

    def profit_excl_exceptional(self, s: Series, p: str) -> float | None:
        """The owners' profit without exceptional items (after tax): Profit for EPS − Exceptional items AT."""
        base = self.profit_for_eps(s, p)
        ex = s.get("Net Profit › Exceptional items AT", p)
        if base is None:
            return None
        return base - (ex or 0.0)


def _actions(symbol: str) -> list[tuple[dt.date, float]]:
    """(ex-date, ratio) of each split and bonus applied in the price store: ratio = new shares per old (2 for 1:1)."""
    out = []
    for r in _all_actions().get(symbol, []):
        f = _f(r.get("factor"))
        if f and 0 < f < 1 and (r.get("kind") in ("split", "bonus")):
            out.append((dt.date.fromisoformat(r["ex_date"]), 1 / f))
    return out


@lru_cache(maxsize=1)
def _all_actions() -> dict[str, list[dict]]:
    by: dict[str, list[dict]] = {}
    for r in read_csv(STORE / "_corporate_actions.csv"):
        by.setdefault(r["symbol"], []).append(r)
    return by


LENDER = {"Sales": "Revenue", "Operating Profit": "Financing Profit", "OPM %": "Financing Margin %"}


def lender_lines(s: Series) -> Series:
    """A bank's or finance company's table names its lines differently; the rules read them under the usual names."""
    for usual, theirs in LENDER.items():
        if usual not in s.lines and theirs in s.lines:
            s.lines[usual] = s.lines[theirs]
    return s


def restate_eps(c: Company, s: Series, kind: str) -> dict[str, float | None]:
    """EPS by period. Where the share count implied by profit ÷ EPS jumps across a split or bonus by about its ratio,
    the source has not restated the earlier periods: they are divided by the ratio (and a note is kept)."""
    periods = s.periods
    eps = {p: s.get("EPS in Rs", p) for p in periods}
    shares = {}
    for p in periods:
        pr, e = c.profit_for_eps(s, p), eps[p]
        if pr is not None and e not in (None, 0) and abs(pr) >= K.MIN_PROFIT_FOR_SHARES and (pr > 0) == (e > 0):
            shares[p] = pr / e
    for ex, ratio in _actions(c.symbol):
        before = [p for p in periods if period_end(p) < ex and p in shares]
        after = [p for p in periods if period_end(p) >= ex and p in shares]
        if not before or not after:
            continue
        jump = shares[after[0]] / shares[before[-1]]
        if jump >= K.SPLIT_RATIO_MIN and abs(jump / ratio - 1) <= K.SPLIT_RATIO_TOL:
            for p in periods:
                if period_end(p) < ex and eps[p] is not None:
                    eps[p] = eps[p] / ratio
            c.restated.append(f"{kind} EPS before {ex} divided by {ratio:g} (a split/bonus of {ex}; the source's share count "
                              f"jumps {jump:.2f}x across it)")
    _restate_before_listing(c, s, kind, eps)
    return eps


def _restate_before_listing(c: Company, s: Series, kind: str, eps: dict[str, float | None]) -> None:
    """Results from before a company listed are on the share capital it had then — a demerged business's shell, the
    capital before a pre-IPO bonus, the other side of a reverse merger — not on the shares that trade. Where the share
    count implied by profit ÷ EPS before the listing date differs 1.8x or more from the first listed period's, the
    earlier EPS is put on the listed share count (profit ÷ listed shares) and a note is kept. The listed count must be
    borne out by the first two listed quarters; the annual table uses the quarterly table's. An IPO's own fresh issue,
    which dilutes the shareholders who buy, is smaller than that and is left alone."""
    listed = _listed().get(c.symbol)
    if listed is None:
        return
    periods = s.periods
    shares = {}
    for p in periods:
        pr, e = c.profit_for_eps(s, p), eps[p]
        if pr is not None and e not in (None, 0) and abs(pr) >= K.MIN_PROFIT_FOR_SHARES and (pr > 0) == (e > 0):
            shares[p] = pr / e
    pre = [p for p in periods if period_end(p) < listed]
    post = [p for p in periods if period_end(p) >= listed and p in shares]
    known = [p for p in pre if p in shares]
    if not pre or not known:
        return
    # the listed share count, confirmed: the first two listed quarters agree (one figure can be the source's slip —
    # a profit for EPS that does not go with the EPS); the annual table uses the quarterly table's
    if kind == "quarterly":
        if len(post) < 2 or abs(shares[post[1]] / shares[post[0]] - 1) > K.SPLIT_RATIO_TOL:
            return
        c.listed_shares = shares[post[0]]
    if c.listed_shares is None or not post:
        return
    ref = c.listed_shares
    done = []
    for p in pre:
        if eps[p] is None:
            continue
        near = min(known, key=lambda q: abs(periods.index(q) - periods.index(p)))
        ratio = ref / shares[near]
        if ratio >= K.LISTING_RATIO_MIN or ratio <= 1 / K.LISTING_RATIO_MIN:
            eps[p] = eps[p] / ratio
            done.append((p, shares[near]))
    if done:
        span = done[0][0] + (f"–{done[-1][0]}" if len(done) > 1 else "")
        counts = ", ".join(sorted({f"{x:,.2f}" if abs(x) >= 0.1 else f"{x:.4f}" for _, x in done}))
        c.restated.append(f"{kind} EPS before the listing on {listed} put on the listed share count ({ref:,.2f} crore, "
                          f"the first two listed quarters): the source's {span} EPS is on {counts} crore shares")


@lru_cache(maxsize=1)
def _listed() -> dict[str, dt.date]:
    """NSE's listing date of each company (PriceVolume/NiftyTotalMarket/_listings.csv)."""
    out = {}
    for r in read_csv(STORE / "_listings.csv"):
        try:
            out[r["symbol"]] = dt.date.fromisoformat(r["listed"])
        except (KeyError, ValueError):
            pass
    return out


@lru_cache(maxsize=1)
def companies_meta() -> dict[str, dict]:
    return {r["symbol"]: r for r in read_csv(QR / "_companies.csv")}


def fname(symbol: str) -> str:
    return symbol.replace("&", "_AND_")


def load(symbol: str, company: str = "", group: str = "", rank: int | None = None) -> Company:
    m = companies_meta().get(symbol, {})
    c = Company(symbol, company or symbol, group, rank, m.get("industry", ""), m.get("broad_industry", ""),
                {k: (m.get(k) or "").split(":")[0] for k in ("quarters", "annual_pl", "balance_sheet")})
    c.q = lender_lines(Series(*read_wide(QR / f"{fname(symbol)}.csv")))
    c.a = lender_lines(Series(*read_wide(PL / f"{fname(symbol)}.csv")))
    c.lender = "Financing Profit" in c.q.lines or "Financing Profit" in c.a.lines
    c.bs = Series(*read_wide(BS / f"{fname(symbol)}.csv"))
    c.eps_q = restate_eps(c, c.q, "quarterly")
    c.eps_a = restate_eps(c, c.a, "annual")
    c.listed = _listed().get(symbol)
    return c


def _fp():
    sys.path.insert(0, str(PV))
    import fetch_price_volume as FP          # noqa: PLC0415  (the price store's collector)
    return FP


def load_prices(c: Company) -> Company:
    """The company's daily closes from the price store, adjusted for splits and bonuses as that store adjusts them,
    so that a close of a year ago is on today's share count — the count the (restated) EPS is on. A split or bonus
    after the latest quarter on file is noted: the source may not have restated its EPS for it yet."""
    FP = _fp()
    rows = [r for r in FP.read_csv(STORE / f"{FP.fname(c.symbol)}.csv") if FP._f(r.get("close"))]
    c.closes = [(r["date"], float(r["close"])) for r in FP.adjusted(rows)] if rows else []
    last = period_end(c.quarters[-1]) if c.quarters else None
    late = [ex for ex, _ in _actions(c.symbol) if last is not None and ex > last]
    c.late_action = max(late).isoformat() if late else ""
    return c


def close_on(c: Company, day: dt.date) -> tuple[str, float] | None:
    """(day, close) of the last session on or before a day."""
    d = day.isoformat()
    xs = [x for x in c.closes if x[0] <= d]
    return xs[-1] if xs else None


@lru_cache(maxsize=4)
def index_closes(name: str = K.MARKET_INDEX) -> dict[str, float]:
    """{day: close} of the market index: the longer history kept for the backtest, then the main store's."""
    out: dict[str, float] = {}
    for path in (PV / K.LONG_INDEX_STORE / "_indices.csv", STORE / "_indices.csv"):
        for r in read_csv(path):
            if r.get("index") == name and r.get("close"):
                out[r["date"]] = float(r["close"])
    return out


# ---------------------------------------------------------------- the universe (from the price store and ChartPattern)

def universe() -> list[dict]:
    """[{symbol, company, group, rank}] — the companies of the price store, grouped as the ChartPattern skill groups
    them: NTM (a Nifty Total Market member, or a company the other skills follow as one) or Size (one of the 1,250
    largest by market value outside the index, or added by hand), with the market-value rank of the size list."""
    sys.path.insert(0, str(PV))
    import fetch_price_volume as FP          # noqa: PLC0415  (the price store's collector)
    group, rank = {}, {}
    for r in FP.read_csv(FP.CONSTITUENTS):
        s = (r.get("nse_symbol") or "").strip()
        if s:
            group[s] = "NTM" if (r.get("source") or "official") in ("official", "both") else "Size"
            try:
                rank[s] = int(r.get("mcap_rank") or 0) or None
            except ValueError:
                pass
    for r in FP.read_csv(FP.EXTRA_MEMBERS):
        if (r.get("symbol") or "").strip():
            group[r["symbol"].strip()] = "NTM"
    for r in FP.read_csv(FP.ADDED_MEMBERS):
        s, was = (r.get("symbol") or "").strip(), (r.get("formerly") or "").strip()
        if s:
            group[s] = group.get(was) or group.get(s) or "Size"
            if was and was in rank:
                rank.setdefault(s, rank[was])
    names = {r["symbol"]: r.get("company") or r["symbol"] for r in read_csv(STORE / "_universe.csv")}
    return [{"symbol": s, "company": names[s], "group": group.get(s, "Size"), "rank": rank.get(s)} for s in names]
