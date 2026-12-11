"""
darvas_probe.py — the DarvasSkill's own engine, run on a list of symbols.

The DarvasSkill screens the whole universe for THIS week's volume
surges; a category wants the same reading for its own members whether or
not they surged. This probe runs the sibling's functions unchanged —
the weekly volume trigger, the month-vs-year gate, the box ladder, the
recommendation with its stop, the monthly volume trend, the earnings-
power table and the cached new-age read — on each symbol's daily bars
and prints one JSON record per symbol.

It runs in its own process (the DarvasSkill's modules are imported by
their plain names, which must not meet this skill's) and writes nothing
into the DarvasSkill's folders: bars fetched with --fetch go to the file
named by --bars-out.

  python3 darvas_probe.py --symbols TCS,INFY [--fetch] [--bars-out FILE] [--tickers 526775=VALIANT.BO]
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
DARVAS = HERE.parents[1] / "DarvasSkill" / "scripts"
sys.path.insert(0, str(DARVAS))

import darvas as D            # noqa: E402
import earnings as E          # noqa: E402
import fetch_data as F        # noqa: E402


def read_symbol(sym: str, bars: list[dict], source: str) -> dict:
    out = {"symbol": sym, "bars_source": source, "bars": len(bars)}
    if len(bars) < 30:
        out["status"] = "too few daily bars to read"
        return out
    out["from"], out["to"], out["last_close"] = bars[0]["date"], bars[-1]["date"], bars[-1]["close"]
    # a week is complete once its Friday has passed: judged against today for fresh bars,
    # against the last bar's own date for the stored archive
    today = dt.date.today() if source == "fetched now" else dt.date.fromisoformat(bars[-1]["date"])
    weeks = F.aggregate_weeks([{"symbol": sym, "open": b.get("open") or b["close"], **b} for b in bars], today=today)
    sig = D.volume_signal(weeks)
    boxes = D.find_boxes(bars)
    out["volume"] = sig
    out["month_gate"] = D.month_vs_year(bars)
    out["ladder_gate"] = D.box_uptrend(boxes["boxes"])
    out["fully_qualifies"] = bool(sig and sig["qualifies"] and out["month_gate"] and out["month_gate"]["qualifies"]
                                  and out["ladder_gate"]["qualifies"])
    out["boxes"] = [{k: b.get(k) for k in ("top", "bottom", "range_pct", "outcome", "top_date", "bottom_date")}
                    for b in boxes["boxes"]]
    out["box_state"] = boxes["state"]
    out["recommendation"] = D.recommend(boxes, sig or {})
    out["monthly_trend"] = D.monthly_trend(D.monthly_volumes(bars))
    year_ago = bars[0]["close"]
    out["price_change_pct"] = round((bars[-1]["close"] - year_ago) / year_ago * 100, 1) if year_ago else None
    hi = max(b["high"] or b["close"] for b in bars)
    out["off_high_pct"] = round((bars[-1]["close"] - hi) / hi * 100, 1) if hi else None
    try:
        out["earnings_power"] = E.earnings_power(sym)
    except Exception as e:                                  # noqa: BLE001
        out["earnings_power"] = {"verdict": "NO DATA", "why": str(e)[:120]}
    try:
        out["new_age"] = E.new_age_verdict(sym, allow_ai=False)   # the cached read only; never a fresh call here
    except Exception as e:                                  # noqa: BLE001
        out["new_age"] = {"status": "error", "new_age": "not assessed", "rationale": str(e)[:120]}
    out["status"] = "ok"
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--symbols", required=True)
    ap.add_argument("--fetch", action="store_true", help="fetch fresh daily bars for these symbols")
    ap.add_argument("--bars-out", default="", help="where fetched bars are written (CSV)")
    ap.add_argument("--tickers", default="", help="SYMBOL=YAHOOTICKER,… for companies that are not SYMBOL.NS "
                                                  "(a BSE-only company is TICKER.BO)")
    args = ap.parse_args()
    syms = [s.strip().upper() for s in args.symbols.split(",") if s.strip()]
    tickers = dict(p.split("=", 1) for p in args.tickers.split(",") if "=" in p)
    plain_url = F._yahoo_url
    stored = None
    fetched_rows: list[dict] = []
    records, meta = [], {"fetched": 0, "fetch_failed": [], "stored_as_of": ""}
    stamp = D.DATA_DIR / "_fetched_at.txt"
    if stamp.exists():
        meta["stored_as_of"] = stamp.read_text().strip()
    for sym in syms:
        bars, source = [], ""
        if args.fetch:
            try:
                if sym in tickers:                          # the sibling builds SYMBOL.NS; this company trades elsewhere
                    F._yahoo_url = lambda s, t=tickers[sym]: plain_url(s).replace(f"/{s}.NS?", f"/{t}?")
                else:
                    F._yahoo_url = plain_url
                rows = F.fetch_symbol(sym)
                bars = [{"date": r["date"], "open": r.get("open"), "high": r["high"], "low": r["low"],
                         "close": r["close"], "volume": r["volume"]} for r in rows]
                fetched_rows += rows
                source = "fetched now"
                meta["fetched"] += 1
                time.sleep(0.1)
            except Exception as e:                          # noqa: BLE001
                meta["fetch_failed"].append({"symbol": sym, "why": str(e)[:120]})
        if not bars:
            if stored is None:
                try:
                    stored = D.load_daily()
                except OSError:
                    stored = {}
            bars = stored.get(sym, [])
            source = f"the DarvasSkill's stored archive ({meta['stored_as_of'][:10] or 'undated'})" if bars else "none"
        records.append(read_symbol(sym, bars, source))
    if args.bars_out and fetched_rows:
        p = Path(args.bars_out)
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=["symbol", "date", "open", "high", "low", "close", "volume"],
                               extrasaction="ignore")
            w.writeheader()
            w.writerows(fetched_rows)
    json.dump({"meta": meta, "records": records}, sys.stdout, default=str)


if __name__ == "__main__":
    main()
