"""
cycles.py — two connections the report draws from the newer passages of *Earnings growth* (the market's cycle and the
kinds of stock; how to read the P/E), set beside the price:

  cycle_section   the market's cycle; growth, cyclical and turnaround stocks since the market's last low; the year's
                  breakouts by kind; cyclicals in a rally with the first hint of an earnings slowdown; young growth stocks
  pe_section      the P/E on the day of each breakout and what followed; the P/E's expansion since; earnings rising on
                  a compressed P/E, beside the chart; the P/E's two wrong uses under a qualifying pattern

Everything is read from the companies' records (analyse.py's). The kinds, the cycle and the P/E are the EarningsGrowth
skill's; the P/E on a breakout's day uses only the quarters announced by then (results.pe_known).
"""
from __future__ import annotations

import connect as CN
import focus as FO
import settings as T
import studies as ST
from rows import co, e_status, eg, kind_txt, lead, link, outcome_table, pe_pair, pe_txt, sg, stage, vs_pivot
from skills import EG

QUAL = ("qualifies_now", "qualified_earlier")
CAP = 40


def _more(rows: list, cols: int, cap: int = CAP) -> list[str]:
    return [f"| … and {len(rows) - cap} more |" + " |" * (cols - 1)] if len(rows) > cap else []


def rally(r: dict) -> bool:
    """A stock in a rally: in an uptrend today, or above the pivot of a breakout of the year."""
    return r["trend"] == "uptrend" or any(p["stage"] == "breakout" and p["outcome"]["now_vs_pivot"] > 0 for p in r["patterns"])


def cycle_section(recs: list[dict], meta: dict, number: int) -> list[str]:
    cy = meta.get("market_cycle")
    A = [f"## {number}. Connection: the market cycle — growth, cyclical and turnaround stocks", "",
         "*Earnings growth*: \"Most bull markets last 2-4 years and are followed by a bear market. Growth companies lead the initial phase of "
         "bull market … Cyclical stocks like steel, chemicals, paper, rubber, autos and machinery usually lack in initial bull market … Three "
         "of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround. Rallies in cyclical stocks tend to be more "
         "short lived and falter on the first hint of recession or earnings slowdown.\"", ""] + [x + "\n" for x in EG.S.cycle_words(cy)]
    # ---- each kind since the market's last low
    low = (cy or {}).get("last_fall")
    rows = ST.since_low_study(recs)
    A += ["**Each kind of stock" + (f" since the market's low of {low['low']}" if low else "") + ".** The kind is the EarningsGrowth skill's: "
          "*cyclical* by the industry (the six the document names), *turnaround* by a loss turned to profit, *growth* by EPS compounding 25%+ a "
          "year with neither; *young*: a growth stock listed within 8 years. "
          + (f"The change is each stock's own, from the close of {low['low']} — the low of the Nifty 500's last fall of 10%+ "
             f"({low['fall']:.1%} from {low['high']}) — to the last close; the index itself is up {cy['since_last_low']:.1%}." if low else ""), "",
          "| Kind | Companies | Median change since the low | In an uptrend today | A qualifying pattern in the year |", "|---|---:|---:|---:|---:|"]
    for x in rows:
        A.append(f"| {x['label']}{' †' if x['small'] else ''} | {x['n']} | {CN.pc(x['since'])} | {CN.pc(x['uptrend'], False)} | {CN.pc(x['pattern'], False)} |")
    by = {x["label"]: x for x in rows}
    g, c = by["Growth stocks"], by["Cyclicals"]
    if g["since"] is not None and c["since"] is not None:
        A += ["", f"**What the run shows.** Since the low, growth stocks are up a median {CN.pc(g['since'])} and cyclicals {CN.pc(c['since'])}: "
              + ("growth stocks have led, as the document says of the initial phase of a bull market." if g["since"] > c["since"] + 0.005 else
                 "cyclicals have led — not what the document says of the initial phase of a bull market." if c["since"] > g["since"] + 0.005 else
                 "neither has led.")]
    # ---- the year's breakouts by kind
    ks = ST.kind_study(recs)
    A += ["", "**The year's breakouts by kind of stock** (each base once; breakouts around an estimated results date left out):", ""
          ] + outcome_table(ks["rows"] + [ks["all"]], "Kind of stock")
    if ks["winners"]:
        A += ["", f"**\"Three of the 4 big market winners were growth stocks.\"** Of the {ks['winners']:,} breakouts that rose 20%+ above the pivot: "
              + "; ".join(f"{label.lower()} {CN.pc(ks['of_winners'][k], False)} (of all breakouts: {CN.pc(ks['of_breakouts'][k], False)})" for k, label in ST.KINDS)
              + ". One year in one market: a count, not a test of the rule."]
    # ---- cyclicals in a rally with the first hint of a slowdown
    slow = sorted([r for r in recs if r["earnings"]["cyclical_slowdown"] and r["price_history"] and rally(r)],
                  key=lambda r: r["snapshot"]["below_high"])
    A += ["", f"**Cyclicals in a rally, with the first hint of an earnings slowdown** ({len(slow)}): a cyclical in an uptrend, or above the pivot of "
          "a breakout of the year, whose latest quarter's EPS is lower than a year earlier or whose EPS growth is below both the quarter "
          "before's and the average of the three before — where, by the document, such rallies falter. Those nearest their 52-week high first.", "",
          "| Company | Group | Industry | The hint | Price trend | Below 52-week high | Pattern | Stage | Last close vs pivot | Earnings |",
          "|---|---|---|---|---|---:|---|---|---:|---|"]
    for r in slow[:CAP]:
        p = lead(r)
        A.append(f"| {co(r)} | {r['group']} | {r['industry']} | {r['earnings']['slowdown_hint']} | {r['trend']} | {CN.pc(r['snapshot']['below_high'], False)} | "
                 f"{p['pattern'] if p else '—'} | {stage(p)} | {vs_pivot(p)} | {e_status(r['earnings'])} |")
    A += _more(slow, 10) or ([] if slow else ["| None | | | | | | | | | |"])
    # ---- young growth stocks
    young = [r for r in recs if r["earnings"]["kind"] == "growth" and r["earnings"]["young"] and r["chart_state"] in QUAL + ("one_short",)]
    young.sort(key=lambda r: (QUAL.index(r["chart_state"]) if r["chart_state"] in QUAL else 2, len(r["earnings"]["failed_core"]), r["symbol"]))
    A += ["", f"**Young growth stocks with a pattern that qualifies or is one rule short** ({len(young)}): \"Young growth stocks will typically "
          "dominate for atleast 2 bull market cycles.\"", "",
          "| Company | Group | Industry | Listed | Pattern | Stage | Last close vs pivot | EPS, latest quarter | Sales | P/E (a year ago) | Earnings |",
          "|---|---|---|---|---|---|---:|---:|---:|---:|---|"]
    for r in young[:CAP]:
        p = lead(r)
        A.append(f"| {co(r)} | {r['group']} | {r['industry']} | {r['earnings']['listed']} | {p['pattern'] if p else '—'} | {stage(p)} | {vs_pivot(p)} | "
                 f"{eg(r)} | {sg(r)} | {pe_pair(r)} | {e_status(r['earnings'])} |")
    A += _more(young, 11) or ([] if young else ["| None | | | | | | | | | | |"])
    return A + [""]


def pe_section(recs: list[dict], number: int) -> list[str]:
    b0, b1 = EG.K.PE_BEGIN
    x0, x1 = EG.K.PE_EXPANDED
    ps = ST.pe_study(recs)
    A = [f"## {number}. Connection: the P/E a move begins from", "",
         f"*Earnings growth*: \"Beginning P/Es of most biggest winners ranged from {b0}-{b1}, and P/E expansion varied from {x0}-{x1}. Primary "
         f"consideration should be given to rate of increase of earnings (earnings growth) and not P/E. If you were not willing to buy growth stocks at "
         f"{b0}-{b1} times earnings, you automatically eliminated biggest winners.\" The P/E is the EarningsGrowth skill's — a close ÷ the EPS of four "
         "quarters, exceptional items out — and no rule of either skill reads it. On the day of a breakout it is that day's close ÷ the four "
         "quarters **known that day**.", "",
         "**The year's breakouts by the P/E they began from** (each base once; breakouts around an estimated results date left out):", ""
         ] + outcome_table([{**x, "label": "No P/E" if x["label"] == "none" else x["label"][0].upper() + x["label"][1:]} for x in ps["rows"]],
                           "P/E on the day of the breakout") + [
         "", "† fewer than 20 cases. *No P/E*: a loss over the four quarters known, or under four quarters known."]
    by = {x["label"]: x for x in ps["rows"]}
    mid, low = by.get(f"{b0}–{b1}"), by.get(f"under {b0}")
    if mid and low and mid["gain"] is not None and low["gain"] is not None:
        A += ["", f"**What the year shows.** Breakouts that began at {b0}–{b1} times earnings rose 20%+ above the pivot {CN.pc(mid['gain'], False)} of the "
              f"time, those that began under {b0} times {CN.pc(low['gain'], False)}; {CN.pc(mid['above'], False)} and {CN.pc(low['above'], False)} stand above "
              "the pivot today. A count of one year, not a test of the rule."]
    # ---- expansion
    grew = sorted(ps["advanced"], key=lambda x: -x[1]["outcome"]["now_vs_pivot"])
    A += ["", f"**P/E expansion.** {len(grew)} companies stand 20%+ above the pivot of a breakout of the year, with a P/E then and today. Their "
          f"median P/E was {pe_txt(ps['then'])} on the day of the breakout and is {pe_txt(ps['now'])} today; it is higher today for "
          f"{CN.pc(ps['expanded'], False)} of them. The largest advances:", "",
          "| Company | Group | Kind | Pattern | Breakout | Last close vs pivot | P/E at the breakout | P/E today | EPS, latest quarter | Earnings |",
          "|---|---|---|---|---|---:|---:|---:|---:|---|"]
    for r, p in grew[:25]:
        A.append(f"| {co(r)} | {r['group']} | {kind_txt(r)} | {p['pattern']} | {p['breakout_date']} | {CN.pc(p['outcome']['now_vs_pivot'])} | "
                 f"{pe_txt(p['link']['pe'])} | {pe_txt(r['earnings']['pe'])} | {eg(r)} | {e_status(r['earnings'])} |")
    A += _more(grew, 10, 25) or ([] if grew else ["| None | | | | | | | | | |"])
    # ---- earnings rising, the P/E compressed
    comp = [r for r in recs if r["earnings"]["profits_rising"] and r["earnings"]["_strong"] and r["earnings"]["pe"] is not None
            and r["earnings"]["pe_year_ago"] is not None and r["earnings"]["pe"] < r["earnings"]["pe_year_ago"] and r["price_history"]]
    comp.sort(key=lambda r: (len(r["earnings"]["failed_core"]), r["earnings"]["pe"] / r["earnings"]["pe_year_ago"]))
    held = sum(1 for r in comp if r["trend"] != "uptrend")
    A += ["", f"**Earnings rising, the P/E compressed — and the chart** ({len(comp)}): \"companies whose profits have risen quarter [on] quarter but "
          "they are held by the general bear market. It compresses the P/E ratio of the stocks to the extent that it attracts institutions.\" EPS up "
          "on a year earlier in each of the last four quarters, a strong latest quarter, and a P/E lower than a year ago: the price has risen less "
          f"than the earnings. Not in an uptrend: {held} of the {len(comp)}. Those failing the fewest core earnings rules first, with the base each is "
          "forming:", "",
          "| Company | Group | Kind | EPS, latest quarter | P/E (a year ago) | Earnings | Price trend | Below 52-week high | Base forming | "
          "Pivot above last close | Core chart rules the base fails |", "|---|---|---|---:|---:|---|---|---:|---|---:|---|"]
    for r in comp[:CAP]:
        f = FO.forming(r)
        A.append(f"| {co(r)} | {r['group']} | {kind_txt(r)} | {eg(r)} | {pe_pair(r)} | {e_status(r['earnings'])} | {r['trend']} | "
                 f"{CN.pc(r['snapshot']['below_high'], False)} | {f['pattern'] if f else 'none'} | {CN.pc(f.get('to_pivot'), False) if f else '—'} | "
                 + ("—" if f is None else "none" if not f["failed_core"] else str(len(f["failed_core"])) if len(f["failed_core"]) > 3 else FO.keys(f["failed_core"])) + " |")
    A += _more(comp, 11) or ([] if comp else ["| None | | | | | | | | | | |"])
    # ---- the two wrong uses, under a qualifying pattern
    qs = [r for r in recs if r["chart_state"] in QUAL]
    just = [r for r in qs if r["earnings"]["pe_low_justified"]]
    lowest = [r for r in qs if r["earnings"]["pe_lowest_in_group"]]
    A += ["", f"**The P/E's two wrong uses, under a qualifying pattern.** Of the {len(qs)} companies with a qualifying pattern in the year:", "",
          f"- **A low P/E that decelerating earnings explain** (\"so low P/E was justified\") — {len(just)}: "
          + (", ".join(f"{link(r['symbol'])} ({pe_txt(r['earnings']['pe'])})" for r in just) or "none") + ".",
          f"- **The lowest P/E of its industry group** (\"the difference is because of a reason\") — {len(lowest)}: "
          + (", ".join(f"{link(r['symbol'])} ({pe_txt(r['earnings']['pe'])}; {e_status(r['earnings'])})" for r in lowest) or "none") + "."]
    return A + [""]
