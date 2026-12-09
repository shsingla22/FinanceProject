"""
When each quarter's results were announced — the day and the time — for every company of the price store
(PriceVolume/NiftyTotalMarket/_universe.csv), from NSE's own two feeds:

  the corporate-announcements feed   every filing, with the time NSE published it. A results filing reads "… has
                                     submitted to the Exchange, the financial results for the period ended September
                                     30, 2026"; many companies file the results under a bare "Outcome of Board Meeting".
  the board-meetings feed            each board meeting's date and purpose ("Financial Results/Dividend", "to consider
                                     and approve the financial results for the period ended March 31, 2025").

A quarter's announcement is dated, in this order, from its *named filings* (those naming its financial results —
not a newspaper copy, an analyst call, a clarification or a notice of the meeting) and its *results meetings* (the
board meetings called to approve them):
  a. a day that is a results meeting and has a named filing: the first of the named filing and the board's outcome
     filing that day                                                   → *results filing* / *board meeting outcome*
  b. otherwise a results meeting whose outcome was filed that day (a named filing days later is a resubmission)
                                                                       → *board meeting outcome*
  c. otherwise the earliest named filing                               → *results filing*
  d. otherwise the day of the results meeting, without a time          → *board meeting date*

  python3 fetch_result_dates.py                 # the days not yet read, up to today; then the dates again
  python3 fetch_result_dates.py --from 2024-07-01
  python3 fetch_result_dates.py --derive        # the dates again from the filings on file (no network)

Writes to QuarterlyResults/NiftyTotalMarket/:
  _result_filings.csv.gz    the filings kept: at, symbol, feed, category, meeting_date, id, text
  _result_dates.csv         symbol, quarter, period_end, announced, how, id, text
  _result_dates_log.csv     each window read: from, to, announcements, board meetings, kept, read_at
"""
from __future__ import annotations

import argparse
import calendar
import csv
import datetime as dt
import gzip
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDIA = HERE.parent
OUT = HERE / "NiftyTotalMarket"
UNIVERSE = INDIA / "PriceVolume" / "NiftyTotalMarket" / "_universe.csv"
ADDED = INDIA / "PriceVolume" / "NiftyTotalMarket" / "_added_members.csv"
CHANGES = INDIA / "Announcements" / "NiftyTotalMarket" / "_nse_symbol_changes.csv"
FILINGS = OUT / "_result_filings.csv.gz"
DATES = OUT / "_result_dates.csv"
LOG = OUT / "_result_dates_log.csv"

FIRST_DAY = dt.date(2024, 7, 1)      # the price store begins on 8 July 2024: the first results inside it are June 2024's
WINDOW_DAYS = 10                     # the feed is read in short ranges
REREAD_DAYS = 10                     # the last days are read again on every run (late filings)
DELAY = 0.6
LATE_DAYS = 120                      # results are due 45 days after a quarter (60 after the year); late ones up to 120
QUARTER_DAYS = 92

F_FIELDS = ["at", "symbol", "feed", "category", "meeting_date", "id", "text"]
D_FIELDS = ["symbol", "quarter", "period_end", "announced", "how", "id", "text"]
HOW_FILING, HOW_OUTCOME, HOW_MEETING = "results filing", "board meeting outcome", "board meeting date"

MONTHS = {m.lower(): i for i, m in enumerate(calendar.month_abbr) if m}
MONTHS.update({m.lower(): i for i, m in enumerate(calendar.month_name) if m})
MONTHS["sept"] = 9
_MON = "|".join(sorted(MONTHS, key=len, reverse=True))
# "ended September 30, 2026" · "ended Jun 30, 2025" · "ended 31-Mar-2025" · "ended 31st March, 2025" · "ended March 2025"
ENDED = re.compile(r"ended(?:\s+on)?\s+(?:(?P<m1>" + _MON + r")\.?\s+(?:\d{1,2}(?:st|nd|rd|th)?,?\s+)?(?P<y1>\d{4})"
                   r"|\d{1,2}(?:st|nd|rd|th)?[\s\-/.]+(?P<m2>" + _MON + r")\.?[\s\-/.,]+(?P<y2>\d{4}))", re.I)
RESULTS = re.compile(r"financial\s+results?", re.I)
SUBMITTED = re.compile(r"submitted to the exchange,?\s+the\s+financial\s+results?\s+for\s+the\s+period\s+ended", re.I)
# filings that mention results without being their announcement
NOT_RESULTS = re.compile(r"newspaper|clarification|analyst|investor meet|con\. call|delayed|non-submission|trading window|"
                         r"board meeting intimation|record date|shareholders? meeting|postal ballot", re.I)
OUTCOME = re.compile(r"outcome of (the )?board meeting|financial result updates", re.I)
KEEP = re.compile(r"outcome of (the )?board meeting|financial result|integrated filing", re.I)
MEETING_FOR_RESULTS = re.compile(r"financial\s+results?|\bresults\b", re.I)


# ---------------------------------------------------------------- small things

def read_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "wt", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def period_end(label: str) -> dt.date:
    """'Sep 2026' → 2026-09-30."""
    mon, yr = label.split()
    m, y = MONTHS[mon.lower()], int(yr)
    return dt.date(y, m, calendar.monthrange(y, m)[1])


def label_of(year: int, month: int) -> str:
    return f"{calendar.month_abbr[month]} {year}"


def periods_named(text: str) -> list[str]:
    """The periods a filing's text says ended: ['Sep 2026'] for '… for the period ended September 30, 2026'."""
    out = []
    for m in ENDED.finditer(text or ""):
        mon, yr = (m.group("m1") or m.group("m2")), (m.group("y1") or m.group("y2"))
        lab = label_of(int(yr), MONTHS[mon.lower()])
        if lab not in out:
            out.append(lab)
    return out


def period_of(text: str) -> str | None:
    """The period a filing is about: the latest it names ('the quarter ended June 30, 2025' beside a comparison
    with 'the year ended March 31, 2025' is about June 2025)."""
    named = periods_named(text)
    return max(named, key=period_end) if named else None


def feed_time(s: str) -> str:
    """'12-Nov-2026 23:56:15' → '2026-11-12T23:56:15'; '12-May-2025' → '2025-05-12'."""
    s = (s or "").strip()
    for fmt, n in (("%d-%b-%Y %H:%M:%S", 19), ("%d-%b-%Y %H:%M", 16), ("%d-%b-%Y", 10)):
        try:
            return dt.datetime.strptime(s, fmt).isoformat()[:n]
        except ValueError:
            pass
    return ""


# ---------------------------------------------------------------- whose filing is it

def members() -> tuple[dict[str, str], dict[str, str]]:
    """({a symbol the feed may use: the store's symbol}, {ISIN: the store's symbol}) — a company is matched by its
    ISIN, its symbol, the symbol it was added under, and its earlier symbols on NSE's list of symbol changes."""
    by_symbol, by_isin = {}, {}
    for r in read_csv(UNIVERSE):
        s = r["symbol"].strip()
        by_symbol[s] = s
        if (r.get("isin") or "").strip():
            by_isin[r["isin"].strip()] = s
    for r in read_csv(ADDED):
        s, was = (r.get("symbol") or "").strip(), (r.get("formerly") or "").strip()
        if s in by_symbol and was:
            by_symbol.setdefault(was, s)
    for _ in range(3):                                   # a company renamed more than once
        for r in read_csv(CHANGES):
            old, new = (r.get("old_symbol") or "").strip(), (r.get("new_symbol") or "").strip()
            if new in by_symbol and old:
                by_symbol.setdefault(old, by_symbol[new])
    return by_symbol, by_isin


def whose(symbol: str, isin: str, by_symbol: dict, by_isin: dict) -> str | None:
    return by_isin.get((isin or "").strip()) or by_symbol.get((symbol or "").strip())


# ---------------------------------------------------------------- the feeds, reduced to the filings kept

def announcement_rows(feed: list[dict], by_symbol: dict, by_isin: dict) -> list[dict]:
    out = []
    for a in feed:
        sym = whose(a.get("symbol"), a.get("sm_isin"), by_symbol, by_isin)
        if not sym:
            continue
        cat, text = (a.get("desc") or "").strip(), re.sub(r"\s+", " ", a.get("attchmntText") or "").strip()
        if not (KEEP.search(cat) or SUBMITTED.search(text)):
            continue
        at = feed_time(a.get("an_dt") or "") or (a.get("sort_date") or "").replace(" ", "T")
        if at:
            out.append({"at": at, "symbol": sym, "feed": "announcement", "category": cat, "meeting_date": "",
                        "id": str(a.get("seq_id") or ""), "text": text[:400]})
    return out


def meeting_rows(feed: list[dict], by_symbol: dict, by_isin: dict) -> list[dict]:
    out = []
    for m in feed:
        sym = whose(m.get("bm_symbol"), m.get("sm_isin"), by_symbol, by_isin)
        if not sym:
            continue
        purpose = (m.get("bm_purpose") or "").strip()
        text = re.sub(r"\s+", " ", f"{purpose}: {m.get('bm_desc') or ''}").strip()
        day = feed_time(m.get("bm_date") or "")
        if not day or not MEETING_FOR_RESULTS.search(text) or "rescheduled" in purpose.lower():
            continue
        out.append({"at": feed_time(m.get("bm_timestamp") or "") or day, "symbol": sym, "feed": "board_meeting",
                    "category": purpose, "meeting_date": day,
                    "id": "bm" + re.sub(r"[^0-9]", "", m.get("bm_timestamp") or day) + sym, "text": text[:400]})
    return out


# ---------------------------------------------------------------- one company's dates

POSTPONED = re.compile(r"postpone|reschedul|adjourn|deferred|scheduled to be held", re.I)


def derive(filings: list[dict], quarters: list[str]) -> list[dict]:
    """One company's filings → [{quarter, period_end, announced, how, id, text}], a row for each quarter that can be
    dated. `quarters` are the quarter labels on file for it ('Sep 2026' …).

    For a quarter, the *named filings* are those that name its financial results, and the *results meetings* are the
    board meetings called for them (naming the quarter, or naming none and held within a quarter of its end).
      a. A day that is a results meeting AND has a named filing is the day (the earliest such): its time is that of
         the first of the named filing and the board's outcome filing that day.
      b. Otherwise a results meeting whose outcome was filed that day (the results went out under a bare "Outcome of
         Board Meeting"; a named filing days later is a resubmission) — the earliest, or the latest when a later
         meeting was called because the first was postponed.
      c. Otherwise the earliest named filing.
      d. Otherwise the day of the results meeting, with no time."""
    ann = sorted((f for f in filings if f["feed"] == "announcement"), key=lambda f: f["at"])
    meets = sorted((f for f in filings if f["feed"] == "board_meeting"), key=lambda f: (f["meeting_date"], f["at"]))
    out = []
    for q in quarters:
        end = period_end(q)
        lo, hi = (end + dt.timedelta(days=1)).isoformat(), (end + dt.timedelta(days=LATE_DAYS)).isoformat() + "T99"
        named = [f for f in ann if lo <= f["at"] <= hi and period_of(f["text"]) == q and RESULTS.search(f["text"])
                 and (SUBMITTED.search(f["text"]) or not NOT_RESULTS.search(f["category"] + " " + f["text"]))]
        days: dict[str, dict] = {}                        # each results meeting of the quarter, by its day
        for m in meets:
            d = m["meeting_date"]
            if not lo <= d <= hi:
                continue
            says = period_of(m["text"])
            if (says and says != q) or (not says and (dt.date.fromisoformat(d) - end).days > QUARTER_DAYS):
                continue                                  # called for another quarter's results
            if d not in days or POSTPONED.search(m["text"]):
                days[d] = m
        outcome = {d: next((f for f in ann if f["at"][:10] == d and OUTCOME.search(f["category"])), None) for d in days}
        pick = None
        both = sorted(d for d in days if any(f["at"][:10] == d for f in named))
        if both:                                          # a
            d = both[0]
            first = min([f for f in named if f["at"][:10] == d] + ([outcome[d]] if outcome[d] else []), key=lambda f: f["at"])
            pick = (first["at"], HOW_FILING if first in named else HOW_OUTCOME, first)
        else:
            filed = sorted(d for d in days if outcome[d])
            if filed:                                     # b
                d = filed[-1] if len(filed) > 1 and POSTPONED.search(days[filed[-1]]["text"]) else filed[0]
                pick = (outcome[d]["at"], HOW_OUTCOME, outcome[d])
            elif named:                                   # c
                pick = (named[0]["at"], HOW_FILING, named[0])
            elif days:                                    # d
                d = sorted(days)[0]
                pick = (d, HOW_MEETING, days[d])
        if pick:
            at, how, f = pick
            out.append({"quarter": q, "period_end": end.isoformat(), "announced": at, "how": how, "id": f["id"], "text": f["text"][:200]})
    return out


def quarters_on_file(symbol: str) -> list[str]:
    path = OUT / f"{symbol.replace('&', '_AND_')}.csv"
    if not path.exists():
        return []
    with open(path, newline="") as fh:
        head = next(csv.reader(fh), [])
    return [c for c in head[2:] if c]


def derive_all(filings: list[dict]) -> list[dict]:
    by: dict[str, list[dict]] = {}
    for f in filings:
        by.setdefault(f["symbol"], []).append(f)
    # a quarter is dated only when the feeds were read from the day after it ended: an earlier quarter's own
    # announcement lies before the first day read, and only a later re-filing of it would be found
    read_from = min((r["from"] for r in read_csv(LOG)), default=FIRST_DAY.isoformat())
    rows = []
    for r in read_csv(UNIVERSE):
        s = r["symbol"].strip()
        qs = [q for q in quarters_on_file(s) if (period_end(q) + dt.timedelta(days=1)).isoformat() >= read_from]
        for d in derive(by.get(s, []), qs):
            rows.append({"symbol": s, **d})
    return rows


# ---------------------------------------------------------------- run

def windows(first: dt.date, last: dt.date) -> list[tuple[dt.date, dt.date]]:
    out, a = [], first
    while a <= last:
        b = min(a + dt.timedelta(days=WINDOW_DAYS - 1), last)
        out.append((a, b))
        a = b + dt.timedelta(days=1)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--from", dest="first", default=None)
    ap.add_argument("--until", default=None)
    ap.add_argument("--derive", action="store_true")
    args = ap.parse_args()
    filings = read_csv(FILINGS)
    if not args.derive:
        sys.path.insert(0, str(INDIA / "Announcements"))
        import fetch_announcements as FA                              # noqa: PLC0415  (NSE's two feeds)
        by_symbol, by_isin = members()
        log = read_csv(LOG)
        done = max((r["to"] for r in log), default="")
        last = dt.date.fromisoformat(args.until) if args.until else dt.date.today()
        first = (dt.date.fromisoformat(args.first) if args.first else
                 max(FIRST_DAY, dt.date.fromisoformat(done) - dt.timedelta(days=REREAD_DAYS)) if done else FIRST_DAY)
        have = {(f["feed"], f["id"]) for f in filings}
        for a, b in windows(first, last):
            try:
                ann = FA.nse_fetch(a, b)
                time.sleep(DELAY)
                bm = FA.nse_board_meetings(a, b)
            except Exception as e:                                    # noqa: BLE001 — the window is read on the next run
                print(f"[result-dates] {a} → {b}: {e}", file=sys.stderr, flush=True)
                break
            new = [r for r in announcement_rows(ann, by_symbol, by_isin) + meeting_rows(bm, by_symbol, by_isin)
                   if (r["feed"], r["id"]) not in have]
            have.update((r["feed"], r["id"]) for r in new)
            filings += new
            log.append({"from": a.isoformat(), "to": b.isoformat(), "announcements": len(ann), "board_meetings": len(bm),
                        "kept": len(new), "read_at": dt.datetime.now().isoformat(timespec="seconds")})
            filings.sort(key=lambda f: (f["at"], f["symbol"], f["id"]))
            write_csv(FILINGS, filings, F_FIELDS)
            write_csv(LOG, log, ["from", "to", "announcements", "board_meetings", "kept", "read_at"])
            print(f"[result-dates] {a} → {b}: {len(ann)} announcements, {len(bm)} board meetings, {len(new)} kept", file=sys.stderr, flush=True)
            time.sleep(DELAY)
    rows = derive_all(filings)
    write_csv(DATES, rows, D_FIELDS)
    how: dict[str, int] = {}
    for r in rows:
        how[r["how"]] = how.get(r["how"], 0) + 1
    print(f"[result-dates] {len(filings)} filings on file; {len(rows)} quarters dated for {len({r['symbol'] for r in rows})} companies: "
          + ", ".join(f"{k} {n}" for k, n in sorted(how.items())))


if __name__ == "__main__":
    main()
