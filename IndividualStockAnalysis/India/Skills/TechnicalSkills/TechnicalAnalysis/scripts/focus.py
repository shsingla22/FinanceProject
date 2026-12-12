"""
focus.py — the report's two closer looks, each one skill's finds read by the other skill:

  breaking out   the stocks the ChartPattern skill finds breaking out now or broken out in the last month, with the
                 EarningsGrowth skill's judgment of each (section 3 of the report)
  qualifiers     the stocks whose earnings pass every core rule of the EarningsGrowth skill, with the ChartPattern
                 skill's reading of each chart: where the price is, the base forming, the breakouts, the volume,
                 and what a breakout will take (section 4)

Everything is read from the companies' records (analyse.py's); nothing is judged again here.
"""
from __future__ import annotations

from collections import Counter

import connect as CN
import rating as RT
import settings as T
import studies as ST
from rows import co, eg, kind_txt, notes, pe_pair, pe_txt, sg
from skills import EG
from skills import CP

# the EarningsGrowth skill's core rules: a short name for a table, and what each asks
E_RULES = {
    "fresh": ("stale results", "the latest quarter on file is out of date"),
    "eps_latest": ("EPS growth", "EPS up 25%+ on the same quarter a year earlier (or a loss turned to profit)"),
    "excl_one_offs": ("one-offs", "the same growth with exceptional items taken out"),
    "operations": ("operating profit", "operating profit higher than a year earlier"),
    "margin_steady": ("margin", "an operating margin not lower than a year earlier"),
    "pat_vs_sales": ("profit vs sales", "profit after tax growing at least as fast as sales"),
    "sales_growth": ("sales growth", "sales up 20%+"),
    "decelerating": ("deceleration", "no two quarters of major earnings deceleration"),
    "group": ("industry group", "at least one other company of the industry with strong earnings"),
    "eps_each_year": ("EPS each year", "EPS higher in each of the last 3 years"),
    "annual_growth": ("3-year growth", "EPS compounding 25%+ a year over 3 years"),
    "roe": ("ROE", "return on equity of 17%+"),
    "growth_slowing": ("growth slowing", "the latest year's EPS growth not half (or less) of an earlier rate of 25%+"),
}
SHORT = ("passes every core chart rule", "one core chart rule short", "two short", "three or more short")
TREND = {"uptrend": "in an uptrend (above its rising 30-week average)", "downtrend": "in a downtrend (below its falling 30-week average)",
         "sideways": "moving sideways (neither above a rising 30-week average nor below a falling one)",
         "too little history": "too newly listed for a 30-week average"}


def e_rule(k: str) -> str:
    return E_RULES.get(k, (k.replace("_", " "),))[0]


def keys(ks: list[str]) -> str:
    return ", ".join(k.replace("_", " ") for k in ks)


def plural(n: int, word: str) -> str:
    return f"{n} {word}{'' if n == 1 else 's'}"


def check(checks: list[dict], key: str) -> dict | None:
    return next((c for c in checks if c["key"] == key), None)


def shares(x: float) -> str:
    return f"{x:,.0f}"


# ---------------------------------------------------------------- which stocks

def recent_breakout(r: dict) -> dict | None:
    """The company's breakout of the last month (the ChartPattern skill's own span for a *recent* breakout). Where
    the month holds several — one base read as several patterns, or two bases — the company is listed under the one
    that passes most core rules, then the newest."""
    month = [p for p in r["patterns"] if p["stage"] == "breakout" and p["outcome"]["sessions_since"] <= CP.K.RECENT_BREAKOUT_SESSIONS]
    return min(month, key=lambda p: (not p["qualifies"], len(p["failed_core"]), p["outcome"]["sessions_since"])) if month else None


def breaking_out(recs: list[dict]) -> list[tuple[dict, dict]]:
    """(company, breakout) for every company with a breakout in the last month, the newest breakouts first."""
    out = [(r, p) for r in recs for p in [recent_breakout(r)] if p is not None]
    return sorted(out, key=lambda x: (x[1]["outcome"]["sessions_since"], x[0]["symbol"]))


def is_now(p: dict) -> bool:
    """Breaking out now: the breakout came within the last week of sessions."""
    return p["stage"] == "breakout" and p["outcome"]["sessions_since"] <= T.BREAKING_OUT_SESSIONS


def short_by(p: dict) -> int:
    """The row of SHORT a breakout belongs to: how many core chart rules it fails (3 = three or more)."""
    return min(len(p["failed_core"]), 3)


def qualifiers(recs: list[dict], state: str = "qualifies") -> list[dict]:
    """The companies whose earnings qualify (or, with `state` "one_short", are one core rule short), those nearest a
    breakout first: breaking out now, then a base forming (the nearest to its pivot first), then a breakout earlier
    in the month, then the rest by distance from the high."""
    def key(r):
        f, bo = forming(r), recent_breakout(r)
        if bo is not None and is_now(bo):
            return (0, bo["outcome"]["sessions_since"], r["symbol"])
        if f is not None:
            return (1, f.get("to_pivot") if f.get("to_pivot") is not None else 9, r["symbol"])
        if bo is not None:
            return (2, bo["outcome"]["sessions_since"], r["symbol"])
        return (3, r["snapshot"]["below_high"] if r["snapshot"] else 9, r["symbol"])
    return sorted([r for r in recs if r["earnings_state"] == state], key=key)


def forming(r: dict) -> dict | None:
    """The base forming now, as the pattern that passes most core rules (studies.events)."""
    return next((p for p in ST.events(r) if p["stage"] == "forming"), None)


def year_breakouts(r: dict) -> list[dict]:
    """The year's breakouts, each base once, the newest first."""
    return sorted([p for p in ST.events(r) if p["stage"] == "breakout"], key=lambda p: p["outcome"]["sessions_since"])


# ---------------------------------------------------------------- the earnings of one company, in words

def e_verdict(r: dict) -> str:
    e = r["earnings"]
    if not e["latest"]:
        return "no results on file"
    if e["qualifies"]:
        return "qualify — every core rule passes"
    n = len(e["failed_core"])
    if n == 0:
        return "not judged — " + keys(e["not_judged"]) + " cannot be measured"
    return "one core rule short" if n == 1 else f"fail {n} core rules"


def e_failed(r: dict, measured: bool = True) -> str:
    """The core earnings rules that fail — by their short names, each with what was measured."""
    e, cks = r["earnings"], r.get("earnings_checks") or []
    out = []
    for k in e["failed_core"]:
        c = check(cks, k)
        out.append(f"{e_rule(k)}: {c['measured']}" if measured and c else e_rule(k))
    return "; ".join(out)


def quarters_line(r: dict) -> str:
    """The last four quarters' growth as the EarningsGrowth skill measured it, and what it makes of the trend."""
    e, c = r["earnings"], check(r.get("earnings_checks") or [], "both_accelerating")
    if c and c["result"] != "n/a":
        s = c["measured"]
    else:
        rec = (r.get("today") or {}).get("recent") or []
        s = "EPS " + " → ".join(f"{q} {CN.gtxt(g, k)}" for q, g, k in rec) if rec else ""
    tag = ("sales and earnings growth both accelerating for 3 quarters" if e["hold"] else
           "two quarters of major earnings deceleration" if "decelerating" in e["failed_core"] else
           "one quarter of major deceleration" if e["one_quarter_decel"] else
           "the latest quarter's EPS growth above the three before it (accelerating)" if e["accelerating"] else "")
    return s + (f" — {tag}" if s and tag else tag)


def years_words(r: dict) -> str:
    """The 3-year EPS growth rate; where there is none (a loss three years ago), what the skill measured instead."""
    e = r["earnings"]
    if e["eps_cagr"] is not None:
        return f"EPS {CN.pc(e['eps_cagr'])} a year over 3 years"
    c = check(r.get("earnings_checks") or [], "annual_growth")
    return f"no 3-year EPS growth rate ({c['measured']})" if c else "no 3-year EPS growth rate"


def kind_line(r: dict) -> str:
    """The kind of stock and the P/E — the document's market-cycle and P/E passages — in one bullet point."""
    e = r["earnings"]
    k = {"growth": "a growth stock" + (f", young (listed {e['listed']})" if e["young"] else ""),
         "cyclical": f"a cyclical ({r['industry']})" + (f" — **with the first hint of an earnings slowdown**: {e['slowdown_hint']}" if e["cyclical_slowdown"] else
                                                        ", with no hint of an earnings slowdown in the latest quarter"),
         "turnaround": f"a turnaround ({e['turnaround']})",
         "other": "neither a growth stock nor a cyclical or turnaround"}[e["kind"]]
    if e["pe"] is None:
        p = f"no P/E ({e['pe_why'] or 'no price or EPS on file'})"
    else:
        b0, b1 = EG.K.PE_BEGIN
        where = {f"under {b0}": f"under the {b0}–{b1} at which most of the biggest winners began", f"{b0}–{b1}": f"in the {b0}–{b1} at which most of the "
                 "biggest winners began", f"over {EG.K.PE_EXPANDED[1]}": f"above the {EG.K.PE_EXPANDED[0]}–{EG.K.PE_EXPANDED[1]} the winners' P/Es expanded to",
                 f"{EG.K.PE_EXPANDED[0]}–{EG.K.PE_EXPANDED[1]}": "in the range the winners' P/Es expanded to"}.get(e["pe_band"], f"above the {b0}–{b1} at "
                                                                                                                  "which most of the biggest winners began")
        p = f"P/E {pe_txt(e['pe'])}, {where}" + (f"; a year ago {pe_txt(e['pe_year_ago'])}" if e["pe_year_ago"] is not None else "")
        if e["pe_lowest_in_group"]:
            p += f"; **the lowest P/E of its industry** ({e['pe_group_n']} companies, median {pe_txt(e['pe_group_median'])}) — low for a reason"
        if e["pe_low_justified"]:
            p += "; **a lower P/E that the decelerating earnings explain**"
    return f"- **Kind and P/E (shown, not judged):** {k}; {p}."


def earnings_lines(r: dict) -> list[str]:
    """The EarningsGrowth skill's judgment of one company, as the bullet points of a write-up."""
    e = r["earnings"]
    if not e["latest"]:
        return ["- **Earnings:** no quarterly results on file."]
    sales = "revenue" if e["lender"] else "sales"
    margin = (f"; operating margin {e['opm']:.0f}% against {e['opm_year_ago']:.0f}% a year earlier"
              if e["opm"] is not None and e["opm_year_ago"] is not None else "")
    A = [f"- **Earnings: {e_verdict(r)}.** {e['latest']}: EPS {eg(r)}, {sales} {sg(r)} on the same quarter a year earlier{margin}; "
         f"{years_words(r)}; return on equity {CN.pc(e['roe'], False)}; "
         f"{e['strengtheners']} of the {e['strengtheners_judged']} strengthening rules pass."]
    q = quarters_line(r)
    if q:
        A.append(f"- **The last four quarters:** {q}.")
    if e["failed_core"]:
        A.append(f"- **What fails:** {e_failed(r)}.")
    A.append(kind_line(r))
    return A


def at_breakout(r: dict, p: dict) -> str:
    """The earnings known on the day of the breakout, how long after the results it came, and the next results."""
    L, v = p["link"], p["link"]["at_end"]
    if v and v.get("judged"):
        s = (f"the latest quarter known that day was {v['latest']} (EPS {CN.gtxt(v['eps_growth'], v['eps_kind'])}, sales "
             f"{CN.gtxt(v['sales_growth'], v['sales_kind'])})")
        n = L["sessions_since_results"]
        if n is not None:
            s += (f"; the breakout came {plural(n, 'session')} after those results" + (" — **on the results**" if L["on_results"] else "")
                  + (" (the results date is an estimate)" if L["estimated"] else ""))
        if L.get("pe") is not None:
            s += f"; the P/E that day was {pe_txt(L['pe'])}"
    else:
        s = "no quarter with a year-earlier quarter was on file that day"
    nx = L.get("next_result")
    if nx:
        s += f"; since then {nx['quarter']} has been reported: EPS {CN.gtxt(nx['eps_growth'], nx['eps_kind'])}"
    due = r.get("next_results")
    if due:
        s += f". Next results: {due['quarter']}, " + ("already due by" if due["overdue"] else "expected about") + f" {due['expected']}"
    return f"- **At the breakout:** {s}."


def chart_verdict(p: dict) -> str:
    n = len(p["failed_core"])
    return "passes every core chart rule" if p["qualifies"] else f"fails {plural(n, 'core chart rule')}: {keys(p['failed_core'])}"


def reading(r: dict, p: dict) -> str:
    """One line on a breakout and the earnings behind it."""
    e, es, n = r["earnings"], r["earnings_state"], len(p["failed_core"])
    chart = "the breakout passes every core chart rule" if p["qualifies"] else f"the breakout is {plural(n, 'core chart rule')} short"
    s = {"qualifies": "Chart and earnings both pass every core rule." if p["qualifies"] else f"The earnings pass every core rule; {chart}.",
         "one_short": f"The earnings are one core rule short ({e_rule(e['failed_core'][0]) if e['failed_core'] else 'a rule not judged'}); {chart}.",
         "strong_quarter": f"A strong latest quarter, but the earnings fail {plural(len(e['failed_core']), 'core rule')}; {chart}.",
         "weak": f"A breakout without a strong quarter behind it (EPS {eg(r)} on sales {sg(r)}); {chart}.",
         "none": f"No results on file to judge; {chart}."}[es]
    extra = notes(r, p)
    return f"- **Reading:** {s}" + (f" Also: {extra}." if extra != "—" else "")


def breakout_block(r: dict, p: dict) -> list[str]:
    """One breaking-out stock written out: the breakout, the earnings rule by rule, the two together."""
    o = p["outcome"]
    ago = "today" if o["sessions_since"] == 0 else plural(o["sessions_since"], "session") + " ago"
    return [f"**{co(r)}** · {r['group']} · {r['industry']}", "", "- " + RT.line(r),
            f"- **{'Breaking out now' if is_now(p) else 'Broke out'} — {ago}:** {p['pattern']} — {p['status']}. It {chart_verdict(p)}."] + earnings_lines(r) + [
            at_breakout(r, p), reading(r, p), ""]


def breakout_row(r: dict, p: dict) -> str:
    e, o, L = r["earnings"], p["outcome"], p["link"]
    bv = check(p["checks"], "breakout_volume")
    vol = CN.pc(bv["value"]) if bv and bv.get("value") is not None else "—"
    rec = (r.get("today") or {}).get("recent") or []
    trend = " → ".join(CN.gtxt(g, k) for _, g, k in rec) or "—"
    margin = f"{e['opm']:.0f}% · {e['opm_year_ago']:.0f}%" if e["opm"] is not None and e["opm_year_ago"] is not None else "—"
    due = r.get("next_results")
    n = len(p["failed_core"])
    return (f"| {co(r)} | {r['group']} | {RT.cell(r)} | {kind_txt(r)} | {p['pattern']} | {p['breakout_date']}{' · **now**' if is_now(p) else ''} | {vol} | {CN.pc(o['now_vs_pivot'])} | "
            + ("**passes**" if p["qualifies"] else f"{n}: {keys(p['failed_core'])}" if n <= 2 else f"{n}") + " | "
            + ("**qualify**" if e["qualifies"] else "—" if not e["latest"] else ", ".join(e_rule(k) for k in e["failed_core"]) or "not judged") + " | "
            f"{eg(r)} | {sg(r)} | {trend} | {margin} | {CN.pc(e['eps_cagr'])} | {CN.pc(e['roe'], False)} | {pe_txt(L.get('pe'))} · {pe_txt(e['pe'])} | "
            + ("yes" if L["on_results"] else "no") + " | " + (f"{due['quarter']} · {due['expected']}" if due else "—") + " |")


def breakouts_section(recs: list[dict]) -> list[str]:
    """Section 3: the stocks breaking out, and the EarningsGrowth skill's judgment of each."""
    bo = breaking_out(recs)
    now = [x for x in bo if is_now(x[1])]
    es = list(CN.EARNINGS_STATES)
    span, week = CP.K.RECENT_BREAKOUT_SESSIONS, T.BREAKING_OUT_SESSIONS
    A = ["## 3. The stocks breaking out — and their earnings", "",
         f"Every company the ChartPattern skill shows breaking out of a base in the last {span} sessions (its own span for a *recent* breakout): "
         f"**{len(bo)}**, of which **{len(now)}** broke out in the last {week} sessions (*breaking out now*). For each, the EarningsGrowth skill's "
         "judgment of its earnings. A base that the skill reads as several patterns is counted once, by the pattern that passes most core rules; "
         "most breakouts fail one or more of the chart rules, and the tables say which.", "",
         "### 3.1 The breakouts by their earnings", "",
         "| The breakout ↓ · Earnings → | " + " | ".join(CN.EARNINGS_STATES[e] for e in es) + " | All |", "|---|" + "---:|" * (len(es) + 1)]
    cell = Counter((short_by(p), r["earnings_state"]) for r, p in bo)
    for i, label in enumerate(SHORT):
        A.append(f"| {label[0].upper() + label[1:]} | " + " | ".join(str(cell[(i, e)]) for e in es) + f" | {sum(cell[(i, e)] for e in es)} |")
    A.append("| **All** | " + " | ".join(str(sum(cell[(i, e)] for i in range(len(SHORT)))) for e in es) + f" | {len(bo)} |")
    # the recent breakouts against every company
    judged_b = [r for r, _ in bo if r["earnings"]["latest"]]
    judged_all = [r for r in recs if r["earnings"]["latest"]]
    def sh(rows, f):                                                                # noqa: E306
        return CN.pc(ST.share([bool(f(r)) for r in rows]), False)
    A += ["", f"Against all {len(judged_all):,} companies with results on file, the {len(judged_b)} breaking out with results on file:", "",
          "| | The stocks breaking out | All companies |", "|---|---:|---:|",
          f"| Earnings qualify | {sh(judged_b, lambda r: r['earnings']['qualifies'])} | {sh(judged_all, lambda r: r['earnings']['qualifies'])} |",
          f"| Strong latest quarter (EPS up 25%+ on sales up 20%+) | {sh(judged_b, lambda r: r['earnings']['_strong'])} | {sh(judged_all, lambda r: r['earnings']['_strong'])} |"]
    fails_b, fails_all = Counter(k for r in judged_b for k in r["earnings"]["failed_core"]), Counter(k for r in judged_all for k in r["earnings"]["failed_core"])
    for k in sorted(E_RULES, key=lambda k: -fails_b[k]):
        if fails_b[k] or fails_all[k]:
            A.append(f"| Fail *{E_RULES[k][0]}* — {E_RULES[k][1]} | {CN.pc(fails_b[k] / len(judged_b), False) if judged_b else '—'} | "
                     f"{CN.pc(fails_all[k] / len(judged_all), False) if judged_all else '—'} |")
    # written out
    near = [x for x in bo if len(x[1]["failed_core"]) <= 1]
    earn = [x for x in bo if len(x[1]["failed_core"]) > 1 and x[0]["earnings_state"] in ("qualifies", "one_short")]
    order = lambda x: (len(x[1]["failed_core"]), es.index(x[0]["earnings_state"]), x[1]["outcome"]["sessions_since"])  # noqa: E731
    A += ["", f"### 3.2 Breakouts that pass the chart rules, or are one rule short — {len(near)}", "",
          "The breakouts the ChartPattern skill rates highest, each with its earnings written out: the verdict, the latest quarter, the last four "
          "quarters, every core rule that fails with what was measured, and the earnings known on the day of the breakout.", ""]
    for r, p in sorted(near, key=order):
        A += breakout_block(r, p)
    if not near:
        A += ["None.", ""]
    A += [f"### 3.3 Other breakouts on earnings that qualify or are one rule short — {len(earn)}", "",
          "Breakouts that fail two or more chart rules, on companies whose earnings pass every core rule or all but one.", ""]
    for r, p in sorted(earn, key=lambda x: (es.index(x[0]["earnings_state"]), len(x[1]["failed_core"]), x[1]["outcome"]["sessions_since"])):
        A += breakout_block(r, p)
    if not earn:
        A += ["None.", ""]
    A += [f"### 3.4 Every stock breaking out, with its earnings — {len(bo)}", "",
          "The newest breakouts first; **now** marks those of the last " + f"{week} sessions. *Chart rules failed*: the core rules of the ChartPattern "
          "skill the breakout fails (named when one or two). *Earnings rules failed*: the core rules of the EarningsGrowth skill, by the short names "
          "of the table in 3.1. *EPS, last 3 quarters*: growth on the same quarter a year earlier, oldest first. *Margin*: the operating margin, "
          "latest quarter · a year earlier. *Kind*: growth, cyclical, turnaround or other. *P/E*: on the day of the breakout · today — shown, "
          "not judged. Each company's page has both skills' rules one by one.", "",
          "| Company | Group | Rating (overall · earnings · chart) | Kind | Pattern | Breakout | Volume that day vs normal | Last close vs pivot | Chart rules failed | "
          "Earnings rules failed | EPS, latest quarter | Sales | EPS, last 3 quarters | Margin | EPS a year, 3 years | ROE | P/E then · now | On the results | Next results |",
          "|---|---|---|---|---|---|---:|---:|---|---|---:|---:|---|---|---:|---:|---|---|---|"]
    A += [breakout_row(r, p) for r, p in bo]
    if not bo:
        A.append("| None | | | | | | | | | | | | | | | | | | |")
    return A + [""]


# ---------------------------------------------------------------- the chart of one company, in words

def price_line(r: dict) -> str:
    s = r["snapshot"]
    def side(ma, name):                                                             # noqa: E306
        return f"{'above' if s['close'] >= ma else 'below'} its {name} average (₹{ma:,.2f})" if ma else f"no {name} average yet"
    rs = f"; over six months its relative-strength line against the Nifty 500 is {CN.pc(r['rs_26w'])}" if r["rs_26w"] is not None else ""
    return (f"- **Where the price is.** Last close ₹{s['close']:,.2f}, {CN.pc(s['below_high'], False)} below the 52-week high ₹{s['high_52w']:,.2f}; "
            f"{side(s['ma10w'], '10-week')} and {side(s['ma30w'], '30-week')}; {TREND[r['trend']]}{rs}.")


def failed_chart(p: dict) -> str:
    """The core chart rules a pattern fails, each with what was measured."""
    return "; ".join(f"{k.replace('_', ' ')} ({(check(p['checks'], k) or {}).get('measured', '—')})" for k in p["failed_core"])


def base_line(r: dict) -> str:
    f = forming(r)
    if f is None:
        return "- **The base forming.** None: the ChartPattern skill finds no base forming now."
    others = [p for p in r["patterns"] if p["stage"] == "forming" and p is not f]
    s = (f"- **The base forming.** {f['pattern']} — {f['status']}. It began {f['start_date']} at ₹{f['start_price']:,.2f} and is "
         f"{CN.pc(f['depth'], False)} deep (low ₹{f['low']:,.2f} on {f['low_date']}). ")
    s += ("It passes every core rule that can be judged before a breakout." if not f["failed_core"] else
          f"It fails {plural(len(f['failed_core']), 'core rule')}: {failed_chart(f)}.")
    if others:
        s += " The same weeks also read as: " + "; ".join(f"{p['pattern'].lower()} (" + ("passes every core rule" if not p["failed_core"] else
                                                          f"fails {len(p['failed_core'])}") + f", pivot ₹{p['pivot']:,.2f})" for p in others) + "."
    return s


def breakout_words(p: dict) -> str:
    o = p["outcome"]
    bv = check(p["checks"], "breakout_volume")
    vol = (f"volume {CN.pc(bv['value'])} against normal — " + ("enough" if bv["result"] == "pass" else "short of the 40% a breakout needs")
           if bv and bv.get("value") is not None else "volume not measured")
    ext = p.get("extended") or {}
    now = (f"the last close {CN.pc(o['now_vs_pivot'])} from the pivot ₹{p['pivot']:,.2f}" + (
        " — **§11: extended 20%+ with the RS line at its high, the time to sell**" if ext.get("sell") else
        " — extended 20%+ above the pivot" if o["now_vs_pivot"] >= CP.K.EXTENDED else
        " — back under the pivot" if o["now_vs_pivot"] < 0 else ""))
    return (f"{p['pattern'].lower()} on {p['breakout_date']} ({vol}; {now}; best close since {CN.pc(o['best_close_vs_pivot'])}; "
            + ("passes every core rule" if p["qualifies"] else f"fails {plural(len(p['failed_core']), 'core rule')}") + ")")


def breakout_short(p: dict) -> str:
    bv, o = check(p["checks"], "breakout_volume"), p["outcome"]
    return (f"{p['pattern'].lower()} {p['breakout_date']} (" + (f"volume {CN.pc(bv['value'])}, " if bv and bv.get("value") is not None else "")
            + f"now {CN.pc(o['now_vs_pivot'])} from the pivot, " + ("passes every core rule" if p["qualifies"] else f"fails {len(p['failed_core'])}") + ")")


def breakouts_line(r: dict) -> str:
    ev = year_breakouts(r)
    if not ev:
        return "- **Breakouts.** None in the last year."
    span, newest = CP.K.RECENT_BREAKOUT_SESSIONS, ev[0]
    n = newest["outcome"]["sessions_since"]
    head = ("**A breakout is happening now** — " + ("today" if n == 0 else plural(n, "session") + " ago") if is_now(newest) else
            f"**Broke out {plural(n, 'session')} ago**" if n <= span else f"No breakout in the last {span} sessions; the last was {plural(n, 'session')} ago")
    rest = f" Earlier in the year: {'; '.join(breakout_short(p) for p in ev[1:4])}" + (f"; and {len(ev) - 4} more" if len(ev) > 4 else "") + "." if len(ev) > 1 else ""
    return f"- **Breakouts.** {head}: {breakout_words(newest)}.{rest}"


def volume_line(r: dict) -> str:
    v = r.get("volume")
    if not v:
        return "- **Volume.** Too little history to measure."
    rv, ud = v["recent_vs_before"], v["up_vs_down"]
    w = r.get("recent_volume")
    s = "- **Volume.** " + (CP.R.recent_volume_words(w) + " " if w else "") + f"Normal volume (the average of the last {CP.K.NORMAL_VOL_SESSIONS} sessions) is {shares(v['normal'])} shares a day. "
    if rv is not None:
        s += (f"The last {T.VOLUME_RECENT} sessions averaged {rv:.2f}x the {T.VOLUME_BEFORE} before them — "
              + ("volume is rising" if rv >= T.VOLUME_RISING else "volume is drying up" if rv <= CP.K.DRYUP_RATIO else "about the same") + ". ")
    if ud is not None:
        s += (f"Over those {CP.K.NORMAL_VOL_SESSIONS} sessions the up days traded {ud:.2f}x the volume of the down days"
              + (" (more on the way up)" if ud >= T.VOLUME_RISING else " (more on the way down)" if ud <= 1 / T.VOLUME_RISING else "") + ". ")
    a, d = v["up_weeks"], v["down_weeks"]
    s += (f"In the last {T.VOLUME_WEEKS} weeks: {plural(len(a), 'up week')} on {CP.K.ACCUM_VOL:g}x+ the 10-week average volume"
          + (f" ({', '.join(a)})" if a else "") + f" against {plural(len(d), 'such down week')}" + (f" ({', '.join(d)})" if d else "") + " — "
          + ("accumulation" if len(a) > len(d) else "distribution" if len(d) > len(a) else "neither buying nor selling stands out") + ".")
    f = forming(r) or (year_breakouts(r) or [None])[0]
    if f is not None:
        inside = [f"{name}: {c['measured']}" for name, key in (("dry-up near the low", "dryup_low"), ("accumulation", "accumulation"), ("heavy selling", "heavy_selling"))
                  for c in [check(f["checks"], key)] if c and c["result"] != "n/a"]
        if inside:
            s += f" Inside the {f['pattern'].lower()} ({'forming' if f['stage'] == 'forming' else 'broke out ' + f['breakout_date']}) — " + "; ".join(inside) + "."
    return s


def needs_line(r: dict, phase: str | None) -> str:
    """What a breakout will take: the price to close above, the volume that day, and the rules the base still fails."""
    f, v, snap = forming(r), r.get("volume"), r["snapshot"]
    mkt = f" The Nifty 500 is in {'a mixed phase' if phase == 'mixed' else 'an uptrend' if phase == 'uptrend' else 'a correction'} today." if phase else ""
    vol = (f"on at least {shares(v['breakout_needs'])} shares — {CP.K.BREAKOUT_VOL_MIN:.0%} above today's normal volume of {shares(v['normal'])} "
           f"(a major breakout: {CP.K.BREAKOUT_VOL_MAJOR:.0%}+ above, {shares(v['normal'] * (1 + CP.K.BREAKOUT_VOL_MAJOR))}+)" if v else "on volume 40%+ above normal")
    if f is not None and f.get("pivot"):
        tp = f.get("to_pivot")
        gap = (f"{CN.pc(tp, False)} above the last close ₹{snap['close']:,.2f}" + (f" (within {CP.K.NEAR_PIVOT:.0%} of the pivot)" if tp <= CP.K.NEAR_PIVOT else "")
               if tp is not None and tp > 0 else f"the last close ₹{snap['close']:,.2f} is already at or above it")
        s = f"- **What a breakout will take.** A close above the pivot ₹{f['pivot']:,.2f} — {gap} — {vol}. "
        s += (f"The {f['pattern'].lower()} passes every core rule that can be judged before the breakout, so a breakout on that volume would qualify." if not f["failed_core"] else
              f"Even then the {f['pattern'].lower()} would not qualify as it stands: it fails {keys(f['failed_core'])}.")
        return s + mkt
    bo = recent_breakout(r)
    if bo is not None:
        o = bo["outcome"]
        return (f"- **What a breakout will take.** It has already broken out ({bo['breakout_date']}); the last close is {CN.pc(o['now_vs_pivot'])} from the pivot "
                f"₹{bo['pivot']:,.2f}. No new base is forming; the next breakout needs one." + mkt)
    up = snap["high_52w"] / snap["close"] - 1
    return (f"- **What a breakout will take.** Nothing to break out of yet: no base is forming. The 52-week high ₹{snap['high_52w']:,.2f} is {CN.pc(up, False)} above "
            f"the last close; a base has to form first, and its breakout would need a close above its pivot {vol}." + mkt)


def chart_block(r: dict, phase: str | None) -> list[str]:
    """One earnings qualifier's chart written out."""
    e, due = r["earnings"], r.get("next_results")
    verdict = "earnings qualify" if e["qualifies"] else f"earnings one core rule short — {e_failed(r)}"
    head = [f"#### {co(r)}", "",
            f"*{r['group']} · {r['industry']} · {kind_txt(r)} · {verdict} · {e['latest']}: EPS {eg(r)}, {'revenue' if e['lender'] else 'sales'} {sg(r)}; "
            f"{years_words(r)}; ROE {CN.pc(e['roe'], False)}; P/E {pe_pair(r)}; {e['strengtheners']} of {e['strengtheners_judged']} strengthening rules pass"
            + (f" · next results {due['quarter']}, about {due['expected']}" if due else "") + "*", ""]
    if not r["price_history"]:
        return head + ["- " + RT.line(r), "", "Too little price history for a chart.", ""]
    return head + ["- " + RT.line(r), price_line(r), base_line(r), breakouts_line(r), volume_line(r), needs_line(r, phase), ""]


def chart_row(r: dict, rule: bool = False) -> str:
    """One company's chart in a row; with `rule`, the earnings rule it fails comes first."""
    return (f"| {co(r)} | {r['group']} | {r['industry']} | {RT.cell(r)} | {kind_txt(r)} | " + (f"{e_failed(r)} | " if rule else "") + f"{pe_pair(r)} | "
            + _chart_cells(r))


def _chart_cells(r: dict) -> str:
    if not r["price_history"]:
        return f"{eg(r)} | {sg(r)} | — | — | — | — | — | — | — | — | — |"
    f, bo, v, s = forming(r), (year_breakouts(r) or [None])[0], r.get("volume"), r["snapshot"]
    base = f"{f['pattern']}" if f else "none"
    fails = ("—" if f is None else "none" if not f["failed_core"] else keys(f["failed_core"]) if len(f["failed_core"]) <= 3 else
             f"{len(f['failed_core'])}: {keys(f['failed_core'][:3])} …")
    last = "none in the year" if bo is None else (f"{bo['breakout_date']}{' · **now**' if is_now(bo) else ''} · {CN.pc(bo['outcome']['now_vs_pivot'])} from the pivot")
    return (f"{eg(r)} | {sg(r)} | {r['trend']} | {CN.pc(s['below_high'], False)} | {base} | "
            + (f"₹{f['pivot']:,.2f}" if f and f.get("pivot") else "—") + " | " + (CN.pc(f.get("to_pivot"), False) if f else "—") + f" | {fails} | {last} | "
            + (f"{v['recent_vs_before']:.2f}x" if v and v["recent_vs_before"] is not None else "—") + " | " + (shares(v["breakout_needs"]) if v else "—") + " |")


def _counts(qs: list[dict]) -> list[str]:
    span, week = CP.K.RECENT_BREAKOUT_SESSIONS, T.BREAKING_OUT_SESSIONS
    f_n = sum(1 for r in qs if forming(r))
    clean = sum(1 for r in qs if forming(r) and not forming(r)["failed_core"])
    rec_n = sum(1 for r in qs if recent_breakout(r))
    now_n = sum(1 for r in qs if recent_breakout(r) and is_now(recent_breakout(r)))
    none_n = sum(1 for r in qs if not forming(r) and not recent_breakout(r))
    return [f"- **A base forming now: {f_n}** — {clean} passing every core rule that can be judged before a breakout.",
            f"- **Broke out in the last {span} sessions: {rec_n}** — {now_n} in the last {week} (*breaking out now*).",
            f"- **Neither a base forming nor a breakout in the last {span} sessions: {none_n}.**", ""]


def _glance(qs: list[dict], rule: bool) -> list[str]:
    A = ["| Company | Group | Industry | Rating (overall · earnings · chart) | Kind | " + ("The earnings rule it fails | " if rule else "")
         + "P/E (a year ago) | EPS, latest quarter | Sales | Price trend | "
         "Below 52-week high | Base forming | Pivot | Pivot above last close | Core chart rules the base fails | Latest breakout | Volume, last 2 weeks | "
         "A breakout needs (shares a day) |",
         "|---|---|---|---|---|" + ("---|" if rule else "") + "---:|---:|---:|---|---:|---|---:|---:|---|---|---:|---:|"]
    A += [chart_row(r, rule) for r in qs]
    if not qs:
        A.append("| None |" + " |" * (17 if rule else 16))
    return A + [""]


def qualifiers_section(recs: list[dict], phase: str | None) -> list[str]:
    """Section 4: the stocks whose earnings qualify — and those one core rule short — with the ChartPattern skill's
    reading of each chart."""
    qs, one = qualifiers(recs), qualifiers(recs, "one_short")
    A = ["## 4. The stocks whose earnings qualify — their charts", "",
         f"The **{len(qs)}** companies whose earnings pass every core rule of the EarningsGrowth skill, and after them the **{len(one)}** that miss by one "
         "core rule, each with the ChartPattern skill's reading of its chart: the base it is forming, whether a breakout is happening, the volume, and "
         "what a breakout will take.", "",
         f"### 4.1 Earnings qualify, at a glance — {len(qs)}", ""] + _counts(qs) + [
         "Those nearest a breakout first. *Pivot above last close*: how far the price has to rise to break out. *Volume, last 2 weeks*: the last "
         f"{T.VOLUME_RECENT} sessions' average against the {T.VOLUME_BEFORE} before them. *A breakout needs*: the shares a breakout day must trade — "
         f"{CP.K.BREAKOUT_VOL_MIN:.0%} above the {CP.K.NORMAL_VOL_SESSIONS}-session average as it stands today.", ""] + _glance(qs, False) + [
         "### 4.2 Earnings qualify, one by one", "",
         "For each: where the price is; the base forming, in the ChartPattern skill's own words, with every core rule it fails and what was measured; the "
         "breakouts of the year (each base once) and whether one is happening now; the volume trends; and what a breakout will take — the price, the "
         "volume, and the rules still failing. *Normal* volume moves each day, so the volume a breakout needs is today's figure.", ""]
    for r in qs:
        A += chart_block(r, phase)
    A += [f"### 4.3 Earnings one core rule short, at a glance — {len(one)}", "",
          "Companies that pass every core earnings rule but one. The first column names the rule and what was measured; the rest reads as in 4.1.", ""
          ] + _counts(one) + _glance(one, True) + ["### 4.4 Earnings one core rule short, one by one", ""]
    for r in one:
        A += chart_block(r, phase)
    return A


def page_lines(r: dict, phase: str | None) -> list[str]:
    """The volume now and what a breakout will take, for a company's own page."""
    return [volume_line(r)[2:], "", needs_line(r, phase)[2:], ""] if r["price_history"] else []

