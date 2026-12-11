"""Judge every company of the price store by *Earnings growth* and write the report, a page and a chart per company.

  python3 scan.py                       # every company, as of today
  python3 scan.py --only FREDUN,CENTUM  # some companies (the report still covers every company)
  python3 scan.py --no-charts
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import csv
import datetime as dt
import gzip
import json
import statistics
from collections import Counter, defaultdict
from pathlib import Path

import config as K
import data as D
import rules as R

OUT = D.INDIA / "Analysis" / "NiftyTotalMarketAnalysis" / "EarningsGrowthAnalysis"
LATEST = "earnings_latest.json.gz"


def fname(s: str) -> str:
    return s.replace("&", "_").replace("/", "_")


def link(s: str) -> str:
    return f"[{s}](companies/{fname(s)}.md)"


# ---------------------------------------------------------------- one company

def base(m: dict) -> tuple[D.Company, dict]:
    c = D.load_prices(D.load(m["symbol"], m["company"], m["group"], m["rank"]))
    strong, g = R.strong_now(c)
    return c, {"strong": strong, "eps_growth": g}


def judge(c: D.Company, group: R.Check, as_of: dt.date) -> dict:
    cs = R.checks(c, group, as_of)
    p = R.latest(c)
    g, k = R.yoy(c, c.eps_q, p) if p else (None, R.MISSING)
    s = {q: c.q.get("Sales", q) for q in c.q.periods}
    gs, ks = R.growth(s.get(p), s.get(D.year_before(p))) if p else (None, R.MISSING)
    cagr, _ = R.eps_cagr(c)
    roe, roe_year, _ = R.roe(c)
    by = {x.key: x for x in cs}
    fails = [x.key for x in cs if x.core and x.passed is False]
    dec = by["decelerating"].measured
    one_decel = "one quarter of major deceleration" in dec
    slow = by["growth_slowing"].passed is False
    earlier, latest_year, _ = R.annual_rates(c)
    kind, hint, pe = R.kind(c), R.slowdown_hint(c), R.pe(c, as_of)
    cheaper = pe["pe"] is not None and (pe["pe"] < K.PE_BEGIN[0] or (pe["pe_year_ago"] is not None and pe["pe"] < pe["pe_year_ago"]))
    rising = R.eps_growths(c)[-K.PE_QUARTERS:]
    return {
        "kind": kind, "cyclical": kind == R.CYCLICAL, "turnaround": R.turnaround(c), "young": R.young(c, as_of),
        "listed": c.listed.isoformat() if c.listed else None, "slowdown_hint": hint, "cyclical_slowdown": bool(kind == R.CYCLICAL and hint),
        "growth_slowing": slow, "annual_earlier": earlier, "annual_latest": latest_year,
        "pe": pe["pe"], "pe_year_ago": pe["pe_year_ago"], "pe_band": R.pe_band(pe["pe"]), "pe_why": pe["why"], "eps_4q": pe["eps_4q"], "eps_4q_reported": pe["eps_4q_reported"],
        "price": pe["price"], "price_day": pe["price_day"],
        "pe_low_justified": bool(cheaper and ("decelerating" in fails or one_decel or slow)),
        "pe_lowest_in_group": False, "pe_group_n": 0, "pe_group_median": None,           # set once every company is judged
        "profits_rising": len(rising) == K.PE_QUARTERS and all((k_ == R.GROWTH and g_ > 0) or k_ == R.TURNAROUND for _, g_, k_ in rising),
        "symbol": c.symbol, "company": c.company, "group": c.group, "rank": c.rank, "industry": c.industry,
        "broad_industry": c.broad_industry, "lender": c.lender, "basis": c.basis.get("quarters", ""),
        "latest": p, "eps": c.eps_q.get(p) if p else None, "eps_growth": g, "eps_kind": k, "sales_growth": gs,
        "sales_kind": ks, "opm": c.q.get("OPM %", p) if p else None, "opm_year_ago": c.q.get("OPM %", D.year_before(p)) if p else None,
        "eps_cagr": cagr, "roe": roe, "roe_year": roe_year,
        "qualifies": R.qualifies(cs), "failed_core": fails,
        "not_judged": [k for k in R.GATE if k in by and by[k].passed is None],
        "strengtheners": sum(1 for x in cs if not x.core and x.passed), "strengtheners_judged": sum(1 for x in cs if not x.core and x.passed is not None),
        "hold": by["both_accelerating"].passed is True, "accelerating": by["accelerating"].passed is True,
        "winner_70": k == R.GROWTH and g is not None and g >= K.EPS_WINNER_GROWTH,
        "one_quarter_decel": one_decel, "restated": c.restated,
        "checks": [{"key": x.key, "group": x.group, "rule": x.rule, "measured": x.measured, "result": x.mark(), "core": x.core,
                    "value": x.value} for x in cs],
    }


# ---------------------------------------------------------------- the company page

def quarter_table(c: D.Company) -> list[str]:
    qs = c.quarters[-9:]
    s = {p: c.q.get("Sales", p) for p in c.q.periods}
    n = {p: c.q.get("Net Profit", p) for p in c.q.periods}
    out = ["| Quarter | " + ("Revenue" if c.lender else "Sales") + " | vs a year earlier | " + ("Financing margin" if c.lender else "OPM")
           + " | Net profit | vs a year earlier | EPS | vs a year earlier |", "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for p in qs:
        py = D.year_before(p)
        out.append(f"| {p} | {R.crore(s.get(p))} | {R.describe(*R.growth(s.get(p), s.get(py)))} | "
                   f"{_pc(c.q.get('OPM %', p))} | {R.crore(n.get(p))} | "
                   f"{R.describe(*R.growth(n.get(p), n.get(py)))} | {R.money(c.eps_q.get(p))} | {R.describe(*R.yoy(c, c.eps_q, p))} |")
    return out


def _pc(x) -> str:
    return "—" if x is None else f"{x:.0f}%"


def annual_table(c: D.Company) -> list[str]:
    ys = [p for p in c.a.periods if c.eps_a.get(p) is not None][-6:]
    out = ["| Year | " + ("Revenue" if c.lender else "Sales") + " | Net profit | EPS | EPS vs the year before | Return on equity |",
           "|---|---:|---:|---:|---:|---:|"]
    for y in ys:
        prev = D.year_before(y) if D.year_before(y) in c.a.periods else None              # the year before, not the column before
        eq = lambda p: (c.bs.get("Equity Capital", p) or 0) + (c.bs.get("Reserves", p) or 0) if p and c.bs.get("Reserves", p) is not None else None  # noqa: E731
        e0, e1 = eq(prev), eq(y)
        base_ = [x for x in (e0, e1) if x is not None]
        pr = c.profit_for_eps(c.a, y)
        roe = pr / (sum(base_) / len(base_)) if base_ and pr is not None and sum(base_) > 0 else None
        out.append(f"| {y} | {R.crore(c.a.get('Sales', y))} | {R.crore(c.a.get('Net Profit', y))} | {R.money(c.eps_a.get(y))} | "
                   f"{R.describe(*R.growth(c.eps_a.get(y), c.eps_a.get(prev))) if prev else '—'} | {R.pct(roe, False)} |")
    return out


def status(r: dict) -> str:
    """Qualifies; or the core rules failed; or, with none failed, the rules that could not be judged."""
    if r["qualifies"]:
        return "**qualifies**"
    if not r["latest"]:
        return "no results on file"
    if r["failed_core"]:
        return "fails " + ", ".join(k.replace("_", " ") for k in r["failed_core"])
    return "not judged: " + ", ".join(k.replace("_", " ") for k in r["not_judged"])


def headline(r: dict) -> str:
    if r["latest"] is None:
        return "No quarterly results on file."
    eg = R.describe(r["eps_growth"], r["eps_kind"])
    sg = R.describe(r["sales_growth"], r["sales_kind"])
    q = ("**Qualifies — every core rule passes.**" if r["qualifies"] else
         f"Does not qualify — {status(r)} (a rule that cannot be measured is not passed)." if not r["failed_core"] else
         f"Does not qualify — {status(r)}.")
    return (f"**{r['latest']}: EPS {eg}, {'revenue' if r['lender'] else 'sales'} {sg} on the same quarter a year earlier; EPS "
            f"{R.pct(r['eps_cagr']) if r['eps_cagr'] is not None else '—'} a year over 3 years; return on equity "
            f"{R.pct(r['roe'], False)}.** {q}")


KIND_WORDS = {R.GROWTH_STOCK: "growth", R.CYCLICAL: "cyclical", R.TURNAROUND_STOCK: "turnaround", R.OTHER: "other"}


def pe_txt(x: float | None) -> str:
    return "—" if x is None else f"{x:,.1f}"


def kind_txt(r: dict) -> str:
    return KIND_WORDS[r["kind"]] + (" · young" if r["young"] and r["kind"] == R.GROWTH_STOCK else "")


def cycle_lines(r: dict) -> list[str]:
    """The company against the document's market cycle, weeding-out and P/E passages, in sentences."""
    by = {x["key"]: x for x in r["checks"]}
    k = r["kind"]
    A = [{R.GROWTH_STOCK: f"**A growth stock** — {by['growth_stock']['measured']}; not in a cyclical industry, and no loss turned to profit. "
                          "\"Three of the 4 big market winners were growth stocks.\"",
          R.CYCLICAL: f"**A cyclical stock** — {r['industry'] or r['broad_industry']}, one of the industries the document names (steel, chemicals, "
                      "paper, rubber, autos, machinery). \"Rallies in cyclical stocks tend to be more short lived and falter on the first hint of "
                      "recession or earnings slowdown\"; they \"usually lack in initial bull market\". "
                      + (f"**The first hint of a slowdown is here:** {r['slowdown_hint']}." if r["slowdown_hint"] else
                         "No hint of an earnings slowdown in the latest quarter."),
          R.TURNAROUND_STOCK: f"**A turnaround** — {r['turnaround']}. \"One in four [of the big winners] was a cyclical or turnaround.\"",
          R.OTHER: f"**Neither a growth stock nor a cyclical or turnaround** — {by['growth_stock']['measured']}."}[k]]
    if r["young"] and k == R.GROWTH_STOCK:
        A.append(f"**A young growth stock** — listed on NSE on {r['listed']}, within 8 years. \"Young growth stocks will typically dominate "
                 "for atleast 2 bull market cycles.\"")
    gs = by["growth_slowing"]
    A.append(("**Annual growth slowing — a red flag:** " if gs["result"] == "FAIL" else "**Annual growth against its earlier rate:** ") + gs["measured"] + ".")
    if r["pe"] is None:
        A.append(f"**P/E:** none — {r['pe_why'] or 'no price or EPS on file'}.")
    else:
        where = {f"under {K.PE_BEGIN[0]}": f"under the {K.PE_BEGIN[0]}–{K.PE_BEGIN[1]} at which most of the biggest winners began",
                 f"{K.PE_BEGIN[0]}–{K.PE_BEGIN[1]}": "in the range at which most of the biggest winners began",
                 f"{K.PE_BEGIN[1]}–{K.PE_EXPANDED[0]}": f"above the {K.PE_BEGIN[0]}–{K.PE_BEGIN[1]} at which most of the biggest winners began",
                 f"{K.PE_EXPANDED[0]}–{K.PE_EXPANDED[1]}": "in the range the winners' P/Es expanded to",
                 f"over {K.PE_EXPANDED[1]}": f"above the {K.PE_EXPANDED[0]}–{K.PE_EXPANDED[1]} the winners' P/Es expanded to"}[r["pe_band"]]
        s = (f"**P/E {pe_txt(r['pe'])}** — the close of {r['price_day']} (₹{r['price']:,.2f}) ÷ the EPS of the four quarters to {r['latest']} "
             f"(₹{r['eps_4q']:,.2f}" + (f" with exceptional items taken out; ₹{r['eps_4q_reported']:,.2f} as reported"
                                        if abs(r["eps_4q"] - r["eps_4q_reported"]) >= 0.005 else "") + f"); {where}" + (f"; a year ago {pe_txt(r['pe_year_ago'])}" if r["pe_year_ago"] is not None else "")
             + ". The P/E is shown, not judged: \"primary consideration should be given to rate of increase of earnings and not P/E\".")
        if r["pe_low_justified"]:
            s += (" **A lower P/E that the earnings explain:** the earnings are decelerating, as at the document's Gillette and Coca-Cola — "
                  "\"so low P/E was justified\".")
        if r["pe_lowest_in_group"]:
            s += (f" **The lowest P/E of its industry** ({r['pe_group_n']} companies with one; their median {pe_txt(r['pe_group_median'])}): "
                  "buying the lowest P/E of a group is \"another wrong use of P/E … the difference is because of a reason\".")
        A.append(s)
    return A


def company_page(c: D.Company, r: dict, as_of: dt.date) -> str:
    A = [f"# {c.symbol} — {c.company}", "",
         f"*Earnings-growth skill · results to {r['latest'] or '—'} ({r['basis'] or '—'} figures) · as of {as_of}*", "",
         headline(r), ""]
    notes = []
    if r["hold"]:
        notes.append("**Hold on (§1):** both sales and earnings growth have accelerated in each of the last 3 quarters.")
    if r["one_quarter_decel"]:
        notes.append("**One quarter of major deceleration** (the latest): the document waits for a second before turning negative.")
    if r["winner_70"]:
        notes.append("**EPS up more than 70%** in the latest quarter, like three of four of the best performers before they took off.")
    if r["growth_slowing"]:
        notes.append("**Annual growth slowing (§2, a red flag):** the latest year's growth is half the earlier rate or less.")
    if r["cyclical_slowdown"]:
        notes.append("**A cyclical with the first hint of an earnings slowdown** — where the document says its rallies falter.")
    if c.lender:
        notes.append("A bank or finance company: its *revenue*, *financing profit* and *financing margin* are read as sales, "
                     "operating profit and operating margin.")
    for x in c.restated:
        notes.append(f"EPS restated by the skill: {x}.")
    A += [n + "\n" for n in notes]
    A += ["![quarterly EPS, sales and annual EPS](../charts/" + fname(c.symbol) + ".png)", "",
          f"**The company.** {'Nifty Total Market member' if r['group'] == 'NTM' else 'Not in the Nifty Total Market: one of the 1,250 largest listed companies by market value'}"
          + (f" (rank {r['rank']})" if r["rank"] else "") + f". Industry: {c.industry or '—'} ({c.broad_industry or '—'}).", "",
          "## The market cycle, weeding out, and the P/E (§2)", ""] + [x + "\n" for x in cycle_lines(r)] + [
          "## Quarterly results", ""] + quarter_table(c) + ["", "## Annual results", ""] + annual_table(c) + [
          "", "## The rules, one by one", "",
          "Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, "
          "the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.", "",
          "| | Rule (from the document) | Measured | Result |", "|---|---|---|---|"]
    icon = {"pass": "✅ pass", "FAIL": "❌ **fail**", "n/a": "— n/a"}
    for x in r["checks"]:
        A.append(f"| {x['group']}{' · core' if x['core'] else ''} | {x['rule']} | {x['measured'].replace('|', '/')} | {icon[x['result']]} |")
    A += ["", "*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in "
          "`QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*", ""]
    return "\n".join(A)


# ---------------------------------------------------------------- the report

def gtxt(r: dict) -> str:
    return R.describe(r["eps_growth"], r["eps_kind"])


def stxt(r: dict) -> str:
    return R.describe(r["sales_growth"], r["sales_kind"])


def _key_growth(r: dict) -> float:
    return r["eps_growth"] if r["eps_growth"] is not None else (99.0 if r["eps_kind"] == R.TURNAROUND else -99.0)


def _med(xs) -> float | None:
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else None


def _share(k: int, n: int) -> str:
    return f"{k / n:.1%}" if n else "—"


def cycle_words(cy: dict | None) -> list[str]:
    """Where the market stands in its cycle, in sentences."""
    if not cy:
        return ["No index history on file to date the market's cycle from."]
    lo, hi = K.BULL_YEARS
    A = [f"The {K.MARKET_INDEX}'s closes on file run from {cy['from']} to {cy['to']} ({cy['history_years']:.1f} years). A *bear market* is read as a "
         f"fall of {K.BEAR_MARKET_FALL:.0%} or more from a high (Skill: the usual convention; the document gives no number)."]
    bears = "; ".join(f"{b['high']} → {b['low']}, down {b['fall']:.1%}" for b in cy["bears"])
    if cy["in_bear"]:
        A.append(f"**The index is in a bear market**: {cy['below_high']:.1%} below its high of {cy['bears'][-1]['high']}. Bear markets on file: {bears}.")
    elif cy["bull_from"]:
        age = cy["bull_years"]
        A.append(f"**Bear markets on file:** {bears}. **The present advance began at the low of {cy['bull_from']}: {age:.1f} years ago** — "
                 + (f"longer than the {lo}–{hi} years the document gives for most bull markets" if age > hi else
                    f"within the {lo}–{hi} years the document gives for most bull markets" if age >= lo else
                    f"younger than the {lo}–{hi} years most bull markets last: its initial phase, by the document's count")
                 + f". The index stands {cy['below_high']:.1%} below its high of {cy['high']}.")
    else:
        A.append(f"No fall of {K.BEAR_MARKET_FALL:.0%} on file: the advance is at least {cy['history_years']:.1f} years old. The index stands "
                 f"{cy['below_high']:.1%} below its high of {cy['high']}.")
    short = [f for f in cy["falls"] if f["fall"] < K.BEAR_MARKET_FALL]
    if short:
        A.append(f"**Falls of {K.CORRECTION_FALL:.0%} or more that stopped short of a bear market:** "
                 + "; ".join(f"{f['high']} → {f['low']}, down {f['fall']:.1%}" for f in short) + "."
                 + (f" From the last of those lows the index is up {cy['since_last_low']:.1%} in {cy['since_last_low_years']:.1f} years — the age of "
                    "the advance for a reader who counts that fall as the bear market." if cy["last_fall"] in short else ""))
    return A


def render(rs: list[dict], as_of: dt.date, cycle: dict | None = None) -> str:
    n = len(rs)
    judged = [r for r in rs if r["latest"]]
    q = sorted([r for r in rs if r["qualifies"]], key=lambda r: (-r["strengtheners"], -_key_growth(r)))
    one = [r for r in rs if len(r["failed_core"]) == 1 and r["latest"]]
    latest_q = Counter(r["latest"] for r in judged).most_common(3)
    A = ["# Earnings growth — NiftyTotalMarket and the 1,250 largest companies", "",
         "The Nifty Total Market's members and the rest of the 1,250 largest listed companies by market value (the *size list*), "
         "judged by the document *Earnings growth*: §1 big or accelerating quarterly earnings per share and sales, §2 big "
         "annual earnings growth and return on equity. **NTM** marks an index member, **Size** the size list.", "",
         f"*As of {as_of} · {n} companies · {len(judged)} with quarterly results to judge · the latest quarter on file: "
         + ", ".join(f"{p} for {k}" for p, k in latest_q) + " · consolidated figures where the company reports them · every "
         "growth figure is against the same quarter (or year) a year earlier, as the document asks.*", "",
         "**A company qualifies** when every core rule passes: EPS up 25%+ in the latest quarter, also without one-offs; "
         "operating profit up; the operating margin not deteriorating; profit up at least as much as sales; sales up 20%+; "
         "no two quarters of major deceleration; at least one other strong company in its industry; EPS up in each of the last "
         "3 years, compounding 25%+ a year, and the latest year's growth not dropped to half an earlier rate of 25%+; return on "
         "equity of 17%+; results not out of date — and the annual rules can be judged (four consecutive years of EPS, a balance "
         "sheet). Each company is also marked a growth stock, a cyclical or a turnaround, and its P/E is shown — never judged.", "",
         "## At a glance", "",
         "| | Companies |", "|---|---:|",
         f"| With quarterly results to judge | {len(judged)} |",
         f"| EPS up 25%+ in the latest quarter (the document's minimum) | {sum(1 for r in judged if (r['eps_kind'] == R.GROWTH and r['eps_growth'] >= K.EPS_MIN_GROWTH) or r['eps_kind'] == R.TURNAROUND)} |",
         f"| EPS up 70%+ (\"three out of 4 showed more than 70%\") | {sum(1 for r in judged if r['winner_70'])} |",
         f"| Sales up 20%+ | {sum(1 for r in judged if r['sales_kind'] == R.GROWTH and r['sales_growth'] >= K.SALES_MIN_GROWTH)} |",
         f"| EPS up in each of the last 3 years | {sum(1 for r in judged if next(x for x in r['checks'] if x['key'] == 'eps_each_year')['result'] == 'pass')} |",
         f"| EPS compounding 25%+ a year over 3 years | {sum(1 for r in judged if r['eps_cagr'] is not None and r['eps_cagr'] >= K.ANNUAL_MIN_GROWTH)} |",
         f"| Return on equity 17%+ | {sum(1 for r in judged if r['roe'] is not None and r['roe'] >= K.ROE_MIN)} |",
         f"| **Every core rule passes — qualify** | **{len(q)}** ({sum(1 for r in q if r['group'] == 'NTM')} NTM, {sum(1 for r in q if r['group'] == 'Size')} Size) |",
         f"| Fail exactly one core rule | {len(one)} |",
         f"| Both sales and earnings accelerating 3 quarters running (\"hold on\") | {sum(1 for r in judged if r['hold'])} |",
         f"| Two quarters of major earnings deceleration | {sum(1 for r in judged if 'decelerating' in r['failed_core'])} |",
         f"| Annual growth dropped to half an earlier rate of 25%+ (a red flag) | {sum(1 for r in judged if r['growth_slowing'])} |",
         f"| Growth stocks · cyclicals · turnarounds · other | {sum(1 for r in judged if r['kind'] == R.GROWTH_STOCK)} · "
         f"{sum(1 for r in judged if r['kind'] == R.CYCLICAL)} · {sum(1 for r in judged if r['kind'] == R.TURNAROUND_STOCK)} · "
         f"{sum(1 for r in judged if r['kind'] == R.OTHER)} |",
         f"| With a P/E (a profit over the last four quarters) · at {K.PE_BEGIN[0]}–{K.PE_BEGIN[1]} times | {sum(1 for r in judged if r['pe'] is not None)} · "
         f"{sum(1 for r in judged if r['pe_band'] == f'{K.PE_BEGIN[0]}–{K.PE_BEGIN[1]}')} |", ""]
    # 1 qualifying
    A += ["## 1. Companies that pass every core rule", "",
          "Ordered by the strengtheners passed (EPS 40%+, three strong quarters, the operating margin rising, no dilution, "
          "accelerating, sales and earnings both accelerating, ROE 25%+, stable annual earnings, a growth stock), then by the latest "
          "quarter's EPS growth. *Kind*: growth, cyclical or turnaround (section 6). *P/E*: the last close ÷ the EPS of the last four "
          "quarters, and a year ago — shown, not judged (section 8).", "",
          "| Company | Group | Industry | Kind | Quarter | EPS vs a year earlier | Sales | OPM (a year earlier) | EPS a year, 3 years | ROE | P/E (a year ago) | Strengtheners | Notes |",
          "|---|---|---|---|---|---:|---:|---|---:|---:|---:|---:|---|"]
    for r in q:
        notes = ", ".join(x for x in ("hold on" if r["hold"] else "", "70%+" if r["winner_70"] else "",
                                       "accelerating" if r["accelerating"] else "",
                                       "1 quarter of deceleration" if r["one_quarter_decel"] else "",
                                       "a cyclical with a hint of slowdown" if r["cyclical_slowdown"] else "",
                                       "lowest P/E of its industry" if r["pe_lowest_in_group"] else "") if x)
        A.append(f"| {link(r['symbol'])} — {r['company']} | {r['group']} | {r['industry']} | {kind_txt(r)} | {r['latest']} | {gtxt(r)} | {stxt(r)} | "
                 f"{_opm(r)} | {R.pct(r['eps_cagr'])} | {R.pct(r['roe'], False)} | {_pe2(r)} | {r['strengtheners']} of {r['strengtheners_judged']} | {notes} |")
    if not q:
        A.append("| None | | | | | | | | | | | | |")
    # 2 near misses
    A += ["", "## 2. Near misses — one core rule fails", "", "Grouped by the rule that fails, the strongest latest quarter first.", ""]
    by_rule = defaultdict(list)
    for r in one:
        by_rule[r["failed_core"][0]].append(r)
    names = {x["key"]: x["rule"] for r in rs for x in r["checks"]}
    for k, lst in sorted(by_rule.items(), key=lambda kv: -len(kv[1])):
        A += [f"**{k.replace('_', ' ')}** — {len(lst)} compan{'y' if len(lst) == 1 else 'ies'}: *{names[k][:160]}*", "",
              "| Company | Group | Industry | Quarter | EPS | Sales | EPS a year, 3 years | ROE | Measured |", "|---|---|---|---|---:|---:|---:|---:|---|"]
        for r in sorted(lst, key=lambda r: -_key_growth(r))[:40]:
            m = next(x["measured"] for x in r["checks"] if x["key"] == k)
            A.append(f"| {link(r['symbol'])} — {r['company']} | {r['group']} | {r['industry']} | {r['latest']} | {gtxt(r)} | {stxt(r)} | "
                     f"{R.pct(r['eps_cagr'])} | {R.pct(r['roe'], False)} | {m.replace('|', '/')[:150]} |")
        if len(lst) > 40:
            A.append(f"| … and {len(lst) - 40} more (see section 11) | | | | | | | | |")
        A.append("")
    # 3 the biggest quarterly increases
    big = sorted([r for r in judged if r["winner_70"] and r["sales_kind"] == R.GROWTH and r["sales_growth"] >= K.SALES_MIN_GROWTH],
                 key=lambda r: -_key_growth(r))
    A += ["## 3. The biggest quarterly increases — EPS up 70%+ on sales up 20%+", "",
          "\"From the best performing 600 stocks, three out of 4 showed more than 70% earnings increase in the latest quarter before "
          "they took off.\" These pass that test; the core rules they fail are named.", "",
          "| Company | Group | Industry | Quarter | EPS | Sales | EPS a year, 3 years | ROE | Qualifies / fails |", "|---|---|---|---|---:|---:|---:|---:|---|"]
    for r in big[:80]:
        A.append(f"| {link(r['symbol'])} — {r['company']} | {r['group']} | {r['industry']} | {r['latest']} | {gtxt(r)} | {stxt(r)} | "
                 f"{R.pct(r['eps_cagr'])} | {R.pct(r['roe'], False)} | {status(r)} |")
    if len(big) > 80:
        A.append(f"| … and {len(big) - 80} more | | | | | | | | |")
    # 4 hold on, and deceleration
    hold = sorted([r for r in judged if r["hold"]], key=lambda r: -_key_growth(r))
    dec2 = sorted([r for r in judged if "decelerating" in r["failed_core"]], key=lambda r: r["symbol"])
    dec1 = sorted([r for r in judged if r["one_quarter_decel"]], key=lambda r: r["symbol"])
    A += ["", "## 4. Acceleration and deceleration", "",
          f"**Hold on — sales and earnings growth both accelerating for the last 3 quarters** ({len(hold)}): \"you should not get "
          "impatient and sell, hold on.\"", "",
          "| Company | Group | Industry | Quarter | EPS | Sales | Qualifies / fails |", "|---|---|---|---|---:|---:|---|"]
    A += [f"| {link(r['symbol'])} — {r['company']} | {r['group']} | {r['industry']} | {r['latest']} | {gtxt(r)} | {stxt(r)} | "
          f"{status(r)} |" for r in hold] or ["| None | | | | | | |"]
    A += ["", f"**Two quarters of major earnings deceleration** ({len(dec2)}): \"can be trouble for the stock\" — growth that "
          "was 40%+ fell under half of it, and under 25%, in each of the last two quarters.", "",
          ", ".join(link(r["symbol"]) for r in dec2) or "None.", "",
          f"**One quarter of major deceleration — wait for the next** ({len(dec1)}): \"before turning negative on a stock on basis "
          "of 1 quarter wait for 2 quarters.\"", "", ", ".join(link(r["symbol"]) for r in dec1) or "None.", ""]
    # 5 industries
    ind = defaultdict(list)
    for r in judged:
        if r["industry"]:
            ind[r["industry"]].append(r)
    rows = []
    for name, lst in ind.items():
        strong = [r for r in lst if r["_strong"]]
        gs = [r["eps_growth"] for r in lst if r["eps_growth"] is not None]
        rows.append((len(strong), len(lst), name, statistics.median(gs) if gs else None, strong, [r for r in lst if r["qualifies"]]))
    rows.sort(key=lambda x: (-x[0], -x[1]))
    A += ["## 5. Industry groups — \"check other stocks in the group\"", "",
          "Industries by how many of their companies are strong now (EPS up 25%+ on sales up 20%+ in the latest quarter). A company "
          "needs at least one other strong company in its industry to qualify.", "",
          "| Industry | Companies | Strong now | Median EPS growth | Strong | Qualify |", "|---|---:|---:|---:|---|---|"]
    for s_, t, name, med, strong, qual in rows[:40]:
        A.append(f"| {name} | {t} | {s_} | {R.pct(med)} | {', '.join(r['symbol'] for r in strong[:8])}{' …' if len(strong) > 8 else ''} | "
                 f"{', '.join(link(r['symbol']) for r in qual)} |")
    A += [""] + cycle_section(rs, judged, q, one, cycle) + weed_section(judged) + pe_section(judged, q)
    # 9 why companies fail
    fails = Counter(k for r in judged for k in r["failed_core"])
    na = Counter(x["key"] for r in judged for x in r["checks"] if x["core"] and x["result"] == "n/a")
    A += ["## 9. Why companies fail — each core rule", "", f"Of the {len(judged)} companies with results (a company can fail several):", "",
          "| Rule | Fails | Cannot be judged |", "|---|---:|---:|"]
    for k in [x["key"] for x in judged[0]["checks"] if x["core"]] if judged else []:
        A.append(f"| {k.replace('_', ' ')}: {names[k][:110]} | {fails.get(k, 0)} | {na.get(k, 0)} |")
    # method
    A += ["", "## 10. How the document's rules are read", "", "| Document | Measured as |", "|---|---|"] + [f"| {a} | {b} |" for a, b in R.METHOD]
    # every company
    A += ["", "## 11. Every company", "", "| Company | Group | Industry | Kind | Quarter | EPS | Sales | EPS a year, 3 years | ROE | P/E | Status |",
          "|---|---|---|---|---|---:|---:|---:|---:|---:|---|"]
    for r in sorted(rs, key=lambda r: r["symbol"]):
        st = status(r)
        A.append(f"| {link(r['symbol'])} — {r['company']} | {r['group']} | {r['industry']} | {kind_txt(r)} | {r['latest'] or '—'} | {gtxt(r)} | {stxt(r)} | "
                 f"{R.pct(r['eps_cagr'])} | {R.pct(r['roe'], False)} | {pe_txt(r['pe'])} | {st} |")
    A += ["", "*Source: the companies' reported results (quarterly and annual profit and loss, balance sheets), refreshed by "
          "`QuarterlyResults/fetch_financials.py`; groups and ranks from `PriceVolume/`.*", ""]
    return "\n".join(A)


def _pe2(r: dict) -> str:
    return pe_txt(r["pe"]) + (f" ({pe_txt(r['pe_year_ago'])})" if r["pe"] is not None and r["pe_year_ago"] is not None else "")


def _row(r: dict, *cells: str) -> str:
    return f"| {link(r['symbol'])} — {r['company']} | {r['group']} | {r['industry']} | " + " | ".join(cells) + " |"


def cycle_section(rs: list[dict], judged: list[dict], q: list[dict], one: list[dict], cycle: dict | None) -> list[str]:
    """Section 6: the market's cycle, and the companies as growth stocks, cyclicals and turnarounds."""
    kinds = (R.GROWTH_STOCK, R.CYCLICAL, R.TURNAROUND_STOCK, R.OTHER)
    A = ["## 6. The market cycle — growth, cyclical and turnaround stocks", "",
         "\"Most bull markets last 2-4 years and are followed by a bear market. Growth companies lead the initial phase of bull market … "
         "Cyclical stocks like steel, chemicals, paper, rubber, autos and machinery usually lack in initial bull market … Three of the 4 "
         "big market winners were growth stocks, one in four was a cyclical or turnaround.\"", ""] + [x + "\n" for x in cycle_words(cycle)] + [
         "**Every company by kind.** *Cyclical*: in one of the industries the document names, by the source's industry (the mapping is in "
         "section 10). *Turnaround*: a loss turned to profit — the latest quarter against a year earlier, or a loss in one of the three years "
         "before the latest year's profit. *Growth*: neither, and EPS compounding 25%+ a year over 3 years. *Other*: none of these.", "",
         "| Kind | Companies | Strong latest quarter | Median EPS growth, latest quarter | Qualify | One core rule short | Median P/E |",
         "|---|---:|---:|---:|---:|---:|---:|"]
    for k in kinds:
        lst = [r for r in judged if r["kind"] == k]
        A.append(f"| {KIND_WORDS[k].capitalize()} | {len(lst)} | {sum(1 for r in lst if r['_strong'])} ({_share(sum(1 for r in lst if r['_strong']), len(lst))}) | "
                 f"{R.pct(_med(r['eps_growth'] for r in lst))} | {sum(1 for r in lst if r['qualifies'])} | "
                 f"{sum(1 for r in lst if r in one)} | {pe_txt(_med(r['pe'] for r in lst))} |")
    gq = sum(1 for r in q if r["kind"] == R.GROWTH_STOCK)
    A += ["", f"**Of the {len(q)} companies that qualify, {gq} are growth stocks ({_share(gq, len(q))}), "
          f"{sum(1 for r in q if r['kind'] == R.CYCLICAL)} cyclicals and {sum(1 for r in q if r['kind'] == R.TURNAROUND_STOCK)} turnarounds** — "
          "the document's winners were three growth stocks in four.", ""]
    slow = sorted([r for r in judged if r["cyclical_slowdown"] and (r["qualifies"] or r in one or r["_strong"])],
                  key=lambda r: (not r["qualifies"], len(r["failed_core"]), r["symbol"]))
    A += [f"**Cyclicals with the first hint of an earnings slowdown** ({len(slow)} that qualify, are one rule short, or have a strong latest quarter): "
          "\"Rallies in cyclical stocks tend to be more short lived and falter on the first hint of recession or earnings slowdown.\" The hint: the "
          "latest quarter's EPS lower than a year earlier, or its growth below both the quarter before's and the average of the three before.", "",
          "| Company | Group | Industry | Quarter | EPS | Sales | The hint | Qualifies / fails |", "|---|---|---|---|---:|---:|---|---|"]
    A += [_row(r, r["latest"], gtxt(r), stxt(r), r["slowdown_hint"], status(r)) for r in slow[:40]] or ["| None | | | | | | | |"]
    if len(slow) > 40:
        A.append(f"| … and {len(slow) - 40} more | | | | | | | |")
    yg = sorted([r for r in judged if r["young"] and r["kind"] == R.GROWTH_STOCK and (r["qualifies"] or r in one)],
                key=lambda r: (not r["qualifies"], -_key_growth(r)))
    A += ["", f"**Young growth stocks that qualify or are one rule short** ({len(yg)}): \"Young growth stocks will typically dominate for atleast 2 "
          f"bull market cycles.\" Young: listed on NSE within {K.YOUNG_CYCLES * K.BULL_YEARS[1]} years.", "",
          "| Company | Group | Industry | Listed | Quarter | EPS | Sales | EPS a year, 3 years | P/E | Qualifies / fails |", "|---|---|---|---|---|---:|---:|---:|---:|---|"]
    A += [_row(r, r["listed"], r["latest"], gtxt(r), stxt(r), R.pct(r["eps_cagr"]), pe_txt(r["pe"]), status(r)) for r in yg] or ["| None | | | | | | | | | |"]
    return A + [""]


def weed_section(judged: list[dict]) -> list[str]:
    """Section 7: three years of growth, and growth dropping from its earlier rate."""
    res = lambda r, k: next(x for x in r["checks"] if x["key"] == k)["result"]                     # noqa: E731
    can = [r for r in judged if res(r, "eps_each_year") != "n/a"]
    out = sum(1 for r in can if res(r, "eps_each_year") == "FAIL")
    slow = sorted([r for r in judged if r["growth_slowing"]], key=lambda r: (len(r["failed_core"]), -(r["annual_earlier"] or 0)))
    only = [r for r in slow if r["failed_core"] == ["growth_slowing"]]
    A = ["## 7. Weeding out the losers", "",
         f"**\"Insisting on 3 years of earnings growth will help weed out {K.WEED_OUT_SHARE:.0%} of the stocks.\"** Of the {len(can)} companies with four "
         f"consecutive years of EPS on file, {out} ({_share(out, len(can))}) do not have EPS up in each of the last 3 years.", "",
         f"**\"If the growth rates drop from the earlier rates that is a red flag. Example YoY annual growth of 30% if drops to 10-15%.\"** "
         f"{len(slow)} companies grew EPS {K.SLOW_FROM:.0%}+ a year over the two years before the latest and then half that rate or less, and under "
         f"{K.ANNUAL_MIN_GROWTH:.0%}, in the latest year. {len(only)} of them pass every other core rule"
         + (": " + ", ".join(link(r["symbol"]) for r in only) if only else "") + ". Those that fail the fewest other rules:", "",
         "| Company | Group | Industry | EPS a year, the two years before | The latest year | Quarter | EPS, latest quarter | Sales | Qualifies / fails |",
         "|---|---|---|---:|---:|---|---:|---:|---|"]
    A += [_row(r, R.pct(r["annual_earlier"]), R.pct(r["annual_latest"]), r["latest"], gtxt(r), stxt(r), status(r)) for r in slow[:40]] or ["| None | | | | | | | | |"]
    if len(slow) > 40:
        A.append(f"| … and {len(slow) - 40} more (section 11) | | | | | | | | |")
    return A + [""]


def pe_section(judged: list[dict], q: list[dict]) -> list[str]:
    """Section 8: the P/E, shown beside the earnings and never judged."""
    b0, b1 = K.PE_BEGIN
    x0, x1 = K.PE_EXPANDED
    bands = [f"under {b0}", f"{b0}–{b1}", f"{b1}–{x0}", f"{x0}–{x1}", f"over {x1}", "none"]
    label = {bands[0]: f"Under {b0}", bands[1]: f"{b0}–{b1} — where most of the biggest winners began", bands[2]: f"{b1}–{x0}",
             bands[3]: f"{x0}–{x1} — where the winners' P/Es expanded to", bands[4]: f"Over {x1}", "none": "No P/E (a loss over four quarters, or too few quarters)"}
    strong = [r for r in judged if r["_strong"]]
    A = ["## 8. The P/E — shown, not a rule", "",
         f"\"Beginning P/Es of most biggest winners ranged from {b0}-{b1}, and P/E expansion varied from {x0}-{x1}. Primary consideration should be "
         "given to rate of increase of earnings (earnings growth) and not P/E.\" The P/E here is the last close ÷ the EPS of the last four "
         "quarters, with exceptional items taken out. No company passes or fails on it.", "",
         "| P/E | All companies | Strong latest quarter | Qualify |", "|---|---:|---:|---:|"]
    for b in bands:
        A.append(f"| {label[b]} | {sum(1 for r in judged if r['pe_band'] == b)} | {sum(1 for r in strong if r['pe_band'] == b)} | {sum(1 for r in q if r['pe_band'] == b)} |")
    qp = [r for r in q if r["pe"] is not None]
    over = sum(1 for r in qp if r["pe"] >= b0)
    A += ["", f"**\"If you were not willing to buy growth stocks at {b0}-{b1} times earnings, you automatically eliminated biggest winners.\"** Of the "
          f"{len(qp)} qualifiers with a P/E, {over} trade at {b0} times earnings or more: a limit of {b0} would drop them.", "",
          "**\"High P/Es signal a bull market\"; \"cyclical stocks usually have lower P/E\".** The median P/E, today and a year ago (the companies with "
          "both):", "", "| | Companies | Median P/E today | A year ago |", "|---|---:|---:|---:|"]
    for name, lst in (("All companies", judged), ("Growth stocks", [r for r in judged if r["kind"] == R.GROWTH_STOCK]),
                      ("Cyclicals", [r for r in judged if r["kind"] == R.CYCLICAL]), ("Turnarounds", [r for r in judged if r["kind"] == R.TURNAROUND_STOCK]),
                      ("Other", [r for r in judged if r["kind"] == R.OTHER]), ("Companies that qualify", q)):
        both = [r for r in lst if r["pe"] is not None and r["pe_year_ago"] is not None]
        A.append(f"| {name} | {len(both)} | {pe_txt(_med(r['pe'] for r in both))} | {pe_txt(_med(r['pe_year_ago'] for r in both))} |")
    comp = sorted([r for r in strong if r["profits_rising"] and r["pe"] is not None and r["pe_year_ago"] is not None and r["pe"] < r["pe_year_ago"]],
                  key=lambda r: (len(r["failed_core"]), r["pe"] / r["pe_year_ago"]))
    A += ["", f"**Earnings rising, the P/E compressed** ({len(comp)}): \"companies whose profits have risen quarter [on] quarter but they are held by the "
          "general bear market. It compresses the P/E ratio of the stocks to the extent that it attracts institutions.\" EPS up on a year earlier "
          "in each of the last four quarters, a strong latest quarter, and a P/E lower than a year ago — those failing the fewest core rules first.", "",
          "| Company | Group | Industry | Kind | Quarter | EPS | Sales | P/E | A year ago | Change | Qualifies / fails |", "|---|---|---|---|---|---:|---:|---:|---:|---:|---|"]
    A += [_row(r, kind_txt(r), r["latest"], gtxt(r), stxt(r), pe_txt(r["pe"]), pe_txt(r["pe_year_ago"]), R.pct(r["pe"] / r["pe_year_ago"] - 1), status(r))
          for r in comp[:40]] or ["| None | | | | | | | | | | |"]
    if len(comp) > 40:
        A.append(f"| … and {len(comp) - 40} more | | | | | | | | | | |")
    just = sorted([r for r in judged if r["pe_low_justified"]], key=lambda r: r["pe"])
    A += ["", f"**A low P/E that the earnings explain** ({len(just)}): \"Gillete and Coca-Cola looked attractive buys because [the] P/Es looked more "
          f"attractive but the earnings at both were showing a material decelartion. So low P/E was justified.\" A P/E under {b0}, or lower than a year "
          "ago, on a company with a major deceleration of quarterly earnings (one quarter or two) or annual growth dropped to half its earlier rate. "
          "The lowest P/Es:", "",
          "| Company | Group | Industry | P/E | A year ago | EPS, latest quarter | EPS a year: two years before → latest | Deceleration |", "|---|---|---|---:|---:|---:|---|---|"]
    A += [_row(r, pe_txt(r["pe"]), pe_txt(r["pe_year_ago"]), gtxt(r), f"{R.pct(r['annual_earlier'])} → {R.pct(r['annual_latest'])}",
               ", ".join(x for x in ("2 quarters" if "decelerating" in r["failed_core"] else "", "1 quarter" if r["one_quarter_decel"] else "",
                                     "annual growth slowing" if r["growth_slowing"] else "") if x)) for r in just[:30]] or ["| None | | | | | | | |"]
    if len(just) > 30:
        A.append(f"| … and {len(just) - 30} more | | | | | | | |")
    low = sorted([r for r in judged if r["pe_lowest_in_group"]], key=lambda r: (-r["pe_group_n"], r["industry"]))
    fl = [len(r["failed_core"]) for r in low]
    A += ["", f"**The lowest P/E of each industry group** ({len(low)} industries with {K.PE_GROUP_MIN}+ companies that have a P/E): \"Another wrong use of "
          "P/E ratio is for buying the stock in an industry group with the lowest p/E. The difference is because of a reason.\" "
          f"Of these {len(low)} companies, {sum(1 for r in low if r['qualifies'])} qualify; they fail a median of "
          f"{statistics.median(fl) if fl else 0:g} core rules. The largest industries:", "",
          "| Industry | Companies with a P/E | Median P/E | The lowest | Its P/E | The reason — qualifies / fails |", "|---|---:|---:|---|---:|---|"]
    A += [f"| {r['industry']} | {r['pe_group_n']} | {pe_txt(r['pe_group_median'])} | {link(r['symbol'])} — {r['company']} | {pe_txt(r['pe'])} | {status(r)} |"
          for r in low[:40]] or ["| None | | | | | |"]
    if len(low) > 40:
        A.append(f"| … and {len(low) - 40} more industries | | | | | |")
    return A + [""]


def _opm(r: dict) -> str:
    if r["opm"] is None:
        return "—"
    return f"{r['opm']:.0f}% ({r['opm_year_ago']:.0f}%)" if r["opm_year_ago"] is not None else f"{r['opm']:.0f}%"


# ---------------------------------------------------------------- run

def judge_all(as_of: dt.date) -> list[tuple[D.Company, dict]]:
    """Every company of the universe, loaded and judged: [(the company's figures, its record)]. Nothing is written —
    run() writes the pages and the report from this, and the TechnicalAnalysis skill reads it as it is."""
    uni = D.universe()
    loaded = [base(m) for m in uni]
    # the group check: other companies of the industry (else of the broad industry) strong now
    by_ind, by_broad = defaultdict(list), defaultdict(list)
    for c, b in loaded:
        if c.industry:
            by_ind[c.industry].append((c, b))
        if c.broad_industry:
            by_broad[c.broad_industry].append((c, b))
    out = []
    for c, b in loaded:
        if c.industry and len(by_ind[c.industry]) > 1:
            level, name, pool = "industry", c.industry, by_ind[c.industry]
        elif c.broad_industry and len(by_broad[c.broad_industry]) > 1:
            level, name, pool = "broad industry", c.broad_industry, by_broad[c.broad_industry]
        else:
            level, name, pool = "industry", c.industry or c.broad_industry, None
        peers = None if pool is None else sorted([(o.symbol, o.company, ob["eps_growth"]) for o, ob in pool if o.symbol != c.symbol and ob["strong"]],
                                                 key=lambda x: -(x[2] if x[2] is not None else 99))
        r = judge(c, R.group_check(c, peers, level, name), as_of)
        r["_strong"] = bool(b["strong"])
        out.append((c, r))
    mark_lowest_pe([r for _, r in out])
    return out


def mark_lowest_pe(rs: list[dict]) -> None:
    """In every industry with enough companies that have a P/E: its median, and which company has the lowest."""
    by_ind = defaultdict(list)
    for r in rs:
        if r["industry"] and r["pe"] is not None:
            by_ind[r["industry"]].append(r)
    for lst in by_ind.values():
        if len(lst) < K.PE_GROUP_MIN:
            continue
        m = statistics.median(r["pe"] for r in lst)
        low = min(lst, key=lambda r: (r["pe"], r["symbol"]))
        for r in lst:
            r["pe_group_n"], r["pe_group_median"], r["pe_lowest_in_group"] = len(lst), m, r is low


def run(as_of: dt.date, only: list[str], charts: bool, workers: int = 4) -> list[dict]:
    out = judge_all(as_of)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "companies").mkdir(exist_ok=True)
    (OUT / "charts").mkdir(exist_ok=True)
    want = set(only) if only else None
    todo = [(c, r) for c, r in out if want is None or c.symbol in want]
    for c, r in todo:
        (OUT / "companies" / f"{fname(c.symbol)}.md").write_text(company_page(c, r, as_of))
    if charts:
        import chart as CH                                                     # noqa: PLC0415

        def draw(cr):
            c, r = cr
            sub = (f"{r['latest']}: EPS {gtxt(r)}, {'revenue' if r['lender'] else 'sales'} {stxt(r)} on a year earlier · "
                   + ("qualifies" if r["qualifies"] else f"fails {len(r['failed_core'])} core rule(s)")) if r["latest"] else "no quarterly results"
            CH.draw(c, OUT / "charts" / f"{fname(c.symbol)}.png", sub)
        with cf.ThreadPoolExecutor(max_workers=1) as ex:                       # matplotlib: one at a time
            list(ex.map(draw, todo))
    rs = [r for _, r in out]
    cycle = R.market_cycle(D.index_closes(), as_of)
    (OUT / "EARNINGS_GROWTH_REPORT.md").write_text(render(rs, as_of, cycle))
    keys = [x["key"] for x in rs[0]["checks"]] if rs else []
    with open(OUT / "_earnings.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["symbol", "company", "group", "rank", "industry", "broad_industry", "lender", "basis", "latest_quarter", "eps",
                    "eps_growth", "sales_growth", "opm", "opm_year_ago", "eps_cagr_3y", "roe", "roe_year", "qualifies", "failed_core",
                    "strengtheners", "hold", "accelerating", "eps_70", "kind", "young", "listed", "cyclical_slowdown", "annual_eps_growth_earlier",
                    "annual_eps_growth_latest", "price", "eps_4q", "pe", "pe_year_ago", "pe_low_justified", "pe_lowest_in_group"]
                   + [f"rule_{k}" for k in keys])
        for r in sorted(rs, key=lambda r: r["symbol"]):
            res = {x["key"]: x["result"] for x in r["checks"]}
            w.writerow([r["symbol"], r["company"], r["group"], r["rank"] or "", r["industry"], r["broad_industry"], r["lender"], r["basis"],
                        r["latest"] or "", r["eps"] if r["eps"] is not None else "",
                        "" if r["eps_growth"] is None else round(r["eps_growth"], 4) if r["eps_kind"] == R.GROWTH or r["eps_growth"] is not None else r["eps_kind"],
                        "" if r["sales_growth"] is None else round(r["sales_growth"], 4), r["opm"] if r["opm"] is not None else "",
                        r["opm_year_ago"] if r["opm_year_ago"] is not None else "", "" if r["eps_cagr"] is None else round(r["eps_cagr"], 4),
                        "" if r["roe"] is None else round(r["roe"], 4), r["roe_year"], r["qualifies"], " ".join(r["failed_core"]),
                        r["strengtheners"], r["hold"], r["accelerating"], r["winner_70"], r["kind"], "" if r["young"] is None else r["young"],
                        r["listed"] or "", r["cyclical_slowdown"]] + ["" if r[k] is None else round(r[k], 4) for k in
                                                                     ("annual_earlier", "annual_latest", "price", "eps_4q", "pe", "pe_year_ago")]
                       + [r["pe_low_justified"], r["pe_lowest_in_group"]] + [res.get(k, "") for k in keys])
    with gzip.open(OUT / LATEST, "wt") as fh:
        json.dump({"as_of": as_of.isoformat(), "market_cycle": cycle, "companies": rs}, fh, default=str)
    return rs


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--as-of", default=None)
    ap.add_argument("--only", default="")
    ap.add_argument("--no-charts", action="store_true")
    args = ap.parse_args()
    as_of = dt.date.fromisoformat(args.as_of) if args.as_of else dt.date.today()
    only = [s.strip().upper() for s in args.only.split(",") if s.strip()]
    rs = run(as_of, only, not args.no_charts)
    print(f"[earnings] {len(rs)} companies; {sum(1 for r in rs if r['latest'])} with results; "
          f"{sum(1 for r in rs if r['qualifies'])} qualify; report {OUT / 'EARNINGS_GROWTH_REPORT.md'}")


if __name__ == "__main__":
    main()
