"""
scan.py — run the chart-pattern skill over the NiftyTotalMarket companies.

For every company: its daily NSE prices and NSE + BSE volume (adjusted for
splits and bonuses), weekly bars built from them, every pattern of
patterns/ found in the last year and judged by the document's rules, a
weekly chart, and a page. Then one report over all of them.

Usage:
  python3 scan.py                         # every company, as of the last day on file
  python3 scan.py --only RBLBANK,CGPOWER  # some companies
  python3 scan.py --as-of 2026-06-30      # as things stood that day (nothing later is read)
  python3 scan.py --no-charts             # pages and report without the charts

Writes to Analysis/NiftyTotalMarketAnalysis/ChartPatternAnalysis/:
  CHART_PATTERN_REPORT.md   the report
  companies/<SYMBOL>.md     one page per company, with its chart
  charts/<SYMBOL>.png       the weekly charts
  _patterns.csv             every pattern found, with every rule's result
  chart_pattern_latest.json.gz  the run (every pattern, every rule, as data)
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import csv
import datetime as dt
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import config as K                      # noqa: E402
import data as D                        # noqa: E402
import rules as R                       # noqa: E402
from patterns import PATTERNS           # noqa: E402

OUT = D.INDIA / "Analysis" / "NiftyTotalMarketAnalysis" / "ChartPatternAnalysis"
_MKT: dict[str, float] = {}


def _init() -> None:
    global _MKT
    _MKT = D.market()


def fname(sym: str) -> str:
    return sym.replace("&", "_").replace("/", "_")


# ------------------------------------------------------------- one pattern, as data

def as_dict(b: D.Bars, p) -> dict:
    day = lambda i: b.dates[i] if i is not None else ""      # noqa: E731
    out = {"symbol": p.symbol, "pattern": p.name, "stage": p.stage, "status": p.status, "qualifies": p.qualifies(),
           "score": round(p.score(), 3), "left_peak_date": day(p.lip), "left_peak": round(p.peak, 2),
           "cup_low_date": day(p.low), "cup_low": round(p.cup_low, 2), "depth": round(p.depth, 4),
           "market_decline": None if p.market_decline is None else round(p.market_decline, 4),
           "handle_start": day(p.hs), "handle_low_date": day(p.handle_low),
           "handle_low": None if p.handle_low is None else round(float(b.l[p.handle_low]), 2),
           "pivot": None if p.pivot is None else round(p.pivot, 2), "handle_end": day(p.end), "breakout_date": day(p.breakout),
           "failed_core": [c.key for c in p.failed_core()],
           "checks": [{"key": c.key, "group": c.group, "rule": c.rule, "measured": c.measured, "result": c.mark(), "core": c.core,
                       "value": None if c.value is None else round(float(c.value), 4)} for c in p.checks]}
    if p.breakout is not None:
        since = b.c[p.breakout:]
        out["outcome"] = {"sessions_since": len(b) - 1 - p.breakout, "now_vs_pivot": round(float(b.c[-1] / p.pivot - 1), 4),
                          "best_close_vs_pivot": round(float(since.max() / p.pivot - 1), 4),
                          "worst_close_vs_pivot": round(float(since.min() / p.pivot - 1), 4)}
    if p.stage == "handle_forming":
        out["to_pivot"] = round(float(p.pivot / b.c[-1] - 1), 4)
    return out


def priority(b: D.Bars, p) -> tuple:
    """Which pattern a company's page and chart lead with: one that qualifies
    (a handle forming now first, then the most recent breakout), then a
    handle forming now, then any other breakout, then a right side or cup
    still forming, then the rest — the most recent first within each."""
    q = p.qualifies()
    rank = (0 if (q and p.stage == "handle_forming") else 1 if q else 2 if p.stage == "handle_forming" else 3 if p.stage == "breakout"
            else 4 if p.stage in ("handle_too_short", "cup_forming") else 5)
    return (rank, -(p.hs if p.hs is not None else p.low))


def snapshot(b: D.Bars) -> dict:
    n = len(b) - 1
    lo = max(0, n - 251)
    hi52, lo52 = float(b.h[lo:].max()), float(b.l[lo:].min())
    return {"date": b.dates[n], "close": round(float(b.c[n]), 2), "high_52w": round(hi52, 2), "low_52w": round(lo52, 2),
            "below_high": round(1 - float(b.c[n]) / hi52, 4), "above_low": round(float(b.c[n]) / lo52 - 1, 4),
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


def company_page(b: D.Bars, m: dict, pats: list, main, snap: dict, today: list[R.Check], charts: bool) -> str:
    A = [f"# {m['symbol']} — {m['company']}", "",
         f"*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to {snap['date']} · adjusted for splits and bonuses*", ""]
    if main is None:
        A += ["**No cup with handle formed in the last year.**", ""]
    else:
        tag = "**qualifies — every core rule passes**" if main.qualifies() else (
            f"does not qualify — fails {', '.join(c.key.replace('_', ' ') for c in main.failed_core())}" if main.failed_core() else "not yet judged on every rule")
        A += [f"**{main.name}: {main.status}.** {tag[0].upper() + tag[1:]}.", ""]
    if charts:
        A += [f"![weekly chart](../charts/{fname(m['symbol'])}.png)", ""]
    A += ["## Where the stock stands", "",
          "| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |",
          "|---:|---:|---:|---:|---:|---:|---:|",
          f"| ₹{snap['close']:,.2f} | ₹{snap['high_52w']:,.2f} | ₹{snap['low_52w']:,.2f} | {R.pct(snap['below_high'])} | "
          + (f"₹{snap['ma10w']:,.2f}" if snap['ma10w'] else "—") + " | " + (f"₹{snap['ma30w']:,.2f}" if snap['ma30w'] else "—")
          + f" | {snap['avg_volume_50d']:,} |" if snap['avg_volume_50d'] else " | — |", ""]
    if main is not None and main.hs is not None:
        d = b.dates
        A += ["## The pattern", "", "| | Date | Price | |", "|---|---|---:|---|",
              f"| Left peak | {d[main.lip]} | ₹{main.peak:,.2f} | |",
              f"| Cup low | {d[main.low]} | ₹{main.cup_low:,.2f} | {R.pct(main.depth)} below the peak |",
              f"| Handle starts (the pivot) | {d[main.hs]} | ₹{main.pivot:,.2f} | {R.pct(1 - main.pivot / main.peak)} below the left peak |"]
        if main.handle_low is not None:
            A.append(f"| Handle low | {d[main.handle_low]} | ₹{b.l[main.handle_low]:,.2f} | {R.pct(1 - b.l[main.handle_low] / main.pivot)} below the pivot |")
        if main.breakout is not None:
            A.append(f"| Breakout | {d[main.breakout]} | ₹{b.c[main.breakout]:,.2f} | volume {b.v[main.breakout]:,.0f} |")
        A.append(f"| Last close | {d[-1]} | ₹{b.c[-1]:,.2f} | {R.pct(b.c[-1] / main.pivot - 1, True)} from the pivot |")
        A += [""]
    if main is not None:
        A += ["## The rules, one by one", "",
              "Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the "
              "skill's reading of it is in `config.py` and the report's notes.", ""] + checklist(main) + [""]
    others = [p for p in pats if p is not main]
    if others:
        A += ["## Other bases found in the year", "", "| Left peak | Depth | Stage | Qualifies | Fails |", "|---|---:|---|---|---|"]
        A += [f"| {b.dates[p.lip]} | {R.pct(p.depth)} | {p.status} | {'yes' if p.qualifies() else 'no'} | "
              f"{', '.join(c.key.replace('_', ' ') for c in p.failed_core()) or '—'} |" for p in others]
        A += [""]
    if main is None:
        A += ["## The general rules today", "", "With no base in the year, the document's general rules as they stand on the last day:", "",
              "| Rule | Measured | Result |", "|---|---|---|"]
        A += [f"| {c.rule} | {c.measured.replace('|', '/')} | {c.mark()} |" for c in today]
        A += [""]
    A += ["*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. "
          "Market: the Nifty 500.*", ""]
    return "\n".join(A)


def run_one(args: tuple) -> dict | None:
    m, as_of, since, out_dir, charts = args
    b = D.load(m["symbol"], as_of)
    if b is None:
        return {"symbol": m["symbol"], "company": m["company"], "error": "too little price history"}
    pats = []
    for mod in PATTERNS.values():
        pats += mod.detect(b, _MKT, since)
    main = min(pats, key=lambda p: priority(b, p)) if pats else None
    snap = snapshot(b)
    today = R.today(b) if main is None else []
    if charts:
        import chart                                        # noqa: PLC0415
        sub = (main.status if main else "No cup with handle in the last year")
        if "last close" not in sub:
            sub += f" · last close ₹{snap['close']:,.2f} on {snap['date']}"
        chart.draw(b, main, Path(out_dir) / "charts" / f"{fname(m['symbol'])}.png", f"{m['symbol']} — {m['company']}", sub[:150])
    (Path(out_dir) / "companies" / f"{fname(m['symbol'])}.md").write_text(company_page(b, m, pats, main, snap, today, charts))
    return {"symbol": m["symbol"], "company": m["company"], "snapshot": snap, "patterns": [as_dict(b, p) for p in pats],
            "main": None if main is None else pats.index(main), "today": [{"key": c.key, "result": c.mark(), "measured": c.measured} for c in today]}


# ------------------------------------------------------------- the report

def link(sym: str) -> str:
    return f"[{sym}](companies/{fname(sym)}.md)"


def render(record: dict) -> str:
    meta, cos = record["meta"], [c for c in record["companies"] if "error" not in c]
    allp = [(c, p) for c in cos for p in c["patterns"]]
    main = [(c, c["patterns"][c["main"]]) for c in cos if c.get("main") is not None]
    q = [(c, p) for c, p in allp if p["qualifies"]]
    recent = sorted([(c, p) for c, p in q if p["stage"] == "breakout" and p["outcome"]["sessions_since"] <= K.RECENT_BREAKOUT_SESSIONS],
                    key=lambda x: x[1]["breakout_date"], reverse=True)
    forming = sorted([(c, p) for c, p in q if p["stage"] == "handle_forming"], key=lambda x: x[1]["to_pivot"])
    older = sorted([(c, p) for c, p in q if p["stage"] == "breakout" and p["outcome"]["sessions_since"] > K.RECENT_BREAKOUT_SESSIONS],
                   key=lambda x: x[1]["breakout_date"], reverse=True)
    judged = [(c, p) for c, p in allp if p["stage"] in ("breakout", "handle_forming")]
    near = sorted([(c, p) for c, p in judged if len(p["failed_core"]) == 1], key=lambda x: x[1]["handle_start"], reverse=True)
    fails = Counter(k for _, p in judged for k in p["failed_core"])
    mk = record.get("market") or {}
    A = ["# Chart patterns — NiftyTotalMarket", "",
         f"*As of {meta['as_of']} · the last year ({meta['since']} → {meta['as_of']}) · {len(cos)} companies · pattern: cup with handle · "
         f"daily prices from NSE, volume NSE + BSE, from the exchanges' own files ({meta['first_day']} onward), adjusted for splits and bonuses · "
         f"market: Nifty 500.*", "",
         "| | |", "|---|---:|",
         f"| Companies scanned | {len(cos)} |",
         f"| Cups with a handle found in the year (forming or broken out) | {len(judged)} at {len({c['symbol'] for c, _ in judged})} companies |",
         f"| …that pass every core rule | **{len(q)}** |",
         f"| Qualifying breakouts in the last {K.RECENT_BREAKOUT_SESSIONS} sessions | **{len(recent)}** |",
         f"| Qualifying handles forming now | **{len(forming)}** |",
         f"| Near misses — fail exactly one core rule | {len(near)} |",
         f"| Companies with no cup with handle in the year | {sum(1 for c in cos if c.get('main') is None or c['patterns'][c['main']]['stage'] not in ('breakout', 'handle_forming'))} |",
         ""]
    if mk:
        A += [f"**The market.** The Nifty 500 closed at {mk['last']:,.2f} on {meta['as_of']}, {R.pct(mk['year_change'], True)} over the year; "
              f"its deepest fall in the year was {R.pct(mk['max_drawdown'])} ({mk['dd_from']} → {mk['dd_to']}). The document's 2.5x rule "
              f"judges each cup against the market's fall over that cup's own weeks.", ""]
    A += ["## 1. Breakouts in the last month — every core rule passes", "",
          "The stock closed above the pivot (the handle's high) on volume at least 40% above its 50-day average.", ""]
    A += (["| Company | Breakout | Pivot | Volume vs normal | Last close vs pivot | Depth | Cup vs market | Base | Handle |",
           "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
          + [f"| {link(c['symbol'])} — {c['company']} | {p['breakout_date']} | ₹{p['pivot']:,.2f} | {_val(p, 'breakout_volume', True)} | "
             f"{R.pct(p['outcome']['now_vs_pivot'], True)} | {R.pct(p['depth'])} | {_x(p)} | {_val(p, 'base_length', unit=' mo')} | "
             f"{_val(p, 'handle_length', unit=' d')} |" for c, p in recent]) if recent else ["None in the last month."]
    A += ["", "## 2. Handles forming now — every core rule passes so far", "",
          "No breakout yet: the pivot is the price to watch, with volume at least 40–50% above normal on the day it is crossed.", ""]
    A += ((["| Company | Pivot | Pivot above last close | Handle so far | Handle drop | Volume drying up in the handle | Depth | Cup vs market | Tight weeks |",
           "|---|---:|---:|---:|---:|---|---:|---:|---:|"]
          + [f"| {link(c['symbol'])} — {c['company']} | ₹{p['pivot']:,.2f} | {R.pct(p['to_pivot'])} | {_val(p, 'handle_length', unit=' d')} | "
             f"{_val(p, 'handle_drop', True)} | {_res(p, 'handle_dryup')} | {R.pct(p['depth'])} | {_x(p)} | {_val(p, 'tightness')} |" for c, p in forming])
          if forming else ["None at present."])
    A += ["", "## 3. Earlier qualifying breakouts in the year — and what followed", "",
          "Every cup with handle of the year that passed every core rule and broke out more than a month ago, with the closes since.", ""]
    A += (["| Company | Breakout | Pivot | Volume vs normal | Best close since | Worst close since | Last close vs pivot |",
           "|---|---|---:|---:|---:|---:|---:|"]
          + [f"| {link(c['symbol'])} — {c['company']} | {p['breakout_date']} | ₹{p['pivot']:,.2f} | {_val(p, 'breakout_volume', True)} | "
             f"{R.pct(p['outcome']['best_close_vs_pivot'], True)} | {R.pct(p['outcome']['worst_close_vs_pivot'], True)} | "
             f"{R.pct(p['outcome']['now_vs_pivot'], True)} |" for c, p in older]) if older else ["None."]
    if older:
        o = [p["outcome"] for _, p in older]
        A += ["", f"Of these {len(o)}: {sum(1 for x in o if x['now_vs_pivot'] > 0)} close above their pivot today; "
              f"{sum(1 for x in o if x['best_close_vs_pivot'] >= 0.20)} rose 20% or more above it at some point; "
              f"{sum(1 for x in o if x['worst_close_vs_pivot'] <= -0.08)} fell 8% or more below it at some point."]
    A += ["", "## 4. Near misses — one core rule fails", "",
          "A cup with handle that forms or broke out in the year and fails exactly one of the document's core rules — the rule is named.", ""]
    A += ((["| Company | Stage | Pivot | The rule it fails | Measured |", "|---|---|---:|---|---|"]
          + [f"| {link(c['symbol'])} — {c['company']} | {p['status'][:90]} | ₹{p['pivot']:,.2f} | {RULE_NAMES.get(p['failed_core'][0], p['failed_core'][0])} | "
             f"{next(x['measured'] for x in p['checks'] if x['key'] == p['failed_core'][0]).replace('|', '/')[:160]} |" for c, p in near])
          if near else ["None."])
    A += ["", "## 5. Why cups with handles fail the rules", "",
          f"Of the {len(judged)} cups with a handle found in the year (forming or broken out), how many fail each core rule (a cup can fail several):", "",
          "| Core rule | Fails |", "|---|---:|"] + [f"| {RULE_NAMES.get(k, k)} | {n} |" for k, n in fails.most_common()]
    A += ["", "## 6. How the document's rules are read", ""] + METHOD
    A += ["", "## 7. Every company", "", "| Company | Pattern | Status |", "|---|---|---|"]
    for c in sorted(cos, key=lambda c: c["symbol"]):
        p = c["patterns"][c["main"]] if c.get("main") is not None else None
        A.append(f"| {link(c['symbol'])} — {c['company']} | {'—' if p is None else ('**qualifies**' if p['qualifies'] else 'found')} | "
                 f"{'No cup with handle in the year' if p is None else p['status'][:140]} |")
    return "\n".join(A) + "\n"


RULE_NAMES = {"prior_uptrend": "Prior uptrend of 30% or more", "clear_uptrend": "A clear and definite uptrend into the base", "depth": "Depth 12% to under 50%",
              "vs_market": "No more than 2.5x the market's decline", "rounded": "A rounded bottom, not a V", "base_length": "Base 3–6 months",
              "handle_length": "Handle more than a week, up to six", "shakeout": "A downward shakeout in the handle",
              "upper_half": "Handle in the upper half of the base", "above_10wk": "Handle above the 10-week average",
              "no_wedge": "No upward wedging", "handle_drop": "Handle drop within 10–12%", "breakout_volume": "Breakout volume 40%+ above normal"}

METHOD = [
    "Each rule of the document is applied as written where it gives a number; where it does not, the skill's reading is stated here and kept in `config.py`.",
    "",
    "| Document | How it is measured |", "|---|---|",
    "| A clear and definite uptrend before the base | The left peak is within 10% of the highest high of the year before it (a lower high under an earlier top is a base in a downtrend), and the 30-week average is rising into it |",
    "| At least a 30% increase in the prior uptrend | The left peak's high against the lowest low of the year before it (at least three months of history) |",
    "| Tight price areas | A week whose high-to-low range is at most 60% of the stock's median weekly range of the year before the base; at least two in the base's last six weeks (a strengthener, not core) |",
    "| Volume dry-ups near the lows | The quietest week trading in the lowest quarter of the cup at most 75% of the base's average weekly volume; in the handle, the quietest five sessions at most 75% of the 50-day average (strengtheners) |",
    "| Big volume increases on the buy side (weekly) | Up weeks on volume at least 1.5x the 10-week average, outnumbering such down weeks, from the cup's low to the handle (a strengthener) |",
    "| Correction 12–15% to upwards of 33%; deep 50% cuts don't work | Depth from the left peak's high to the cup's low: 12% to under 50% is core; 33% or less is preferred |",
    "| A downturn over 2.5 times the market's is too wide and loose | The Nifty 500's deepest fall (closes) between the left peak and the cup's low; the cup's depth at most 2.5x it |",
    "| Rounded U, not a narrow V | At least 40% of the cup's weekly closes (and at least three) in its lower third — a straight V spends a third of its time there, a U with a month-long bottom over half |",
    "| Base 3–6 months | From the left peak to the breakout (or to the last day of a handle still forming), within a quarter-month of 3–6 months |",
    "| Handle more than 1–2 weeks, up to 6 | 5 to 30 sessions from the handle's high |",
    "| A downward shakeout | The handle's low comes after its first three days and undercuts their low |",
    "| Upper half of the base; above the 10-week average | The handle's low above the midpoint of peak and cup low; and above the 10-week average as it stood that day |",
    "| Upward wedging is error-prone | The handle's lows and highs both trending up (least-squares) |",
    "| Handle drop within 10–12%, unless a very big cup | At most 12% below the pivot; 15% for a cup 33% deep or longer than six months |",
    "| Pivot usually 5–10% below the previous peak | The handle's high against the left peak (a strengthener: 'usually') |",
    "| Breakout volume at least 40–50% above normal; major +200% | The breakout day's NSE + BSE volume against the 50 sessions before; +40% is core |",
    "| Stocks whose bases deteriorate the least | Shown as 'cup vs market' — the cup's depth over the market's fall — beside every pattern |",
    "",
    "Finding the shape: a left peak is the highest high within three weeks either side; the cup runs from it to the lowest low until the right side "
    "is back within 12% of the peak and in the upper half of the base; the handle is the pullback from the right side's high until a close above that high (the breakout). A right side that runs 3% past the "
    "left peak without a week's pullback is a cup without a handle and is not judged. Nothing after the day examined is used — the evaluation re-runs "
    "every breakout on the bars as they stood the day before.",
]


def _val(p: dict, key: str, signed: bool = False, unit: str = "") -> str:
    c = next((x for x in p["checks"] if x["key"] == key), None)
    if c is None or c["value"] is None:
        return "—"
    v = c["value"]
    if key in ("base_length",):
        return f"{v:.1f}{unit}"
    if key in ("handle_length", "tightness"):
        return f"{v:.0f}{unit}"
    return R.pct(v, signed)


def _res(p: dict, key: str) -> str:
    c = next((x for x in p["checks"] if x["key"] == key), None)
    return "—" if c is None else {"pass": "yes", "FAIL": "no", "n/a": "—"}[c["result"]]


def _x(p: dict) -> str:
    md = p.get("market_decline")
    return "—" if not md else f"{p['depth'] / md:.1f}x"


def market_summary(as_of: str, since: str) -> dict:
    m = D.market()
    days = [d for d in sorted(m) if since <= d <= as_of]
    if len(days) < 2:
        return {}
    peak, worst, top, f, t = m[days[0]], 0.0, days[0], days[0], days[0]
    for d in days:
        if m[d] > peak:
            peak, top = m[d], d
        if 1 - m[d] / peak > worst:
            worst, f, t = 1 - m[d] / peak, top, d
    return {"last": m[days[-1]], "year_change": m[days[-1]] / m[days[0]] - 1, "max_drawdown": worst, "dd_from": f, "dd_to": t}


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
    mkt = D.market()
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
    record = {"meta": {"as_of": as_of, "since": since, "first_day": first, "companies": len(results), "run_at": dt.datetime.now().isoformat(timespec="seconds")},
              "market": market_summary(as_of, since), "companies": sorted(results, key=lambda r: r["symbol"])}
    import gzip                                                     # noqa: PLC0415
    with gzip.open(out / "chart_pattern_latest.json.gz", "wt", encoding="utf-8") as fh:
        json.dump(record, fh, default=str, ensure_ascii=False)
    rows = []
    for c in record["companies"]:
        for p in c.get("patterns", []):
            row = {k: p.get(k) for k in ("symbol", "pattern", "stage", "qualifies", "score", "left_peak_date", "left_peak", "cup_low_date", "cup_low",
                                         "depth", "market_decline", "handle_start", "handle_low", "pivot", "breakout_date", "status")}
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
    q = sum(1 for c in record["companies"] for p in c.get("patterns", []) if p["qualifies"])
    print(f"wrote {out / 'CHART_PATTERN_REPORT.md'} ({len(md.splitlines())} lines); {len(results)} companies; "
          f"{sum(len(c.get('patterns', [])) for c in record['companies'])} patterns found; {q} qualify")


if __name__ == "__main__":
    main()
