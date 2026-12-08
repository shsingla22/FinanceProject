"""
data.py — a company's daily and weekly bars, comparable across splits and
bonuses, and the market's, from the exchanges' own files stored by
`PriceVolume/fetch_price_volume.py`.

Prices are NSE's; volume is NSE + BSE together. Every earlier price is
multiplied by the later split / bonus factors and every earlier volume
divided by them, so a 10-for-1 split does not look like a 90% fall.
"""

from __future__ import annotations

import csv
import datetime as dt
import sys
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
INDIA = HERE.parents[3]
PV = INDIA / "PriceVolume"
STORE = PV / "NiftyTotalMarket"
sys.path.insert(0, str(PV))

import fetch_price_volume as FP     # noqa: E402  (the collector: universe, adjusted())

MARKET_INDEX = "Nifty 500"


@dataclass
class Bars:
    """Daily bars (o, h, l, c, v as arrays) with the weekly bars built from them."""
    symbol: str
    dates: list[str]
    o: np.ndarray
    h: np.ndarray
    l: np.ndarray
    c: np.ndarray
    v: np.ndarray
    wk: np.ndarray = field(default=None)          # the week number of each day
    w_dates: list[str] = field(default_factory=list)   # the last trading day of each week
    w_o: np.ndarray = field(default=None)
    w_h: np.ndarray = field(default=None)
    w_l: np.ndarray = field(default=None)
    w_c: np.ndarray = field(default=None)
    w_v: np.ndarray = field(default=None)
    w_first: np.ndarray = field(default=None)     # the first and last day of each week
    w_last: np.ndarray = field(default=None)

    def __post_init__(self):
        if self.wk is None:
            self._weeks()

    def __len__(self) -> int:
        return len(self.dates)

    def _weeks(self) -> None:
        keys = [dt.date.fromisoformat(d).isocalendar()[:2] for d in self.dates]
        wk, first, last, k = np.zeros(len(keys), dtype=int), [], [], -1
        for i, key in enumerate(keys):
            if i == 0 or key != keys[i - 1]:
                k += 1
                first.append(i)
                if i:
                    last.append(i - 1)
            wk[i] = k
        if keys:
            last.append(len(keys) - 1)
        self.wk, self.w_first, self.w_last = wk, np.array(first, dtype=int), np.array(last, dtype=int)
        self.w_dates = [self.dates[j] for j in last]
        self.w_o = np.array([self.o[a] for a in first])
        self.w_h = np.array([self.h[a:b + 1].max() for a, b in zip(first, last)])
        self.w_l = np.array([self.l[a:b + 1].min() for a, b in zip(first, last)])
        self.w_c = np.array([self.c[b] for b in last])
        self.w_v = np.array([self.v[a:b + 1].sum() for a, b in zip(first, last)])

    def upto(self, i: int) -> "Bars":
        """The bars as they stood at the close of day i — nothing after it."""
        return Bars(self.symbol, self.dates[:i + 1], self.o[:i + 1], self.h[:i + 1], self.l[:i + 1], self.c[:i + 1], self.v[:i + 1])

    # ---- averages, as they stood on a given day (no later day used)
    def week_ma(self, i: int, weeks: int) -> float | None:
        """The weekly-close moving average as it stood on day i: the last
        weeks-1 completed weekly closes and day i's close."""
        k = self.wk[i]
        done = self.w_c[max(0, k - weeks + 1):k]
        if len(done) < weeks - 1:
            return None
        return float((done.sum() + self.c[i]) / weeks)

    def avg_volume(self, i: int, n: int) -> float | None:
        """The average daily volume of the n sessions before day i."""
        if i < n:
            return None
        return float(self.v[i - n:i].mean())

    def week_avg_volume(self, k: int, n: int = 10) -> float | None:
        """The average weekly volume of the n weeks before week k."""
        if k < n:
            return None
        return float(self.w_v[k - n:k].mean())


def load(symbol: str, until: str | None = None) -> Bars | None:
    rows = FP.read_csv(STORE / f"{FP.fname(symbol)}.csv")
    rows = [r for r in rows if (not until or r["date"] <= until) and FP._f(r.get("close"))]
    if len(rows) < 30:
        return None
    adj = FP.adjusted(rows)
    num = lambda k: np.array([float(r[k]) if r.get(k) not in (None, "") else np.nan for r in adj])   # noqa: E731
    o, h, l, c, v = num("open"), num("high"), num("low"), num("close"), num("volume_total")
    o = np.where(np.isnan(o), c, o)
    h = np.where(np.isnan(h), c, h)
    l = np.where(np.isnan(l), c, l)
    v = np.nan_to_num(v)
    return Bars(symbol, [r["date"] for r in adj], o, h, l, c, v)


def market(name: str = MARKET_INDEX) -> dict[str, float]:
    """{date: close} of the market index."""
    return {r["date"]: float(r["close"]) for r in FP.read_csv(STORE / "_indices.csv") if r["index"] == name and r.get("close")}


def market_decline(mkt: dict[str, float], start: str, end: str) -> float | None:
    """The market's deepest fall from a high to a later low between two
    days (closes): the 'average market decline' of the same period."""
    xs = [mkt[d] for d in sorted(mkt) if start <= d <= end]
    if len(xs) < 2:
        return None
    peak, worst = xs[0], 0.0
    for x in xs:
        peak = max(peak, x)
        worst = max(worst, 1 - x / peak)
    return worst


def members() -> list[dict]:
    return FP.universe()


INDEX_GROUP, SIZE_GROUP = "Nifty Total Market", "Size list"


def groups() -> dict[str, str]:
    """{symbol: group}: a member of the Nifty Total Market (the index list, or a company the other skills follow
    as one), or one of the 1,250 largest by market value that is not in the index (the size list)."""
    out = {}
    for r in FP.read_csv(FP.CONSTITUENTS):
        if r.get("nse_symbol"):
            out[r["nse_symbol"].strip()] = INDEX_GROUP if (r.get("source") or "official") in ("official", "both") else SIZE_GROUP
    for r in FP.read_csv(FP.EXTRA_MEMBERS):
        if (r.get("symbol") or "").strip():
            out[r["symbol"].strip()] = INDEX_GROUP
    for r in FP.read_csv(FP.ADDED_MEMBERS):                 # added by hand: the size list, under a new name if renamed
        s, was = (r.get("symbol") or "").strip(), (r.get("formerly") or "").strip()
        if s:
            out[s] = out.get(was) or out.get(s) or SIZE_GROUP
    return out
