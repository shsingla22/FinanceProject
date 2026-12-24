"""md.py — small helpers the three skills' pages share."""
from __future__ import annotations

import datetime as dt
import re


def pct(x: float | None, sign: bool = False, places: int = 1) -> str:
    return "—" if x is None else f"{x * 100:{'+' if sign else ''}.{places}f}%"


def num(x: float | None, places: int = 0) -> str:
    return "—" if x is None else f"{x:,.{places}f}"


def crore(x: float | None) -> str:
    return "—" if x is None else f"₹{x:,.0f} cr"


def shares(x: float | None) -> str:
    """A count of shares in crore (1 crore = 10 million)."""
    return "—" if x is None else (f"{x / 1e7:,.2f} crore" if x >= 1e6 else f"{x:,.0f}")


def cell(s) -> str:
    return re.sub(r"\s+", " ", str("—" if s in (None, "") else s)).replace("|", "/").strip()


def clip(s, n: int = 300) -> str:
    s = cell(s)
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def table(head: list[str], rows: list[list], align: str = "") -> list[str]:
    a = (align or "l" * len(head)).ljust(len(head), "l")
    sep = ["---:" if x == "r" else "---" for x in a]
    return ["| " + " | ".join(head) + " |", "| " + " | ".join(sep) + " |"] + ["| " + " | ".join(cell(c) for c in r) + " |" for r in rows]


def long_date(s) -> str:
    try:
        d = dt.date.fromisoformat(str(s)[:10])
    except ValueError:
        return "—"
    return f"{d.day} {d.strftime('%b %Y')}"


def scale(x: float | None, points: tuple) -> float | None:
    """x placed on a line through (x, score) points, flat beyond the ends."""
    if x is None:
        return None
    pts = sorted(points)
    if x <= pts[0][0]:
        return float(pts[0][1])
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x <= x1:
            return float(y0 + (y1 - y0) * (x - x0) / (x1 - x0))
    return float(pts[-1][1])


def grade(score: float, grades: tuple) -> str:
    return next(g for floor, g in grades if score >= floor)
