"""
trade_map.py — India's trade agreements as data.

`reference/agreements.yaml` holds the MARKETS (each with the agreement
that covers it, its status and how much of its benefit to count today),
the SECTORS (the tariff advantage each agreement gives each kind of
exporter, and where the sector's exports typically go) and the
CONCESSIONS India gave on imports. This module loads and checks it and
answers one question: for an exporter of this sector, shipping to these
markets, how much do the agreements help?
"""

from __future__ import annotations

from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
MAP = HERE.parent / "reference" / "agreements.yaml"
BENEFIT_WORDS = {0: "none", 1: "small", 2: "meaningful", 3: "large"}
FULL = 0.5          # the weighted benefit at which an exporter counts as fully advantaged


def parse(raw: dict) -> dict:
    """The map, checked. Raises ValueError naming what is wrong."""
    markets, sectors = raw.get("markets") or {}, raw.get("sectors") or {}
    if "other" not in markets:
        raise ValueError("the map needs a market called 'other' for exports outside every agreement")
    if "none" not in sectors:
        raise ValueError("the map needs a sector called 'none' for companies that do not export")
    for k, m in markets.items():
        for f in ("name", "agreement", "status", "weight"):
            if m.get(f) in (None, ""):
                raise ValueError(f"market '{k}' has no {f}")
        if not 0 <= float(m["weight"]) <= 1:
            raise ValueError(f"market '{k}': weight must be between 0 and 1")
    for k, s in sectors.items():
        if not s.get("name"):
            raise ValueError(f"sector '{k}' has no name")
        for m, b in (s.get("benefit") or {}).items():
            if m not in markets:
                raise ValueError(f"sector '{k}' names an unknown market '{m}'")
            if b not in (0, 1, 2, 3):
                raise ValueError(f"sector '{k}', market '{m}': benefit must be 0, 1, 2 or 3")
        mix = s.get("mix") or {}
        if set(mix) - set(markets):
            raise ValueError(f"sector '{k}' sends exports to an unknown market")
        if round(sum(mix.values())) != 100:
            raise ValueError(f"sector '{k}': the typical destinations add to {sum(mix.values())}, not 100")
    return {"as_of": str(raw.get("as_of", "")), "markets": markets, "sectors": sectors,
            "concessions": raw.get("concessions") or []}


def load(path: Path = MAP) -> dict:
    return parse(yaml.safe_load(path.read_text()) or {})


def clean_mix(mix: dict | None, tmap: dict) -> dict | None:
    """A destination split as {market: share of exports, 0–100}, keeping
    only known markets and scaled to 100; None when there is nothing."""
    if not isinstance(mix, dict):
        return None
    out = {}
    for k, v in mix.items():
        try:
            v = float(v)
        except (TypeError, ValueError):
            continue
        k = str(k).strip().lower()
        if k in tmap["markets"] and v > 0:
            out[k] = v
    total = sum(out.values())
    if total <= 0:
        return None
    if total < 99:                                   # what was not named went somewhere else
        out["other"] = out.get("other", 0) + (100 - total)
        total = 100
    return {k: round(v * 100 / total, 1) for k, v in out.items()}


def advantage(sector: str, mix: dict | None, tmap: dict) -> dict:
    """How much the agreements help an exporter of `sector` shipping to
    `mix`. {'score': 0–1, 'by_market': [{market, share, benefit, weight,
    counts}], 'assumed': the sector's typical destinations were used}."""
    s = tmap["sectors"].get(sector) or tmap["sectors"]["none"]
    used = clean_mix(mix, tmap)
    assumed = used is None
    if assumed:
        used = {k: float(v) for k, v in (s.get("mix") or {"other": 100}).items()}
    rows, total = [], 0.0
    for m, share in sorted(used.items(), key=lambda kv: -kv[1]):
        b = (s.get("benefit") or {}).get(m, 0)
        w = float(tmap["markets"][m]["weight"])
        counts = share / 100 * b / 3 * w
        total += counts
        rows.append({"market": m, "share": share, "benefit": b, "weight": w, "counts": round(counts, 4)})
    return {"score": round(min(1.0, total / FULL), 4), "raw": round(total, 4), "by_market": rows, "assumed": assumed}
