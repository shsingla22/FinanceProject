"""
verify.py — checks of the last run (analyse.py) against things its own code did not decide.

  T1 coverage        every company of the universe has a record, a page and — with a price history — a chart of the
                     expected size that is not blank; the page shows that chart
  T2 chart patterns  the patterns in the run are the ChartPattern skill's own, compared with that skill's last scan
                     (chart_pattern_latest.json.gz): the same patterns, stages, pivots, breakout days and verdicts
  T3 earnings        the earnings verdicts in the run are the EarningsGrowth skill's own, compared with that skill's last
                     scan (earnings_latest.json.gz)
  T4 result dates    how each result inside the price history is dated; every dated announcement falls after its
                     quarter's end and within 120 days; a company's announcements come in the order of its quarters;
                     where a quarter has both a filing that names its results and a board meeting's outcome, how often
                     the two fall on the same day (worked again from the filings)
  T5 no look-ahead   for every pattern, the quarter whose earnings it is read against was announced on or before the
                     breakout (re-worked from the announcement's own day and time and the trading days) and no later
                     quarter had been
  T6 today's view    the earnings as known today equal the EarningsGrowth skill's own record of the company
  T7 reactions       the price's move on each result, re-worked here from the bars and the index by a separate few lines
  T8 the report      the counts the report prints (both qualify; the table of states) equal a recount of the records;
                     _technical.csv has one row per company with the same states
  T9 closer looks    section 3 lists exactly the companies with a breakout in the ChartPattern skill's last month, and
                     section 4 exactly those whose earnings qualify or are one core rule short (recounted here from the
                     records, without the report's code); the volume a breakout needs is re-worked from the price files
  T10 P/E, the low   the P/E on the day of every breakout re-worked by separate code — that day's close ÷ the four
                     quarters whose results had a first tradable session by then, exceptional items out — and each
                     stock's change since the market's last low re-worked from the bars
  T11 ratings        every rating added up again from its parts and its parts from their measures; the grade against
                     the score; the measures the documents give figures for (EPS, sales, the 3-year rate, return on
                     equity), the pattern's share of core rules, the relative strength and the 3-week volume reading
                     scored again from the record by separate code; the report's count of each grade against a recount

  python3 verify.py                → TECHNICAL_ANALYSIS_EVAL.md and _eval.json beside the report
Exit code 1 when a hard check fails (T1, T2, T3, T5, T6, T7, T8, T9, T10 or T11).
"""
from __future__ import annotations

import bisect
import csv
import datetime as dt
import gzip
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np                                 # noqa: E402

import analyse as A                                # noqa: E402
import results as RS                               # noqa: E402
import settings as T                               # noqa: E402
from skills import CP, EG, INDIA, load             # noqa: E402

CAP = 25
TOL = 1e-9
P_KEYS = ("key", "stage", "qualifies", "pivot", "start_date", "end_date", "breakout_date", "failed_core", "depth")
E_KEYS = ("latest", "eps_growth", "eps_kind", "sales_growth", "sales_kind", "qualifies", "failed_core", "hold", "_strong",
          "kind", "young", "cyclical_slowdown", "growth_slowing", "pe", "pe_year_ago", "pe_low_justified", "pe_lowest_in_group")
PE_TOL = 0.005
FILINGS = INDIA / "QuarterlyResults" / "NiftyTotalMarket" / "_result_filings.csv.gz"
LATE_DAYS = 120


def _gz(path: Path):
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        return json.load(fh)


def same(a, b) -> bool:
    if isinstance(a, float) or isinstance(b, float):
        return a is not None and b is not None and abs(a - b) <= 1e-6
    return a == b


# ---------------------------------------------------------------- T1

def t1_coverage(recs: dict[str, dict], universe: list[str]) -> dict:
    from PIL import Image                                      # noqa: PLC0415
    gaps = []
    for s in universe:
        r = recs.get(s)
        if r is None:
            gaps.append(f"{s}: no record")
            continue
        page = A.OUT / "companies" / f"{A.fname(s)}.md"
        if not page.exists():
            gaps.append(f"{s}: no page")
            continue
        text = page.read_text()
        for h in ("## The connections", "## The chart — the ChartPattern skill's verdict", "## The earnings — the EarningsGrowth skill's verdict"):
            if h not in text:
                gaps.append(f"{s}: the page lacks “{h}”")
        png = A.OUT / "charts" / f"{A.fname(s)}.png"
        if r["price_history"]:
            if not png.exists():
                gaps.append(f"{s}: no chart")
                continue
            if f"../charts/{A.fname(s)}.png" not in text:
                gaps.append(f"{s}: the page does not show its chart")
            with Image.open(png) as im:
                if im.size[0] < 900 or im.size[1] < 1000:
                    gaps.append(f"{s}: the chart is {im.size[0]}×{im.size[1]}")
                elif len(im.convert("L").getcolors(256) or range(99)) < 8:
                    gaps.append(f"{s}: the chart is blank")
    extra = sorted(set(recs) - set(universe))
    return {"companies": len(universe), "records": len(recs), "charts": sum(1 for r in recs.values() if r["price_history"]),
            "gaps": gaps, "not_in_universe": extra}


# ---------------------------------------------------------------- T2, T3

def t2_patterns(recs: dict[str, dict], as_of: str) -> dict:
    path = INDIA / "Analysis" / "NiftyTotalMarketAnalysis" / "ChartPatternAnalysis" / "chart_pattern_latest.json.gz"
    if not path.exists():
        return {"skipped": "the ChartPattern skill's last scan is not on file"}
    cp = _gz(path)
    if cp["meta"]["as_of"] != as_of:
        return {"skipped": f"the ChartPattern skill's last scan is as of {cp['meta']['as_of']}, this run {as_of}"}
    theirs, diffs, n = {c["symbol"]: c for c in cp["companies"]}, [], 0
    for s, r in recs.items():
        t = theirs.get(s)
        if t is None:
            if r["patterns"]:
                diffs.append(f"{s}: not in the ChartPattern scan")
            continue
        mine, want = r["patterns"], t["patterns"]
        if len(mine) != len(want) or r["main"] != t["main"]:
            diffs.append(f"{s}: {len(mine)} patterns (leading {r['main']}) against {len(want)} (leading {t['main']})")
            continue
        for a, b in zip(mine, want):
            n += 1
            bad = [k for k in P_KEYS if not same(a.get(k), b.get(k))]
            if bad:
                diffs.append(f"{s} {a['pattern']}: differs in {', '.join(bad)}")
    return {"patterns": n, "companies": len(recs), "diffs": diffs}


def t3_earnings(recs: dict[str, dict]) -> dict:
    path = INDIA / "Analysis" / "NiftyTotalMarketAnalysis" / "EarningsGrowthAnalysis" / "earnings_latest.json.gz"
    if not path.exists():
        return {"skipped": "the EarningsGrowth skill's last scan is not on file"}
    theirs, diffs = {c["symbol"]: c for c in _gz(path)["companies"]}, []
    for s, r in recs.items():
        t = theirs.get(s)
        if t is None:
            diffs.append(f"{s}: not in the EarningsGrowth scan")
            continue
        bad = [k for k in E_KEYS if not same(r["earnings"].get(k), t.get(k))]
        if bad:
            diffs.append(f"{s}: differs in {', '.join(bad)}")
    return {"companies": len(recs), "qualify": sum(1 for r in recs.values() if r["earnings"]["qualifies"]), "diffs": diffs}


# ---------------------------------------------------------------- T4

def t4_dates(recs: dict[str, dict]) -> dict:
    out = _t4_core(recs)
    out.update(_routes())
    return out


def _t4_core(recs: dict[str, dict]) -> dict:
    how, bad, order = Counter(), [], []
    for s, r in recs.items():
        last = ""
        for x in r["results"]:
            if x["session"] is None or x["session"] < 0:
                continue
            how[x["how"]] += 1
            if x["how"] == RS.ESTIMATED:
                continue
            day, end = dt.date.fromisoformat(x["announced"][:10]), dt.date.fromisoformat(x["period_end"])
            if not 0 < (day - end).days <= LATE_DAYS:
                bad.append(f"{s} {x['quarter']}: announced {x['announced']}, {(day - end).days} days after the quarter's end")
            if x["announced"][:10] < last[:10]:
                order.append(f"{s} {x['quarter']}: announced {x['announced'][:10]}, before the quarter before it ({last[:10]})")
            last = x["announced"]
    inside = sum(how.values())
    out = {"inside": inside, "how": dict(how), "estimated": how.get(RS.ESTIMATED, 0), "out_of_range": bad, "out_of_order": order,
           "companies_estimated": sorted({s for s, r in recs.items() for x in r["results"]
                                          if x["how"] == RS.ESTIMATED and x["session"] is not None and x["session"] >= 0})}
    return out


def _routes() -> dict:
    """Where a quarter has both a filing that names its results and a results meeting whose outcome was filed: the day
    of the earliest named filing against the day of the meeting — worked from the filings, apart from the dating rules."""
    if not FILINGS.exists():
        return {}
    import importlib.util                                      # noqa: PLC0415
    spec = importlib.util.spec_from_file_location("fetch_result_dates", INDIA / "QuarterlyResults" / "fetch_result_dates.py")
    F = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(F)
    by: dict[str, list[dict]] = {}
    with gzip.open(FILINGS, "rt", encoding="utf-8", newline="") as fh:
        for f in csv.DictReader(fh):
            by.setdefault(f["symbol"], []).append(f)
    both = agree = 0
    for s, fs in by.items():
        named: dict[str, str] = {}
        for f in sorted((f for f in fs if f["feed"] == "announcement"), key=lambda f: f["at"]):
            q = F.period_of(f["text"])
            if q and F.SUBMITTED.search(f["text"]) and q not in named:
                named[q] = f["at"][:10]
        outcome_days = {f["at"][:10] for f in fs if f["feed"] == "announcement" and F.OUTCOME.search(f["category"])}
        meet_days = sorted({f["meeting_date"] for f in fs if f["feed"] == "board_meeting" and F.MEETING_FOR_RESULTS.search(f["text"])})
        for q, day in named.items():
            end = F.period_end(q)
            lo, hi = (end + dt.timedelta(days=1)).isoformat(), (end + dt.timedelta(days=LATE_DAYS)).isoformat()
            ms = [d for d in meet_days if lo <= d <= hi and d in outcome_days]
            if ms and lo <= day <= hi:
                both += 1
                agree += day in ms
    return {"both_routes": both, "routes_agree": agree}


# ---------------------------------------------------------------- T5

def tradable_day(days: list[str], when: str) -> str | None:
    """The first trading day on which an announcement could be acted on — written apart from results.first_session."""
    day, clock = when[:10], when[11:19]
    later = [d for d in days if d > day]
    if day in days and clock and clock < T.MARKET_CLOSE:
        return day
    return later[0] if later else None


def t5_lookahead(recs: dict[str, dict], days: list[str]) -> dict:
    bad, n = [], 0
    for s, r in recs.items():
        if not r["patterns"]:
            continue
        dated = [(x, tradable_day(days, x["announced"])) for x in r["results"]]
        for p in r["patterns"]:
            n += 1
            ref = p["breakout_date"] if p["stage"] == "breakout" else r["as_of"]
            known = [x for x, d in dated if d is not None and d <= ref]
            # the run of quarters from the first: a quarter is known only once those before it are
            run = []
            for x, d in dated:
                if d is None or d > ref:
                    break
                run.append(x)
            v = p["link"]["at_end"]
            want = run[-1]["quarter"] if run else None
            if p["link"]["known_at_end"] != len(run):
                bad.append(f"{s} {p['pattern']} ({ref}): {p['link']['known_at_end']} quarters taken as known, {len(run)} had been announced")
            elif v is not None and v.get("judged") and v["latest"] not in [x["quarter"] for x in known]:
                bad.append(f"{s} {p['pattern']} ({ref}): read against {v['latest']}, not announced by then")
            elif (v is None) != (want is None):
                bad.append(f"{s} {p['pattern']} ({ref}): earnings {'missing' if v is None else 'present'}; the last announced was {want}")
            nxt = p["link"]["next_result"]
            if nxt is not None:
                d = next(d for x, d in dated if x["quarter"] == nxt["quarter"])
                if d is None or d <= ref:
                    bad.append(f"{s} {p['pattern']} ({ref}): the “next” result {nxt['quarter']} was announced by {d}")
    return {"patterns": n, "bad": bad}


# ---------------------------------------------------------------- T6

def t6_today(recs: dict[str, dict]) -> dict:
    bad, n, behind = [], 0, []
    for s, r in recs.items():
        e, t = r["earnings"], r["today"]
        if not e["latest"]:
            continue
        if any(x["session"] is None for x in r["results"]):
            behind.append(s)                                   # a quarter on file whose announcement is dated after the last price day
            continue
        n += 1
        if not t or not t.get("judged"):
            bad.append(f"{s}: no view today; the EarningsGrowth skill judges {e['latest']}")
            continue
        diffs = [k for k, a, b in (("latest", t["latest"], e["latest"]), ("eps_growth", t["eps_growth"], e["eps_growth"]),
                                   ("sales_growth", t["sales_growth"], e["sales_growth"]), ("strong", t["strong"], bool(e["_strong"])),
                                   ("hold", bool(t["hold"]), bool(e["hold"])),
                                   ("decelerating", t["decel_two"], "decelerating" in e["failed_core"]))
                 if not (a == b or (isinstance(a, float) and isinstance(b, float) and abs(a - b) < 1e-9))]
        if diffs:
            bad.append(f"{s}: differs in {', '.join(diffs)}")
    return {"companies": n, "bad": bad, "not_yet_announced": behind}


# ---------------------------------------------------------------- T7

def t7_reactions(recs: dict[str, dict], index: dict[str, float]) -> dict:
    idays = sorted(index)

    def idx(day: str) -> float:
        return index[idays[bisect.bisect_right(idays, day) - 1]]
    bad, n = [], 0
    for s, r in recs.items():
        if not any(x["reaction"] for x in r["results"]):
            continue
        with CP:
            b = CP.D.load(s, r["as_of"])
        for x in r["results"]:
            k = x["reaction"]
            if not k:
                continue
            n += 1
            day = tradable_day(b.dates, x["announced"])
            if day != k["date"]:
                bad.append(f"{s} {x['quarter']}: reaction on {k['date']}, the first tradable day is {day}")
                continue
            i = b.dates.index(day)
            move = b.c[i] / b.c[i - 1] - 1
            mk = idx(b.dates[i]) / idx(b.dates[i - 1]) - 1
            if abs(move - k["move"]) > TOL or abs((move - mk) - k["vs_market"]) > TOL:
                bad.append(f"{s} {x['quarter']}: move {k['move']:+.4f} (vs market {k['vs_market']:+.4f}); re-worked {move:+.4f} ({move - mk:+.4f})")
            j = i + T.AFTER_SESSIONS[0]
            if j < len(b):
                after = b.c[j] / b.c[i] - 1 - (idx(b.dates[j]) / idx(b.dates[i]) - 1)
                if k["after_20"] is None or abs(after - k["after_20"]) > TOL:
                    bad.append(f"{s} {x['quarter']}: month after {k['after_20']}; re-worked {after:+.4f}")
            elif k["after_20"] is not None:
                bad.append(f"{s} {x['quarter']}: a month after is given, but {len(b) - 1 - i} sessions have passed")
    return {"reactions": n, "bad": bad}


# ---------------------------------------------------------------- T8

def t8_report(recs: dict[str, dict]) -> dict:
    bad = []
    md = (A.OUT / A.REPORT).read_text()
    qual = ("qualifies_now", "qualified_earlier")
    both = sum(1 for r in recs.values() if any(p["qualifies"] for p in r["patterns"]) and r["earnings"]["qualifies"])
    m = re.search(r"### 2\.1 Both qualify — (\d+)", md)
    if not m or int(m.group(1)) != both:
        bad.append(f"the report says {m.group(1) if m else '?'} qualify on both; a recount gives {both}")
    listed = set(re.findall(r"\[([^\]]+)\]\(companies/", md.split("### 2.1")[1].split("### 2.2")[0])) if "### 2.1" in md else set()
    want = {s for s, r in recs.items() if r["chart_state"] in qual and r["earnings_state"] == "qualifies"}
    if listed != want:
        bad.append(f"section 2.1 lists {sorted(listed)}; the records give {sorted(want)}")
    row = re.search(r"\| \*\*All\*\* \| (.+?) \|\n", md)
    counts = Counter(r["earnings_state"] for r in recs.values())
    if not row or [int(x) for x in row.group(1).split(" | ")] != [counts.get(k, 0) for k in A.CN.EARNINGS_STATES] + [len(recs)]:
        bad.append("the totals row of the table of states does not equal a recount")
    for s in recs:
        if f"](companies/{A.fname(s)}.md)" not in md:
            bad.append(f"{s}: not in the report")
    with open(A.OUT / "_technical.csv", newline="") as fh:
        rows = {x["symbol"]: x for x in csv.DictReader(fh)}
    if set(rows) != set(recs):
        bad.append(f"_technical.csv has {len(rows)} rows for {len(recs)} companies")
    else:
        bad += [f"{s}: _technical.csv says {rows[s]['chart_state']} / {rows[s]['earnings_state']}" for s, r in recs.items()
                if rows[s]["chart_state"] != r["chart_state"] or rows[s]["earnings_state"] != r["earnings_state"]]
    return {"both_qualify": both, "bad": bad}


# ---------------------------------------------------------------- T9

def _listed(md: str, start: str, end: str) -> list[str]:
    """The companies a part of the report lists, in order: the links at the head of its table rows and write-ups."""
    part = md.split(start, 1)[1].split(end, 1)[0] if start in md else ""
    return re.findall(r"^(?:\| |#### |\*\*)\[([^\]]+)\]\(companies/", part, flags=re.M)


def t9_sections(recs: dict[str, dict], as_of: str, md: str | None = None, volumes: bool = True) -> dict:
    bad = []
    md = (A.OUT / A.REPORT).read_text() if md is None else md
    with CP:
        month, more = CP.K.RECENT_BREAKOUT_SESSIONS, 1 + CP.K.BREAKOUT_VOL_MIN
    want = {s for s, r in recs.items() if any(p["stage"] == "breakout" and p["outcome"]["sessions_since"] <= month for p in r["patterns"])}
    got = _listed(md, "### 3.4 ", "## 4. ")
    if set(got) != want or len(got) != len(want):
        bad.append(f"section 3.4 lists {len(got)} companies; {len(want)} have a breakout in the last {month} sessions "
                   f"(not listed: {sorted(want - set(got))[:10]}; listed without one: {sorted(set(got) - want)[:10]})")
    m = re.search(r"### 3\.4 [^\n]*— (\d+)\n", md)
    if not m or int(m.group(1)) != len(want):
        bad.append(f"the heading of 3.4 says {m.group(1) if m else '?'}; a recount gives {len(want)}")
    written = set(_listed(md, "### 3.2 ", "### 3.4 "))
    if not written <= want:
        bad.append(f"sections 3.2–3.3 write up companies with no recent breakout: {sorted(written - want)[:10]}")
    groups = (("4.1", "4.2", "4.3", {s for s, r in recs.items() if r["earnings"]["qualifies"]}, "qualify"),
              ("4.3", "4.4", "## 5. ", {s for s, r in recs.items() if r["earnings"]["latest"] and not r["earnings"]["qualifies"]
                                        and len(r["earnings"]["failed_core"]) == 1}, "are one core rule short"))
    for table, blocks, end, who, word in groups:
        rows, one_by_one = _listed(md, f"### {table} ", f"### {blocks} "), _listed(md, f"### {blocks} ", end if end.startswith("#") else f"### {end} ")
        for name, xs in ((table, rows), (blocks, one_by_one)):
            if set(xs) != who or len(xs) != len(who):
                bad.append(f"section {name} lists {len(xs)} companies; the earnings of {len(who)} {word} "
                           f"(not listed: {sorted(who - set(xs))[:10]}; listed in error: {sorted(set(xs) - who)[:10]})")
    worked = 0
    if volumes:
        with CP:
            for s, r in recs.items():
                v = r.get("volume")
                b = CP.D.load(s, as_of) if r["price_history"] else None
                if b is None or len(b) < 50:
                    if v:
                        bad.append(f"{s}: a normal volume without 50 sessions of prices")
                    continue
                normal = sum(float(x) for x in b.v[-50:]) / 50
                worked += 1
                if not v or abs(v["normal"] - normal) > 1 or abs(v["breakout_needs"] - normal * more) > 1:
                    bad.append(f"{s}: normal volume {v and v['normal']}, a breakout needs {v and v['breakout_needs']}; worked again {normal:,.0f} and {normal * more:,.0f}")
    return {"breaking_out": len(want), "qualify": len(groups[0][3]), "one_short": len(groups[1][3]), "volumes": worked, "bad": bad}


# ---------------------------------------------------------------- T10

def pe_on(c, b, rec: dict, day: str) -> float | None:
    """The P/E as it stood at the close of a day, worked here: the quarters whose results could first be traded on by
    that day (the run from the first), the last four of them a year apart, each one's exceptional items taken out
    in proportion to its profit; the day's close ÷ their EPS."""
    if c.late_action:
        return None
    known = []
    for x in rec["results"]:
        if x["session"] is None or (x["session"] >= 0 and b.dates[x["session"]] > day):
            break
        known.append(x["quarter"])
    four = known[-4:]
    if len(four) < 4 or not 250 <= (EG.D.period_end(four[-1]) - EG.D.period_end(four[0])).days <= 290:
        return None
    total = 0.0
    for q in four:
        e, ex, pr = c.eps_q.get(q), c.q.get("Net Profit › Exceptional items AT", q), c.profit_for_eps(c.q, q)
        if e is None:
            return None
        if ex and pr and abs(pr) >= EG.K.MIN_PROFIT_FOR_SHARES and (pr > 0) == (e > 0):
            e -= e * ex / pr
        total += e
    return float(b.c[b.dates.index(day)]) / total if total > 0 else None


def t10_pe(recs: dict[str, dict], as_of: str, low: str | None) -> dict:
    bad, n, m = [], 0, 0
    for s, r in recs.items():
        if not r["price_history"]:
            continue
        with CP:
            b = CP.D.load(s, as_of)
        with EG:
            c = EG.D.load_prices(EG.D.load(s))
            for p in r["patterns"]:
                day = p["breakout_date"] or p["end_date"]
                mine, theirs = pe_on(c, b, r, day), p["link"].get("pe")
                n += 1
                if (mine is None) != (theirs is None) or (mine is not None and abs(mine / theirs - 1) > PE_TOL):
                    bad.append(f"{s} {p['pattern']} {day}: P/E {theirs} in the run, {mine} worked again")
        if low:
            mine = float(b.c[-1] / b.c[next(i for i, d in enumerate(b.dates) if d >= low)] - 1) if b.dates[0] <= low else None
            theirs = r.get("since_market_low")
            m += mine is not None
            if (mine is None) != (theirs is None) or (mine is not None and abs(mine - theirs) > 1e-9):
                bad.append(f"{s}: {theirs} since the market's low in the run, {mine} worked again")
    return {"patterns": n, "since_low": m, "bad": bad}


# ---------------------------------------------------------------- T11

def _line(x, pts) -> float:
    """A score read off the line through the points, flat beyond them (numpy's own interpolation)."""
    return float(np.interp(x, [a for a, _ in pts], [b for _, b in pts]))


def _grade(score: float) -> str:
    for floor, g in sorted(T.GRADES, reverse=True):
        if score >= floor:
            return g
    return T.GRADES[-1][1]


def _close(a, b, tol=1e-6) -> bool:
    return (a is None and b is None) or (a is not None and b is not None and abs(a - b) <= tol)


def rating_faults(r: dict) -> list[str]:
    """What does not add up in one company's rating."""
    x, out = r.get("rating"), []
    if not x:
        return ["no rating"]
    item = lambda part, name: next(i for p in part["parts"] for i in p["items"] if i["name"].startswith(name))       # noqa: E731
    for k in ("earnings", "chart"):
        part = x[k]
        if part is None:
            continue
        for p in part["parts"]:
            have = [(i["weight"], i["score"]) for i in p["items"] if i["score"] is not None]
            mine = sum(w * v for w, v in have) / sum(w for w, _ in have) if have else None
            if not _close(mine, p["score"]):
                out.append(f"{k} · {p['name']}: {p['score']} against {mine} from its measures")
            if any(i["score"] is not None and not 0 <= i["score"] <= 100 for i in p["items"]):
                out.append(f"{k} · {p['name']}: a score outside 0–100")
        have = [(p["weight"], p["score"]) for p in part["parts"] if p["score"] is not None]
        mine = sum(w * v for w, v in have) / sum(w for w, _ in have) if have else None
        if mine is not None and part.get("stale"):
            mine *= T.RATE_STALE
        if not _close(mine, part["score"]):
            out.append(f"{k}: {part['score']} against {mine} from its parts")
        if part["score"] is not None and part["grade"] != _grade(part["score"]):
            out.append(f"{k}: grade {part['grade']} for a score of {part['score']:.1f}")
    e, c, o = x["earnings"], x["chart"], x["overall"]
    both = e and c and e["score"] is not None and c["score"] is not None
    if not _close((e["score"] + c["score"]) / 2 if both else None, o["score"]):
        out.append(f"overall {o['score']} is not the average of {e and e['score']} and {c and c['score']}")
    if o["score"] is not None and o["grade"] != _grade(o["score"]):
        out.append(f"overall: grade {o['grade']} for a score of {o['score']:.1f}")
    # ---- measures scored again from the record
    ev = r["earnings"]
    if e:
        if ev["eps_kind"] == "growth" and ev["eps_growth"] is not None and not _close(item(e, "EPS on the same quarter")["score"], _line(ev["eps_growth"], T.RATE_EPS)):
            out.append(f"EPS growth {ev['eps_growth']:.3f} scored {item(e, 'EPS on the same quarter')['score']}")
        if ev["sales_kind"] == "growth" and ev["sales_growth"] is not None and not _close(item(e, "Sales")["score"], _line(ev["sales_growth"], T.RATE_SALES)):
            out.append(f"sales growth {ev['sales_growth']:.3f} scored {item(e, 'Sales')['score']}")
        if ev["eps_cagr"] is not None and not _close(item(e, "EPS growth a year over 3 years")["score"], _line(ev["eps_cagr"], T.RATE_ANNUAL)):
            out.append(f"3-year EPS growth {ev['eps_cagr']:.3f} scored {item(e, 'EPS growth a year over 3 years')['score']}")
        if not _close(item(e, "Return on equity")["score"], _line(ev["roe"], T.RATE_ROE) if ev["roe"] is not None else 0.0):
            out.append(f"return on equity {ev['roe']} scored {item(e, 'Return on equity')['score']}")
    if c:
        p = A.lead(r)
        want = 0.0
        if p is not None:
            core = [k for k in p["checks"] if k["core"] and k["result"] != "n/a"]
            want = 100.0 * (sum(1 for k in core if k["result"] == "pass") / len(core)) ** T.RATE_PATTERN_POWER if core else 0.0
            if p["stage"] == "breakout":
                want *= _line(p["outcome"]["now_vs_pivot"], T.RATE_FAILED_BREAKOUT)
            if p["qualifies"] and p["stage"] == "forming" and not _close(want, 100.0):
                out.append("a qualifying pattern still forming does not score 100")
        if not _close(c["parts"][0]["score"], want):
            out.append(f"the pattern scored {c['parts'][0]['score']} against {want}")
        if r["rs_26w"] is not None and not _close(item(c, "The RS line against the Nifty 500")["score"], _line(r["rs_26w"], T.RATE_RS_CHANGE)):
            out.append(f"relative strength {r['rs_26w']:.3f} scored {item(c, 'The RS line against the Nifty 500')['score']}")
        w = r.get("recent_volume")
        if w:
            with CP:
                heavy, light, flat = CP.K.RECENT_VOL_HEAVY, CP.K.DRYUP_RATIO, CP.K.RECENT_PRICE_FLAT
            level = "heavier" if w["vs_before"] >= heavy else "lighter" if w["vs_before"] <= light else "same"
            move = "up" if w["price"] > flat else "down" if w["price"] < -flat else "flat"
            want = {("heavier", "up"): 100, ("heavier", "flat"): 65, ("heavier", "down"): 0, ("lighter", "down"): 65, ("lighter", "flat"): 55,
                    ("lighter", "up"): 40}.get((level, move), 50)
            if not _close(item(c, "The last 3 weeks")["score"], float(want)):
                out.append(f"the last 3 weeks' volume ({w['vs_before']:.2f}x, price {w['price']:+.1%}) scored {item(c, 'The last 3 weeks')['score']}")
    return out


def t11_ratings(recs: dict[str, dict], md: str | None = None) -> dict:
    bad = [f"{s}: {x}" for s, r in recs.items() for x in rating_faults(r)]
    md = (A.OUT / A.REPORT).read_text() if md is None else md
    part = md.split("### 1.1 Ratings", 1)[1].split("### 1.2", 1)[0] if "### 1.1 Ratings" in md else ""
    grades = Counter()
    for k in ("overall", "earnings", "chart"):
        grades.update((k, (r["rating"][k] or {}).get("grade", "—") if r.get("rating") else "—") for r in recs.values())
    for _, g in T.GRADES:
        row = re.search(rf"^\| {re.escape(g)} \| (\d+) \| (\d+) \| (\d+) \|", part, flags=re.M)
        want = [grades[(k, g)] for k in ("overall", "earnings", "chart")]
        if not row or [int(x) for x in row.groups()] != want:
            bad.append(f"the report's count of grade {g} ({row.groups() if row else 'missing'}) against a recount {want}")
    return {"rated": sum(1 for r in recs.values() if (r.get("rating") or {}).get("overall", {}).get("score") is not None),
            "grades": {g: grades[("overall", g)] for _, g in T.GRADES}, "bad": bad}


# ---------------------------------------------------------------- run

def evaluate() -> dict:
    load()
    record = _gz(A.OUT / A.LATEST)
    recs = {r["symbol"]: r for r in record["companies"]}
    as_of = record["meta"]["as_of"]
    with CP:
        index = dict(CP.MK.Market())
        universe = [m["symbol"] for m in CP.D.members()]
    with EG:
        eg_universe = {m["symbol"] for m in EG.D.universe()}
    universe = [s for s in universe if s in eg_universe]
    days = sorted(d for d in index if d <= as_of)
    return {"as_of": as_of, "run_at": record["meta"]["run_at"], "checked_at": dt.datetime.now().isoformat(timespec="seconds"),
            "t1": t1_coverage(recs, universe), "t2": t2_patterns(recs, as_of), "t3": t3_earnings(recs), "t4": t4_dates(recs),
            "t5": t5_lookahead(recs, days), "t6": t6_today(recs), "t7": t7_reactions(recs, index), "t8": t8_report(recs),
            "t9": t9_sections(recs, as_of),
            "t10": t10_pe(recs, as_of, ((record["meta"].get("market_cycle") or {}).get("last_fall") or {}).get("low")),
            "t11": t11_ratings(recs)}


def hard_fails(ev: dict) -> list[str]:
    out = []
    for k, field in (("t1", "gaps"), ("t2", "diffs"), ("t3", "diffs"), ("t5", "bad"), ("t6", "bad"), ("t7", "bad"), ("t8", "bad"), ("t9", "bad"), ("t10", "bad"), ("t11", "bad")):
        if ev[k].get(field):
            out.append(k.upper())
    return out


def _lines(xs: list[str]) -> list[str]:
    if not xs:
        return ["- none"]
    return [f"- {x}" for x in xs[:CAP]] + ([f"- … and {len(xs) - CAP} more (`_eval.json`)"] if len(xs) > CAP else [])


def _res(xs: list | None, skipped: str | None = None) -> str:
    if skipped:
        return f"— not checked: {skipped}"
    return "✅ pass" if not xs else f"❌ **fail** — {len(xs)}"


def render(ev: dict) -> str:
    t1, t2, t3, t4, t5, t6, t7, t8, t9, t10, t11 = (ev[f"t{i}"] for i in range(1, 12))
    how = t4["how"]
    routes = (f"; a named filing and a board meeting's outcome fall on the same day in {t4['routes_agree']:,} of {t4['both_routes']:,} quarters "
              f"that have both ({t4['routes_agree'] / t4['both_routes']:.1%})" if t4.get("both_routes") else "")
    A_ = [f"# Technical analysis — evaluation ({ev['checked_at'][:10]})", "",
          f"Checks of the run of {ev['run_at'][:10]} (prices to {ev['as_of']}) against things its own code did not decide: the two skills' "
          "own scans, the filings, and the arithmetic worked a second time by separate code. A hard check that fails ends with exit code 1.", "",
          "| Check | What | Result |", "|---|---|---|",
          f"| T1 coverage | a record, a page and a chart for each of the {t1['companies']:,} companies | {_res(t1['gaps'])} — {t1['records']:,} records, "
          f"{t1['charts']:,} charts |",
          f"| T2 chart patterns | the run's patterns = the ChartPattern skill's last scan | {_res(t2.get('diffs'), t2.get('skipped'))}"
          + (f" — {t2['patterns']:,} patterns of {t2['companies']:,} companies compared |" if "patterns" in t2 else " |"),
          f"| T3 earnings | the run's earnings verdicts = the EarningsGrowth skill's last scan | {_res(t3.get('diffs'), t3.get('skipped'))}"
          + (f" — {t3['companies']:,} companies compared, {t3['qualify']} qualify |" if "companies" in t3 else " |"),
          f"| T4 result dates | each result inside the price history, and how it is dated | {t4['inside']:,} results: "
          + ", ".join(f"{how[k]:,} {k}" for k in sorted(how, key=lambda k: -how[k])) + f"; {len(t4['out_of_range'])} outside 1–{LATE_DAYS} days of the "
          f"quarter's end, {len(t4['out_of_order'])} out of order{routes} (info) |",
          f"| T5 no look-ahead | each pattern is read against earnings announced by its breakout | {_res(t5['bad'])} — {t5['patterns']:,} patterns checked |",
          f"| T6 today's view | the earnings as known today = the EarningsGrowth skill's record | {_res(t6['bad'])} — {t6['companies']:,} companies compared |",
          f"| T7 reactions | the price's move on each result, worked again | {_res(t7['bad'])} — {t7['reactions']:,} results re-worked |",
          f"| T8 the report | the report's counts and `_technical.csv` = a recount of the records | {_res(t8['bad'])} — {t8['both_qualify']} qualify on both |",
          f"| T9 the two closer looks | sections 3 and 4 list the right companies; the volume a breakout needs, worked again | {_res(t9['bad'])} — "
          f"{t9['breaking_out']} breaking out, {t9['qualify']} whose earnings qualify, {t9['one_short']} one rule short; {t9['volumes']:,} volumes re-worked |",
          f"| T10 the P/E and the market's low | the P/E on each pattern's day and each stock's change since the market's low, worked again | {_res(t10['bad'])} — "
          f"{t10['patterns']:,} patterns and {t10['since_low']:,} stocks re-worked |",
          f"| T11 ratings | each rating added up again from its parts, its measures scored again, the grades recounted | {_res(t11['bad'])} — "
          f"{t11['rated']:,} companies rated: " + ", ".join(f"{g} {n}" for g, n in t11["grades"].items()) + " |",
          ""]
    A_ += ["## T1 — gaps", ""] + _lines(t1["gaps"]) + [""]
    A_ += ["## T2 — patterns that differ from the ChartPattern skill's scan", ""] + ([f"- not checked: {t2['skipped']}"] if t2.get("skipped") else _lines(t2["diffs"])) + [""]
    A_ += ["## T3 — earnings that differ from the EarningsGrowth skill's scan", ""] + ([f"- not checked: {t3['skipped']}"] if t3.get("skipped") else _lines(t3["diffs"])) + [""]
    A_ += ["## T4 — result dates", "",
           f"Companies with a result inside their price history placed by estimate ({len(t4['companies_estimated'])}) — NSE's feeds hold no "
           "results filing for these quarters (companies that file with BSE only, or quarters before the company's listing):", "",
           "- " + (", ".join(t4["companies_estimated"]) or "none"), "",
           "Announcements dated outside 1–120 days after the quarter's end:", ""] + _lines(t4["out_of_range"]) + [
           "", "Announcements dated before the previous quarter's (a company that filed two quarters together shares one day, which is in order):", ""
           ] + _lines(t4["out_of_order"]) + [""]
    A_ += ["## T5 — patterns read against a result not yet announced", ""] + _lines(t5["bad"]) + [""]
    A_ += ["## T6 — today's view against the EarningsGrowth record", ""] + _lines(t6["bad"]) + [
        "", f"Not compared — a quarter is on file whose announcement is dated after the last day of prices ({len(t6['not_yet_announced'])}): "
        + (", ".join(t6["not_yet_announced"]) or "none") + ".", ""]
    A_ += ["## T7 — reactions that do not re-work", ""] + _lines(t7["bad"]) + [""]
    A_ += ["## T8 — the report against the records", ""] + _lines(t8["bad"]) + [""]
    A_ += ["## T9 — the two closer looks against the records and the price files", ""] + _lines(t9["bad"]) + [""]
    A_ += ["## T10 — the P/E on a pattern's day and the change since the market's low, worked again", ""] + _lines(t10["bad"]) + [""]
    A_ += ["## T11 — ratings that do not add up", ""] + _lines(t11["bad"]) + [""]
    return "\n".join(A_)


def main() -> None:
    ev = evaluate()
    (A.OUT / "TECHNICAL_ANALYSIS_EVAL.md").write_text(render(ev))
    (A.OUT / "_eval.json").write_text(json.dumps(ev, indent=1, default=str))
    fails = hard_fails(ev)
    print(f"wrote {A.OUT / 'TECHNICAL_ANALYSIS_EVAL.md'}; " + ("all hard checks pass" if not fails else "FAILED: " + ", ".join(fails)))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
