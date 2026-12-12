"""
scan.py — run the chart-pattern skill over the NiftyTotalMarket companies.

For every company: its daily NSE prices and NSE + BSE volume (adjusted for
splits and bonuses), weekly bars, every pattern of patterns/ — the cup with
handle, saucer with handle, double bottom, flat base, high tight flag, base
on top of base and ascending base — found in the last year and judged by
the document's general rules and its own, a weekly chart with the general
market beneath, and a page. Then one report over all of them.

Usage:
  python3 scan.py                         # every company, as of the last day on file
  python3 scan.py --only RBLBANK,CGPOWER  # some companies
  python3 scan.py --as-of 2026-06-30      # as things stood that day (nothing later is read)
  python3 scan.py --no-charts

Writes to Analysis/NiftyTotalMarketAnalysis/ChartPatternAnalysis/:
  CHART_PATTERN_REPORT.md       the report
  companies/<SYMBOL>.md         one page per company, with its chart
  charts/<SYMBOL>.png           the weekly charts
  _patterns.csv                 every pattern found, with every rule's result
  chart_pattern_latest.json.gz  the run (every pattern, every rule, as data)
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import csv
import datetime as dt
import gzip
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import config as K                      # noqa: E402
import data as D                        # noqa: E402
import market as MK                     # noqa: E402
import overlay as OV                    # noqa: E402
import rules as R                       # noqa: E402
from patterns import PATTERNS           # noqa: E402

OUT = D.INDIA / "Analysis" / "NiftyTotalMarketAnalysis" / "ChartPatternAnalysis"
_MKT = None
_RANK: dict[str, int] = {}
_GROUP: dict[str, str] = {}
NAMES = {k: m.NAME for k, m in PATTERNS.items()}


def _init() -> None:
    global _MKT, _RANK, _GROUP
    _MKT = MK.Market()
    _RANK = MK.ranks()
    _GROUP = D.groups()


def fname(sym: str) -> str:
    return sym.replace("&", "_").replace("/", "_")


# one consolidation can meet two patterns' rules (a second base on top of a base is often a flat base too): it is listed
# once, as the more specific pattern, and says so
SPECIFIC = ("base_on_base", "high_tight_flag", "ascending_base", "flat_base")


def detect_all(b: D.Bars, mkt, since: str) -> list:
    """Every pattern of every kind whose base ends in the window (or is live on the last day). Each
    module sees what the earlier ones found over the whole history (a flat base follows a cup …)."""
    found, last = [], len(b) - 1
    for mod in PATTERNS.values():
        found += mod.detect(b, mkt, b.dates[0], list(found))
    # sections 9–11 of the document (wide and loose, faulty structures, relative strength), over every pattern
    for p in found:
        if p.stage in ("breakout", "forming") and p.end is not None:
            p.checks += OV.checks(b, p, mkt)
    by: dict[tuple, list] = defaultdict(list)
    for p in found:
        if p.key in SPECIFIC:
            by[(p.hs, p.breakout if p.breakout is not None else p.end)].append(p)
    drop = set()
    for same in by.values():
        if len(same) > 1:
            same.sort(key=lambda p: SPECIFIC.index(p.key))
            keep = same[0]
            keep.extra["also"] = [p.name for p in same[1:]]
            keep.status += " (the same base also meets the " + " and ".join(p.name.lower() for p in same[1:]) + " rules)"
            drop.update(id(p) for p in same[1:])
    found = [p for p in found if id(p) not in drop]
    # bases of one kind, one inside another, that break out on the same day — or are forming today under the same
    # pivot, which is one breakout to come — are listed once: the base passing the most core rules before the
    # breakout, then the latest to start (its pivot is the line the price crossed). The breakout rules take no
    # part, so the choice the day before is the same.
    nest: dict[tuple, list] = defaultdict(list)
    for p in found:
        if p.stage == "breakout":
            nest[(p.key, "breakout", p.breakout)].append(p)
        elif p.stage == "forming" and p.pivot:
            nest[(p.key, "forming", round(float(p.pivot), 2))].append(p)
    drop = set()
    for same in nest.values():
        if len(same) > 1:
            same.sort(key=lambda p: (sum(1 for c in p.failed_core() if c.key not in BREAKOUT_KEYS), -p.lip))
            keep = same[0]
            keep.extra["nested"] = [b.dates[p.lip] for p in same[1:]]
            keep.status += (f" ({'another base' if len(same) == 2 else f'{len(same) - 1} other bases'} of the same kind, from "
                            + ", ".join(b.dates[p.lip] for p in same[1:]) + ", "
                            + ("broke out the same day" if keep.breakout is not None else "forming too") + ")")
            drop.update(id(p) for p in same[1:])
    found = [p for p in found if id(p) not in drop]
    return [p for p in found if b.dates[p.breakout if p.breakout is not None else p.end] >= since or p.end == last]


BREAKOUT_KEYS = ("breakout_volume", "charges_up")


# ------------------------------------------------------------- one pattern, as data

def as_dict(b: D.Bars, p) -> dict:
    day = lambda i: b.dates[i] if i is not None else ""      # noqa: E731
    out = {"symbol": p.symbol, "pattern": p.name, "key": p.key, "stage": p.stage, "status": p.status, "qualifies": p.qualifies(),
           "score": round(p.score(), 3), "start_date": day(p.lip), "start_price": round(p.peak, 2),
           "low_date": day(p.low), "low": round(p.cup_low, 2), "depth": round(p.depth, 4),
           "market_decline": None if p.market_decline is None else round(p.market_decline, 4),
           "pivot_date": day(p.hs), "pivot": None if p.pivot is None else round(p.pivot, 2), "end_date": day(p.end),
           "breakout_date": day(p.breakout), "failed_core": [c.key for c in p.failed_core()],
           # the pattern's own rules and the general rules, before sections 9–11 of the document are laid over them
           "own_rules_pass": all(c.passed is not False for c in p.checks if c.core and c.key not in OV.KEYS),
           "checks": [{"key": c.key, "group": c.group, "rule": c.rule, "measured": c.measured, "result": c.mark(), "core": c.core,
                       "value": None if c.value is None else round(float(c.value), 4)} for c in p.checks]}
    if p.breakout is not None:
        since = b.c[p.breakout:]
        out["outcome"] = {"sessions_since": len(b) - 1 - p.breakout, "now_vs_pivot": round(float(b.c[-1] / p.pivot - 1), 4),
                          "best_close_vs_pivot": round(float(since.max() / p.pivot - 1), 4),
                          "worst_close_vs_pivot": round(float(since.min() / p.pivot - 1), 4)}
        out["extended"] = OV.extended(b, p, _MKT)      # §11: extended from the base with high RS — the time to sell
    if p.stage == "forming" and p.pivot:
        out["to_pivot"] = round(float(p.pivot / b.c[-1] - 1), 4)
    return out


def priority(b: D.Bars, p) -> tuple:
    """Which pattern a company's page and chart lead with: one that qualifies
    (still forming first, then the most recent breakout), then one forming
    now, then any other breakout, then the rest — the most recent first."""
    q = p.qualifies()
    rank = 0 if (q and p.stage == "forming") else 1 if q else 2 if p.stage == "forming" else 3 if p.stage == "breakout" else 4
    return (rank, -(p.breakout if p.breakout is not None else p.end))


def snapshot(b: D.Bars) -> dict:
    n = len(b) - 1
    lo = max(0, n - 251)
    hi52, lo52 = float(b.h[lo:].max()), float(b.l[lo:].min())
    return {"date": b.dates[n], "close": round(float(b.c[n]), 2), "high_52w": round(hi52, 2), "low_52w": round(lo52, 2),
            "below_high": round(1 - float(b.c[n]) / hi52, 4),
            "ma10w": None if b.week_ma(n, 10) is None else round(b.week_ma(n, 10), 2),
            "ma30w": None if b.week_ma(n, 30) is None else round(b.week_ma(n, 30), 2),
            "avg_volume_50d": None if b.avg_volume(n + 1, 50) is None else int(b.avg_volume(n + 1, 50))}


# ------------------------------------------------------------- one company

def checklist(p) -> list[str]:
    A = ["| | Rule (from the document) | Measured | Result |", "|---|---|---|---|"]
    for c in p.checks:
        res = {"pass": "✅ pass", "FAIL": "❌ **fail**", "n/a": "— n/a"}[c.mark()]
        A.append(f"| {c.group}{' · core' if c.core else ''} | {c.rule} | {c.measured.replace('|', '/')} | {res} |")
    return A


def market_line(mkt, sym: str, b: D.Bars) -> str:
    seg, rank = MK.segment(_RANK.get(sym)), _RANK.get(sym)
    a, z = b.dates[max(0, len(b) - 252)], b.dates[-1]
    own = b.c[-1] / b.c[max(0, len(b) - 252)] - 1
    parts = [f"the stock {R.pct(own, True)}"]
    for name in ("Nifty 500", MK.segment_index(seg)):
        ch = mkt.change(a, z, name)
        if ch is not None:
            parts.append(f"{name} {R.pct(ch, True)}")
    who = ("" if _GROUP.get(sym, D.INDEX_GROUP) == D.INDEX_GROUP else
           f"Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank {rank:,}). " if rank else
           "Not in the Nifty Total Market. ")
    where = (f"It ranks {rank:,} by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, "
             "stands in for its segment" if seg == MK.BEYOND else f"Its size segment is the {seg}")
    return (f"**The market around it.** {who}{where}. Over the last year: " + ", ".join(dict.fromkeys(parts)) +
            f". The Nifty 500 is in {mkt.phase(z) if mkt.phase(z) != 'mixed' else 'a mixed phase'} today.")


def newer_line(lst: dict | None, bnc: dict | None) -> str:
    """§12 of the document, for one company."""
    if not lst:
        return ""
    s = f"**Listed on NSE** on {lst['listed']} ({lst['years']:.1f} years ago)"
    if lst["new_issue"]:
        s += (" — a newer stock, a new issue of the last 15 years (§12: \"track all the new issues that have emerged in the last 10-15 years\""
              + ("; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings" if lst["young"] else "") + ")")
    if bnc and lst["new_issue"]:
        s += (f". It made its 52-week low ₹{bnc['low']:,.2f} on {bnc['low_date']}, with the Nifty 500 in a correction, and is "
              f"{R.pct(bnc['up'], True)} off it, above a rising 10-week average: a newcomer bouncing back (§12)")
    return s + "."


def sell_line(e: dict | None) -> str:
    """§11 of the document, for a pattern that broke out."""
    if not e:
        return ""
    rs = "" if e["rs_at_high"] is None else (", its RS line at a 52-week high" if e["rs_at_high"] else ", its RS line below its 52-week high")
    if e["sell"]:
        return (f"**§11 — the time to sell:** {R.pct(e['gain'], True)} above the pivot{rs}: \"the time to sell is when the stock has "
                "advanced rapidly, is extended materially from its base and is showing high relative price strength\".")
    return f"**§11:** {R.pct(e['gain'], True)} from the pivot{rs} — not extended with high RS, so no sell signal by §11."


def company_page(b: D.Bars, m: dict, pats: list, main, snap: dict, today: list, charts: bool, mkt, lst: dict | None = None,
                 bnc: dict | None = None) -> str:
    A = [f"# {m['symbol']} — {m['company']}", "",
         f"*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to {snap['date']} · adjusted for splits and bonuses*", ""]
    if main is None:
        A += ["**No chart pattern formed or broke out in the last year.**", ""]
    else:
        tag = "qualifies — every core rule passes" if main.qualifies() else (
            f"does not qualify — fails {', '.join(c.key.replace('_', ' ') for c in main.failed_core())}" if main.failed_core() else "not yet judged on every rule")
        A += [f"**{main.name}: {main.status}.** {tag[0].upper() + tag[1:]}.", ""]
        own = [c for c in main.failed_core() if c.key not in OV.KEYS]
        new = [c for c in main.failed_core() if c.key in OV.KEYS]
        if new and not own:
            A += ["It passes the pattern's own rules and the general rules, and fails only the rules of the document's sections 9–11 "
                  "(wide and loose structures, faulty patterns, relative strength): " + ", ".join(c.key.replace('_', ' ') for c in new) + ".", ""]
        if main.breakout is not None:
            A += [sell_line(OV.extended(b, main, mkt)), ""]
    if charts:
        A += [f"![weekly chart with the general market](../charts/{fname(m['symbol'])}.png)", ""]
    A += [market_line(mkt, m["symbol"], b), ""]
    if newer_line(lst, bnc):
        A += [newer_line(lst, bnc), ""]
    rv = R.recent_volume(b)
    A += ["## Volume — the last 3 weeks against the weeks before", "", R.recent_volume_words(rv), ""]
    if rv:
        A += [f"Each week's average volume a day (NSE + BSE) against the average day of the {K.RECENT_VOL_BASE_WEEKS} weeks before the three "
              f"({rv['before_daily']:,.0f} shares):", "",
              "| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |", "|---|---:|---:|---:|---:|"]
        A += [f"| {w['week']}{' (in progress)' if w is rv['weeks'][-1] and w['sessions'] < 5 else ''} | {w['sessions']} | {w['daily']:,.0f} | "
              f"{w['vs_before']:.2f}x | {R.pct(w['price'], True)} |" for w in rv["weeks"]]
        A += [f"| **The {len(rv['weeks'])} weeks** | {sum(w['sessions'] for w in rv['weeks'])} | "
              f"{sum(w['daily'] * w['sessions'] for w in rv['weeks']) / sum(w['sessions'] for w in rv['weeks']):,.0f} | **{rv['vs_before']:.2f}x** | "
              f"**{R.pct(rv['price'], True)}** |", ""]
    A += ["## Where the stock stands", "",
          "| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |",
          "|---:|---:|---:|---:|---:|---:|---:|",
          f"| ₹{snap['close']:,.2f} | ₹{snap['high_52w']:,.2f} | ₹{snap['low_52w']:,.2f} | {R.pct(snap['below_high'])} | "
          + (f"₹{snap['ma10w']:,.2f}" if snap['ma10w'] else "—") + " | " + (f"₹{snap['ma30w']:,.2f}" if snap['ma30w'] else "—")
          + (f" | {snap['avg_volume_50d']:,} |" if snap['avg_volume_50d'] else " | — |"), ""]
    if main is not None:
        A += [f"## The pattern: {main.name}", "", "| Point | Date | Price |", "|---|---|---:|"]
        A += [f"| {label.replace(chr(10), ' ')} | {b.dates[i]} | ₹{price:,.2f} |" for i, price, label, _ in sorted(main.marks)]
        if main.pivot:
            A.append(f"| Pivot | {b.dates[main.hs]} | ₹{main.pivot:,.2f} |")
        if main.breakout is not None:
            A.append(f"| Breakout | {b.dates[main.breakout]} | ₹{b.c[main.breakout]:,.2f} |")
        A += [f"| Last close | {b.dates[-1]} | ₹{b.c[-1]:,.2f} |", "", "## The rules, one by one", "",
              "Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the "
              "skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.", ""] + checklist(main) + [""]
    others = [p for p in pats if p is not main and p.stage in ("breakout", "forming")]
    if others:
        A += ["## Other patterns found in the year", "", "| Pattern | Started | Stage | Qualifies | Fails |", "|---|---|---|---|---|"]
        A += [f"| {p.name} | {b.dates[p.lip]} | {p.status} | {'yes' if p.qualifies() else 'no'} | "
              f"{', '.join(c.key.replace('_', ' ') for c in p.failed_core()) or '—'} |" for p in sorted(others, key=lambda p: -(p.breakout or p.end))]
        A += [""]
    if main is None:
        A += ["## The general rules today", "", "With no pattern in the year, the document's general rules as they stand on the last day:", "",
              "| Rule | Measured | Result |", "|---|---|---|"]
        A += [f"| {c.rule} | {c.measured.replace('|', '/')} | {c.mark()} |" for c in today]
        A += [""]
    A += ["*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in "
          "`PriceVolume/NiftyTotalMarket/`.*", ""]
    return "\n".join(A)


def _short(s: str, n: int) -> str:
    """A subtitle within n characters, cut at the end of a clause, never mid-word."""
    if len(s) <= n:
        return s
    cut = s[:n]
    k = max(cut.rfind("; "), cut.rfind(" · "))
    return cut[:k] if k > n // 2 else cut[:cut.rfind(" ")] + " …"


def run_one(args: tuple) -> dict | None:
    m, as_of, since, out_dir, charts = args
    b = D.load(m["symbol"], as_of)
    if b is None:
        return {"symbol": m["symbol"], "company": m["company"], "group": _GROUP.get(m["symbol"], D.INDEX_GROUP), "error": "too little price history"}
    pats = detect_all(b, _MKT, since)
    judged = [p for p in pats if p.stage in ("breakout", "forming")]
    main = min(judged, key=lambda p: priority(b, p)) if judged else None
    snap = snapshot(b)
    today = R.today(b) if main is None else []
    if charts:
        import chart                                        # noqa: PLC0415
        sub = f"{main.name}: {main.status.split(' (the same base also')[0]}" if main else "No chart pattern in the last year"
        if "last close" not in sub:
            sub += f" · last close ₹{snap['close']:,.2f} on {snap['date']}"
        chart.draw(b, main, Path(out_dir) / "charts" / f"{fname(m['symbol'])}.png", f"{m['symbol']} — {m['company']}", _short(sub, 140), _MKT)
    lst, bnc = OV.listing(m["symbol"], b.dates[-1]), OV.bounce(b, _MKT)
    (Path(out_dir) / "companies" / f"{fname(m['symbol'])}.md").write_text(company_page(b, m, pats, main, snap, today, charts, _MKT, lst, bnc))
    return {"symbol": m["symbol"], "company": m["company"], "segment": MK.segment(_RANK.get(m["symbol"])), "rank": _RANK.get(m["symbol"]),
            "group": _GROUP.get(m["symbol"], D.INDEX_GROUP), "snapshot": snap, "listing": lst, "bounce": bnc,
            "recent_volume": R.recent_volume(b),
            "patterns": [as_dict(b, p) for p in judged], "main": None if main is None else judged.index(main),
            "today": [{"key": c.key, "result": c.mark(), "measured": c.measured} for c in today],
            "all_found": dict(Counter(f"{p.key}:{p.stage}" for p in pats))}


# ------------------------------------------------------------- the report

def link(sym: str) -> str:
    return f"[{sym}](companies/{fname(sym)}.md)"


def render(record: dict) -> str:
    from patterns import PATTERNS as P
    meta, cos = record["meta"], [c for c in record["companies"] if "error" not in c]
    allp = [(c, p) for c in cos for p in c["patterns"]]
    q = [(c, p) for c, p in allp if p["qualifies"]]
    recent = sorted([(c, p) for c, p in q if p["stage"] == "breakout" and p["outcome"]["sessions_since"] <= K.RECENT_BREAKOUT_SESSIONS],
                    key=lambda x: x[1]["breakout_date"], reverse=True)
    forming = sorted([(c, p) for c, p in q if p["stage"] == "forming"], key=lambda x: x[1].get("to_pivot", 9))
    older = sorted([(c, p) for c, p in q if p["stage"] == "breakout" and p["outcome"]["sessions_since"] > K.RECENT_BREAKOUT_SESSIONS],
                   key=lambda x: x[1]["breakout_date"], reverse=True)
    near = sorted([(c, p) for c, p in allp if len(p["failed_core"]) == 1], key=lambda x: (x[1]["key"], x[1]["breakout_date"] or x[1]["end_date"]), reverse=False)
    n_ix = sum(1 for c in cos if c.get("group", D.INDEX_GROUP) == D.INDEX_GROUP)
    both = n_ix < len(cos)
    A = ["# Chart patterns — NiftyTotalMarket" + (" and the 1,250 largest companies" if both else ""), "",
         *([f"The Nifty Total Market's {n_ix} members and {len(cos) - n_ix} more of the 1,250 largest listed companies by market value that are "
            "not in the index (the *size list*, mostly ranks 751–1,250), judged by the same rules. The **Group** column says which is which: "
            "**NTM** for an index member, **Size** for the size list.", ""] if both else []),
         f"*As of {meta['as_of']} · the last year ({meta['since']} → {meta['as_of']}) · {len(cos)} companies · seven patterns of "
         f"*Common chart patterns*, each judged by its own rules and the document's general rules, with the document's sections 9–12 "
         f"(wide and loose structures, faulty patterns, relative strength, newer stocks) laid over every pattern · daily prices from NSE, "
         f"volume NSE + BSE, from the exchanges' own files ({meta['first_day']} onward), adjusted for splits and bonuses · market: NSE's indices.*", "",
         "**A pattern qualifies** when every core rule passes: its own, the general rules, and the core rules of sections 9–11 "
         "(no wide and loose structure; 7–8 weeks of consolidation; no heavy selling; no three bottoms; the RS line not falling "
         "through the base and recovered for as long as it fell; the stock beating the market over the last six months).", ""]
    # ---- the market
    A += ["## The general market", "",
          "Several of the patterns are defined by the market around them: a base on top of a base forms while \"the general market averages keep "
          "making new lows\"; each pullback of an ascending base \"occurs due to the general market declining\"; a high tight flag \"occurs … during a "
          "bull market\"; a cup's decline is judged against the market's. *Uptrend*: the index above its rising 30-week average; *correction*: below "
          "its falling one.", "",
          "| Index | Last | Over the year | Below its 52-week high | Deepest fall in the year | Phase today | Days in uptrend / correction | New 3-month lows | Turnover, last 10 days vs the 50 before |",
          "|---|---:|---:|---:|---|---|---:|---:|---:|"]
    for s in record.get("market", []):
        A.append(f"| {s['index']} | {s['last']:,.2f} | {R.pct(s['year'], True)} | {R.pct(s['below_high'])} | {R.pct(s['max_drawdown'])} "
                 f"({s['dd_from']} → {s['dd_to']}) | {s['phase']} | {R.pct(s['uptrend_share'])} / {R.pct(s['correction_share'])} | {s['new_lows']} | "
                 f"{R.pct(s['turnover_vs_normal'], True)} |")
    # ---- by pattern
    own = [(c, p) for c, p in allp if p.get("own_rules_pass")]
    A += ["", "## The patterns at a glance", "",
          "*Pass their own rules*: the pattern's own core rules and the general rules, as before the document's sections 9–11. "
          "*Pass every core rule*: those and sections 9–11 — the patterns that qualify.", "",
          "| Pattern | Found in the year (forming or broken out) | Companies | Pass their own rules | Pass every core rule | Qualifying breakouts, last month | Qualifying, forming now | Fail exactly one core rule |",
          "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for key, mod in P.items():
        xs = [(c, p) for c, p in allp if p["key"] == key]
        A.append(f"| {mod.NAME} | {len(xs)} | {len({c['symbol'] for c, _ in xs})} | {sum(1 for _, p in xs if p.get('own_rules_pass'))} | "
                 f"**{sum(1 for _, p in xs if p['qualifies'])}** | "
                 f"{sum(1 for _, p in recent if p['key'] == key)} | {sum(1 for _, p in forming if p['key'] == key)} | "
                 f"{sum(1 for _, p in near if p['key'] == key)} |")
    A += [f"| **All** | {len(allp)} | {len({c['symbol'] for c, _ in allp})} | {len(own)} | **{len(q)}** | {len(recent)} | {len(forming)} | {len(near)} |", ""]
    if both:
        A += ["**By group**", "", "| Group | Companies | Patterns found | Pass every core rule | Qualifying breakouts, last month | Qualifying, forming now | "
              "Fail exactly one core rule |", "|---|---:|---:|---:|---:|---:|---:|"]
        for grp, label in ((D.INDEX_GROUP, "Nifty Total Market members"), (D.SIZE_GROUP, "Size list (not in the index)")):
            inn = lambda xs: [x for x in xs if _g(x[0]) == grp]                                        # noqa: E731
            A.append(f"| {label} | {sum(1 for c in cos if c.get('group', D.INDEX_GROUP) == grp)} | {len(inn(allp))} | **{len(inn(q))}** | "
                     f"{len(inn(recent))} | {len(inn(forming))} | {len(inn(near))} |")
        A += [""]
    # ---- 1–3
    A += ["## 1. Breakouts in the last month — every core rule passes", "",
          "The stock closed above the pattern's pivot on volume at least 40% above its 50-day average.", ""]
    A += (["| Company | Group | Pattern | Breakout | Pivot | Volume vs normal | Last close vs pivot | Depth | Strengtheners passed | "
           "Volume, last 3 weeks vs the 10 before (week by week) | §11 |", "|---|---|---|---|---:|---:|---:|---:|---:|---|---|"]
          + [f"| {link(c['symbol'])} — {c['company']} | {_gs(c)} | {p['pattern']} | {p['breakout_date']} | ₹{p['pivot']:,.2f} | {_val(p, 'breakout_volume', True)} | "
             f"{R.pct(p['outcome']['now_vs_pivot'], True)} | {R.pct(p['depth'])} | {_soft(p)} | {R.recent_volume_cell(c.get('recent_volume'))} | {_sell(p)} |"
             for c, p in recent]) if recent else ["None in the last month."]
    A += ["", "## 2. Patterns forming now — every core rule passes so far", "",
          "No breakout yet: the pivot is the price to watch, with volume at least 40–50% above normal on the day it is crossed.", ""]
    A += (["| Company | Group | Pattern | Pivot | Pivot above last close | Started | Depth | Strengtheners passed | "
           "Volume, last 3 weeks vs the 10 before (week by week) |", "|---|---|---|---:|---:|---|---:|---:|---|"]
          + [f"| {link(c['symbol'])} — {c['company']} | {_gs(c)} | {p['pattern']} | ₹{p['pivot']:,.2f} | {R.pct(p.get('to_pivot'))} | {p['start_date']} | "
             f"{R.pct(p['depth'])} | {_soft(p)} | {R.recent_volume_cell(c.get('recent_volume'))} |" for c, p in forming]) if forming else ["None at present."]
    A += ["", "## 3. Earlier qualifying breakouts in the year — and what followed", "",
          "Every pattern of the year that passed every core rule and broke out more than a month ago, with the closes since.", ""]
    A += (["| Company | Group | Pattern | Breakout | Pivot | Volume vs normal | Best close since | Worst close since | Last close vs pivot | §11 |",
           "|---|---|---|---|---:|---:|---:|---:|---:|---|"]
          + [f"| {link(c['symbol'])} — {c['company']} | {_gs(c)} | {p['pattern']} | {p['breakout_date']} | ₹{p['pivot']:,.2f} | {_val(p, 'breakout_volume', True)} | "
             f"{R.pct(p['outcome']['best_close_vs_pivot'], True)} | {R.pct(p['outcome']['worst_close_vs_pivot'], True)} | "
             f"{R.pct(p['outcome']['now_vs_pivot'], True)} | {_sell(p)} |" for c, p in older]) if older else ["None."]
    if recent or older:
        A += ["", "*§11*: **sell** — the last close 20%+ above the pivot with the RS line at its 52-week high: \"the time to sell is when the "
              "stock has advanced rapidly, is extended materially from its base and is showing high relative price strength\"."]
    if older:
        o = [p["outcome"] for _, p in older]
        A += ["", f"Of these {len(o)}: {sum(1 for x in o if x['now_vs_pivot'] > 0)} close above their pivot today; "
              f"{sum(1 for x in o if x['best_close_vs_pivot'] >= 0.20)} rose 20% or more above it at some point; "
              f"{sum(1 for x in o if x['worst_close_vs_pivot'] <= -0.08)} fell 8% or more below it at some point."]
    # ---- 4 near misses, by pattern
    A += ["", "## 4. Near misses — one core rule fails", "",
          "A pattern that is forming or broke out in the year and fails exactly one core rule — the rule is named, with what was measured. "
          "Grouped by pattern; the most recent first.", ""]
    if near:
        for key, mod in P.items():
            xs = sorted([(c, p) for c, p in near if p["key"] == key], key=lambda x: x[1]["breakout_date"] or x[1]["end_date"], reverse=True)
            if not xs:
                continue
            A += [f"**{mod.NAME}** ({len(xs)})", "", "| Company | Group | Stage | The rule it fails | Measured |", "|---|---|---|---|---|"]
            A += [f"| {link(c['symbol'])} — {c['company']} | {_gs(c)} | {p['status'][:95]} | {_rule(p, p['failed_core'][0])} | "
                  f"{next(x['measured'] for x in p['checks'] if x['key'] == p['failed_core'][0]).replace('|', '/')[:150]} |" for c, p in xs[:25]]
            if len(xs) > 25:
                A.append(f"| … and {len(xs) - 25} more | | | | |")
            A += [""]
    else:
        A += ["None."]
    # ---- 5 why they fail
    A += ["## 5. Why patterns fail the rules", "", "For each pattern found in the year (forming or broken out), how many fail each core rule (a pattern can fail several):", ""]
    for key, mod in P.items():
        xs = [p for _, p in allp if p["key"] == key]
        if not xs:
            continue
        cnt = Counter(k for p in xs for k in p["failed_core"])
        A += [f"**{mod.NAME}** — {len(xs)} found", "", "| Core rule | Fails |", "|---|---:|"] + [f"| {_rule(xs[0], k, cnt)} | {n} |" for k, n in cnt.most_common()] + [""]
    # ---- 6 sections 9–11 at work
    from overlay import KEYS as OK, METHOD as OM                                    # noqa: PLC0415
    dropped = [(c, p) for c, p in own if not p["qualifies"]]
    A += ["## 6. Sections 9–11 at work — what the new rules change", "",
          f"Of the {len(own)} patterns that pass their own rules and the general rules, **{len(q)} pass sections 9–11 too** and "
          f"{len(dropped)} do not. How often each rule of sections 9–11 fails among those {len(own)}:", "",
          "| Rule | Core | Fails | Passes | Cannot be judged |", "|---|---|---:|---:|---:|"]
    for k in OK:
        res = Counter(next((x["result"] for x in p["checks"] if x["key"] == k), "absent") for _, p in own)
        sample = next((x for _, p in own for x in p["checks"] if x["key"] == k), None)
        if sample is None:
            continue
        A.append(f"| {sample['group']}: {sample['rule'][:120]} | {'core' if sample['core'] else 'strengthens'} | {res.get('FAIL', 0)} | "
                 f"{res.get('pass', 0)} | {res.get('n/a', 0)} |")
    A += ["", f"**The {len(dropped)} patterns the new rules set aside** (they pass their own rules; the most recent first):", ""]
    if dropped:
        A += ["| Company | Group | Pattern | Stage | Fails (sections 9–11) | Measured |", "|---|---|---|---|---|---|"]
        for c, p in sorted(dropped, key=lambda x: x[1]["breakout_date"] or x[1]["end_date"], reverse=True):
            f = [k for k in p["failed_core"] if k in OK]
            first = next(x["measured"] for x in p["checks"] if x["key"] == f[0]) if f else ""
            A.append(f"| {link(c['symbol'])} — {c['company']} | {_gs(c)} | {p['pattern']} | "
                     f"{'breakout ' + p['breakout_date'] if p['stage'] == 'breakout' else 'forming'} | {', '.join(k.replace('_', ' ') for k in f)} | "
                     f"{first.replace('|', '/')[:150]} |")
    else:
        A += ["None."]
    # ---- 7 newer stocks
    newer = [c for c in cos if (c.get("listing") or {}).get("new_issue")]
    nq = [(c, p) for c, p in q if (c.get("listing") or {}).get("new_issue") and (p["stage"] == "forming" or p["outcome"]["sessions_since"] <= K.RECENT_BREAKOUT_SESSIONS)]
    bounce = sorted([c for c in newer if c.get("bounce")], key=lambda c: -c["bounce"]["up"])
    A += ["", "## 7. Newer stocks (§12)", "",
          "\"Excellent opportunities in the unfamiliar, newer stocks\": the document asks to track every new issue of the last 10–15 years "
          "(young growth stocks have their fastest earnings 5–10 years in), and to watch newcomers that fell to new lows in a bear market "
          f"when they bounce back. By NSE's listing dates, **{len(newer)} of the {len(cos)} companies listed within the last 15 years** "
          f"({sum(1 for c in newer if c['listing']['young'])} of them 5–10 years ago).", "",
          "**Newer stocks with a qualifying pattern — forming now or broken out in the last month**", ""]
    A += (["| Company | Group | Listed | Years | Pattern | Stage | Pivot | Last close vs pivot |", "|---|---|---|---:|---|---|---:|---:|"]
          + [f"| {link(c['symbol'])} — {c['company']} | {_gs(c)} | {c['listing']['listed']} | {c['listing']['years']:.1f}{' · young' if c['listing']['young'] else ''} | "
             f"{p['pattern']} | {'breakout ' + p['breakout_date'] if p['stage'] == 'breakout' else 'forming'} | ₹{p['pivot']:,.2f} | "
             f"{R.pct(p['outcome']['now_vs_pivot'] if p['stage'] == 'breakout' else -p.get('to_pivot', 0) / (1 + p.get('to_pivot', 0)), True)} |"
             for c, p in sorted(nq, key=lambda x: x[0]['listing']['listed'], reverse=True)]) if nq else ["None."]
    A += ["", "**Newcomers bouncing back** — a newer stock whose 52-week low came after a 15%+ fall while the Nifty 500 was in a correction (a listing-day low does not count), now 25%+ above "
          "that low and above a rising 10-week average:", ""]
    A += (["| Company | Group | Listed | Years | 52-week low | On | Up from it | Pattern now |", "|---|---|---|---:|---:|---|---:|---|"]
          + [f"| {link(c['symbol'])} — {c['company']} | {_gs(c)} | {c['listing']['listed']} | {c['listing']['years']:.1f} | ₹{c['bounce']['low']:,.2f} | "
             f"{c['bounce']['low_date']} | {R.pct(c['bounce']['up'], True)} | "
             f"{'—' if c.get('main') is None else c['patterns'][c['main']]['pattern'] + (' · **qualifies**' if c['patterns'][c['main']]['qualifies'] else '')} |"
             for c in bounce]) if bounce else ["None at present."]
    A += [""] + volume_section(cos)
    # ---- 9 method
    A += ["## 9. How the document's rules are read", "",
          "Every rule, with exactly how it is measured and which numbers are the skill's own, is in "
          "`Skills/TechnicalSkills/ChartPattern/HOW_THE_SKILL_WORKS.md`. In short:", "",
          "**General rules (every pattern).** A clear and definite uptrend into the base (its start within 10% of the year's high, the 30-week average "
          "rising) and a rise of 30%+ into it are core. Tight weeks, volume drying up at the low and big-volume up weeks strengthen it.", ""]
    for key, mod in P.items():
        A += [f"**{mod.NAME}**", "", "| Document | Measured as |", "|---|---|"] + [f"| {a} | {b} |" for a, b in getattr(mod, "METHOD", [])] + [""]
    A += ["**Sections 9–12, over every pattern**", "", "| Document | Measured as |", "|---|---|"] + [f"| {a} | {b} |" for a, b in OM] + [""]
    # ---- 10 every company
    A += ["## 10. Every company", "", "| Company | Group | Segment | Listed | Pattern | Status | Volume, last 3 weeks vs the 10 before |",
          "|---|---|---|---|---|---|---|"]
    for c in sorted(cos, key=lambda c: c["symbol"]):
        p = c["patterns"][c["main"]] if c.get("main") is not None else None
        ls = c.get("listing") or {}
        A.append(f"| {link(c['symbol'])} — {c['company']} | {_gs(c)} | {c.get('segment', '')} | "
                 f"{ls.get('listed', '—')[:4]}{' · newer' if ls.get('new_issue') else ''} | "
                 f"{'—' if p is None else p['pattern'] + (' · **qualifies**' if p['qualifies'] else '')} | "
                 f"{'No pattern in the year' if p is None else p['status'][:140]} | {R.recent_volume_cell(c.get('recent_volume'))} |")
    return "\n".join(A) + "\n"


def volume_section(cos: list[dict]) -> list[str]:
    """Section 8: the last three weeks' volume against the ten weeks before — across the companies, beside the
    patterns forming and the breakouts of the last month, and where the buying and the selling are heaviest."""
    n, base = K.RECENT_VOL_WEEKS, K.RECENT_VOL_BASE_WEEKS
    have = [c for c in cos if c.get("recent_volume")]
    A = [f"## 8. Volume in the last {n} weeks", "",
         f"Each company's volume over the last {n} weeks (the week in progress included) against the {base} weeks before them, as average volume a "
         f"day, with the price's move over the same {n} weeks. *Heavier*: {K.RECENT_VOL_HEAVY:.2f}x or more; *lighter*: {K.DRYUP_RATIO:.2f}x or less. "
         "\"Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing\"; \"look for volume "
         "dry-ups near the lows of a price pattern\"; \"heavy selling volume in base is a red flag\".", "",
         f"| Volume, last {n} weeks | Price up over 2% | Price within 2% | Price down over 2% | All |", "|---|---:|---:|---:|---:|"]
    for level, label in (("heavier", "Heavier"), ("about the same", "About the same"), ("lighter", "Lighter")):
        xs = [c for c in have if c["recent_volume"]["level"] == level]
        A.append(f"| {label} | " + " | ".join(str(sum(1 for c in xs if c["recent_volume"]["move"] == m)) for m in ("up", "flat", "down")) + f" | {len(xs)} |")
    A.append("| **All** | " + " | ".join(str(sum(1 for c in have if c["recent_volume"]["move"] == m)) for m in ("up", "flat", "down")) + f" | {len(have)} |")

    def row(c: dict, p: dict | None) -> str:
        v = c["recent_volume"]
        where = ("—" if p is None else f"{p['pattern']}, breakout {p['breakout_date']}" if p["stage"] == "breakout" else
                 f"{p['pattern']}, forming, pivot {R.pct(p.get('to_pivot'))} above")
        return (f"| {link(c['symbol'])} — {c['company']} | {_gs(c)} | {where} | {'—' if p is None else 'yes' if p['qualifies'] else len(p['failed_core'])} | "
                f"{v['vs_before']:.2f}x | {' → '.join(format(w['vs_before'], '.2f') for w in v['weeks'])} | {v['path']} | {R.pct(v['price'], True)} | {v['reading']} |")
    head = [f"| Company | Group | Pattern | Qualifies (or core rules failed) | Volume, {n} weeks vs the {base} before | Week by week | Moving | "
            f"Price over the {n} weeks | Reading |", "|---|---|---|---|---:|---|---|---:|---|"]
    lead = lambda c: c["patterns"][c["main"]] if c.get("main") is not None else None                       # noqa: E731
    near = [(c, p) for c in have for p in [lead(c)] if p is not None and len(p["failed_core"]) <= 1]
    form = sorted([x for x in near if x[1]["stage"] == "forming"], key=lambda x: x[1].get("to_pivot", 9))
    A += ["", f"**Patterns forming now that pass every core rule or all but one** ({len(form)}) — the nearest to their pivot first. Volume drying up "
          "in a base is what the document looks for; heavier volume with the price falling is selling.", ""]
    A += head + [row(c, p) for c, p in form[:40]] if form else ["None."]
    if len(form) > 40:
        A.append(f"| … and {len(form) - 40} more | | | | | | | | |")
    brk = sorted([x for x in near if x[1]["stage"] == "breakout" and x[1]["outcome"]["sessions_since"] <= K.RECENT_BREAKOUT_SESSIONS],
                 key=lambda x: x[1]["breakout_date"], reverse=True)
    A += ["", f"**Breakouts of the last month that pass every core rule or all but one** ({len(brk)}) — the newest first. A breakout should hold "
          "its volume: heavier volume with the price rising.", ""]
    A += head + [row(c, p) for c, p in brk[:40]] if brk else ["None."]
    if len(brk) > 40:
        A.append(f"| … and {len(brk) - 40} more | | | | | | | | |")
    buy = sorted([c for c in have if c["recent_volume"]["level"] == "heavier" and c["recent_volume"]["move"] == "up"], key=lambda c: -c["recent_volume"]["vs_before"])
    sell = sorted([c for c in have if c["recent_volume"]["level"] == "heavier" and c["recent_volume"]["move"] == "down"], key=lambda c: -c["recent_volume"]["vs_before"])
    A += ["", f"**The heaviest buying** — the largest rises in volume with the price up, of {len(buy)} companies:", ""]
    A += head + [row(c, lead(c)) for c in buy[:30]] if buy else ["None."]
    A += ["", f"**The heaviest selling** — the largest rises in volume with the price down, of {len(sell)} companies:", ""]
    A += head + [row(c, lead(c)) for c in sell[:30]] if sell else ["None."]
    return A + [""]


def _g(c: dict) -> str:
    return c.get("group", D.INDEX_GROUP)


def _gs(c: dict) -> str:
    return "NTM" if _g(c) == D.INDEX_GROUP else "Size"


def _rule(p: dict, key: str, _cnt=None) -> str:
    c = next((x for x in p["checks"] if x["key"] == key), None)
    return key.replace("_", " ") if c is None else f"{c['rule'][:110]}"


def _sell(p: dict) -> str:
    e = p.get("extended")
    return "—" if not e else ("**sell**" if e["sell"] else "")


def _soft(p: dict) -> str:
    soft = [x for x in p["checks"] if not x["core"] and x["result"] != "n/a"]
    return f"{sum(1 for x in soft if x['result'] == 'pass')} of {len(soft)}" if soft else "—"


def _val(p: dict, key: str, signed: bool = False) -> str:
    c = next((x for x in p["checks"] if x["key"] == key), None)
    return "—" if c is None or c["value"] is None else R.pct(c["value"], signed)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--as-of", dest="as_of", default=None)
    ap.add_argument("--only", default="")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--out", default=None)
    ap.add_argument("--no-charts", action="store_true")
    args = ap.parse_args()
    out = Path(args.out) if args.out else OUT
    (out / "companies").mkdir(parents=True, exist_ok=True)
    (out / "charts").mkdir(parents=True, exist_ok=True)
    mkt = MK.Market()
    as_of = args.as_of or max(mkt)
    since = (dt.date.fromisoformat(as_of) - dt.timedelta(days=K.ANALYSIS_DAYS)).isoformat()
    members = D.members()
    if args.only:
        want = {s.strip().upper() for s in args.only.split(",")}
        members = [m for m in members if m["symbol"] in want]
    jobs = [(m, as_of, since, str(out), not args.no_charts) for m in members]
    results = []
    with cf.ProcessPoolExecutor(max_workers=max(1, args.workers), initializer=_init) as ex:
        for i, r in enumerate(ex.map(run_one, jobs, chunksize=4), 1):
            results.append(r)
            if i % 100 == 0:
                print(f"[chart-pattern] {i}/{len(jobs)}", file=sys.stderr, flush=True)
    first = min((r["date"] for r in D.FP.read_csv(D.STORE / "_days.csv") if r.get("nse") == "ok"), default="")
    prior = out / "chart_pattern_latest.json.gz"
    if args.only and prior.exists():
        # a run for a few companies joins the last full run of the same day instead of replacing the report
        with gzip.open(prior, "rt", encoding="utf-8") as fh:
            old = json.load(fh)
        if old.get("meta", {}).get("as_of") == as_of:
            redone = {r["symbol"] for r in results}
            results = [c for c in old["companies"] if c["symbol"] not in redone] + results
        else:
            print(f"[chart-pattern] the last full run is as of {old.get('meta', {}).get('as_of')}, not {as_of}: "
                  "the report written now covers only these companies", file=sys.stderr)
    record = {"meta": {"as_of": as_of, "since": since, "first_day": first, "companies": len(results), "run_at": dt.datetime.now().isoformat(timespec="seconds"),
                       "patterns": NAMES},
              "market": mkt.summary(since, as_of), "companies": sorted(results, key=lambda r: r["symbol"])}
    with gzip.open(out / "chart_pattern_latest.json.gz", "wt", encoding="utf-8") as fh:
        json.dump(record, fh, default=str, ensure_ascii=False)
    rows = []
    for c in record["companies"]:
        for p in c.get("patterns", []):
            row = {k: p.get(k) for k in ("symbol", "pattern", "stage", "qualifies", "score", "start_date", "start_price", "low_date", "low",
                                         "depth", "market_decline", "pivot_date", "pivot", "breakout_date", "status")}
            row["failed_core"] = " ".join(p["failed_core"])
            for x in p["checks"]:
                row[x["key"]] = x["result"]
            rows.append(row)
    if rows:
        keys = list(dict.fromkeys(k for r in rows for k in r))
        with open(out / "_patterns.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=keys)
            w.writeheader()
            w.writerows(rows)
    md = render(record)
    (out / "CHART_PATTERN_REPORT.md").write_text(md)
    by = Counter(p["pattern"] for c in record["companies"] for p in c.get("patterns", []))
    qual = Counter(p["pattern"] for c in record["companies"] for p in c.get("patterns", []) if p["qualifies"])
    print(f"wrote {out / 'CHART_PATTERN_REPORT.md'} ({len(md.splitlines())} lines); {len(results)} companies; "
          + "; ".join(f"{k}: {n} found, {qual.get(k, 0)} qualify" for k, n in by.items()))


if __name__ == "__main__":
    main()
