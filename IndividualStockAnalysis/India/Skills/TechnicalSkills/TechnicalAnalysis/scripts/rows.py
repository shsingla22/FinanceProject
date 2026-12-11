"""
rows.py — small readings of a company's record (analyse.py's) that the report's tables and sections share: its name as a
link, the pattern it is listed under, a pattern's stage and distance from its pivot, the earnings figures as words.
"""
from __future__ import annotations

import connect as CN
from skills import EG


def fname(s: str) -> str:
    return s.replace("&", "_").replace("/", "_")


def e_status(e: dict) -> str:
    with EG:
        return EG.S.status(e)


def link(sym: str) -> str:
    return f"[{sym}](companies/{fname(sym)}.md)"


def co(r: dict) -> str:
    return f"{link(r['symbol'])} — {r['company']}"


def _newest(ps: list[dict]) -> dict:
    return min(ps, key=lambda p: (p["stage"] != "forming", p["outcome"]["sessions_since"] if p["stage"] == "breakout" else 0))


def lead(r: dict) -> dict | None:
    """The pattern a company is listed under: the newest that qualifies (one still forming first); with none, the
    newest that is one core rule short; else the ChartPattern skill's own leading pattern."""
    q = [p for p in r["patterns"] if p["qualifies"]]
    if q:
        return _newest(q)
    one = [p for p in r["patterns"] if len(p["failed_core"]) == 1]
    if one:
        return _newest(one)
    return r["patterns"][r["main"]] if r["main"] is not None else None


def stage(p: dict | None) -> str:
    if p is None:
        return "—"
    return f"breakout {p['breakout_date']}" if p["stage"] == "breakout" else "forming"


def vs_pivot(p: dict | None) -> str:
    if p is None or not p.get("pivot"):
        return "—"
    return CN.pc(p["outcome"]["now_vs_pivot"]) if p["stage"] == "breakout" else CN.pc(-p["to_pivot"] / (1 + p["to_pivot"])) if p.get("to_pivot") is not None else "—"


def eg(r: dict) -> str:
    e = r["earnings"]
    return CN.gtxt(e["eps_growth"], e["eps_kind"]) if e["latest"] else "—"


def sg(r: dict) -> str:
    e = r["earnings"]
    return CN.gtxt(e["sales_growth"], e["sales_kind"]) if e["latest"] else "—"


def notes(r: dict, p: dict | None) -> str:
    out = []
    if p is not None:
        L = p["link"]
        if L["on_results"]:
            out.append("breakout on the results")
        if L["drastic"]:
            out.append("drastic earnings (§9)")
        if p.get("hold_or_sell") == "hold":
            out.append("§11 sell — but **hold on**")
        elif p.get("hold_or_sell"):
            out.append("**§11 sell**")
    e = r["earnings"]
    if e["hold"] and not any("hold on" in x for x in out):
        out.append("sales and earnings accelerating")
    if "decelerating" in e["failed_core"]:
        out.append("**2 quarters of deceleration**")
    elif e["one_quarter_decel"]:
        out.append("1 quarter of deceleration")
    if (r.get("today") or {}).get("sales_short"):
        out.append("earnings without sales")
    return "; ".join(out) or "—"


def kind_txt(r: dict) -> str:
    """Growth, cyclical, turnaround or other (the EarningsGrowth skill's reading); a young growth stock is marked."""
    e = r["earnings"]
    return "—" if not e["latest"] else e["kind"] + (" · young" if e["young"] and e["kind"] == "growth" else "")


def pe_txt(x: float | None) -> str:
    return "—" if x is None else f"{x:,.1f}"


def pe_pair(r: dict) -> str:
    """The P/E today, and a year ago in brackets."""
    e = r["earnings"]
    return pe_txt(e["pe"]) + (f" ({pe_txt(e['pe_year_ago'])})" if e["pe"] is not None and e["pe_year_ago"] is not None else "")


def outcome_table(rows: list[dict], first: str) -> list[str]:
    A = [f"| {first} | Breakouts | Median best close since, vs pivot | Median last close vs pivot | Rose 20%+ above the pivot | Fell 8%+ below it | "
         "Above the pivot today | Median sessions since |", "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for x in rows:
        A.append(f"| {x['label']}{' †' if x['small'] else ''} | {x['n']} | {CN.pc(x['best'])} | {CN.pc(x['now'])} | {CN.pc(x['gain'], False)} | "
                 f"{CN.pc(x['loss'], False)} | {CN.pc(x['above'], False)} | " + (f"{x['sessions']:.0f}" if x["sessions"] is not None else "—") + " |")
    return A
