"""
backtest.py — the chart-pattern skill replayed day by day over a past period.

    python3 backtest.py                                   # 2022-04-01 → 2025-03-31 (the defaults)
    python3 backtest.py --start 2022-04-01 --end 2025-03-31 --store Backtest2022to2025

On every trading day of the period, for every company that was in the
point-in-time universe that month, the skill is run exactly as it runs
live (scan.detect_all) on the bars as they stood at that day's close —
the company's prices and the market's indices cut at that day, nothing
later. A company is a BUY on a day when a pattern breaks out that day and
passes every core rule of the document, the general rules (G1, G2) and
the pattern's own, the breakout volume included.

The buy price is that day's close: the breakout is only known at the
close, when the day's volume is in. What followed is then read from the
rest of the store: the highest price after the buy (the day's high, from
the next session on) and the latest close.

Universe: the rolling month-by-month list of the largest companies by
market value (`VolumeAndPricingBacktest/ROLLING_MCAP1250_…/_membership_long.csv`),
decided each month from the previous month only — companies that later
fell out, were renamed, merged or delisted are in while they were
members. A company is judged only on days of months it was a member.

Prices: the exchanges' own daily files (NSE prices, NSE + BSE volume)
from 2020, in `PriceVolume/<store>/`, adjusted for splits and bonuses —
the buy price is given adjusted (comparable with every later price) and
as it traded that day.

Speed: the full skill runs only on days whose volume is at least 40%
above the 50-day average. Every pattern's breakout must pass exactly
that core rule, so no buy is lost by skipping the other days.
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import csv
import datetime as dt
import json
import statistics as st
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import config as K                      # noqa: E402
import data as D                        # noqa: E402
import market as MK                     # noqa: E402
import scan as S                        # noqa: E402

MEMBERSHIP = D.INDIA / "VolumeAndPricingBacktest" / "ROLLING_MCAP1250_2019-06-01_to_2026-09-22" / "_membership_long.csv"
OUT_ROOT = D.INDIA / "Analysis" / "NiftyTotalMarketAnalysis" / "ChartPatternAnalysis"

_ROWS: list[dict] = []
_MKT: dict[str, MK.Market] = {}


def _init(store: str) -> None:
    global _ROWS
    D.STORE = D.PV / store
    _ROWS = D.FP.read_csv(D.STORE / "_indices.csv")


def market_at(day: str) -> MK.Market:
    """The indices as they stood at the close of `day` — nothing later."""
    if day not in _MKT:
        if len(_MKT) > 400:
            _MKT.clear()
        _MKT[day] = MK.Market([r for r in _ROWS if r["date"] <= day])
    return _MKT[day]


def months_of(store: Path) -> dict[str, set[str]]:
    """{today's symbol: months it was a member}: the membership list is by the symbol of the time."""
    sys.path.insert(0, str(D.INDIA / "Skills" / "DarvasSkill" / "scripts"))
    from pit_universe import is_etf          # noqa: PLC0415 — the membership list's own fund filter
    to_now = {}
    for r in D.FP.read_csv(store / "_members.csv"):
        names = (r.get("as_listed") or r["symbol"]).split()
        if is_etf(r["symbol"]) or any(is_etf(s) for s in names):
            continue                         # a fund renamed since slipped past the list's filter: stocks only
        for s in names:
            to_now[s] = r["symbol"]
    out: dict[str, set[str]] = defaultdict(set)
    for r in D.FP.read_csv(MEMBERSHIP):
        if r["symbol"] in to_now:
            out[to_now[r["symbol"]]].add(r["month"])
    return out


def run_symbol(job: tuple) -> dict:
    sym, months, start, end = job
    b = D.load(sym)
    if b is None:
        return {"symbol": sym, "signals": [], "days": 0, "judged": 0, "note": "too little price history"}
    raw = {r["date"]: r for r in D.FP.read_csv(D.STORE / f"{D.FP.fname(sym)}.csv")}
    days = [i for i, d in enumerate(b.dates) if start <= d <= end and d[:7] in months]
    bse_only = [(raw.get(d) or {}).get("series") == "BSE only" for d in b.dates]
    sigs, judged, mixed = [], 0, 0
    for i in days:
        avg = b.avg_volume(i, K.NORMAL_VOL_SESSIONS)
        if avg and b.v[i] / avg - 1 < K.BREAKOUT_VOL_MIN:
            continue                                     # the breakout-volume core rule cannot pass today
        window = bse_only[max(0, i - K.NORMAL_VOL_SESSIONS):i + 1]
        if any(window) and not all(window):
            mixed += 1                                   # BSE's volume alone on some of these days, NSE + BSE on others:
            continue                                     # "volume vs normal" would compare different things
        judged += 1
        cut = b.upto(i)
        day = b.dates[i]
        hits = [p for p in S.detect_all(cut, market_at(day), day)
                if p.stage == "breakout" and p.breakout == i and p.qualifies()]
        if not hits:
            continue
        main = max(hits, key=lambda p: p.score())
        after_h = b.h[i + 1:]
        k = int(after_h.argmax()) + i + 1 if len(after_h) else None
        soft = [c for c in main.checks if not c.core and c.passed is not None]
        sigs.append({
            "symbol": sym, "buy_date": day, "pattern": main.name, "also": [p.name for p in hits if p is not main],
            "start_date": b.dates[main.lip], "pivot": round(float(main.pivot), 2), "depth": round(float(main.depth), 4),
            "volume_vs_normal": None if not avg else round(float(b.v[i] / avg - 1), 4),
            "buy_price": round(float(b.c[i]), 2), "buy_price_as_traded": D.FP._f(raw.get(day, {}).get("close")),
            "ath_after": None if k is None else round(float(b.h[k]), 2), "ath_date": None if k is None else b.dates[k],
            "best_close_after": None if k is None else round(float(b.c[i + 1:].max()), 2),
            "last_price": round(float(b.c[-1]), 2), "last_date": b.dates[-1],
            "strengtheners": f"{sum(1 for c in soft if c.passed)} of {len(soft)}", "every_rule": all(c.passed for c in soft),
            "phase": market_at(day).phase(day),
            "checks": [{"key": c.key, "core": c.core, "result": c.mark(), "measured": c.measured} for c in main.checks],
        })
    return {"symbol": sym, "signals": sigs, "days": len(days), "judged": judged, "mixed": mixed}


# ------------------------------------------------------------- data checks on the companies bought

ARCHIVE = MEMBERSHIP.parent / "_all_daily_long.csv.gz"     # the same NSE files, adjusted separately (from the price alone)


def check_data(sigs: list[dict], store: str) -> dict:
    """For every company bought: (1) overnight moves beyond 0.65x / 1.5x with no corporate action, from a year before
    the buy to today — a missed split would show here; (2) the return from the buy to the archive's last day, against
    the second archive's own adjustment of the same exchange files."""
    _init(store)
    syms = sorted({s["symbol"] for s in sigs})
    as_listed = {r["symbol"]: (r.get("as_listed") or r["symbol"]).split() for r in D.FP.read_csv(D.STORE / "_members.csv")}
    jumps = []
    for sym in syms:
        b = D.load(sym)
        first = min(s["buy_date"] for s in sigs if s["symbol"] == sym)
        i0 = max(1, b.dates.index(first) - 252)
        raw = {r["date"]: r for r in D.FP.read_csv(D.STORE / f"{D.FP.fname(sym)}.csv")}
        for i in range(i0, len(b)):
            r = b.c[i] / b.c[i - 1]
            if (r < 0.65 or r > 1.5) and (D.FP._f(raw[b.dates[i]].get("adj_factor")) or 1.0) == 1.0:
                jumps.append({"symbol": sym, "date": b.dates[i], "move": round(float(r - 1), 4)})
    arch: dict[str, dict[str, float]] = defaultdict(dict)
    wanted = {n: s for s in syms for n in as_listed.get(s, [s])}
    import gzip                                               # noqa: PLC0415
    if ARCHIVE.exists():
        with gzip.open(ARCHIVE, "rt", newline="") as fh:
            for r in csv.DictReader(fh):
                if r["symbol"] in wanted and r.get("close"):
                    arch[wanted[r["symbol"]]][r["date"]] = float(r["close"])
    compared, differ = 0, []
    for s in sigs:
        a = arch.get(s["symbol"])
        if not a or s["buy_date"] not in a:
            continue
        b = D.load(s["symbol"])
        end = max(d for d in a if d in set(b.dates))
        mine = b.c[b.dates.index(end)] / s["buy_price"] - 1
        theirs = a[end] / a[s["buy_date"]] - 1
        compared += 1
        if abs((1 + mine) / (1 + theirs) - 1) > 0.05:
            differ.append({"symbol": s["symbol"], "buy_date": s["buy_date"], "to": end, "store": round(float(mine), 4), "archive": round(theirs, 4)})
    return {"companies": len(syms), "jumps": jumps, "compared": compared, "differ": differ}


# ------------------------------------------------------------- the report

def pct(x: float | None, signed: bool = True) -> str:
    return "—" if x is None else (f"{x:+.1%}" if signed else f"{x:.1%}")


def rs(x: float | None) -> str:
    return "—" if x is None else f"₹{x:,.2f}"


def render(rec: dict) -> str:
    meta, sigs = rec["meta"], rec["signals"]
    mkt = rec["_market"]
    last_day = meta["last_day"]
    for s in sigs:
        s["gain_to_ath"] = None if s["ath_after"] is None else s["ath_after"] / s["buy_price"] - 1
        s["return_now"] = s["last_price"] / s["buy_price"] - 1
        s["nifty500_same_dates"] = mkt.change(s["buy_date"], last_day)
        s["delisted"] = s["last_date"] < meta["stale_before"]
    A = [f"# Chart-pattern backtest — buys from {meta['start']} to {meta['end']}", "",
         f"*The ChartPattern skill (seven patterns of* Common chart patterns*, the general rules and each pattern's own) replayed on every "
         f"trading day from {meta['start']} to {meta['end']}, on the bars as they stood at that day's close. Prices and volumes from the "
         f"exchanges' own daily files (NSE prices; NSE + BSE volume), adjusted for splits and bonuses; outcomes to {last_day}.*", "",
         "## How the buys were chosen", "",
         f"- **Universe, point in time.** Each month, the largest listed companies by market value as of the month before "
         f"(the rolling top-1,250 list, {meta['members_low']:,}–{meta['members_high']:,} names a month with its buffer). "
         f"{meta['companies']:,} companies were members at some point; companies that were later renamed, merged or delisted are included "
         "while they were members. Nothing from after a day is used on that day.",
         "- **A buy** is a day on which a pattern breaks out above its pivot and passes **every core rule**: the general rules (a clear "
         "and definite uptrend into the base; a rise of 30%+ before it) and all of the pattern's own core rules, including breakout volume "
         "at least 40% above the 50-day average. Strengthening rules (tight weeks, volume drying up at the low, accumulation weeks) are shown, "
         "not required; buys passing every one of them too are marked ★.",
         "- **Buy price** is the breakout day's close (the breakout is known only once the day's volume is in). **All-time high after "
         "buying** is the highest price traded from the next session to " + last_day + ". **Current price** is the last close on file. "
         "All prices are adjusted for later splits and bonuses so they compare; where a split followed, the price as traded that day is "
         "given beside it.", ""]
    # ---- summary
    n = len(sigs)
    uniq = len({s["symbol"] for s in sigs})
    A += ["## Summary", ""]
    if not n:
        A += ["No buy signals in the period.", ""]
        return "\n".join(A)
    now = [s["return_now"] for s in sigs]
    ath = [s["gain_to_ath"] for s in sigs if s["gain_to_ath"] is not None]
    nif = [s["nifty500_same_dates"] for s in sigs if s["nifty500_same_dates"] is not None]
    A += ["| Measure | Value |", "|---|---:|",
          f"| Buy signals | {n} |", f"| Companies | {uniq} |",
          f"| Days the skill was run in full (volume ≥ +40%) / company-days in the universe | {meta['judged']:,} / {meta['company_days']:,} |",
          f"| Days set aside: the 50-day volume mixes BSE-only days with NSE + BSE days | {meta.get('mixed_volume_days', 0):,} |",
          f"| Median return, buy → {last_day} | {pct(st.median(now))} |",
          f"| Mean return, buy → {last_day} | {pct(st.mean(now))} |",
          f"| Nifty 500 over the same dates (median) | {pct(st.median(nif)) if nif else '—'} |",
          f"| Buys above their buy price today | {sum(1 for x in now if x > 0)} of {n} ({sum(1 for x in now if x > 0) / n:.0%}) |",
          f"| Buys that beat the Nifty 500 over the same dates | {sum(1 for s in sigs if s['nifty500_same_dates'] is not None and s['return_now'] > s['nifty500_same_dates'])} of {n} |",
          f"| Median rise to the all-time high after buying | {pct(st.median(ath)) if ath else '—'} |",
          f"| Buys that rose 20%+ at some point / 50%+ / doubled | {sum(1 for x in ath if x >= 0.2)} / {sum(1 for x in ath if x >= 0.5)} / {sum(1 for x in ath if x >= 1.0)} |",
          f"| Buys now 20%+ below the buy price | {sum(1 for x in now if x <= -0.2)} |",
          f"| Buys that also pass every strengthening rule (★) | {sum(1 for s in sigs if s['every_rule'])} |", ""]
    by_pat = defaultdict(list)
    for s in sigs:
        by_pat[s["pattern"]].append(s)
    A += ["**By pattern**", "", "| Pattern | Buys | Median return to now | Above buy price today | Median rise to the high after buying |",
          "|---|---:|---:|---:|---:|"]
    for k, xs in sorted(by_pat.items(), key=lambda kv: -len(kv[1])):
        A.append(f"| {k} | {len(xs)} | {pct(st.median(x['return_now'] for x in xs))} | {sum(1 for x in xs if x['return_now'] > 0)} of {len(xs)} | "
                 f"{pct(st.median([x['gain_to_ath'] for x in xs if x['gain_to_ath'] is not None]) if any(x['gain_to_ath'] is not None for x in xs) else None)} |")
    by_fy = defaultdict(list)
    for s in sigs:
        y = int(s["buy_date"][:4]) + (1 if s["buy_date"][5:7] >= "04" else 0)
        by_fy[f"FY{y}"].append(s)
    A += ["", "**By financial year of the buy**", "", "| Year | Buys | Median return to now | Nifty 500 same dates (median) |", "|---|---:|---:|---:|"]
    for k in sorted(by_fy):
        xs = by_fy[k]
        nn = [x["nifty500_same_dates"] for x in xs if x["nifty500_same_dates"] is not None]
        A.append(f"| {k} (Apr {int(k[2:]) - 1} – Mar {k[2:]}) | {len(xs)} | {pct(st.median(x['return_now'] for x in xs))} | {pct(st.median(nn)) if nn else '—'} |")
    # ---- the table
    A += ["", "## The buys", "",
          "Every buy signal of the period, in date order. A company can appear more than once (a later base, a later breakout).", "",
          "| # | Stock | Pattern | Buy date | Buy price | All-time high after buying | ATH date | Rise to ATH | Current price | Price date | Return | Nifty 500 same dates | Volume vs normal | Strengtheners |",
          "|---:|---|---|---|---:|---:|---|---:|---:|---|---:|---:|---:|---|"]
    for j, s in enumerate(sorted(sigs, key=lambda s: (s["buy_date"], s["symbol"])), 1):
        traded = s["buy_price_as_traded"]
        buy = rs(s["buy_price"]) + (f" (traded ₹{traded:,.2f})" if traded and abs(traded / s["buy_price"] - 1) > 0.01 else "")
        name = f"**{s['symbol']}**" + (" ★" if s["every_rule"] else "")
        pat = s["pattern"] + (f" (also {', '.join(s['also'])})" if s["also"] else "")
        A.append(f"| {j} | {name} | {pat} | {s['buy_date']} | {buy} | {rs(s['ath_after'])} | {s['ath_date'] or '—'} | {pct(s['gain_to_ath'])} | "
                 f"{rs(s['last_price'])} | {s['last_date']}{' (last trade — no longer traded)' if s['delisted'] else ''} | **{pct(s['return_now'])}** | "
                 f"{pct(s['nifty500_same_dates'])} | {pct(s['volume_vs_normal'])} | {s['strengtheners']} |")
    chk = rec.get("checks")
    if chk:
        A += ["", "## Data checks on the companies bought", "",
              f"- **Overnight moves beyond −35% / +50% with no corporate action**, from a year before each company's first buy to {last_day}: "
              + (f"{len(chk['jumps'])} — " + "; ".join(f"{j['symbol']} {j['date']} {pct(j['move'])}" for j in chk["jumps"][:30])
                 + ". Each is a real move of the stock (results, news) unless a corporate action is missing; none is near a buy date unless named below."
                 if chk["jumps"] else "none, in any of the " + str(chk["companies"]) + " companies."),
              f"- **A second adjustment of the same exchange files** (the rolling archive, adjusted from the price alone, to its last day): "
              f"{chk['compared']} buys compared; {len(chk['differ'])} differ by more than 5% in the return from the buy"
              + (": " + "; ".join(f"{d['symbol']} {d['buy_date']} → {d['to']}: {pct(d['store'])} here, {pct(d['archive'])} there" for d in chk["differ"][:20])
                 if chk["differ"] else "."),
              *(f"- {x}" for x in chk.get("reviewed", [])), ""]
    gone = [s for s in sigs if s["delisted"]]
    A += ["", "## Notes", "",
          f"- {len(gone)} buy(s) are in companies no longer traded ("
          + ", ".join(f"{s['symbol']} last {s['last_date']}" for s in sorted(gone, key=lambda s: s['last_date'])) + "): merged into another "
          "company (HDFC into HDFC Bank in July 2023, for one) or delisted. Their current price is the last close on file, and the return "
          "stops there — it does not follow the shares of the company they merged into."
          if gone else "- Every company bought still trades; the current price is the close of " + last_day + ".",
          "- No costs, taxes or position sizing; no selling rule — the document gives buy points only. The all-time high shows the best "
          "price reachable after buying, not a price a rule would have sold at.",
          "- The rule-by-rule reading of every buy (what was measured, pass or fail) is in `backtest_signals.json` beside this file; "
          "the table above is also in `backtest_signals.csv`.",
          f"- Run: `python3 Skills/TechnicalSkills/ChartPattern/scripts/backtest.py --start {meta['start']} --end {meta['end']}` "
          f"(store `PriceVolume/{meta['store']}/`, filled by `fetch_price_volume.py --store {meta['store']}`).", ""]
    return "\n".join(A)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", default="2022-04-01")
    ap.add_argument("--end", default="2025-03-31")
    ap.add_argument("--store", default="Backtest2022to2025")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--only", default="")
    ap.add_argument("--report-only", action="store_true", help="re-render the report from backtest_signals.json, with the data checks")
    args = ap.parse_args()
    if args.report_only:
        out = OUT_ROOT / f"Backtest_{args.start}_to_{args.end}"
        rec = json.loads((out / "backtest_signals.json").read_text())
        rec["checks"] = check_data(rec["signals"], args.store)
        rev = D.FP.read_csv(HERE.parent / "evals" / "backtest_reviewed.csv")
        rec["checks"]["reviewed"] = [f"*Reviewed:* {r['symbol']} — {r['note']}" for r in rev]
        _init(args.store)
        rec["_market"] = MK.Market(_ROWS)
        (out / "BACKTEST_REPORT.md").write_text(render(rec))
        rec.pop("_market")
        (out / "backtest_signals.json").write_text(json.dumps(rec, indent=1, default=str, ensure_ascii=False))
        print(f"wrote {out / 'BACKTEST_REPORT.md'} with the data checks: {len(rec['checks']['jumps'])} unexplained moves, "
              f"{len(rec['checks']['differ'])} of {rec['checks']['compared']} differ from the archive")
        return
    _init(args.store)
    store = D.STORE
    months = months_of(store)
    want = {s.strip().upper() for s in args.only.split(",") if s.strip()}
    jobs = [(s, ms, args.start, args.end) for s, ms in sorted(months.items()) if (not want or s in want)]
    days = [r["date"] for r in D.FP.read_csv(store / "_days.csv") if r.get("nse") == "ok"]
    results = []
    with cf.ProcessPoolExecutor(max_workers=max(1, args.workers), initializer=_init, initargs=(args.store,)) as ex:
        for k, r in enumerate(ex.map(run_symbol, jobs, chunksize=2), 1):
            results.append(r)
            if k % 100 == 0:
                print(f"[backtest] {k}/{len(jobs)} companies; {sum(len(x['signals']) for x in results)} buys so far", file=sys.stderr, flush=True)
    sigs = [s for r in results for s in r["signals"]]
    per_month = Counter(m for ms in months.values() for m in ms if args.start[:7] <= m <= args.end[:7])
    last_day = max(days)
    stale = days[max(0, len(days) - 6)]                  # no trade in the last week on file: no longer traded
    meta = {"start": args.start, "end": args.end, "store": args.store, "last_day": last_day, "stale_before": stale,
            "companies": len(jobs), "members_low": min(per_month.values()) if per_month else 0,
            "members_high": max(per_month.values()) if per_month else 0,
            "company_days": sum(r["days"] for r in results), "judged": sum(r["judged"] for r in results),
            "mixed_volume_days": sum(r.get("mixed", 0) for r in results),
            "run_at": dt.datetime.now().isoformat(timespec="seconds")}
    out = OUT_ROOT / f"Backtest_{args.start}_to_{args.end}"
    out.mkdir(parents=True, exist_ok=True)
    rec = {"meta": meta, "signals": sigs, "_market": MK.Market(_ROWS)}
    md = render(rec)
    if not want:
        (out / "BACKTEST_REPORT.md").write_text(md)
        rec.pop("_market")
        (out / "backtest_signals.json").write_text(json.dumps(rec, indent=1, default=str, ensure_ascii=False))
        cols = ["symbol", "buy_date", "pattern", "start_date", "pivot", "buy_price", "buy_price_as_traded", "ath_after", "ath_date", "gain_to_ath",
                "last_price", "last_date", "return_now", "nifty500_same_dates", "volume_vs_normal", "depth", "strengtheners", "every_rule", "phase", "delisted"]
        with open(out / "backtest_signals.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
            w.writeheader()
            w.writerows(sorted(sigs, key=lambda s: (s["buy_date"], s["symbol"])))
        print(f"wrote {out / 'BACKTEST_REPORT.md'}: {len(sigs)} buys in {len({s['symbol'] for s in sigs})} companies; "
              f"{meta['judged']:,} of {meta['company_days']:,} company-days run in full")
    else:
        print(md)


if __name__ == "__main__":
    main()
