"""
quality.py — each company's quality rating, from the skills that already
exist.

  1. A stored AnalystSkill report (QualityAnalysis/{SYMBOL}_analysis.md)
     gives the full rating — business quality, multibagger fit, risk
     safety and standing against the Nifty 50 — and the stored
     ComparisonSkill report gives the direction over the last year.
  2. A company with no stored report is rated by the AnalystSkill in its
     numbers-only mode (no reading of calls), from its stored financial
     statements; that rating is marked 'numbers only'.
  3. A company with no stored statements is not rated.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDIA = HERE.parent.parent.parent
STORED = INDIA / "Analysis" / "NiftyTotalMarketAnalysis" / "QualityAnalysis"
ANALYST = INDIA / "Skills" / "AnalystSkill" / "scripts" / "analyze.py"
STATEMENTS = INDIA / "ProfitStatement" / "NiftyTotalMarket"


def _names(sym: str) -> list[str]:
    return list(dict.fromkeys([sym, sym.replace("&", "_AND_"), sym.replace("&", "")]))


def stored(sym: str, folder: Path = STORED) -> dict | None:
    """The rating in a stored AnalystSkill report, or None."""
    for n in _names(sym):
        a = folder / f"{n}_analysis.md"
        if not a.exists():
            continue
        md = a.read_text()
        grade = re.search(r"^## The verdict: (.+?)(?:\s*[—(]|$)", md, flags=re.M)
        score = re.search(r"(\d+) out of 100", md)
        if not score or (grade and grade.group(1).strip() == "Not rated"):
            return {"score": None, "grade": "Not rated", "basis": "full analysis", "direction": ""}
        direction = ""
        c = folder / f"{n}_comparison.md"
        if c.exists():
            d = re.search(r"## Step 1 — The overall rating: (.+)", c.read_text())
            if d:
                direction = re.sub(r"[^\w\s]", "", d.group(1).replace(" in the last year", "")).strip().lower()
        return {"score": int(score.group(1)), "grade": grade.group(1).strip() if grade else "", "basis": "full analysis",
                "direction": direction}
    return None


def has_statements(sym: str) -> bool:
    return any((STATEMENTS / f"{n}.csv").exists() for n in _names(sym))


def numbers_only(sym: str, run=None) -> dict:
    """The AnalystSkill's numbers-only rating of one company."""
    if not has_statements(sym):
        return {"score": None, "grade": "Not rated", "basis": "no statements on file", "direction": ""}
    try:
        if run is not None:
            out = run(sym)
        else:
            proc = subprocess.run([sys.executable, str(ANALYST), "company", sym, "--quick"], capture_output=True,
                                  text=True, timeout=600)
            out = proc.stdout
        rating = (json.loads(out).get("rating") or {})
    except Exception as e:                                    # noqa: BLE001
        return {"score": None, "grade": "Not rated", "basis": f"rating failed: {str(e)[:60]}", "direction": ""}
    if rating.get("score") is None:
        return {"score": None, "grade": "Not rated", "basis": "too little data to rate", "direction": ""}
    return {"score": int(round(rating["score"])), "grade": rating.get("grade", ""), "basis": "numbers only", "direction": ""}


def collect(symbols: list[str], kept: dict | None = None, workers: int = 6, run=None, note=print) -> dict[str, dict]:
    """{symbol: {score, grade, basis, direction}} for every symbol.
    `kept` holds numbers-only ratings from an earlier run, reused for a
    company whose statements have not changed since."""
    kept = kept or {}
    out, todo = {}, []
    for s in symbols:
        got = stored(s)
        if got is not None:
            out[s] = got
            continue
        stamp = ""
        for n in _names(s):
            f = STATEMENTS / f"{n}.csv"
            if f.exists():
                stamp = f"{f.stat().st_size}:{int(f.stat().st_mtime)}"
        if kept.get(s, {}).get("stamp") == stamp and stamp:
            out[s] = kept[s]
        else:
            todo.append((s, stamp))
    if todo:
        note(f"[quality] rating {len(todo)} companies from their numbers")
        with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
            for (s, stamp), got in zip(todo, pool.map(lambda j: numbers_only(j[0], run), todo)):
                out[s] = {**got, "stamp": stamp}
    return out
