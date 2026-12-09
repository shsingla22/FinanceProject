"""
evaluate.py — checks of the financials and of the last scan against things the rules themselves did not decide.

  E1 coverage       every company of the universe has quarterly, annual and balance-sheet tables on file
  E2 freshness      the latest quarter on file is recent (a company that has not reported for 200 days is listed)
  E3 margins        the operating margin the source gives agrees with Operating Profit ÷ Sales
  E4 periods        the profit growth on a year earlier, worked out here from the raw table, agrees with the source's
                    own "YOY Profit Growth %" line (worked from its "Profit for PE", within rounding) — this checks that each figure sits under the right quarter
  E5 four quarters  the four quarters of the last full year add up to that year's sales, profit and EPS
  E6 share count    the share count implied by profit ÷ EPS (after the skill's restatements) stays steady across the
                    quarters — a jump means a split or bonus left unrestated, which would fake an EPS fall or rise
  E7 restatements   the EPS this skill restated, each against the split or bonus it rests on
  E8 basis          consolidated or standalone, and why
  E9 qualifiers     each company the scan passed, re-worked from the raw files by a separate few lines of code:
                    the latest quarter's EPS growth ≥ 25%, sales growth ≥ 20%, EPS up in each of the last 3 years,
                    return on equity ≥ 17%

  python3 evaluate.py                → EARNINGS_GROWTH_EVAL.md and _eval.json beside the report
Exit code 1 when a hard check fails (E1 gaps, E3, E4, E6 or E9) other than an exception a person has reviewed
(evals/reviewed_exceptions.csv).
"""
from __future__ import annotations

import csv
import datetime as dt
import gzip
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import config as K                                 # noqa: E402
import data as D                                   # noqa: E402
import scan as S                                   # noqa: E402

REVIEWED = HERE.parent / "evals" / "reviewed_exceptions.csv"
OPM_TOL = 1.5          # percentage points: the source rounds the margin to a whole percent
OPM_MIN_SALES = 20.0   # ₹ crore: below this, rounding of the crore figures alone moves the margin by points
YOY_TOL = 2.0          # percentage points: the source rounds its growth to a whole percent
YOY_MIN_PROFIT = 10.0  # ₹ crore a year earlier: below this, rounding moves the growth by points
SUM_TOL = 0.05         # four quarters against the year: 5% (restated quarters, mergers mid-year)
SUM_MIN = 20.0         # ₹ crore (sales or profit of the year) / ₹1 of EPS: below this rounding dominates
SHARE_JUMP = 1.4       # the implied share count may drift (buybacks, issues, rounding) but not jump this much


def reviewed() -> dict[tuple[str, str], str]:
    """{(check, symbol): note} — exceptions a person has read and explained."""
    if not REVIEWED.exists():
        return {}
    with open(REVIEWED, newline="") as fh:
        return {(r["check"], r["symbol"]): r["note"] for r in csv.DictReader(fh)}


def _g(now, then):
    if now is None or then is None or then <= 0:
        return None
    return now / then - 1


def e3_margin(c: D.Company) -> list[str]:
    bad = []
    for s, kind in ((c.q, "quarter"), (c.a, "year")):
        for p in s.periods:
            sales, op, opm = s.get("Sales", p), s.get("Operating Profit", p), s.get("OPM %", p)
            if None in (sales, op, opm) or sales < OPM_MIN_SALES:
                continue
            mine = op / sales * 100
            rounding = 100 * (0.5 + 0.5 * abs(op / sales)) / sales        # the crore figures are rounded to ±0.5
            if abs(mine - opm) > OPM_TOL + rounding:
                bad.append(f"{kind} {p}: OPM {opm:g}% given, {mine:.1f}% from {op:g} ÷ {sales:g}")
    return bad


def e4_periods(c: D.Company) -> tuple[int, list[str]]:
    """The source's YoY profit growth line against the profit it is worked from (its "Profit for PE": the owners'
    profit) a year earlier, for each quarter where both exist."""
    n, bad = 0, []
    line = c.q.lines.get("Net Profit › YOY Profit Growth %")
    if line is None:
        return 0, []
    for p in c.q.periods:
        given = c.q.get("Net Profit › YOY Profit Growth %", p)
        base = "Net Profit › Profit for PE" if "Net Profit › Profit for PE" in c.q.lines else "Net Profit"
        now, then = c.q.get(base, p), c.q.get(base, D.year_before(p))
        if given is None or now is None or then is None or then < YOY_MIN_PROFIT:
            continue
        mine = (now / then - 1) * 100
        n += 1
        # the source works from unrounded figures; the files hold them rounded to ₹1 crore (±0.5 on each)
        rounding = 100 * abs(now / then) * (0.5 / max(abs(now), 1) + 0.5 / then)
        if abs(mine - given) > YOY_TOL + rounding:
            bad.append(f"{p}: {given:g}% given, {mine:.1f}% from {now:g} on {then:g}")
    return n, bad


def e5_four_quarters(c: D.Company) -> tuple[str | None, list[str]]:
    """The last year on the annual table whose four quarters are all on the quarterly table."""
    for y in reversed(c.a.periods):
        if y.startswith("TTM"):
            continue
        end = D.period_end(y)
        qs = [p for p in c.q.periods if 0 < (end - D.period_end(p)).days < 365] + ([y] if y in c.q.periods else [])
        qs = sorted(set(qs), key=D.period_end)
        if len(qs) != 4:
            continue
        out = []
        for line, label, floor in (("Sales", "sales", SUM_MIN), ("Net Profit", "net profit", SUM_MIN)):
            vals = [c.q.get(line, p) for p in qs]
            yr = c.a.get(line, y)
            if None in vals or yr is None or abs(yr) < floor:
                continue
            tot = sum(vals)
            if abs(tot - yr) > SUM_TOL * abs(yr) + 2:
                out.append(f"{label}: quarters add to {tot:g}, the year {yr:g}")
        eq = [c.eps_q.get(p) for p in qs]
        ea = c.eps_a.get(y)
        if None not in eq and ea is not None and abs(ea) >= 1:
            tot = sum(eq)
            if abs(tot - ea) > SUM_TOL * abs(ea) + 0.1:
                out.append(f"EPS: quarters add to ₹{tot:.2f}, the year ₹{ea:g}")
        return y, out
    return None, []


def e6_shares(c: D.Company) -> list[str]:
    """Implied shares (owners' profit ÷ restated EPS) from one reported quarter to the next."""
    pts = []
    for p in c.quarters:
        pr, e = c.profit_for_eps(c.q, p), c.eps_q.get(p)
        if pr is None or e in (None, 0) or abs(pr) < K.MIN_PROFIT_FOR_SHARES * 4 or (pr > 0) != (e > 0):
            continue
        pts.append((p, pr / e))
    bad = []
    for (p0, s0), (p1, s1) in zip(pts, pts[1:]):
        r = s1 / s0
        if r >= SHARE_JUMP or r <= 1 / SHARE_JUMP:
            bad.append(f"{p0} → {p1}: implied shares {s0:.2f} → {s1:.2f} crore ({r:.2f}x)")
    return bad


def e9_recheck(c: D.Company) -> list[str]:
    """The core numbers of a qualifier, re-worked from the raw lines with nothing shared but the file reader."""
    why = []
    qs = [p for p in c.q.periods if c.q.get("EPS in Rs", p) is not None]
    if not qs:
        return ["no quarterly EPS"]
    p = qs[-1]
    e_now, e_then = c.eps_q.get(p), c.eps_q.get(D.year_before(p))
    if e_then is not None and e_then > 0:
        g = _g(e_now, e_then)
        if g is None or g < K.EPS_MIN_GROWTH:
            why.append(f"{p} EPS ₹{e_now} on ₹{e_then}: {g}")
    elif e_now is None or e_now <= 0:
        why.append(f"{p} EPS ₹{e_now} (a year earlier ₹{e_then})")
    sg = _g(c.q.get("Sales", p), c.q.get("Sales", D.year_before(p)))
    if sg is not None and sg < K.SALES_MIN_GROWTH:
        why.append(f"{p} sales growth {sg:.1%}")
    ys = [y for y in c.a.periods if not y.startswith("TTM") and c.eps_a.get(y) is not None]
    last = ys[-(K.ANNUAL_YEARS + 1):]
    if len(last) < K.ANNUAL_YEARS + 1 or any(c.eps_a[b] <= c.eps_a[a] for a, b in zip(last, last[1:])):
        why.append("annual EPS not up in each of the last 3 years: " + ", ".join(f"{y} ₹{c.eps_a[y]}" for y in last))
    if ys:
        y = ys[-1]
        eq = [(c.bs.get("Equity Capital", t) or 0) + (c.bs.get("Reserves", t) or 0) for t in (D.year_before(y), y)]
        prof = c.profit_for_eps(c.a, y)
        if eq[1] > 0 and prof is not None:
            avg = sum(eq) / 2 if eq[0] > 0 else eq[1]
            if prof / avg < K.ROE_MIN:
                why.append(f"{y} return on equity {prof / avg:.1%}")
    return why


def evaluate(record: dict | None, as_of: dt.date) -> dict:
    rev = reviewed()
    uni = D.universe()
    meta = D.companies_meta()
    ev: dict = {"as_of": as_of.isoformat(), "companies": len(uni)}

    missing = {"quarters": [], "annual": [], "balance_sheet": []}
    stale, basis = [], Counter()
    why_basis = Counter()
    e3, e4, e5, e6, e7 = {}, {}, {}, {}, []
    e4_n = 0
    e5_years = Counter()
    loaded = {}
    for m in uni:
        sym = m["symbol"]
        c = D.load(sym, m["company"], m["group"], m["rank"])
        loaded[sym] = c
        for k, path in (("quarters", D.QR), ("annual", D.PL), ("balance_sheet", D.BS)):
            if not (path / f"{D.fname(sym)}.csv").exists():
                missing[k].append(sym)
        qs = c.quarters
        if qs and (as_of - D.period_end(qs[-1])).days > K.STALE_QUARTER_DAYS:
            stale.append((sym, qs[-1], (meta.get(sym) or {}).get("status", "")))
        basis[c.basis.get("quarters") or "none"] += 1
        why_basis[(meta.get(sym) or {}).get("quarters", "").partition(":")[2].strip() or "—"] += 1
        if (b := e3_margin(c)):
            e3[sym] = b
        n, b = e4_periods(c)
        e4_n += n
        if b:
            e4[sym] = b
        y, b = e5_four_quarters(c)
        if y:
            e5_years[y] += 1
        if b:
            e5[sym] = (y, b)
        if (b := e6_shares(c)):
            e6[sym] = b
        e7 += [(sym, note) for note in c.restated]

    def split(d: dict, key: str) -> tuple[dict, dict]:
        open_, done = {}, {}
        for s, v in d.items():
            (done if (key, s) in rev else open_)[s] = v
        return open_, done

    ev["E1"] = {k: v for k, v in missing.items()}
    ev["E1_hard"] = sorted({s for v in missing.values() for s in v if ("E1", s) not in rev})
    ev["E2"] = stale
    ev["E3"], ev["E3_reviewed"] = split(e3, "E3")
    ev["E4_checked"] = e4_n
    ev["E4"], ev["E4_reviewed"] = split(e4, "E4")
    ev["E5_years"] = dict(e5_years)
    ev["E5"] = e5
    ev["E6"], ev["E6_reviewed"] = split(e6, "E6")
    ev["E7"] = e7
    ev["E8"] = {"basis": dict(basis), "why": dict(why_basis)}
    e9, e9_list = {}, []
    if record:
        for r in record["companies"]:
            if r.get("qualifies"):
                e9_list.append(r["symbol"])
                if (b := e9_recheck(loaded[r["symbol"]])):
                    e9[r["symbol"]] = b
        ev["E9_scan_as_of"] = record.get("as_of")
    ev["E9_checked"] = e9_list
    ev["E9"], ev["E9_reviewed"] = split(e9, "E9")
    ev["reviewed_notes"] = {f"{k[0]} {k[1]}": v for k, v in rev.items()}
    ev["hard_fail"] = bool(ev["E1_hard"] or ev["E3"] or ev["E4"] or ev["E6"] or ev["E9"])
    return ev


def _lines(d: dict, cap: int = 40) -> list[str]:
    out = []
    for s, v in sorted(d.items())[:cap]:
        items = v[1] if isinstance(v, tuple) else v
        head = f"{v[0]}: " if isinstance(v, tuple) else ""
        out.append(f"- **{s}** — {head}" + "; ".join(items[:3]) + (f" (+{len(items) - 3} more)" if len(items) > 3 else ""))
    if len(d) > cap:
        out.append(f"- … and {len(d) - cap} more (in `_eval.json`)")
    return out


def render(ev: dict) -> str:
    ok = lambda b: "✅ pass" if b else "❌ fail"                         # noqa: E731
    n = ev["companies"]
    L = [f"# Earnings growth — evaluation ({ev['as_of']})", "",
         "Checks of the financials the skill reads, and of the scan's qualifiers, made apart from the rules themselves. "
         "A hard check fails the run (exit code 1) unless a person has read the exception and recorded why it is "
         "right (`evals/reviewed_exceptions.csv`).", "",
         "| Check | What | Result |", "|---|---|---|",
         f"| E1 coverage | tables on file for each of the {n:,} companies | {ok(not ev['E1_hard'])} — missing: quarters {len(ev['E1']['quarters'])}, "
         f"annual {len(ev['E1']['annual'])}, balance sheet {len(ev['E1']['balance_sheet'])} |",
         f"| E2 freshness | latest quarter within {K.STALE_QUARTER_DAYS} days | {n - len(ev['E2']):,} fresh, {len(ev['E2'])} not (the rules mark these, info) |",
         f"| E3 margins | OPM % = Operating Profit ÷ Sales (±{OPM_TOL} pt) | {ok(not ev['E3'])} — {len(ev['E3'])} open, {len(ev['E3_reviewed'])} reviewed |",
         f"| E4 periods | YoY profit growth here = the source's own line (±{YOY_TOL:g} pt) | {ok(not ev['E4'])} — {ev['E4_checked']:,} quarters checked; "
         f"{len(ev['E4'])} open, {len(ev['E4_reviewed'])} reviewed |",
         f"| E5 four quarters | the quarters add to the year (±{SUM_TOL:.0%}) | {len(ev['E5'])} companies differ (info) |",
         f"| E6 share count | no unexplained jump in profit ÷ EPS | {ok(not ev['E6'])} — {len(ev['E6'])} open, {len(ev['E6_reviewed'])} reviewed |",
         f"| E7 restatements | EPS restated for a split/bonus | {len(ev['E7'])} restatements (info) |",
         f"| E9 qualifiers | the scan's qualifiers re-worked from the raw files | {ok(not ev['E9'])} — {len(ev['E9_checked'])} checked, {len(ev['E9'])} disagree |",
         ""]
    if ev["E1_hard"]:
        L += ["## E1 — tables missing", ""] + [f"- {k}: {', '.join(v)}" for k, v in ev["E1"].items() if v] + [""]
    L += ["## E2 — no results for over 200 days", "",
          "The rules judge these on old figures only after saying so (the *latest results* rule fails them).", ""]
    L += [f"- **{s}** — latest {q}" + (f" ({st})" if st and st != "ok" else "") for s, q, st in sorted(ev["E2"])] or ["- none"]
    L += [""]
    for key, title, note in (
            ("E3", "E3 — margins that do not agree", "The source's OPM % against Operating Profit ÷ Sales."),
            ("E4", "E4 — growth that does not agree with the source's", "A difference here would mean a figure sits under the wrong quarter."),
            ("E6", "E6 — jumps in the share count", "Profit ÷ EPS jumping without a split or bonus the skill restated for.")):
        L += [f"## {title}", "", note, ""] + (_lines(ev[key]) or ["- none open"]) + [""]
        if ev[f"{key}_reviewed"]:
            L += [f"Reviewed: " + ", ".join(sorted(ev[f"{key}_reviewed"])) + "", ""]
    L += ["## E5 — four quarters against the year", "",
          "Years checked: " + ", ".join(f"{y} ({k})" for y, k in sorted(ev["E5_years"].items(), key=lambda x: -x[1])) + ". "
          "A difference usually means the company restated earlier quarters (a merger, a new subsidiary) or the year "
          "is on a different basis; the quarterly rules compare like with like within the quarterly table.", ""]
    L += _lines(ev["E5"], 30) or ["- none"]
    L += ["", "## E7 — EPS restated by the skill", ""]
    L += [f"- **{s}** — {n_}" for s, n_ in ev["E7"]] or ["- none: the source had already restated every split and bonus on file"]
    L += ["", "## E8 — basis of the quarterly table", "",
          ", ".join(f"{k}: {v:,}" for k, v in sorted(ev["E8"]["basis"].items(), key=lambda x: -x[1])) + ".", "",
          "| Why | Companies |", "|---|---:|"] + [f"| {k} | {v:,} |" for k, v in sorted(ev["E8"]["why"].items(), key=lambda x: -x[1])]
    L += ["", "## E9 — the qualifiers, re-worked", "",
          f"Scan of {ev.get('E9_scan_as_of', '—')}: " + (", ".join(ev["E9_checked"]) or "no qualifiers") + ".", ""]
    L += _lines(ev["E9"]) or ["- every qualifier re-works to a pass"]
    if ev["reviewed_notes"]:
        L += ["", "## Reviewed exceptions", ""] + [f"- **{k}** — {v}" for k, v in sorted(ev["reviewed_notes"].items())]
    return "\n".join(L) + "\n"


def main() -> None:
    rec = None
    if (S.OUT / S.LATEST).exists():
        with gzip.open(S.OUT / S.LATEST, "rt") as fh:
            rec = json.load(fh)
    as_of = dt.date.fromisoformat(rec["as_of"]) if rec else dt.date.today()
    ev = evaluate(rec, as_of)
    S.OUT.mkdir(parents=True, exist_ok=True)
    (S.OUT / "EARNINGS_GROWTH_EVAL.md").write_text(render(ev))
    (S.OUT / "_eval.json").write_text(json.dumps(ev, indent=1, default=str))
    print(f"[eval] E1 {len(ev['E1_hard'])} · E2 {len(ev['E2'])} · E3 {len(ev['E3'])} · E4 {len(ev['E4'])}/{ev['E4_checked']} · "
          f"E5 {len(ev['E5'])} · E6 {len(ev['E6'])} · E7 {len(ev['E7'])} · E9 {len(ev['E9'])}/{len(ev['E9_checked'])} → "
          f"{'FAIL' if ev['hard_fail'] else 'pass'}")
    sys.exit(1 if ev["hard_fail"] else 0)


if __name__ == "__main__":
    main()
