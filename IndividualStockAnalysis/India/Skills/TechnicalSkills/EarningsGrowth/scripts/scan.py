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
    c = D.load(m["symbol"], m["company"], m["group"], m["rank"])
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
    return {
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
        "one_quarter_decel": "one quarter of major deceleration" in dec, "restated": c.restated,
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
    if c.lender:
        notes.append("A bank or finance company: its *revenue*, *financing profit* and *financing margin* are read as sales, "
                     "operating profit and operating margin.")
    for x in c.restated:
        notes.append(f"EPS restated by the skill: {x}.")
    A += [n + "\n" for n in notes]
    A += ["![quarterly EPS, sales and annual EPS](../charts/" + fname(c.symbol) + ".png)", "",
          f"**The company.** {'Nifty Total Market member' if r['group'] == 'NTM' else 'Not in the Nifty Total Market: one of the 1,250 largest listed companies by market value'}"
          + (f" (rank {r['rank']})" if r["rank"] else "") + f". Industry: {c.industry or '—'} ({c.broad_industry or '—'}).", "",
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


def render(rs: list[dict], as_of: dt.date) -> str:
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
         "3 years, compounding 25%+ a year; return on equity of 17%+; results not out of date — and the annual rules can be "
         "judged (four consecutive years of EPS, a balance sheet).", "",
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
         f"| Two quarters of major earnings deceleration | {sum(1 for r in judged if 'decelerating' in r['failed_core'])} |", ""]
    # 1 qualifying
    A += ["## 1. Companies that pass every core rule", "",
          "Ordered by the strengtheners passed (EPS 40%+, three strong quarters, the operating margin rising, no dilution, "
          "accelerating, sales and earnings both accelerating, ROE 25%+, stable annual earnings), then by the latest quarter's EPS growth.", "",
          "| Company | Group | Industry | Quarter | EPS vs a year earlier | Sales | OPM (a year earlier) | EPS a year, 3 years | ROE | Strengtheners | Notes |",
          "|---|---|---|---|---:|---:|---|---:|---:|---:|---|"]
    for r in q:
        notes = ", ".join(x for x in ("hold on" if r["hold"] else "", "70%+" if r["winner_70"] else "",
                                       "accelerating" if r["accelerating"] else "",
                                       "1 quarter of deceleration" if r["one_quarter_decel"] else "") if x)
        A.append(f"| {link(r['symbol'])} — {r['company']} | {r['group']} | {r['industry']} | {r['latest']} | {gtxt(r)} | {stxt(r)} | "
                 f"{_opm(r)} | {R.pct(r['eps_cagr'])} | {R.pct(r['roe'], False)} | {r['strengtheners']} of {r['strengtheners_judged']} | {notes} |")
    if not q:
        A.append("| None | | | | | | | | | | |")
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
            A.append(f"| … and {len(lst) - 40} more (see section 7) | | | | | | | | |")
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
    # 6 why companies fail
    fails = Counter(k for r in judged for k in r["failed_core"])
    na = Counter(x["key"] for r in judged for x in r["checks"] if x["core"] and x["result"] == "n/a")
    A += ["", "## 6. Why companies fail — each core rule", "", f"Of the {len(judged)} companies with results (a company can fail several):", "",
          "| Rule | Fails | Cannot be judged |", "|---|---:|---:|"]
    for k in [x["key"] for x in judged[0]["checks"] if x["core"]] if judged else []:
        A.append(f"| {k.replace('_', ' ')}: {names[k][:110]} | {fails.get(k, 0)} | {na.get(k, 0)} |")
    # method
    A += ["", "## 7. How the document's rules are read", "", "| Document | Measured as |", "|---|---|"] + [f"| {a} | {b} |" for a, b in R.METHOD]
    # every company
    A += ["", "## 8. Every company", "", "| Company | Group | Industry | Quarter | EPS | Sales | EPS a year, 3 years | ROE | Status |",
          "|---|---|---|---|---:|---:|---:|---:|---|"]
    for r in sorted(rs, key=lambda r: r["symbol"]):
        st = status(r)
        A.append(f"| {link(r['symbol'])} — {r['company']} | {r['group']} | {r['industry']} | {r['latest'] or '—'} | {gtxt(r)} | {stxt(r)} | "
                 f"{R.pct(r['eps_cagr'])} | {R.pct(r['roe'], False)} | {st} |")
    A += ["", "*Source: the companies' reported results (quarterly and annual profit and loss, balance sheets), refreshed by "
          "`QuarterlyResults/fetch_financials.py`; groups and ranks from `PriceVolume/`.*", ""]
    return "\n".join(A)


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
    return out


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
    (OUT / "EARNINGS_GROWTH_REPORT.md").write_text(render(rs, as_of))
    keys = [x["key"] for x in rs[0]["checks"]] if rs else []
    with open(OUT / "_earnings.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["symbol", "company", "group", "rank", "industry", "broad_industry", "lender", "basis", "latest_quarter", "eps",
                    "eps_growth", "sales_growth", "opm", "opm_year_ago", "eps_cagr_3y", "roe", "roe_year", "qualifies", "failed_core",
                    "strengtheners", "hold", "accelerating", "eps_70"] + [f"rule_{k}" for k in keys])
        for r in sorted(rs, key=lambda r: r["symbol"]):
            res = {x["key"]: x["result"] for x in r["checks"]}
            w.writerow([r["symbol"], r["company"], r["group"], r["rank"] or "", r["industry"], r["broad_industry"], r["lender"], r["basis"],
                        r["latest"] or "", r["eps"] if r["eps"] is not None else "",
                        "" if r["eps_growth"] is None else round(r["eps_growth"], 4) if r["eps_kind"] == R.GROWTH or r["eps_growth"] is not None else r["eps_kind"],
                        "" if r["sales_growth"] is None else round(r["sales_growth"], 4), r["opm"] if r["opm"] is not None else "",
                        r["opm_year_ago"] if r["opm_year_ago"] is not None else "", "" if r["eps_cagr"] is None else round(r["eps_cagr"], 4),
                        "" if r["roe"] is None else round(r["roe"], 4), r["roe_year"], r["qualifies"], " ".join(r["failed_core"]),
                        r["strengtheners"], r["hold"], r["accelerating"], r["winner_70"]] + [res.get(k, "") for k in keys])
    with gzip.open(OUT / LATEST, "wt") as fh:
        json.dump({"as_of": as_of.isoformat(), "companies": rs}, fh, default=str)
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
