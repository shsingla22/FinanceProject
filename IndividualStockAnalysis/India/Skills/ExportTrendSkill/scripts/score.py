"""
score.py — from an export record to a score, by arithmetic anyone can redo.

EXPORT AND TRADE-AGREEMENT SCORE, 0–100, in three parts and one deduction:

  1. Export intensity, 0–35. The share of revenue exported from India;
     70% or more earns the full 35.
  2. Trade-agreement advantage, 0–45. For each market the company ships
     to: its share of exports × the tariff advantage the agreement gives
     that sector (none, small, meaningful, large) × how far the agreement
     has got (in force, about to be signed, agreed in principle). Scaled
     by how much of the business is exports (half or more counts in
     full).
  3. Already showing, 0–20. Exports growing (8) or steady (3); and what
     management has said — a concrete gain tied to an agreement or
     tariff change (12), or talk of one (5). Counted in full once
     exports are 15% of revenue, in proportion below that.
  less  Import competition, up to 10: India's own duty cuts letting
        rivals in.

THE EXPORT-TREND RATING is 65% that score and 35% the company's quality
rating from the AnalystSkill. A company with no quality rating is given
the middle quality rating of the rated companies, and marked.
"""

from __future__ import annotations

import trade_map as TM
from reader import BANDS

INTENSITY, ADVANTAGE, SHOWING = 35, 45, 20
FULL_INTENSITY, FULL_EXPOSURE, SHOWING_FULL = 70.0, 50.0, 15.0
TREND = {"growing": 8, "steady": 3}
ACTION = {"concrete": 12, "talk": 5}
RISK = {"high": 10, "medium": 5}
EXPORT_WEIGHT, QUALITY_WEIGHT = 0.65, 0.35
TIERS = ((65, "Top"), (50, "High"), (30, "Moderate"), (10, "Low"), (0, "Serves India"))
GAIN = ((27, "large"), (15, "meaningful"), (6, "small"), (0, "little"))     # words for the agreement-advantage points


def share_of(rec: dict) -> tuple[float | None, str]:
    """(export share in per cent, how it is known)."""
    if rec.get("exports") == "none":
        return 0.0, "no exports"
    if rec.get("export_share_pct") is not None:
        return float(rec["export_share_pct"]), "stated by the company"
    band = rec.get("export_share_band", "unknown")
    if band in BANDS:
        return BANDS[band], ("from memory, a range" if rec.get("route") == "memory" else "read as a range, no figure stated")
    return None, "not known"


def tier_of(score: float) -> str:
    return next(name for floor, name in TIERS if score >= floor)


def gain_word(points: float) -> str:
    return next(word for floor, word in GAIN if points >= floor)


def export_score(rec: dict, tmap: dict) -> dict:
    """The export and trade-agreement score of one record, with every
    part shown."""
    if rec.get("status") != "read":
        return {"score": None, "tier": "Not read", "parts": {}, "share": None, "share_basis": rec.get("status", "not read"),
                "advantage": None}
    share, basis = share_of(rec)
    e = share or 0.0
    intensity = INTENSITY * min(e, FULL_INTENSITY) / FULL_INTENSITY
    adv = TM.advantage(rec.get("sector", "none"), rec.get("destinations"), tmap)
    advantage = ADVANTAGE * min(1.0, e / FULL_EXPOSURE) * adv["score"]
    showing = 0.0
    if e > 0:                                             # counted in full only once exports are a real part of the business
        showing = (TREND.get(rec.get("trend"), 0) + ACTION.get(rec.get("trade_action"), 0)) * min(1.0, e / SHOWING_FULL)
    risk = RISK.get(rec.get("import_risk"), 0)
    total = max(0.0, min(100.0, intensity + advantage + showing - risk))
    return {"score": round(total, 1), "tier": tier_of(total), "share": share, "share_basis": basis, "advantage": adv,
            "parts": {"intensity": round(intensity, 1), "advantage": round(advantage, 1), "showing": round(showing, 1),
                      "import_competition": -risk}}


def rating(export: float | None, quality: float | None, middle_quality: float) -> tuple[float | None, bool]:
    """(export-trend rating, quality was assumed)."""
    if export is None:
        return None, quality is None
    q = quality if quality is not None else middle_quality
    return round(EXPORT_WEIGHT * export + QUALITY_WEIGHT * q, 1), quality is None
