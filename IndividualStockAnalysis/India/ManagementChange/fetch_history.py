"""
fetch_history.py — the older years, for the ownership (promoter change) part
of ManagementChangeSkill.

`fetch_management_change.py` keeps one year. A five-year look at who owns
each company needs the same sources further back, and only the ownership
side of them:

1. INDEX (`_history_index.csv.gz`): every universe filing of the months the
   all-filings store does not cover (it starts in 2024) — date, category,
   headline, attachment. No text yet.
2. REG 29 and BULK / BLOCK DEALS for the whole span, added to the same
   `_sast_reg29.csv` and `_deals.csv` the skill reads.
3. PRICE FILES for the whole span (`Announcements/_bhav_bundles/`), for the
   share price beside each step of a timeline.
4. TEXT, read in full into the skill's own `_filings.csv.gz`, of:
   a. every filing in a category that is about ownership by its nature
      (open offers, offers for sale, schemes of arrangement, delistings);
   b. around each EVENT the exchange's registers show — a quarter in which
      the promoter holding stepped by a point or more, a Reg 29 disclosure
      by a promoter of a point or more or by an outsider reaching 10%, a
      bulk or block deal of 2% or more — every board outcome, update, press
      release, shareholders' meeting and takeover disclosure of that company
      from five months before to eight months after;
   c. for every company, any such filing whose index line itself speaks of
      promoters, control, an open offer or reclassification.

A company is followed under the symbols it carried then (NSE's list of
symbol changes): a 2023 filing of AKZOINDIA belongs to JSWDULUX.

Nothing here classifies. Usage:
  python3 fetch_history.py --years 5 --stage registers     # 1, 2, 3
  python3 fetch_history.py --years 5 --stage plan          # what 4 would read
  python3 fetch_history.py --years 5 --stage read --workers 8
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import json
import re
import sys
import time
import concurrent.futures as cf
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import fetch_management_change as MF        # noqa: E402
from fetch_management_change import FA, DR  # noqa: E402

INDEX = MF.OUT_DIR / "_history_index.csv.gz"
MONTHS_DONE = MF.OUT_DIR / "_history_months.json"
INDEX_FIELDS = ["date", "symbol", "company", "category", "headline", "attachment", "ann_id", "file_size", "filed_as"]

# about ownership by their nature: read for every company
OWN_CATEGORIES = {"open offer", "public announcement-open offer", "offer for sale", "scheme of arrangement",
                  "amalgamation/merger", "delisting", "reclassification of promoters"}
# where a change of ownership is told: read around an event, or when the index line says so
TELLING_CATEGORIES = {"general updates", "updates", "outcome of board meeting", "press release", "shareholders meeting",
                      "disclosure under sebi takeover regulations", "news verification", "preferential issue", "allotment of securities",
                      "change in management", "clarification", "agreements", "acquisition", "disclosure of material issue",
                      "disclosure of other upsi/material event", "communication to shareholders as per reg 30", "postal ballot"}
OWN_LINE_RX = re.compile(r"re-?classif|open offer|promoter|change (?:in|of) control|share purchase|takeover|sast|stake sale|"
                         r"acquisition of (?:shares|stake|control|majority)|strategic invest|delist|controlling (?:stake|interest)|"
                         r"resolution plan|change in (?:the )?ownership", re.I)
BEFORE_DAYS, AFTER_DAYS = 150, 240
STEP_PTS, REG29_PROMOTER_PCT, REG29_OUTSIDER_PCT, DEAL_PCT = 1.0, 1.0, 10.0, 2.0


def log(msg: str) -> None:
    print(f"[history] {msg}", file=sys.stderr, flush=True)


def aliases(members: dict[str, str], since: str = "2021-06-01") -> dict[str, tuple[str, str]]:
    """{old symbol: (today's symbol, the day the change took effect)} for the universe's companies."""
    by_new = defaultdict(list)
    for r in MF.read_csv(MF.SYMBOL_CHANGES):
        by_new[r["new_symbol"]].append((r["effective_date"], r["old_symbol"]))
    out = {}
    for sym in members:
        cur, guard = sym, 0
        while guard < 5:
            guard += 1
            olds = sorted((eff, old) for eff, old in by_new.get(cur, []) if eff >= since)
            if not olds:
                break
            eff, old = olds[-1]
            if old in members or old in out:
                break
            out[old] = (sym, eff)
            cur = old
    return out


def span(today: dt.date, years: int) -> tuple[dt.date, dt.date]:
    return today - dt.timedelta(days=365 * years + 2 + 150), today


def fetch_index(today: dt.date, years: int, members: dict[str, str]) -> int:
    """The index of every universe filing in the months before the store begins."""
    store_from = min((r["date"] for r in DR.load_all().values()), default=today.isoformat())
    start, _ = span(today, years)
    rows = {r["ann_id"]: r for r in MF.read_csv(INDEX)}
    done = set(json.loads(MONTHS_DONE.read_text())) if MONTHS_DONE.exists() else set()
    al = aliases(members)
    wide = dict(members) | {old: members[new] for old, (new, _) in al.items()}
    for a, b in FA.month_windows(dt.date.fromisoformat(store_from), (dt.date.fromisoformat(store_from) - start).days):
        key = f"{a}:{b}"
        if key in done:
            continue
        try:
            feed = FA.nse_fetch(a, b)
        except Exception as e:                           # noqa: BLE001
            log(f"index {a}→{b}: {e}")
            time.sleep(5)
            continue
        n = 0
        for r in DR.feed_to_all(feed, wide):
            filed_as = r["symbol"]
            if filed_as in al:
                new, eff = al[filed_as]
                if r["date"] >= eff:                     # the old symbol, reused later by someone else
                    continue
                r["symbol"], r["company"] = new, members[new]
            if r["ann_id"] and r["date"] < store_from:
                rows[r["ann_id"]] = {k: r.get(k, "") for k in INDEX_FIELDS[:-1]} | {"filed_as": filed_as}
                n += 1
        done.add(key)
        MF.write_csv(INDEX, sorted(rows.values(), key=lambda r: (r["date"], r["symbol"], r["ann_id"])), INDEX_FIELDS)
        MONTHS_DONE.write_text(json.dumps(sorted(done)))
        log(f"index {a}→{b}: {n} universe filings ({len(rows)} in all)")
        time.sleep(1.5)
    return len(rows)


def remap(path: Path, fields: list[str], members: dict[str, str]) -> int:
    """Rows the feeds filed under an old symbol are moved to today's."""
    al = aliases(members)
    rows, n = MF.read_csv(path), 0
    for r in rows:
        if r["symbol"] in al and r["date"] < al[r["symbol"]][1]:
            r["symbol"], r["company"] = al[r["symbol"]][0], members[al[r["symbol"]][0]]
            n += 1
    rows = [r for r in rows if r["symbol"] in members]
    MF.write_csv(path, rows, fields)
    return n


def fetch_registers(today: dt.date, years: int, members: dict[str, str]) -> dict:
    days = (today - span(today, years)[0]).days
    al = aliases(members)
    wide = dict(members) | {old: members[new] for old, (new, _) in al.items()}
    out = {"index": fetch_index(today, years, members)}
    out["sast"] = MF.fetch_sast(today, days, wide)
    out["sast_moved"] = remap(MF.SAST, MF.SAST_FIELDS, members)
    out["deals"] = MF.fetch_deals(today, days, wide)
    out["deals_moved"] = remap(MF.DEALS, MF.DEAL_FIELDS, members)
    import demerger_ground_truth as DG
    got = 0
    for d in DG.trading_days(today, days + 30):
        try:
            got += bool(DG.fetch_bundle(d))
        except Exception as e:                           # noqa: BLE001
            log(f"prices {d}: {e}")
    out["price_files"] = got
    return out


# ------------------------------------------------------------ what to read

def _f(x) -> float | None:
    try:
        return float(str(x).replace(",", "").replace("%", ""))
    except ValueError:
        return None


def events(today: dt.date, years: int, members: dict[str, str]) -> dict[str, list[tuple[str, str]]]:
    """{symbol: [(date, why)]}: the days the exchange's own registers show the ownership moving."""
    start = span(today, years)[0].isoformat()
    out: dict[str, list[tuple[str, str]]] = defaultdict(list)
    by = defaultdict(list)
    for r in MF.read_csv(MF.SHP):
        v = _f(r.get("promoter_pct"))
        if v is not None:
            by[r["symbol"]].append((r["as_of"], v))
    for sym, xs in by.items():
        xs.sort()
        for (d0, v0), (d1, v1) in zip(xs, xs[1:]):
            if d1 >= start and abs(v1 - v0) >= STEP_PTS:
                out[sym].append((d1, f"promoter holding {v0:g}% → {v1:g}%"))
    for r in MF.read_csv(MF.SAST):
        if r["date"] < start or r["symbol"] not in members:
            continue
        moved = max(_f(r.get("pct_acquired")) or 0, _f(r.get("pct_sold")) or 0)
        promoter = (r.get("promoter") or "").strip().upper().startswith("Y") or "promoter" in (r.get("promoter") or "").lower()
        if (promoter and moved >= REG29_PROMOTER_PCT) or (not promoter and (_f(r.get("pct_after")) or 0) >= REG29_OUTSIDER_PCT and moved >= 1):
            out[r["symbol"]].append((r["date"], f"Reg 29: {r['acquirer'][:40]} {moved:g}%"))
    return out


def plan(today: dt.date, years: int, members: dict[str, str]) -> list[dict]:
    """The filings whose text is to be read, each with why."""
    start = span(today, years)[0].isoformat()
    have = {r["ann_id"] for r in MF.read_csv(MF.FILINGS)}
    ev = events(today, years, members)
    windows = {s: [((dt.date.fromisoformat(d) - dt.timedelta(days=BEFORE_DAYS)).isoformat(),
                    (dt.date.fromisoformat(d) + dt.timedelta(days=AFTER_DAYS)).isoformat()) for d, _ in xs] for s, xs in ev.items()}
    pool = [dict(r, _store=False) for r in MF.read_csv(INDEX)]
    for r in DR.load_all().values():                     # the store's years: only what it did not read
        pool.append(dict(r, _store=True))
    out = []
    for r in pool:
        if r["date"] < start or r["ann_id"] in have or not r.get("attachment") or r["symbol"] not in members:
            continue
        read_already = r["_store"] and r.get("read_status") == "read"
        cat = (r["category"] or "").strip().lower()             # the exchange's own spelling varies by year ('General updates')
        why = ""
        if cat in OWN_CATEGORIES:
            why = "" if read_already else "ownership category"
        elif cat in TELLING_CATEGORIES:
            if read_already:
                why = ""
            elif any(a <= r["date"] <= b for a, b in windows.get(r["symbol"], [])):
                why = "around a register event"
            elif OWN_LINE_RX.search(r.get("headline") or ""):
                why = "index line speaks of ownership"
        if why:
            out.append({k: r.get(k, "") for k in MF.FILING_FIELDS[:8]} | {"why": why})
    return out


def read(today: dt.date, years: int, members: dict[str, str], workers: int) -> dict:
    todo = plan(today, years, members)
    mine = {r["ann_id"]: r for r in MF.read_csv(MF.FILINGS)}
    for r in todo:
        mine[r["ann_id"]] = {k: r.get(k, "") for k in MF.FILING_FIELDS[:8]} | {"read_status": "", "text_file": "", "pages": "", "chars": "", "method": ""}
    pending = [r for r in mine.values() if not r.get("read_status")]
    log(f"{len(todo)} planned; {len(pending)} to read")
    order = lambda rows: sorted(rows, key=lambda r: (r["date"], r["symbol"], r["ann_id"]))   # noqa: E731
    done, t0 = 0, time.time()
    with cf.ProcessPoolExecutor(max_workers=workers) as ex:
        for res in ex.map(MF.read_one, pending, chunksize=2):
            mine[res["ann_id"]] = res
            done += 1
            if done % 500 == 0:
                MF.write_csv(MF.FILINGS, order(mine.values()), MF.FILING_FIELDS)
                log(f"{done}/{len(pending)} read ({time.time() - t0:.0f}s)")
    MF.write_csv(MF.FILINGS, order(mine.values()), MF.FILING_FIELDS)
    by = defaultdict(int)
    for r in mine.values():
        by[(r.get("read_status") or "").split(":")[0]] += 1
    return dict(by)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--years", type=int, default=5)
    ap.add_argument("--as-of", dest="as_of", default=None)
    ap.add_argument("--stage", default="registers", help="registers | plan | read")
    ap.add_argument("--workers", type=int, default=8)
    args = ap.parse_args()
    today = dt.date.fromisoformat(args.as_of) if args.as_of else dt.date.today()
    members = FA.universe()
    if args.stage == "registers":
        print(json.dumps(fetch_registers(today, args.years, members)))
    elif args.stage == "plan":
        p = plan(today, args.years, members)
        by = defaultdict(int)
        for r in p:
            by[(r["date"][:4], r["why"])] += 1
        print(json.dumps({"to_read": len(p), "by": {f"{k[0]} {k[1]}": v for k, v in sorted(by.items())}}, indent=1))
    else:
        print(json.dumps(read(today, args.years, members, args.workers)))


if __name__ == "__main__":
    main()
