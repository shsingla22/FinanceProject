"""
stocks.py — the data the SupplyDemand, Leaders and InstitutionalSponsorship skills read, from where the other skills
and the collectors keep it.

  prices        PriceVolume/NiftyTotalMarket/{SYMBOL}.csv (adjusted for splits and bonuses), _indices.csv,
                _corporate_actions.csv, _universe.csv
  scans         Analysis/NiftyTotalMarketAnalysis/{ChartPattern,EarningsGrowth,NewSkill}Analysis/*_latest.json.gz
  shareholding  ShareholdingPattern/NSE/_index.csv, _categories.csv.gz, _holders.csv.gz (fetch_shareholding_nse.py)
  deals         BulkBlockDeals/NSE/_bulk.csv.gz, _block.csv.gz (fetch_deals_nse.py)
  filings       ExchangeFilings/Universe/_filings.csv.gz, _documents.csv and text/ (fetch_filings.py)
  management    Analysis/NiftyTotalMarketAnalysis/ManagementChangeAnalysis/_seat_changes.csv
"""
from __future__ import annotations

import csv
import datetime as dt
import gzip
import json
import sys
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
INDIA = HERE.parents[2]
PV = INDIA / "PriceVolume"
STORE = PV / "NiftyTotalMarket"
ANALYSIS = INDIA / "Analysis" / "NiftyTotalMarketAnalysis"
SHP = INDIA / "ShareholdingPattern" / "NSE"
DEALS = INDIA / "BulkBlockDeals" / "NSE"
FILED = INDIA / "ExchangeFilings" / "Universe"
MARKET_INDEX = "Nifty 500"
sys.path.insert(0, str(PV))
import fetch_price_volume as FP     # noqa: E402  (the collector: universe, adjusted())


def rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(path: Path, data: list[dict], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "wt", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(data)


def by_symbol(data: list[dict]) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for r in data:
        out.setdefault(r["symbol"], []).append(r)
    return out


def num(x) -> float | None:
    try:
        return float(x) if x not in (None, "") else None
    except (TypeError, ValueError):
        return None


def universe() -> list[dict]:
    return rows(STORE / "_universe.csv")


# ------------------------------------------------------------------ prices

@dataclass
class Bars:
    """Daily bars, adjusted for splits and bonuses: dates, closes, volumes, and NSE's trades and volume (unadjusted,
    for the size of a trade)."""
    symbol: str
    dates: list[str]
    c: np.ndarray
    h: np.ndarray
    l: np.ndarray
    v: np.ndarray
    trades: np.ndarray
    v_nse: np.ndarray

    def __len__(self) -> int:
        return len(self.dates)

    def index_on(self, day: str) -> int | None:
        """The last session on or before `day`."""
        i = int(np.searchsorted(np.array(self.dates), day, side="right")) - 1
        return i if i >= 0 else None


def bars(symbol: str, until: str | None = None) -> Bars | None:
    raw = FP.read_csv(STORE / f"{FP.fname(symbol)}.csv")
    raw = [r for r in raw if (not until or r["date"] <= until) and FP._f(r.get("close"))]
    if len(raw) < 30:
        return None
    adj = FP.adjusted(raw)
    col = lambda rs, k: np.array([float(r[k]) if r.get(k) not in (None, "") else np.nan for r in rs])   # noqa: E731
    c = col(adj, "close")
    h, l = col(adj, "high"), col(adj, "low")
    return Bars(symbol, [r["date"] for r in adj], c, np.where(np.isnan(h), c, h), np.where(np.isnan(l), c, l),
                np.nan_to_num(col(adj, "volume_total")), np.nan_to_num(col(raw, "trades_nse")), np.nan_to_num(col(raw, "volume_nse")))


@lru_cache(maxsize=4)
def market(name: str = MARKET_INDEX) -> dict[str, float]:
    return {r["date"]: float(r["close"]) for r in FP.read_csv(STORE / "_indices.csv") if r["index"] == name and r.get("close")}


def corporate_actions() -> dict[str, list[dict]]:
    return by_symbol(rows(STORE / "_corporate_actions.csv"))


# ------------------------------------------------------------------ the other skills' scans

def scan_of(path: Path) -> tuple[dict[str, dict], dict]:
    with gzip.open(path, "rt", encoding="utf-8") as f:
        d = json.load(f)
    return {c["symbol"]: c for c in d.pop("companies")}, d


def earnings() -> tuple[dict[str, dict], dict]:
    return scan_of(ANALYSIS / "EarningsGrowthAnalysis" / "earnings_latest.json.gz")


def charts() -> tuple[dict[str, dict], dict]:
    return scan_of(ANALYSIS / "ChartPatternAnalysis" / "chart_pattern_latest.json.gz")


def new_skill() -> tuple[dict[str, dict], dict]:
    return scan_of(ANALYSIS / "NewSkillAnalysis" / "new_latest.json.gz")


def new_top(n: int) -> list[str]:
    """The n companies the NewSkill rates best, in its order (TOP_50.md's)."""
    recs, _ = new_skill()
    return [r["symbol"] for r in sorted(recs.values(), key=lambda r: (-(r.get("score") or 0), r["symbol"]))][:n]


# ------------------------------------------------------------------ shareholding

# the categories a filing names the promoter group's holders under (Table II of the pattern); the others name public holders
PROMOTER_HOLDERS = ("IndividualsOrHUF", "OthersIndianShareholders", "OtherForeignShareholders", "NonResidentIndividualsOrForeignIndividuals")


def split_factors(actions: list[dict], quarters: list[str]) -> dict[str, float]:
    """{quarter: the number each of its share counts is multiplied by to be counted in the latest quarter's shares}: the
    splits and bonus issues whose ex-date falls after the quarter and on or before the latest."""
    latest = max(quarters, default="")
    out = {}
    for q in quarters:
        f = 1.0
        for a in actions:
            if a.get("kind") in ("split", "bonus") and q < a["ex_date"] <= latest and num(a.get("factor")):
                f /= num(a["factor"])
        out[q] = f
    return out


def shareholding(adjust: bool = True) -> dict[str, dict]:
    """{symbol: {"quarters": [quarter_end, newest first], "categories": {q: {category: row}}, "holders": {q: [row]}}}.
    With `adjust`, every share count is in the latest quarter's shares (a split or bonus issue in between is undone);
    the count as filed is kept as shares_filed."""
    out: dict[str, dict] = {}
    for r in rows(SHP / "_categories.csv.gz"):
        d = out.setdefault(r["symbol"], {"categories": {}, "holders": {}})
        d["categories"].setdefault(r["quarter_end"], {})[r["category"]] = {"shares": num(r["shares"]), "pct": num(r["pct"]), "holders": num(r["holders"])}
    for r in rows(SHP / "_holders.csv.gz"):
        d = out.setdefault(r["symbol"], {"categories": {}, "holders": {}})
        d["holders"].setdefault(r["quarter_end"], []).append({"category": r["category"], "name": r["name"], "shares": num(r["shares"]), "pct": num(r["pct"])})
    acts = corporate_actions() if adjust else {}
    for sym, d in out.items():
        d["quarters"] = sorted(d["categories"], reverse=True)
        fs = split_factors(acts.get(sym, []), d["quarters"])
        for q, f in fs.items():
            for row in list(d["categories"].get(q, {}).values()) + d["holders"].get(q, []):
                row["shares_filed"] = row["shares"]
                if row["shares"] is not None:
                    row["shares"] = row["shares"] * f
            d.setdefault("factors", {})[q] = f
    return out


def deals() -> dict[str, list[dict]]:
    """{symbol: bulk and block deals, oldest first}, each with its kind."""
    out = [dict(r, kind=k, quantity=num(r["quantity"]), price=num(r["price"])) for k in ("bulk", "block") for r in rows(DEALS / f"_{k}.csv.gz")]
    return by_symbol(sorted(out, key=lambda r: (r["date"], r["kind"])))


def deals_fetched() -> set[str]:
    """The companies whose deals were asked for (a company with none asked for still counts as read)."""
    return {r[1] for r in csv.reader(open(DEALS / "_fetch_log.csv"))} if (DEALS / "_fetch_log.csv").exists() else set()


# ------------------------------------------------------------------ filings

def filings() -> dict[str, list[dict]]:
    return by_symbol(rows(FILED / "_filings.csv.gz"))


@lru_cache(maxsize=1)
def _documents() -> dict[tuple[str, str], dict]:
    return {(d["symbol"], d["id"]): d for d in rows(FILED / "_documents.csv") if d["status"] == "read"}


def documents(symbol: str, kind: str | None = None) -> list[dict]:
    return sorted((d for (s, _), d in _documents().items() if s == symbol and (kind is None or d["kind"] == kind)), key=lambda d: d["date"])


def text_of(doc: dict) -> str:
    with gzip.open(FILED / doc["file"], "rt", encoding="utf-8") as f:
        return f.read()


def filing_text(symbol: str, ann_id: str) -> str:
    d = _documents().get((symbol, ann_id))
    return text_of(d) if d else ""


def seat_changes() -> dict[str, list[dict]]:
    return by_symbol(rows(ANALYSIS / "ManagementChangeAnalysis" / "_seat_changes.csv"))


def day(s: str | None) -> dt.date | None:
    try:
        return dt.date.fromisoformat((s or "")[:10])
    except ValueError:
        return None
