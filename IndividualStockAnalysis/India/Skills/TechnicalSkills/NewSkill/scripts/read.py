"""
read.py — put every company's pack to the reading model.

    python3 read.py                       # every company not yet read (or whose documents have changed), 8 at a time
    python3 read.py --only SONACOMS,PARAGMILK
    python3 read.py --workers 4 --limit 200
    python3 read.py --dry                 # how many would be read, and how large the packs are

Companies are read the largest by market value first, after any named in --first. Each answer is kept as soon as it
arrives (readings/{SYMBOL}.json), so the run can be stopped and taken up again: a company whose pack has not changed
is not asked about twice. When the model refuses for a usage limit the run stops at once, says so, and exits with
status 3; nothing already read is lost.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import csv
import sys
import threading
import time

import data as D
import pack as P
import reader as RD
import rules as R

LOG = D.OUT / "_reading_log.csv"
LOG_FIELDS = ["symbol", "status", "read_at", "input_tokens", "output_tokens", "seconds", "cost_usd", "pack_chars", "note"]


def packs(only: list[str] | None = None):
    """(symbol, the pack) for every company of the universe, the largest first."""
    charts, meta = D.scan_of(D.CHARTS)
    earnings, _ = D.scan_of(D.EARNINGS)
    as_of = R.day(meta["meta"]["as_of"])
    filings, documents = D.filings(), D.by_symbol(D.documents())
    uni = D.universe()
    rank = lambda u: (charts.get(u["symbol"], {}).get("rank") or earnings.get(u["symbol"], {}).get("rank") or 10 ** 6)   # noqa: E731
    for u in sorted(uni, key=rank):
        if only and u["symbol"] not in only:
            continue
        yield u["symbol"], P.build(u["symbol"], u["company"], as_of, filings.get(u["symbol"], []), documents.get(u["symbol"], []),
                                   earnings.get(u["symbol"], {}))


def run(only=None, first=None, workers=8, limit=None, dry=False, reverse=False) -> int:
    todo, have, sizes, empty = [], 0, [], []
    for sym, pk in packs(only):
        if not pk.sections:              # nothing filed with NSE as text (a company whose filings go to BSE alone): nothing to ask about
            empty.append(sym)
            continue
        text = P.render(pk)
        if RD.cached(sym, RD.stamp_of(text)):
            have += 1
            continue
        todo.append((sym, text, P.index(pk)))
        sizes.append(len(text))
    if reverse:                          # a second run, from the other end of the list (each asks only what is not yet answered)
        todo.reverse()
    if first:
        todo.sort(key=lambda t: (t[0] not in first, ))
    if limit:
        todo = todo[:limit]
    if empty:
        print(f"[read] {len(empty)} companies have no document on file and are not asked about: {', '.join(empty[:20])}", flush=True)
    print(f"[read] {have} companies already read; {len(todo)} to read"
          + (f"; packs average {sum(sizes) / len(sizes) / 4:,.0f} tokens, {sum(sizes) / 4 / 1e6:.1f} million in all" if sizes else ""), flush=True)
    if dry or not todo:
        return 0
    if not RD.available():
        print("[read] the `claude` command is not on this machine: nothing read", flush=True)
        return 2
    stop, lock, done, t0 = threading.Event(), threading.Lock(), [0, 0, 0.0, 0], time.time()
    new_log = not LOG.exists()
    LOG.parent.mkdir(parents=True, exist_ok=True)
    out = open(LOG, "a", newline="", encoding="utf-8")
    log = csv.DictWriter(out, fieldnames=LOG_FIELDS)
    if new_log:
        log.writeheader()

    def one(job):
        sym, text, given = job
        if stop.is_set():
            return
        try:
            res = RD.ask(sym, text, given=given)
        except RD.LimitReached as e:
            stop.set()
            with lock:
                log.writerow({"symbol": sym, "status": "limit", "read_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "note": str(e)[:200]})
                out.flush()
            return
        u = res.get("usage") or {}
        with lock:
            done[0] += 1
            done[1] += res["status"].startswith("failed")
            done[2] += res.get("cost_usd") or 0.0
            done[3] += (u.get("input") or 0) + (u.get("output") or 0)
            log.writerow({"symbol": sym, "status": res["status"][:60], "read_at": res.get("read_at", time.strftime("%Y-%m-%dT%H:%M:%S")),
                          "input_tokens": u.get("input"), "output_tokens": u.get("output"), "seconds": u.get("seconds"),
                          "cost_usd": res.get("cost_usd"), "pack_chars": len(text), "note": "" if res.get("answer") else res["status"][:200]})
            out.flush()
            if done[0] % 10 == 0 or done[0] == len(todo):
                mins = (time.time() - t0) / 60
                print(f"[read] {done[0]}/{len(todo)} in {mins:.0f} min; {done[1]} failed; {done[3] / 1e6:.1f} million tokens; "
                      f"about {mins / done[0] * (len(todo) - done[0]):.0f} min to go", flush=True)

    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        list(ex.map(one, todo))
    out.close()
    if stop.is_set():
        print(f"[read] STOPPED: the model refused for a usage limit after {done[0]} companies. Nothing read is lost; run again to go on.", flush=True)
        return 3
    print(f"[read] done: {done[0]} read, {done[1]} failed", flush=True)
    return 1 if done[1] else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--first", default="", help="companies to read before the rest")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--reverse", action="store_true", help="the smallest companies first (to run beside another run)")
    a = ap.parse_args()
    sys.exit(run([s for s in a.only.split(",") if s] or None, [s for s in a.first.split(",") if s], a.workers, a.limit or None, a.dry, a.reverse))
