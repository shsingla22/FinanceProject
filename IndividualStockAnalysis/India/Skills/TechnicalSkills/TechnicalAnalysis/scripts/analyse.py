"""
analyse.py — run the TechnicalAnalysis skill: the ChartPattern skill and the EarningsGrowth skill on every company,
on one time axis, with the connections between them.

For every company: the ChartPattern skill's patterns of the last year (found and judged by its own code), the
EarningsGrowth skill's verdict (its own code), each quarter's results placed on the day they were announced, the
connections between the two (connect.py), one chart with everything on the same weeks, and a page. Then one report.

  python3 analyse.py                          # every company, as of the last day of prices on file
  python3 analyse.py --only TDPOWERSYS,RUBICON  # some companies (they join the same day's full report)
  python3 analyse.py --no-charts

Writes to Analysis/NiftyTotalMarketAnalysis/TechnicalAnalysis/:
  TECHNICAL_ANALYSIS_REPORT.md     the report
  companies/<SYMBOL>.md            one page per company, with its chart
  charts/<SYMBOL>.png              the charts
  _technical.csv                   one row per company
  technical_latest.json.gz         the run, as data
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import csv
import datetime as dt
import gzip
import json
import multiprocessing as mp
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import connect as CN                    # noqa: E402
import cycles as CY                     # noqa: E402
import rating as RT                     # noqa: E402
import focus as FO                      # noqa: E402
import results as RS                    # noqa: E402
import settings as T                    # noqa: E402
import studies as ST                    # noqa: E402
from rows import co, e_status, eg, fname, kind_txt, lead, link, notes, outcome_table, pe_pair, pe_txt, sg, stage, vs_pivot  # noqa: E402, F401
from skills import CP, EG, INDIA, load  # noqa: E402

OUT = INDIA / "Analysis" / "NiftyTotalMarketAnalysis" / "TechnicalAnalysis"
REPORT, LATEST = "TECHNICAL_ANALYSIS_REPORT.md", "technical_latest.json.gz"
_EARN: dict[str, tuple] = {}            # symbol → (the EarningsGrowth company, its record)
_INDEX: RS.Index | None = None
E_KEYS = ("latest", "eps", "eps_growth", "eps_kind", "sales_growth", "sales_kind", "opm", "opm_year_ago", "eps_cagr", "roe", "roe_year",
          "qualifies", "failed_core", "not_judged", "strengtheners", "strengtheners_judged", "hold", "accelerating", "winner_70",
          "one_quarter_decel", "lender", "basis", "_strong",
          # the document's newer §2 passages: the kind of stock, annual growth against its earlier rate, the P/E
          "kind", "cyclical", "turnaround", "young", "listed", "slowdown_hint", "cyclical_slowdown", "growth_slowing", "annual_earlier",
          "annual_latest", "pe", "pe_year_ago", "pe_band", "pe_why", "eps_4q", "eps_4q_reported", "price", "price_day", "pe_low_justified",
          "pe_lowest_in_group", "pe_group_n", "pe_group_median", "profits_rising")
_CYCLE: dict | None = None              # the market's cycle (the EarningsGrowth skill's reading of the Nifty 500)


def prepare(as_of_day: dt.date) -> None:
    """Both skills loaded, the market read, and every company judged by the EarningsGrowth skill (its group rule needs
    them all). Done once, before the companies are worked through."""
    global _EARN, _INDEX, _CYCLE
    load()
    with CP:
        CP.S._init()
        _INDEX = RS.Index(dict(CP.S._MKT))
    with EG:
        _EARN = {c.symbol: (c, r) for c, r in EG.S.judge_all(as_of_day)}
        _CYCLE = EG.R.market_cycle(EG.D.index_closes(), as_of_day)


# ---------------------------------------------------------------- one company

def where_was(b, judged: list, main, session: int) -> str:
    """Where a results day fell against the year's patterns: inside a base, or just before or after a breakout."""
    for p in sorted(judged, key=lambda p: p is not main):
        if p.breakout is not None and 0 <= session - p.breakout <= 20:
            n = session - p.breakout
            return f"{'the day of' if n == 0 else f'{n} session' + ('s' if n != 1 else '') + ' after'} the {p.name.lower()} breakout"
        if p.lip < session <= p.end:
            n = (p.breakout - session) if p.breakout is not None else 0
            to = f", {n} session{'s' if n != 1 else ''} before its breakout" if p.breakout is not None else ""
            return f"inside the {p.name.lower()}{to}"
    return "—"


def results_table(b, tl: list, judged: list, main) -> list[str]:
    A = ["| Quarter | Announced | EPS vs a year earlier | Sales | That session, vs the market | Volume vs normal | Month before | Month after | "
         "Quarter after | Where the price was |", "|---|---|---:|---:|---:|---:|---:|---:|---:|---|"]
    for r in tl:
        if r.session is None or r.session < 0:
            continue
        k = r.reaction or {}
        vol = f"{k['volume']:.1f}x" if k.get("volume") else "—"
        A.append(f"| {r.quarter} | {CN.when(r)} | {CN.gtxt(r.eps_growth, r.eps_kind)} | {CN.gtxt(r.sales_growth, r.sales_kind)} | "
                 f"{CN.pc(k.get('vs_market'))} | {vol} | {CN.pc(k.get('before'))} | {CN.pc(k.get('after_20'))} | {CN.pc(k.get('after_60'))} | "
                 f"{where_was(b, judged, main, r.session)} |")
    return A


def trend_words(rec: dict, v: dict | None) -> list[str]:
    snap = rec["snapshot"]
    tw = {"uptrend": "in an uptrend (above its rising 30-week average)", "downtrend": "in a downtrend (below its falling 30-week average)",
          "sideways": "moving sideways (neither above a rising 30-week average nor below a falling one)",
          "too little history": "too newly listed for a 30-week average"}[rec["trend"]]
    A = [f"**The price** is {tw}, {CN.pc(snap['below_high'], False)} below its 52-week high"
         + (f"; over the last six months its relative-strength line against the Nifty 500 is {CN.pc(rec['rs_26w'])}" if rec["rs_26w"] is not None else "") + "."]
    if v and v.get("judged"):
        A.append(f"**The earnings**: the latest quarter is {'strong' if v['strong'] else 'not strong'} (EPS {CN.gtxt(v['eps_growth'], v['eps_kind'])} on sales "
                 f"{CN.gtxt(v['sales_growth'], v['sales_kind'])}; strong = EPS up 25%+ on sales up 20%+). " + (CN.trend_words(v) + "." if CN.trend_words(v) else ""))
    else:
        A.append("**The earnings**: no quarter with a year-earlier quarter on file.")
    A.append({"both": "**Together: price and earnings are both rising** — the price confirms the earnings.",
              "earnings_ahead": "**Together: the earnings are ahead of the price** — a strong quarter the price trend does not yet show; "
                                "the place to watch for a base forming.",
              "price_ahead": "**Together: the price is ahead of the earnings** — an uptrend without a strong latest quarter behind it.",
              "neither": "**Together: neither is rising.**",
              "unknown": "**Together:** too little history to compare the two trends (no 30-week average yet, or no quarter to judge)."}[rec["alignment"]])
    return A


def other_patterns_table(rec: dict) -> list[str]:
    A = ["| Pattern | Base | Breakout | Qualifies | Earnings known then (EPS · sales) | Results in the base | Sessions from results to breakout | "
         "§9 drastic earnings | What followed (best · last close vs pivot) |", "|---|---|---|---|---|---|---:|---|---|"]
    for p in sorted(rec["patterns"], key=lambda p: p["breakout_date"] or p["end_date"], reverse=True):
        L, v = p["link"], p["link"]["at_end"]
        known = f"{v['latest']}: {CN.gtxt(v['eps_growth'], v['eps_kind'])} · {CN.gtxt(v['sales_growth'], v['sales_kind'])}" if v and v.get("judged") else "—"
        since = "—" if L["sessions_since_results"] is None or p["stage"] != "breakout" else (
            f"{L['sessions_since_results']}{' · **on the results**' if L['on_results'] else ''}")
        o = p.get("outcome")
        A.append(f"| {p['pattern']} | {p['start_date']} → {p['end_date']} | {p['breakout_date'] or 'forming'} | {'**yes**' if p['qualifies'] else 'no'} | "
                 f"{known} | {', '.join(L['inside']) or '—'} | {since} | {'—' if L['drastic'] is None else 'yes' if L['drastic'] else 'no'} | "
                 + (f"{CN.pc(o['best_close_vs_pivot'])} · {CN.pc(o['now_vs_pivot'])}" if o else "—") + " |")
    return A


E_WORDS = {"qualifies": "the earnings qualify", "one_short": "the earnings are one core rule short of qualifying",
           "strong_quarter": "the latest quarter is strong, but the earnings fail more than one core rule",
           "weak": "the latest quarter is not strong", "none": "no results are on file"}


def together_line(rec: dict) -> str:
    cs, p = rec["chart_state"], lead(rec)
    if cs in ("qualifies_now", "qualified_earlier"):
        c = f"a qualifying {p['pattern'].lower()} ({stage(p)})"
    elif cs == "one_short":
        c = f"a {p['pattern'].lower()} ({stage(p)}) one core rule short — it fails {p['failed_core'][0].replace('_', ' ')}"
    else:
        c = "a pattern, but none that passes its core rules" if cs == "pattern" else "no pattern in the last year"
    s = f"**Together:** {c}; {E_WORDS[rec['earnings_state']]}. {CN.ALIGNMENTS[rec['alignment']]}."
    hs = rec.get("hold_or_sell")
    if hs == "hold":
        s += (" **Hold on:** the chart is extended with high relative strength (§11's time to sell), but sales and earnings growth have both "
              "accelerated for 3 quarters — \"you should not get impatient and sell\".")
    elif hs:
        s += " **§11 — the time to sell:** extended from its base with high relative strength" + (
            ", and earnings have decelerated for two quarters." if "decelerating" in hs else ", with no acceleration in sales and earnings to argue for holding.")
    return s


def company_page(rec: dict, b, c, e: dict, judged: list, main, tl: list, views: list, charts: bool) -> str:
    sym = rec["symbol"]
    first = b.w_dates[CP.C.first_week(b, main, T.SHOW_WEEKS)] if b is not None else "—"
    A = [f"# {sym} — {rec['company']}", "",
         f"*Technical-analysis skill: the ChartPattern skill and the EarningsGrowth skill on one time axis · prices to {rec['as_of']} · "
         f"results to {e['latest'] or '—'} · every panel weekly, {first} → {rec['as_of']}*", ""]
    if main is None:
        A += ["**Chart:** no chart pattern formed or broke out in the last year.", ""]
    else:
        tag = "qualifies — every core rule passes" if main.qualifies() else (
            "does not qualify — fails " + ", ".join(k.key.replace("_", " ") for k in main.failed_core()))
        A += [f"**Chart:** {main.name}: {main.status}. {tag[0].upper() + tag[1:]}.", ""]
    with EG:
        A += ["**Earnings:** " + EG.S.headline(e).replace("**", "", 2), ""]
    A += [together_line(rec), "", RT.line(rec), ""]
    if charts and b is not None:
        A += [f"![price, patterns and earnings on one time axis](../charts/{fname(sym)}.png)", ""]
    x = rec["rating"]
    A += ["## The rating, part by part", "",
          "Pass and fail above are the two skills' verdicts. The rating says how far the company is from each rule: every measure is "
          "scored from 0 to 100 against the documents' own figures (a rule narrowly missed scores nearly as much as one narrowly passed), "
          "the parts are weighted, and the overall rating is the average of the earnings rating and the chart rating.", "",
          f"### Earnings — {RT.short(x['earnings'])}" + (" (halved: the results are out of date)" if x["earnings"] and x["earnings"]["stale"] else ""), ""
          ] + RT.table(x["earnings"]) + ["", f"### Chart — {RT.short(x['chart'])}", "",
          "The pattern stays pass or fail; its part of the rating is the share of its core rules that pass, less for a breakout that has "
          "fallen back under its pivot.", ""] + RT.table(x["chart"]) + [""]
    A += ["## The connections", ""]
    if b is None:
        A += ["Too little price history for a chart: the earnings alone are judged below.", ""]
    else:
        if main is not None:
            L = rec["patterns"][rec["main"]]["link"]
            A += [f"### The {main.name.lower()} and the earnings", ""] + [s + "\n" for s in CN.pattern_words(b, main, L, tl)]
        A += ["### Each result and the price", "",
              "Each quarter's results on the first session that could trade on them (published before the 15:30 close: that day; later: the "
              "next). Moves are the stock's less the Nifty 500's over the same sessions.", ""] + results_table(b, tl, judged, main) + [""]
        due = rec.get("next_results")
        if due:
            A += [f"**Next results:** {due['quarter']}, " + ("already due by" if due["overdue"] else "expected about") + f" {due['expected']} — "
                  + (f"{due['lag_days']} days after the quarter's end, the company's own usual gap ({due['from_quarters']} quarters on file)."
                     if due["from_quarters"] else "the regulations' deadline; no announcement of this company is on file."), ""]
        A += ["### The price trend and the earnings trend", ""] + [s + "\n" for s in trend_words(rec, views[-1] if views else None)]
        if len(rec["patterns"]) > (1 if main is not None else 0):
            A += ["### Every pattern of the year and the earnings at the time", "",
                  "For each pattern the ChartPattern skill judged: the earnings known when it broke out (or today, if still forming) — "
                  "nothing announced later is used.", ""] + other_patterns_table(rec) + [""]
    # ---- the two skills' own verdicts
    with CP:
        A += ["## The chart — the ChartPattern skill's verdict", ""]
        if b is not None:
            A += [CP.S.market_line(CP.S._MKT, sym, b), ""]
            nl = CP.S.newer_line(rec.get("listing"), rec.get("bounce"))
            if nl:
                A += [nl, ""]
            snap = rec["snapshot"]
            A += ["| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average |", "|---:|---:|---:|---:|---:|---:|",
                  f"| ₹{snap['close']:,.2f} | ₹{snap['high_52w']:,.2f} | ₹{snap['low_52w']:,.2f} | {CN.pc(snap['below_high'], False)} | "
                  + (f"₹{snap['ma10w']:,.2f}" if snap["ma10w"] else "—") + " | " + (f"₹{snap['ma30w']:,.2f}" if snap["ma30w"] else "—") + " |", ""]
        A += FO.page_lines(rec, CP.S._MKT.phase(rec["as_of"]) if b is not None else None)
        if main is not None:
            if main.breakout is not None:
                A += [CP.S.sell_line(CP.OV.extended(b, main, CP.S._MKT)), ""]
            A += [f"**{main.name}** — the rules, one by one (core rules must all pass for the pattern to qualify):", ""] + CP.S.checklist(main) + [""]
        A += [f"*The full pattern page: [ChartPatternAnalysis/companies/{fname(sym)}.md](../../ChartPatternAnalysis/companies/{fname(sym)}.md).*", ""]
    with EG:
        A += ["## The earnings — the EarningsGrowth skill's verdict", "",
              f"Industry: {c.industry or '—'} ({c.broad_industry or '—'}). " + ("A bank or finance company: revenue, financing profit and financing "
                                                                               "margin are read as sales, operating profit and operating margin. " if c.lender else "")
              + "".join(f"EPS restated by the skill: {x}. " for x in c.restated), "",
              "### The market cycle, weeding out, and the P/E (§2)", ""] + [x + "\n" for x in EG.S.cycle_lines(e)] + [
              "### Quarterly results", ""] + EG.S.quarter_table(c) + ["", "### Annual results", ""] + EG.S.annual_table(c) + [
              "", "### The rules, one by one", "", "| | Rule (from the document) | Measured | Result |", "|---|---|---|---|"]
        icon = {"pass": "✅ pass", "FAIL": "❌ **fail**", "n/a": "— n/a"}
        A += [f"| {x['group']}{' · core' if x['core'] else ''} | {x['rule']} | {x['measured'].replace('|', '/')} | {icon[x['result']]} |" for x in e["checks"]]
        A += ["", f"*The full earnings page: [EarningsGrowthAnalysis/companies/{fname(sym)}.md](../../EarningsGrowthAnalysis/companies/{fname(sym)}.md).*", ""]
    A += ["*Sources: the exchanges' daily price and volume files (`PriceVolume/`), the companies' reported results (`QuarterlyResults/`, "
          "`ProfitStatement/`, `BalanceSheet/`) and NSE's record of when each result was filed (`QuarterlyResults/NiftyTotalMarket/_result_dates.csv`).*", ""]
    return "\n".join(A)


def run_one(job: tuple) -> dict:
    m, as_of, since, out_dir, charts = job
    sym = m["symbol"]
    c, e = _EARN[sym]
    b, judged, main, pdicts, snap, lst, bnc, rs26, rs_low, vol3 = None, [], None, [], None, None, None, None, None, None
    with CP:
        b = CP.D.load(sym, as_of)
        if b is not None:
            pats = CP.S.detect_all(b, CP.S._MKT, since)
            judged = [p for p in pats if p.stage in ("breakout", "forming")]
            main = min(judged, key=lambda p: CP.S.priority(b, p)) if judged else None
            pdicts = [CP.S.as_dict(b, p) for p in judged]
            snap, lst, bnc = CP.S.snapshot(b), CP.OV.listing(sym, b.dates[-1]), CP.OV.bounce(b, CP.S._MKT)
            rs = CP.OV.rs_weekly(b, CP.S._MKT)
            if rs is not None and len(rs) > 26 and rs[-27] and rs[-27] == rs[-27] and rs[-1] == rs[-1]:
                rs26 = float(rs[-1] / rs[-27] - 1)
                rs_low = float(1 - rs[-1] / np.nanmax(rs[max(0, len(rs) - 52):]))       # the RS line below its 52-week high
            vol3 = CP.R.recent_volume(b)
    with EG:
        tl = RS.timeline(c, b, _INDEX, RS.announced().get(sym), as_of)
        views = [RS.view(c, k) for k in range(len(tl) + 1)]
        due = RS.next_due(c, tl, as_of)
        gs = EG.R.eps_growths(c)[-EG.K.RECENT_QUARTERS:]
        last3 = [(k == EG.R.GROWTH and g >= EG.K.EPS_MIN_GROWTH) or k == EG.R.TURNAROUND for _, g, k in gs]
        ys = EG.R.annual_eps(c)
        years_up = sum(1 for x, y in zip(ys, ys[1:]) if y[1] > x[1]) if len(ys) == EG.K.ANNUAL_YEARS + 1 else None
    last = len(b) - 1 if b is not None else -1
    today = views[RS.known(tl, last)] if b is not None else views[-1]
    for p, d in zip(judged, pdicts):
        d["link"] = CN.pattern_link(b, p, tl, views)
        d["hold_or_sell"] = CN.hold_or_sell(d, e)
        with EG:                                    # the P/E on the day of the breakout (or today, for a base still forming)
            d["link"]["pe"] = RS.pe_known(c, d["link"]["known_at_end"], float(b.c[p.breakout if p.breakout is not None else p.end]))
    trend = CN.price_trend(b) if b is not None else "too little history"
    with CP:
        volume = CN.volume_trend(b) if b is not None else None
    in_year = [i for i, d in enumerate(b.dates) if d >= since] if b is not None else []
    marks = [r.session for r in tl if r.session is not None and r.session >= 0 and r.how != RS.ESTIMATED]
    near = sum(1 for i in in_year if any(0 <= i - s <= T.ON_RESULTS_SESSIONS for s in marks))
    sells = [d["hold_or_sell"] for d in sorted(pdicts, key=lambda d: d["breakout_date"] or "", reverse=True) if d.get("hold_or_sell")]
    rec = {"symbol": sym, "company": m["company"], "group": e["group"], "rank": e["rank"], "industry": e["industry"], "as_of": as_of,
           "price_history": b is not None, "chart_state": CN.chart_state(pdicts), "earnings_state": CN.earnings_state(e),
           "trend": trend, "alignment": CN.alignment(trend, None if not e["latest"] else bool(e["_strong"])), "rs_26w": rs26,
           "snapshot": snap, "listing": lst, "bounce": bnc, "patterns": pdicts, "main": None if main is None else judged.index(main),
           "earnings": {k: e[k] for k in E_KEYS}, "volume": volume,
           "recent_volume": vol3, "rs_below_high": rs_low,
           "since_market_low": CN.since_low(b, (_CYCLE or {}).get("last_fall")) if b is not None else None,
           "earnings_checks": [{k: x[k] for k in ("key", "core", "result", "measured")} for x in e["checks"]], "today": today, "results": [r.as_dict() for r in tl], "next_results": due,
           "hold_or_sell": sells[0] if sells else None, "sessions_in_year": len(in_year), "sessions_after_results": near}
    rec["rating"] = RT.rate(rec, e, last3, years_up)
    out = Path(out_dir)
    if charts and b is not None:
        import figure                                             # noqa: PLC0415
        spans = [{"key": p.key, "lip": p.lip, "end": p.end, "breakout": p.breakout, "qualifies": p.qualifies(), "main": p is main} for p in judged]
        l1 = "Chart: " + (f"{main.name}: {main.status.split(' (the same base also')[0]}" if main else "no chart pattern in the last year")
        with EG:
            l2 = ("Earnings: " + (f"{e['latest']} EPS {EG.S.gtxt(e)}, {'revenue' if e['lender'] else 'sales'} {EG.S.stxt(e)} on a year earlier · "
                                  + EG.S.status(e).replace("**", "") if e["latest"] else "no quarterly results on file")
                  + f" · {CN.ALIGNMENTS[rec['alignment']].lower()}")
        with CP:
            figure.draw(b, main, spans, tl, out / "charts" / f"{fname(sym)}.png", f"{sym} — {m['company']}",
                        [CP.S._short(l1, 150), CP.S._short(l2, 150)], CP.S._MKT)
    (out / "companies" / f"{fname(sym)}.md").write_text(company_page(rec, b, c, e, judged, main, tl, views, charts))
    return rec


# ---------------------------------------------------------------- the report

def both_table(rows: list[dict]) -> list[str]:
    if not rows:
        return ["None."]
    A = ["| Company | Group | Industry | Rating (overall · earnings · chart) | Kind | Pattern | Stage | Pivot | Last close vs pivot | EPS, latest quarter | Sales | "
         "EPS a year, 3 years | ROE | P/E (a year ago) | Earnings | Price trend | Connections |", "|---|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|"]
    for r in rows:
        p, e = lead(r), r["earnings"]
        A.append(f"| {co(r)} | {r['group']} | {r['industry']} | {RT.cell(r)} | {kind_txt(r)} | {p['pattern'] if p else '—'} | {stage(p)} | "
                 + (f"₹{p['pivot']:,.2f}" if p and p.get("pivot") else "—") + f" | {vs_pivot(p)} | {eg(r)} | {sg(r)} | {CN.pc(e['eps_cagr'])} | "
                 f"{CN.pc(e['roe'], False)} | {pe_pair(r)} | {e_status(e)} | {r['trend']} | {notes(r, p)} |")
    return A


def _cmp(a: float | None, b: float | None, more: str = "more", less: str = "less") -> str:
    return "as" if a is None or b is None or abs(a - b) < 0.005 else more if a > b else less


def reading_3(bs: dict, bq: dict) -> str:
    """What the breakout tables show, in the run's own numbers."""
    s, _, w = bs["by_strength"]
    out = (f"**What the year shows.** Of all breakouts, those on a strong quarter rose 20%+ above the pivot {CN.pc(s['gain'], False)} of the time "
           f"against {CN.pc(w['gain'], False)} for those on EPS under 25%, fell 8%+ below it {CN.pc(s['loss'], False)} against {CN.pc(w['loss'], False)}, "
           f"and stand above the pivot today {CN.pc(s['above'], False)} against {CN.pc(w['above'], False)}.")
    qs, _, qw = bq["by_strength"]
    if qs["n"] and qw["n"]:
        out += (f" Among qualifying breakouts the same three figures are {CN.pc(qs['gain'], False)} against {CN.pc(qw['gain'], False)}, "
                f"{CN.pc(qs['loss'], False)} against {CN.pc(qw['loss'], False)} and {CN.pc(qs['above'], False)} against {CN.pc(qw['above'], False)}"
                f" ({qs['n']} and {qw['n']} breakouts).")
    return out + " One year in one market: a count of what happened, not a test of the rule."


def reading_4(tg: dict) -> str:
    if not tg["chance"] or tg["share"] is None:
        return ""
    on, later = tg["rows"]
    return (f"**What the year shows.** Breakouts came on the results {tg['share'] / tg['chance']:.1f} times as often as chance alone would give; "
            f"they rose 20%+ above the pivot {CN.pc(on['gain'], False)} of the time against {CN.pc(later['gain'], False)} for the rest, and stand "
            f"above the pivot today {CN.pc(on['above'], False)} against {CN.pc(later['above'], False)}.")


def reading_5(lt: list[dict]) -> str:
    d, n = lt
    return (f"**What the year shows.** Bases that ended on a drastic increase in earnings were tight {_cmp(d['tight'], n['tight'], 'more often than', 'less often than')} "
            f"{'often as ' if _cmp(d['tight'], n['tight']) == 'as' else ''}the rest ({CN.pc(d['tight'], False)} against {CN.pc(n['tight'], False)}) and passed every core "
            f"rule {_cmp(d['qualify'], n['qualify'], 'more often', 'less often')}{' often' if _cmp(d['qualify'], n['qualify']) == 'as' else ''} "
            f"({CN.pc(d['qualify'], False)} against {CN.pc(n['qualify'], False)}). Tightness is judged for {d['judged_tight'] + n['judged_tight']:,} of the "
            f"{d['n'] + n['n']:,} bases (the patterns whose rules include tight weeks).")


def reading_8(ys: list[dict]) -> str:
    known = [x for x in ys if x["label"] != "listing date not on file" and x["eps"] is not None and x["cagr"] is not None]
    if not known:
        return ""
    q, y = max(known, key=lambda x: x["eps"]), max(known, key=lambda x: x["cagr"])
    return (f"**What the year shows.** The latest quarter's median EPS growth is highest among companies listed {q['label'].replace(' (young)', '')} "
            f"({CN.pc(q['eps'])}); the 3-year rate is highest among those listed {y['label'].replace(' (young)', '')} ({CN.pc(y['cagr'])}).")


def _by_recent(rows: list[dict]) -> list[dict]:
    def key(r):
        p = lead(r)
        return (0, 0) if p is None else (p["stage"] != "forming", p["outcome"]["sessions_since"] if p["stage"] == "breakout" else 0)
    return sorted(rows, key=key)


GRADE_NAMES = [g for _, g in T.GRADES]


def ratings_part(recs: list[dict]) -> list[str]:
    """Section 1's ratings: how they are made, the grades across the companies and against the two verdicts, the
    highest rated, and the companies rated high on earnings that fail a rule narrowly."""
    rated = [r for r in recs if (r.get("rating") or {}).get("overall", {}).get("score") is not None]
    sc = lambda r, k: r["rating"][k]["score"]                                        # noqa: E731
    gr = lambda r, k: (r["rating"][k] or {}).get("grade", "—") if r.get("rating") else "—"   # noqa: E731
    ew = " · ".join(f"{n.lower()} {w}%" for _, n, w in T.RATE_EARNINGS)
    cw = " · ".join(f"{n.lower()} {w}%" for _, n, w in T.RATE_CHART)
    A = ["### 1.1 Ratings", "",
         "Pass and fail are the two skills' verdicts; a **rating** says how far a company is from each rule. Every measure is scored from 0 to "
         "100 against the documents' own figures — a quarter's EPS up 25% scores 60, 40% scores 80, 70% scores 100; sales up 19.7% against the "
         "20% rule scores 69, a point less than 20% — so a rule narrowly missed counts for nearly as much as one narrowly passed. "
         f"**Earnings** ({ew}) grades every rule of the EarningsGrowth skill. **Chart** ({cw}): the pattern stays pass or fail, and its part is the "
         "share of its core rules that pass (less for a breakout back under its pivot); the price trend, the relative-strength line and the "
         "volume — the last 3 weeks against the 10 before among it — are graded beside it. **Overall** is the average of the two. Grades: "
         + ", ".join(f"{g} {floor}+" for floor, g in T.GRADES[:-1]) + f", {T.GRADES[-1][1]} below. Each company's page gives its rating part by part.", "",
         "| Grade | Overall | Earnings | Chart | Earnings qualify (by earnings grade) | A qualifying pattern in the year (by chart grade) |", "|---|---:|---:|---:|---:|---:|"]
    qual_c = ("qualifies_now", "qualified_earlier")
    for g in GRADE_NAMES:
        A.append(f"| {g} | {sum(1 for r in recs if gr(r, 'overall') == g)} | {sum(1 for r in recs if gr(r, 'earnings') == g)} | "
                 f"{sum(1 for r in recs if gr(r, 'chart') == g)} | {sum(1 for r in recs if gr(r, 'earnings') == g and r['earnings']['qualifies'])} | "
                 f"{sum(1 for r in recs if gr(r, 'chart') == g and r['chart_state'] in qual_c)} |")
    A.append(f"| Not rated | {len(recs) - len(rated)} | {sum(1 for r in recs if gr(r, 'earnings') == '—')} | {sum(1 for r in recs if gr(r, 'chart') == '—')} | | |")
    top = sorted(rated, key=lambda r: -sc(r, "overall"))[:40]
    A += ["", f"### 1.2 The highest rated — the first {len(top)} of {len(rated):,}", "",
          "| Company | Group | Industry | Rating (overall · earnings · chart) | Kind | Pattern | Stage | Chart | EPS, latest quarter | Sales | Earnings |",
          "|---|---|---|---|---|---|---|---|---:|---:|---|"]
    short_c = {"qualifies_now": "**qualifies now**", "qualified_earlier": "**qualified earlier**", "one_short": "one rule short", "pattern": "fails more",
               "none": "no pattern"}
    for r in top:
        p = lead(r)
        A.append(f"| {co(r)} | {r['group']} | {r['industry']} | {RT.cell(r)} | {kind_txt(r)} | {p['pattern'] if p else '—'} | {stage(p)} | "
                 f"{short_c[r['chart_state']]} | {eg(r)} | {sg(r)} | {e_status(r['earnings'])} |")
    near = sorted([r for r in recs if r.get("rating") and r["rating"]["earnings"] and sc(r, "earnings") >= T.GRADES[1][0] and not r["earnings"]["qualifies"]],
                  key=lambda r: -sc(r, "earnings"))
    A += ["", f"### 1.3 Rated {T.GRADES[1][1]} or better on earnings without passing every rule — {len(near)}", "",
          "Companies whose earnings fail a core rule and still rate highly: the rules they fail are missed narrowly, or outweighed by the rest. "
          "Each failed rule is given with what was measured.", "",
          "| Company | Group | Industry | Earnings rating | Chart rating | The earnings rules it fails, and what was measured |", "|---|---|---|---|---|---|"]
    for r in near[:60]:
        A.append(f"| {co(r)} | {r['group']} | {r['industry']} | {RT.short(r['rating']['earnings'])} | {RT.short(r['rating']['chart'])} | "
                 f"{FO.e_failed(r) or 'not judged: ' + FO.keys(r['earnings']['not_judged'])} |")
    if len(near) > 60:
        A.append(f"| … and {len(near) - 60} more (section 15) | | | | | |")
    return A + [""]


def render(record: dict) -> str:
    meta, recs = record["meta"], record["companies"]
    n = len(recs)
    X = ST.cross(recs)
    cs, es = list(CN.CHART_STATES), list(CN.EARNINGS_STATES)
    qual_c = ("qualifies_now", "qualified_earlier")
    A = ["# Technical analysis — chart patterns and earnings growth together", "",
         "The Nifty Total Market's members and the rest of the 1,250 largest listed companies by market value (the *size list*), each "
         "judged by two skills at once and on one time axis: the **ChartPattern** skill (the seven patterns of *Common chart patterns* and "
         "its rules) and the **EarningsGrowth** skill (the rules of *Earnings growth*). The patterns and the earnings verdicts are those "
         "skills' own; this report adds the connections between them. **NTM** marks an index member, **Size** the size list.", "",
         f"*As of {meta['as_of']} · {n:,} companies · patterns of the last year ({meta['since']} → {meta['as_of']}) · the latest quarter on file "
         f"for most: {meta['latest_quarter']} · every chart weekly over the same {T.SHOW_WEEKS} weeks ({meta['window_from']} → {meta['as_of']}) in "
         f"every panel · each quarter's results placed on the day NSE published them ({meta['dated']['results'] - meta['dated']['estimated']:,} of "
         f"{meta['dated']['results']:,} results inside the price history are dated from the filings; the rest are placed by estimate and marked).*", "",
         "**How to read it.** A *qualifying pattern* passes every core rule of the ChartPattern skill; a company's *earnings qualify* when "
         "every core rule of the EarningsGrowth skill passes. Each company's page shows both verdicts rule by rule, one chart with the "
         "price, the patterns and the earnings on the same weeks, and how each result and each pattern line up.", "",
         "## 1. Both verdicts, side by side", "",
         "Every company by what its chart shows (rows) and what its earnings show (columns).", "",
         "| Chart ↓ · Earnings → | " + " | ".join(CN.EARNINGS_STATES[e] for e in es) + " | All |", "|---|" + "---:|" * (len(es) + 1)]
    for c in cs:
        A.append(f"| {CN.CHART_STATES[c]} | " + " | ".join(f"**{len(X[(c, e)])}**" if c in qual_c and e == "qualifies" else str(len(X[(c, e)])) for e in es)
                 + f" | {sum(len(X[(c, e)]) for e in es)} |")
    A.append("| **All** | " + " | ".join(str(sum(len(X[(c, e)]) for c in cs)) for e in es) + f" | {n} |")
    A += ["", "*Strong latest quarter*: EPS up 25%+ (or a loss turned to profit) on sales up 20%+ on the same quarter a year earlier, "
          "the EarningsGrowth skill's own measure of a strong quarter.", ""]
    A += ratings_part(recs)
    # ---- 2 where both agree
    both = _by_recent([r for c in qual_c for r in X[(c, "qualifies")]])
    now_near = _by_recent(X[("qualifies_now", "one_short")] + X[("qualifies_now", "strong_quarter")])
    old_near = _by_recent(X[("qualified_earlier", "one_short")] + X[("qualified_earlier", "strong_quarter")])
    earn_q = sorted([r for c in ("one_short", "pattern", "none") for r in X[(c, "qualifies")]], key=lambda r: (cs.index(r["chart_state"]), r["snapshot"]["below_high"] if r["snapshot"] else 9))
    A += ["## 2. Where the two skills agree", "",
          f"### 2.1 Both qualify — {len(both)}", "", "A pattern that passes every core rule of the ChartPattern skill, on a company whose earnings "
          "pass every core rule of the EarningsGrowth skill.", ""] + both_table(both) + [
          "", f"### 2.2 A qualifying pattern now, on earnings that are strong or one rule short — {len(now_near)}", "",
          "A qualifying pattern forming now or broken out in the last month; the company's earnings either fail exactly one core rule or "
          "show a strong latest quarter. The *Earnings* column names what fails.", ""] + both_table(now_near) + [
          "", f"### 2.3 A qualifying breakout earlier in the year, on earnings that are strong or one rule short — {len(old_near)}", ""] + both_table(old_near) + [
          "", f"### 2.4 Earnings qualify; the chart does not (yet) — {len(earn_q)}", "",
          "Companies whose earnings pass every core rule but whose pattern fails a core rule, or that have no pattern. The pattern shown is "
          "the ChartPattern skill's leading one, with the rules it fails.", "",
          "| Company | Group | Industry | EPS, latest quarter | Sales | EPS a year, 3 years | ROE | Pattern | Stage | The chart rules it fails | "
          "Below 52-week high | Price trend | Price and earnings |", "|---|---|---|---:|---:|---:|---:|---|---|---|---:|---|---|"]
    for r in earn_q:
        p, e = lead(r), r["earnings"]
        A.append(f"| {co(r)} | {r['group']} | {r['industry']} | {eg(r)} | {sg(r)} | {CN.pc(e['eps_cagr'])} | {CN.pc(e['roe'], False)} | "
                 f"{p['pattern'] if p else 'none'} | {stage(p)} | {', '.join(k.replace('_', ' ') for k in p['failed_core']) if p else '—'} | "
                 f"{CN.pc(r['snapshot']['below_high'], False) if r['snapshot'] else '—'} | {r['trend']} | {CN.ALIGNMENTS[r['alignment']]} |")
    if not earn_q:
        A.append("| None | | | | | | | | | | | | |")
    # ---- 3 the stocks breaking out, 4 the stocks whose earnings qualify
    A += [""] + FO.breakouts_section(recs) + FO.qualifiers_section(recs, meta.get("market_phase"))
    # ---- 5 earnings before the advance
    bs, bq = ST.breakout_study(recs), ST.breakout_study(recs, True)
    nq = ST.next_quarter(recs)
    A += ["## 5. Connection: the earnings before the advance", "",
          "*Earnings growth*: \"Large percentage earnings increase per share each winner reported in the latest quarter or the 2 before its "
          "major price advance … three out of 4 showed more than 70% earnings increase in the latest quarter before they took off.\"", "",
          f"Every breakout the ChartPattern skill found in the year, by the EPS growth of the latest quarter **known on the day of the "
          "breakout** — results announced later are not used — and what the price did afterwards. The skill found "
          f"{bs['patterns']:,} patterns that broke out; the same weeks are often read as several patterns (a cup and a double bottom breaking out "
          f"the same day), so breakouts of one stock within {T.SAME_BREAKOUT_SESSIONS} sessions of each other are counted once, by the pattern "
          f"that passes most rules: {bs['all']['n'] + bs['left_out']:,} breakouts, most of which fail one or more of the skill's core rules. "
          f"{bs['left_out']:,} are left out because a results date around them is estimated, leaving {bs['all']['n']:,}.", "",
          "**All breakouts of the year**", ""] + outcome_table(bs["by_grade"] + [bs["all"]], "EPS growth known at the breakout") + [
          ""] + outcome_table(bs["by_strength"] + bs["by_trend"], "Earnings known at the breakout") + [
          "", f"**Qualifying breakouts only** — the {bq['all']['n']} that pass every core rule of the ChartPattern skill", ""] + outcome_table(
              bq["by_strength"] + [bq["all"]], "Earnings known at the breakout") + [
          "", "† fewer than 20 cases: too few to read much into. *Best close since* is the highest close after the breakout against the pivot; "
          "breakouts are of different ages (the last column), so a row of recent breakouts has had less time to rise or fall.", "",
          reading_3(bs, bq), "",
          "**\"Those that did not show the earnings increase did so in the very next quarter.\"** Of the breakouts that came on EPS growth under "
          f"25% and have had a result since, {nq['weak_with_next']:,}: the next quarter's EPS was up 25%+ in {nq['next_25']:,} "
          f"({CN.pc(nq['next_25'] / nq['weak_with_next'], False) if nq['weak_with_next'] else '—'}).", ""] + outcome_table(nq["rows"], "The next result after the breakout")
    # ---- 6 results as the trigger
    tg, rx = ST.trigger_study(recs), ST.reaction_study(recs)
    A += ["", "## 6. Connection: results as the trigger", "",
          f"**Breakouts on the results.** {tg['on_results']:,} of {tg['breakouts']:,} breakouts ({CN.pc(tg['share'], False)}) came within "
          f"{T.ON_RESULTS_SESSIONS} sessions of a results announcement. {CN.pc(tg['chance'], False)} of all trading sessions lie that close to one, "
          f"so chance alone would give that share. Of the {tg['qualifying']} qualifying breakouts, {tg['qualifying_on']} came on the results.", ""
          ] + outcome_table(tg["rows"], "The breakout came") + ["", reading_4(tg),
          "", "**The price on the day of the results**, by the EPS growth they showed. The first session that could trade on each result: its "
          "move less the Nifty 500's, the share of results on which the stock beat the market that session, the volume against the 50-session "
          "average, and the stock's move less the market's over the month before and the month and quarter after.", "",
          "| EPS on a year earlier | Results | Median move that session, vs the market | Beat the market that session | Median volume vs normal | "
          "Median month before | Median month after | Median quarter after |", "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for x in rx:
        A.append(f"| {x['label']}{' †' if x['small'] else ''} | {x['n']:,} | {CN.pc(x['move'])} | {CN.pc(x['up'], False)} | "
                 + (f"{x['volume']:.2f}x" if x["volume"] else "—") + f" | {CN.pc(x['before'])} | {CN.pc(x['after_20'])} | {CN.pc(x['after_60'])} |")
    # ---- 7 loose to tight
    lt = ST.loose_tight(recs)
    A += ["", "## 7. Connection: from loose to tight (§9)", "",
          "*Common chart patterns* §9: \"the pattern can tighten later, tight bases, with less volume at the base and improving relative price "
          "strength should be looked for. The drastic increase in earnings is one of the indicators of such a change from loose to tight "
          "patterns.\" The ChartPattern skill could not measure this rule (it reads prices only); here it is measured: a *drastic increase* is "
          "EPS up 40%+ on a year earlier (or a loss turned to profit) in the latest quarter known at the base's end.", "",
          "Each base counted once (as in section 5; a base still forming is judged on the earnings known today).", "",
          "| At the base's end | Bases | Tight (the tight-weeks rule passes) | Wide and loose (§9's 40% and 6 months) | Median depth | "
          "Pass every core rule |", "|---|---:|---:|---:|---:|---:|"]
    for x in lt:
        A.append(f"| {x['label']} | {x['n']:,} | {CN.pc(x['tight'], False)} | {CN.pc(x['wide_loose'], False)} | {CN.pc(x['depth'], False)} | {CN.pc(x['qualify'], False)} |")
    A += ["", reading_5(lt)]
    forming_d = sorted([(r, p) for r in recs for p in r["patterns"] if p["stage"] == "forming" and p["link"]["loose_to_tight"]
                        and len(p["failed_core"]) <= 1], key=lambda x: (len(x[1]["failed_core"]), x[1].get("to_pivot", 9)))
    A += ["", f"**Forming now, tight, on a drastic increase in earnings, and at most one core rule short** ({len(forming_d)}):", ""]
    if forming_d:
        A += ["| Company | Group | Pattern | Pivot | Pivot above last close | EPS known | Sales | The chart rule it fails | Earnings |", "|---|---|---|---:|---:|---:|---:|---|---|"]
        for r, p in forming_d:
            v = p["link"]["at_end"]
            A.append(f"| {co(r)} | {r['group']} | {p['pattern']} | ₹{p['pivot']:,.2f} | {CN.pc(p.get('to_pivot'), False)} | "
                     f"{CN.gtxt(v['eps_growth'], v['eps_kind'])} | {CN.gtxt(v['sales_growth'], v['sales_kind'])} | "
                     f"{', '.join(k.replace('_', ' ') for k in p['failed_core']) or '— (qualifies)'} | {e_status(r['earnings'])} |")
    else:
        A += ["None."]
    # ---- 8 hold or sell
    hs = [(r, p) for r in recs for p in [next((p for p in sorted(r["patterns"], key=lambda p: p["breakout_date"] or "", reverse=True) if p.get("hold_or_sell")), None)] if p]
    hold = [x for x in hs if x[1]["hold_or_sell"] == "hold"]
    A += ["", "## 8. Connection: hold or sell", "",
          "*Common chart patterns* §11: \"Time to sell is when the stock has advanced rapidly, is extended materially from its base and is "
          "showing high relative price strength.\" *Earnings growth*: \"If both sales and earnings growth have accelerated for the last 3 "
          "quarters you should not get impatient and sell, hold on.\" "
          f"{len(hs)} companies carry §11's sell signal on a breakout of the year (20%+ above the pivot, the RS line at its 52-week high); "
          f"for {len(hold)} of them the earnings say hold on.", ""]
    if hs:
        A += ["| Company | Group | Pattern | Breakout | Qualifies | Last close vs pivot | EPS, latest quarter | Sales | Earnings | Together |", "|---|---|---|---|---|---:|---:|---:|---|---|"]
    for r, p in sorted(hs, key=lambda x: (x[1]["hold_or_sell"] != "hold", -x[1]["outcome"]["now_vs_pivot"])):
        word = {"hold": "**hold on** — sales and earnings accelerating 3 quarters", "sell": "§11: time to sell",
                "sell, earnings decelerating": "**§11: time to sell — and 2 quarters of earnings deceleration**"}[p["hold_or_sell"]]
        A.append(f"| {co(r)} | {r['group']} | {p['pattern']} | {p['breakout_date']} | {'yes' if p['qualifies'] else 'no'} | {CN.pc(p['outcome']['now_vs_pivot'])} | "
                 f"{eg(r)} | {sg(r)} | {e_status(r['earnings'])} | {word} |")
    # ---- 9 warnings under a qualifying pattern
    qs = [r for r in recs if r["chart_state"] in qual_c]
    dec2 = [r for r in qs if "decelerating" in r["earnings"]["failed_core"]]
    dec1 = [r for r in qs if r["earnings"]["one_quarter_decel"]]
    short = [r for r in qs if (r.get("today") or {}).get("sales_short")]
    A += ["", "## 9. Connection: earnings warnings under a qualifying pattern", "",
          f"Of the {len(qs)} companies with a qualifying pattern in the year:", "",
          f"- **Two quarters of major earnings deceleration** (\"can be trouble for the stock\") — {len(dec2)}: " + (", ".join(link(r["symbol"]) for r in dec2) or "none") + ".",
          f"- **One quarter of major deceleration** (\"wait for 2 quarters\") — {len(dec1)}: " + (", ".join(link(r["symbol"]) for r in dec1) or "none") + ".",
          f"- **Earnings without sales** — EPS up 25%+ but sales up under 20% (\"insist on sales growth and also earnings growth\"; the document's "
          f"Waste Management) — {len(short)}: " + (", ".join(link(r["symbol"]) for r in short) or "none") + ".",
          f"- **Annual growth dropped from its earlier rate** (\"if the growth rates drop from the earlier rates that is a red flag\": 25%+ a year, "
          f"then half of it or less) — {sum(1 for r in qs if r['earnings']['growth_slowing'])}: "
          + (", ".join(link(r["symbol"]) for r in qs if r["earnings"]["growth_slowing"]) or "none") + ".",
          f"- **A cyclical with the first hint of an earnings slowdown** (\"rallies in cyclical stocks … falter on the first hint of … earnings "
          f"slowdown\") — {sum(1 for r in qs if r['earnings']['cyclical_slowdown'])}: "
          + (", ".join(link(r["symbol"]) for r in qs if r["earnings"]["cyclical_slowdown"]) or "none") + "."]
    # ---- 10 newer stocks
    ys = ST.young_study(recs)
    A += ["", "## 10. Connection: newer stocks and their earnings (§12)", "",
          "*Common chart patterns* §12: \"Young growth stocks tend to enjoy fastest earnings between 5-10 years in business.\" By the years "
          "since each company's NSE listing (the nearest measure on file of its years in business):", "",
          "| Listed | Companies | Median EPS growth, latest quarter | Median EPS growth a year, 3 years | Strong latest quarter | Earnings qualify | "
          "A qualifying pattern in the year |", "|---|---:|---:|---:|---:|---:|---:|"]
    for x in ys:
        A.append(f"| {x['label']}{' †' if x['small'] else ''} | {x['n']} | {CN.pc(x['eps'])} | {CN.pc(x['cagr'])} | {CN.pc(x['strong'], False)} | "
                 f"{CN.pc(x['qualify'], False)} | {CN.pc(x['pattern'], False)} |")
    A += ["", reading_8(ys)]
    # ---- 11 the market cycle and the kinds of stock, 12 the P/E a move begins from
    A += [""] + CY.cycle_section(recs, meta, 11) + CY.pe_section(recs, 12)
    # ---- 13 trend against trend
    al = ST.alignments(recs)
    ahead = sorted([r for r in recs if r["alignment"] == "earnings_ahead" and r["earnings_state"] in ("qualifies", "one_short")],
                   key=lambda r: (es.index(r["earnings_state"]), r["snapshot"]["below_high"] if r["snapshot"] else 9))
    price_first = _by_recent([r for r in recs if r["alignment"] == "price_ahead" and r["chart_state"] in qual_c])
    A += ["## 13. The price trend and the earnings trend", "",
          "Each stock's own trend on the last day (*uptrend*: the close above its 30-week average and that average rising — as the ChartPattern "
          "skill reads the market's phase) beside its latest quarter (*strong*: EPS up 25%+ on sales up 20%+).", "",
          "| | Companies | |", "|---|---:|---|",
          f"| {CN.ALIGNMENTS['both']} | {al['both']} | a strong quarter, and the price in an uptrend: the price confirms the earnings |",
          f"| {CN.ALIGNMENTS['earnings_ahead']} | {al['earnings_ahead']} | a strong quarter the price trend does not show: where a base may be forming |",
          f"| {CN.ALIGNMENTS['price_ahead']} | {al['price_ahead']} | an uptrend without a strong latest quarter behind it |",
          f"| {CN.ALIGNMENTS['neither']} | {al['neither']} | |",
          f"| {CN.ALIGNMENTS['unknown']} | {al['unknown']} | no results, or under 35 weeks of prices |", "",
          f"**Earnings ahead of the price, with earnings that qualify or are one rule short** ({len(ahead)}) — the earnings are there; the chart is "
          "not yet:", "",
          "| Company | Group | Industry | EPS, latest quarter | Sales | Earnings | Price trend | Below 52-week high | Pattern | Stage |", "|---|---|---|---:|---:|---|---|---:|---|---|"]
    for r in ahead[:60]:
        p = lead(r)
        A.append(f"| {co(r)} | {r['group']} | {r['industry']} | {eg(r)} | {sg(r)} | {e_status(r['earnings'])} | {r['trend']} | "
                 f"{CN.pc(r['snapshot']['below_high'], False) if r['snapshot'] else '—'} | {p['pattern'] if p else 'none'} | {stage(p)} |")
    if len(ahead) > 60:
        A.append(f"| … and {len(ahead) - 60} more (section 15) | | | | | | | | | |")
    A += ["", f"**Price ahead of the earnings, under a qualifying pattern** ({len(price_first)}) — the chart qualifies; the latest quarter is not strong:", "",
          ] + (["| Company | Group | Pattern | Stage | Last close vs pivot | EPS, latest quarter | Sales | Earnings |", "|---|---|---|---|---:|---:|---:|---|"]
               if price_first else ["None."])
    for r in price_first:
        p = lead(r)
        A.append(f"| {co(r)} | {r['group']} | {p['pattern']} | {stage(p)} | {vs_pivot(p)} | {eg(r)} | {sg(r)} | {e_status(r['earnings'])} |")
    # ---- 14 method
    A += ["", "## 14. How the connections are read", "",
          "Every rule of the two skills is in their own `HOW_THE_SKILL_WORKS.md`; what this skill adds is in "
          "`Skills/TechnicalSkills/TechnicalAnalysis/HOW_THE_SKILL_WORKS.md`. In short:", "", "| Connection | Measured as |", "|---|---|"]
    A += [f"| {a} | {b} |" for a, b in METHOD]
    # ---- 15 every company
    A += ["", "## 15. Every company", "",
          "| Company | Group | Rating (overall · earnings · chart) | Kind | Pattern | Stage | Chart | EPS, latest quarter | Sales | P/E | Earnings | Price trend | "
          "Price and earnings |", "|---|---|---|---|---|---|---|---:|---:|---:|---|---|---|"]
    short_c = {"qualifies_now": "**qualifies now**", "qualified_earlier": "**qualified earlier**", "one_short": "one rule short", "pattern": "fails more", "none": "no pattern"}
    for r in sorted(recs, key=lambda r: r["symbol"]):
        p = lead(r)
        A.append(f"| {co(r)} | {r['group']} | {RT.cell(r)} | {kind_txt(r)} | {p['pattern'] if p else '—'} | {stage(p)} | {short_c[r['chart_state']]} | {eg(r)} | {sg(r)} | "
                 f"{pe_txt(r['earnings']['pe'])} | {e_status(r['earnings'])} | {r['trend']} | {CN.ALIGNMENTS[r['alignment']]} |")
    A += ["", "*Sources: the exchanges' daily price and volume files and NSE's index files (`PriceVolume/`); the companies' reported results "
          "(`QuarterlyResults/`, `ProfitStatement/`, `BalanceSheet/`); NSE's corporate-announcement and board-meeting feeds for the day and time "
          "each result was published (`QuarterlyResults/fetch_result_dates.py`).*", ""]
    return "\n".join(A)


METHOD = [
    ("One time frame, one window", f"Every panel of a chart is weekly and shows the same {T.SHOW_WEEKS} weeks. A quarter's results sit at the week "
     "of the first session that could trade on them"),
    ("When a result was announced", "NSE's corporate-announcements feed (the filing that names the quarter's financial results) and its "
     "board-meetings feed (the board meeting called for the results, and the outcome filed that day). Published before the 15:30 close: that "
     "session; after it: the next. A quarter with no filing on file is placed by the company's usual gap after a quarter's end and marked "
     "*estimated*; no price reaction is measured for it"),
    ("The earnings known on a day", "The EarningsGrowth skill's own quarterly rules, run on only the quarters announced by that day (on the "
     "figures as the source gives them today)"),
    ("§1 Earnings before the advance", "For each breakout: the latest quarter known at the breakout — its EPS growth against the document's 25%, 40% "
     "and 70% — and the first result after it"),
    ("Results as the trigger", f"A breakout within {T.ON_RESULTS_SESSIONS} sessions of a results announcement is *on the results*. The price's move on "
     "each result is the first tradable session's close against the close before, less the Nifty 500's"),
    ("§9 The drastic increase in earnings (loose to tight)", "At a base's end: EPS up 40%+ on a year earlier, or a loss turned to profit, in the "
     "latest quarter known — beside the ChartPattern skill's tight-weeks rule (Skill: 40%, the EarningsGrowth skill's figure for the biggest moves)"),
    ("§11 time to sell × hold on", "The ChartPattern skill's §11 signal on a breakout (20%+ above the pivot with the RS line at a 52-week high) "
     "beside the EarningsGrowth skill's *hold on* (sales and EPS growth each higher in each of the last 3 quarters)"),
    ("Warnings under a pattern", "The EarningsGrowth skill's two quarters of major deceleration; EPS up 25%+ with sales up under 20%"),
    ("§12 Young growth stocks", "Years since the NSE listing (5–10: young) against the latest EPS growth and the 3-year rate"),
    ("Price trend and earnings trend", "Uptrend: the close above the 30-week (150-session) average, and that average higher than 5 weeks before; "
     "strong quarter: EPS up 25%+ on sales up 20%+"),
    ("The market cycle; growth, cyclical and turnaround stocks", "The EarningsGrowth skill's reading: the Nifty 500's bear markets (20%+ falls) and "
     "10%+ falls; a cyclical by its industry, a turnaround by a loss turned to profit, a growth stock by EPS compounding 25%+ with neither. Here: "
     "each stock's change from the market's last low, and the year's breakouts by kind"),
    ("A cyclical's rally and the first hint of a slowdown", "A cyclical in an uptrend, or above the pivot of a breakout of the year, whose latest "
     "quarter's EPS is down on a year earlier or whose EPS growth is below both the quarter before's and the average of the three before"),
    ("The P/E a move begins from", "The breakout day's close ÷ the EPS of the four quarters known that day, exceptional items out (the "
     "EarningsGrowth skill's four-quarter EPS on the quarters announced by then); beside it the P/E today. Shown against the document's 25–50 and "
     "60–115; no rule reads it"),
    ("Ratings", "A score from 0 to 100 and a grade for the earnings, the chart and overall (their average). Each measure of the two skills is "
     "read off a line through the documents' own figures where they give them (a quarter's EPS: 25% → 60, 40% → 80, 70% → 100; the 3-year "
     "rate: 25% → 65, 36% → 85, 50% → 100; return on equity: 17% → 65, 25% → 85, 50% → 100) and this skill's where they do not; all are in "
     "`settings.py`. Pass and fail are unchanged"),
    ("Annual growth slowing", "The EarningsGrowth skill's core rule: EPS compounding 25%+ over the two years before the latest, then half that "
     "rate or less and under 25%. Judged on the annual figures as they stand today, not as of each day"),
]


# ---------------------------------------------------------------- run

def write_csv(path: Path, recs: list[dict]) -> None:
    cols = ["symbol", "company", "group", "rank", "industry", "chart_state", "earnings_state", "alignment", "price_trend", "pattern", "stage",
            "pattern_qualifies", "breakout_date", "pivot", "last_vs_pivot", "chart_failed_core", "latest_quarter", "eps_growth", "sales_growth",
            "eps_cagr_3y", "roe", "earnings_qualify", "earnings_failed_core", "breakout_on_results", "sessions_results_to_breakout",
            "eps_growth_known_then", "drastic_earnings", "hold_or_sell", "results_dated", "results_estimated", "next_results", "next_results_expected",
            "kind", "young", "growth_slowing", "cyclical_slowdown", "pe", "pe_year_ago", "pe_at_breakout", "since_market_low",
            "rating", "rating_grade", "earnings_rating", "earnings_grade", "chart_rating", "chart_grade", "volume_3_weeks_vs_10_before"]
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(cols)
        for r in sorted(recs, key=lambda r: r["symbol"]):
            p, e = lead(r), r["earnings"]
            L = p["link"] if p else {}
            v = L.get("at_end") or {}
            inside = [x for x in r["results"] if x["session"] is not None and x["session"] >= 0]
            f = lambda x: "" if x is None else round(x, 4)                                      # noqa: E731
            w.writerow([r["symbol"], r["company"], r["group"], r["rank"] or "", r["industry"], r["chart_state"], r["earnings_state"], r["alignment"],
                        r["trend"], p["pattern"] if p else "", p["stage"] if p else "", p["qualifies"] if p else "", p["breakout_date"] if p else "",
                        p["pivot"] if p else "", "" if not p or p["stage"] != "breakout" else f(p["outcome"]["now_vs_pivot"]),
                        " ".join(p["failed_core"]) if p else "", e["latest"] or "", f(e["eps_growth"]), f(e["sales_growth"]), f(e["eps_cagr"]), f(e["roe"]),
                        e["qualifies"], " ".join(e["failed_core"]), L.get("on_results", ""), "" if L.get("sessions_since_results") is None else L["sessions_since_results"],
                        f(v.get("eps_growth")), "" if L.get("drastic") is None else L["drastic"], r["hold_or_sell"] or "",
                        sum(1 for x in inside if x["how"] != RS.ESTIMATED), sum(1 for x in inside if x["how"] == RS.ESTIMATED),
                        (r["next_results"] or {}).get("quarter", ""), (r["next_results"] or {}).get("expected", ""),
                        e["kind"], "" if e["young"] is None else e["young"], e["growth_slowing"], e["cyclical_slowdown"], f(e["pe"]), f(e["pe_year_ago"]),
                        f(L.get("pe")) if p and p["stage"] == "breakout" else "", f(r.get("since_market_low"))]
                       + [x for k in ("overall", "earnings", "chart") for x in (
                           "" if not r["rating"][k] or r["rating"][k]["score"] is None else round(r["rating"][k]["score"], 1),
                           "" if not r["rating"][k] or r["rating"][k]["score"] is None else r["rating"][k]["grade"])]
                       + [f((r.get("recent_volume") or {}).get("vs_before"))])


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--as-of", dest="as_of", default=None)
    ap.add_argument("--only", default="")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--out", default=None)
    ap.add_argument("--no-charts", action="store_true")
    args = ap.parse_args()
    out = Path(args.out) if args.out else OUT
    (out / "companies").mkdir(parents=True, exist_ok=True)
    (out / "charts").mkdir(parents=True, exist_ok=True)
    load()
    with CP:
        as_of = args.as_of or max(CP.MK.Market())
        members = CP.D.members()
        since = (dt.date.fromisoformat(as_of) - dt.timedelta(days=CP.K.ANALYSIS_DAYS)).isoformat()
    prepare(dt.date.fromisoformat(as_of) if args.as_of else dt.date.today())
    members = [m for m in members if m["symbol"] in _EARN]
    if args.only:
        want = {s.strip().upper() for s in args.only.split(",")}
        members = [m for m in members if m["symbol"] in want]
    jobs = [(m, as_of, since, str(out), not args.no_charts) for m in members]
    recs = []
    with cf.ProcessPoolExecutor(max_workers=max(1, args.workers), mp_context=mp.get_context("fork")) as ex:
        for i, r in enumerate(ex.map(run_one, jobs, chunksize=4), 1):
            recs.append(r)
            if i % 100 == 0:
                print(f"[technical-analysis] {i}/{len(jobs)}", file=sys.stderr, flush=True)
    prior = out / LATEST
    if args.only and prior.exists():
        with gzip.open(prior, "rt", encoding="utf-8") as fh:
            old = json.load(fh)
        if old.get("meta", {}).get("as_of") == as_of:
            redone = {r["symbol"] for r in recs}
            recs = [c for c in old["companies"] if c["symbol"] not in redone] + recs
        else:
            print(f"[technical-analysis] the last full run is as of {old.get('meta', {}).get('as_of')}, not {as_of}: the report written now "
                  "covers only these companies", file=sys.stderr)
    recs.sort(key=lambda r: r["symbol"])
    from collections import Counter                                # noqa: PLC0415
    latest_q = Counter(r["earnings"]["latest"] for r in recs if r["earnings"]["latest"]).most_common(1)
    window_from = ""                       # the first week of the window, read off the longest price history
    with CP:
        phase = CP.S._MKT.phase(as_of)
        for r in recs:
            if r["price_history"]:
                w = CP.D.load(r["symbol"], as_of).w_dates
                if len(w) >= T.SHOW_WEEKS:
                    window_from = w[len(w) - T.SHOW_WEEKS]
                    break
    record = {"meta": {"as_of": as_of, "since": since, "companies": len(recs), "run_at": dt.datetime.now().isoformat(timespec="seconds"),
                       "latest_quarter": latest_q[0][0] if latest_q else "", "window_from": window_from, "dated": ST.dated(recs), "market_phase": phase, "market_cycle": _CYCLE},
              "companies": recs}
    with gzip.open(out / LATEST, "wt", encoding="utf-8") as fh:
        json.dump(record, fh, default=str, ensure_ascii=False)
    write_csv(out / "_technical.csv", recs)
    md = render(record)
    (out / REPORT).write_text(md)
    X = ST.cross(recs)
    print(f"wrote {out / REPORT} ({len(md.splitlines())} lines); {len(recs)} companies; "
          f"{sum(len(X[(c, 'qualifies')]) for c in ('qualifies_now', 'qualified_earlier'))} qualify on both")


if __name__ == "__main__":
    main()
