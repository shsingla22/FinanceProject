"""
market.py — the general market, from NSE's own index files: Nifty 50, Next 50,
100, 500, Total Market, Midcap 150 / 100, Smallcap 250 / 100, Microcap 250 —
closes, volume and turnover by day.

The document's later patterns are read against it:
  base on top of base   "the general market averages keep making new lows"
  ascending base        "each pullback occurs due to the general market declining"
  high tight flag       "occurs in few stocks during a bull market"
  cup / saucer / W      "a downturn more than 2.5 times the average market decline"

Phase of an index on a day (SKILL — the document says "bull market" and
"general market declining" in words):
  uptrend     the close above its 30-week (150-session) average, and that
              average higher than five weeks earlier
  correction  the close below its 30-week average, and that average lower than
              five weeks earlier
  mixed       anything else
All read as of the day: nothing later is used.

`Market` is a dict of the Nifty 500's closes ({date: close}) — what the
2.5x rule has always read — with every index beside it.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

import data as D

MAIN = "Nifty 500"
CHART_INDICES = ("Nifty 50", "Nifty Midcap 150", "Nifty Smallcap 250")
SEGMENTS = ((100, "Nifty 100"), (250, "Nifty Midcap 150"), (500, "Nifty Smallcap 250"), (750, "Nifty Microcap 250"))
BEYOND = "beyond the Microcap 250"   # ranks 751–1,250: the size list, outside every Nifty size index
MA_SESSIONS = 150        # the 30-week average
SLOPE_SESSIONS = 25      # … against its value five weeks earlier
NEW_LOW_SESSIONS = 63    # a close lowest of the last three months is a new low


@dataclass
class Series:
    name: str
    dates: list[str]
    close: np.ndarray
    volume: np.ndarray
    turnover: np.ndarray
    pos: dict

    def ma(self, n: int) -> np.ndarray:
        out = np.full(len(self.close), np.nan)
        if len(self.close) >= n:
            c = np.cumsum(np.insert(self.close, 0, 0.0))
            out[n - 1:] = (c[n:] - c[:-n]) / n
        return out


class Market(dict):
    """{date: Nifty 500 close}, with every index in `.series`."""

    def __init__(self, rows: list[dict] | None = None):
        rows = D.FP.read_csv(D.STORE / "_indices.csv") if rows is None else rows
        by: dict[str, list[dict]] = {}
        for r in rows:
            if r.get("close"):
                by.setdefault(r["index"], []).append(r)
        self.series: dict[str, Series] = {}
        for name, rs in by.items():
            rs.sort(key=lambda r: r["date"])
            f = lambda k: np.array([D.FP._f(r.get(k)) or 0.0 for r in rs])      # noqa: E731
            dates = [r["date"] for r in rs]
            self.series[name] = Series(name, dates, f("close"), f("volume"), f("turnover_cr"), {d: i for i, d in enumerate(dates)})
        main = self.series.get(MAIN)
        super().__init__({d: float(c) for d, c in zip(main.dates, main.close)} if main else {})
        self._phase: dict[str, list[str]] = {}

    # ---- the index as of a day
    def _at(self, name: str, day: str) -> int | None:
        s = self.series.get(name)
        if not s:
            return None
        if day in s.pos:
            return s.pos[day]
        i = int(np.searchsorted(np.array(s.dates), day, side="right")) - 1
        return i if i >= 0 else None

    def phases(self, name: str = MAIN) -> list[str]:
        if name not in self._phase:
            s = self.series[name]
            ma = s.ma(MA_SESSIONS)
            out = []
            for i in range(len(s.close)):
                if np.isnan(ma[i]) or i < SLOPE_SESSIONS or np.isnan(ma[i - SLOPE_SESSIONS]):
                    out.append("mixed")
                    continue
                up, rising = s.close[i] > ma[i], ma[i] > ma[i - SLOPE_SESSIONS]
                down, falling = s.close[i] < ma[i], ma[i] < ma[i - SLOPE_SESSIONS]
                out.append("uptrend" if up and rising else "correction" if (down and falling) else "mixed")
            self._phase[name] = out
        return self._phase[name]

    def phase(self, day: str, name: str = MAIN) -> str:
        i = self._at(name, day)
        return "mixed" if i is None else self.phases(name)[i]

    def change(self, start: str, end: str, name: str = MAIN) -> float | None:
        a, b = self._at(name, start), self._at(name, end)
        if a is None or b is None:
            return None
        s = self.series[name]
        return float(s.close[b] / s.close[a] - 1)

    def drawdown(self, start: str, end: str, name: str = MAIN) -> float | None:
        """The index's deepest fall from a high to a later low between two days (closes)."""
        s = self.series.get(name)
        if not s:
            return None
        xs = [c for d, c in zip(s.dates, s.close) if start <= d <= end]
        if len(xs) < 2:
            return None
        peak, worst = xs[0], 0.0
        for x in xs:
            peak = max(peak, x)
            worst = max(worst, 1 - x / peak)
        return float(worst)

    def new_lows(self, start: str, end: str, name: str = MAIN) -> list[str]:
        """The days between start and end whose close was the lowest of the three months before."""
        s = self.series.get(name)
        if not s:
            return []
        out = []
        for i, d in enumerate(s.dates):
            if start <= d <= end and i >= NEW_LOW_SESSIONS and s.close[i] < s.close[i - NEW_LOW_SESSIONS:i].min():
                out.append(d)
        return out

    def below_high(self, day: str, name: str = MAIN) -> float | None:
        """How far the index stood below its 52-week high close on the day."""
        i = self._at(name, day)
        if i is None:
            return None
        s = self.series[name]
        return float(1 - s.close[i] / s.close[max(0, i - 251):i + 1].max())

    def volume_vs_normal(self, day: str, name: str = MAIN) -> float | None:
        """The index's traded value (turnover) over the last 10 sessions against the 50 before."""
        i = self._at(name, day)
        s = self.series.get(name)
        if i is None or i < 60 or not s.turnover[i - 60:i + 1].any():
            return None
        return float(s.turnover[i - 9:i + 1].mean() / s.turnover[i - 59:i - 9].mean() - 1)

    def summary(self, since: str, as_of: str) -> list[dict]:
        out = []
        for name in ("Nifty 50", "Nifty Next 50", "Nifty 500", "Nifty Midcap 150", "Nifty Smallcap 250", "Nifty Microcap 250"):
            s = self.series.get(name)
            if not s:
                continue
            ph = [p for d, p in zip(s.dates, self.phases(name)) if since <= d <= as_of]
            dd_days = [(d, c) for d, c in zip(s.dates, s.close) if since <= d <= as_of]
            peak, worst, f, t, top = dd_days[0][1], 0.0, dd_days[0][0], dd_days[0][0], dd_days[0][0]
            for d, c in dd_days:
                if c > peak:
                    peak, top = c, d
                if 1 - c / peak > worst:
                    worst, f, t = 1 - c / peak, top, d
            out.append({"index": name, "last": float(s.close[self._at(name, as_of)]), "year": self.change(since, as_of, name),
                        "below_high": self.below_high(as_of, name), "max_drawdown": worst, "dd_from": f, "dd_to": t,
                        "phase": self.phase(as_of, name), "uptrend_share": ph.count("uptrend") / len(ph) if ph else None,
                        "correction_share": ph.count("correction") / len(ph) if ph else None,
                        "new_lows": len(self.new_lows(since, as_of, name)), "turnover_vs_normal": self.volume_vs_normal(as_of, name)})
        return out


def segment(rank: int | None) -> str:
    """The size index of a company by its market-value rank: Nifty 100, Midcap 150, Smallcap 250, or Microcap 250."""
    if not rank:
        return "Nifty 500"
    return next((name for top, name in SEGMENTS if rank <= top), BEYOND)


def segment_index(seg: str) -> str:
    """The index a segment is measured against: its own, or for a company beyond the Microcap 250 the nearest one."""
    return "Nifty Microcap 250" if seg == BEYOND else seg


def ranks() -> dict[str, int]:
    out = {}
    for r in D.FP.read_csv(D.FP.CONSTITUENTS):
        try:
            out[r["nse_symbol"]] = int(r.get("mcap_rank") or 0)
        except ValueError:
            pass
    for r in D.FP.read_csv(D.FP.ADDED_MEMBERS):             # a company renamed since it was added keeps its rank
        if r.get("formerly") and r["formerly"] in out:
            out.setdefault(r["symbol"], out[r["formerly"]])
    return out
