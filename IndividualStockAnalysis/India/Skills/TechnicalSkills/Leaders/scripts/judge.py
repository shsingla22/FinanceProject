"""
judge.py — what the Leaders skill asks the reading model (Opus 5.5): is this company the leader of its field, or a
sympathy stock in the leader's space?

The model is given the company's industry group as the EarningsGrowth scan files it, each member's figures (the
document's five measures and the 52-week price change) and, where the NewSkill read it, a line on what each company does.
It names, from that list only, the companies that are truly in the same field, the leader among them, and its verdict.
Symbols it names that were not given are dropped; an answer without a verdict, or naming no given peer, is not used.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
import llm as L               # noqa: E402
import md as M                # noqa: E402
import stocks as S            # noqa: E402

import config as K           # noqa: E402

STORE = S.ANALYSIS / "LeadersAnalysis" / "judgements"
VERSION = "1"

QUESTION = """
THE QUESTION
"Buy the really great companies those that lead their industries and are number 1 in their field. By strongest it doesn't
mean the best brand it means: best quarterly and annual earnings growth, highest return on equity, widest profit margin,
strongest sales growth, most dynamic stock price action. Avoid sympathy stocks, buy new innovative leaders — sympathy stocks
are in the same market space as the leader stock but not showing the same market gains or profit gains."

The exchange's industry label is coarse. Using only the table and descriptions above:
1. Which of the listed companies are truly in the same field as {symbol} (compete for the same customers or products)?
2. Among {symbol} and those, which is the leader by the measures above?
3. Your verdict on {symbol}: leader (number 1 in its field on these measures), co_leader (one of the best two or three,
   close to the leader), follower (in the leader's space without the same gains — a sympathy stock), or laggard.
Use only symbols from the table.

Answer with exactly this JSON:
{{"same_field": ["SYMBOL", "…"], "leader": "SYMBOL", "verdict": "leader | co_leader | follower | laggard",
  "why": "2-4 sentences citing the figures in the table"}}
"""


def fmt(x, kind: str) -> str:
    if x is None:
        return "—"
    return f"{x:.1f}%" if kind == "opm" else f"{x * 100:+.1f}%" if kind != "roe" else f"{x * 100:.1f}%"


def prompt(symbol: str, group: str, rows: list[dict], about: dict[str, str]) -> str:
    head = "symbol | company | quarterly EPS growth | annual EPS growth | ROE | operating margin | sales growth | 52-week price change | place on these"
    lines = [f"{r['symbol']} | {r.get('company', '')} | " + " | ".join(fmt(r.get(k), k) for k, _ in K.MEASURES) + f" | {r['place']}" for r in rows]
    desc = [f"{s}: {M.clip(t, 300)}" for s, t in about.items() if t]
    return (f"INDUSTRY GROUP: {group}\n\n{head}\n" + "\n".join(lines) + "\n\nWHAT EACH DOES (where known)\n" + "\n".join(desc)
            + "\n\n" + QUESTION.format(symbol=symbol).strip() + "\n")


def held(ans: dict | None, symbol: str, given: set[str]) -> dict | None:
    if not isinstance(ans, dict) or ans.get("verdict") not in K.RATE_VERDICT:
        return None
    same = [s for s in ans.get("same_field") or [] if s in given and s != symbol]
    leader = ans.get("leader") if ans.get("leader") in given else None
    if leader is None:
        return None
    return {"verdict": ans["verdict"], "same_field": same, "leader": leader, "why": ans.get("why") or "",
            "dropped": len(ans.get("same_field") or []) - len(same) - (1 if symbol in (ans.get("same_field") or []) else 0)}


def verdict(symbol: str, group: str, rows: list[dict], about: dict[str, str], runner=None) -> dict:
    p = prompt(symbol, group, rows, about)
    res = L.ask(STORE, symbol, p, ("verdict", "leader"), VERSION, runner=runner)
    h = held(res.get("answer"), symbol, {r["symbol"] for r in rows})
    return dict(h or {"verdict": None}, model=res.get("model"), status=res.get("status") if h else f"{res.get('status')} (not used)")
