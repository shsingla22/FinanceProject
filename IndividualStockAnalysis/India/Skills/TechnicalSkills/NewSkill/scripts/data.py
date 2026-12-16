"""
data.py — what the skill reads, and where it is.

  the universe          PriceVolume/NiftyTotalMarket/_universe.csv (the Nifty Total Market and the 1,250 largest)
  listing dates         PriceVolume/NiftyTotalMarket/_listings.csv
  exchange filings      ExchangeFilings/Universe/_filings.csv.gz, _documents.csv and text/ (fetch_filings.py)
  earnings and charts   the latest scans of the EarningsGrowth and ChartPattern skills, as they wrote them
  what was read         this skill's own store of the sentences it counted (extract.py), kept with the results
"""
from __future__ import annotations

import csv
import datetime as dt
import gzip
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDIA = HERE.parents[3]
STORE = INDIA / "PriceVolume" / "NiftyTotalMarket"
FILED = INDIA / "ExchangeFilings" / "Universe"
ANALYSIS = INDIA / "Analysis" / "NiftyTotalMarketAnalysis"
OUT = ANALYSIS / "NewSkillAnalysis"
EARNINGS = ANALYSIS / "EarningsGrowthAnalysis" / "earnings_latest.json.gz"
CHARTS = ANALYSIS / "ChartPatternAnalysis" / "chart_pattern_latest.json.gz"
SEATS = ANALYSIS / "ManagementChangeAnalysis" / "_seat_changes.csv"
EVIDENCE = OUT / "_evidence.csv.gz"
READ = OUT / "_documents_read.csv"
MOVES = OUT / "_seat_moves.csv"

EVIDENCE_FIELDS = ["symbol", "kind", "date", "id", "topic", "planned", "percent", "sentence"]
MOVE_FIELDS = ["symbol", "date", "id", "source", "move", "seat", "name", "role", "succession", "quote"]
READ_FIELDS = ["symbol", "kind", "date", "id", "sentences", "product", "share", "shortage", "price", "technology",
               "subject"]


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


def day(s: str | None) -> dt.date | None:
    try:
        return dt.date.fromisoformat((s or "")[:10])
    except ValueError:
        return None


def universe() -> list[dict]:
    return rows(STORE / "_universe.csv")


def listings() -> dict[str, dt.date]:
    return {r["symbol"]: d for r in rows(STORE / "_listings.csv") if (d := day(r.get("listed")))}


LONG_STORE = INDIA / "PriceVolume" / "Backtest2022to2025"      # the price store with the longer history (from 2020)


def _first_day(path: Path) -> dt.date | None:
    if not path.exists():
        return None
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", newline="", encoding="utf-8") as f:
        row = next(csv.DictReader(f), None)
    return day(row["date"]) if row else None


def first_traded() -> dict[str, dt.date]:
    """{symbol: the first day of prices on file for it}, on either exchange, in either price store."""
    out = {}
    for u in universe():
        days = [d for d in (_first_day(LONG_STORE / f"{u['symbol']}.csv.gz"), _first_day(STORE / f"{u['symbol']}.csv")) if d]
        if days:
            out[u["symbol"]] = min(days)
    return out


def filings() -> dict[str, list[dict]]:
    return by_symbol(rows(FILED / "_filings.csv.gz"))


def documents() -> list[dict]:
    """The documents fetched and reduced to text (status 'read'), and those that could not be."""
    return rows(FILED / "_documents.csv")


def text_of(doc: dict) -> str:
    with gzip.open(FILED / doc["file"], "rt", encoding="utf-8") as f:
        return f.read()


def scan_of(path: Path) -> tuple[dict[str, dict], dict]:
    """({symbol: the skill's record}, the rest of its file)."""
    with gzip.open(path, "rt", encoding="utf-8") as f:
        d = json.load(f)
    return {c["symbol"]: c for c in d.pop("companies")}, d


def seats() -> list[dict]:
    """The chief-executive changes the ManagementChange skill found (it follows the Nifty Total Market only)."""
    return [r for r in rows(SEATS) if r.get("group") == "CEO/MD"]
