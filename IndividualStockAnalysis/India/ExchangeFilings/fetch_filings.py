"""
fetch_filings.py — what every company in the universe told the exchange over the last two years, and the
text of the documents it filed: conference-call transcripts, investor presentations, annual reports, and
the first pages of the filings whose headline alone says too little.

    python3 fetch_filings.py                      # everything, the last 760 days
    python3 fetch_filings.py --stages feed        # only the list of filings
    python3 fetch_filings.py --stages feed,transcripts,filings
    python3 fetch_filings.py --only GREAVESCOT,EMUDHRA   # these companies alone: their own feed and documents
    python3 fetch_filings.py --days 400 --workers 6

The universe is the one the price store uses (`PriceVolume/NiftyTotalMarket/_universe.csv`: the Nifty Total
Market and the 1,250 largest companies).

WHAT IS READ
  feed          NSE's corporate-announcements feed, month by month for the whole exchange; the rows of the
                universe's companies are kept (matched on symbol or ISIN) with NSE's own subject for each.
  transcripts   every filing whose headline says it is a transcript of a call.
  presentations the latest investor presentations of each company (PRESENTATIONS_EACH at most).
  reports       the latest annual reports of each company (REPORTS_EACH at most), from NSE's annual-reports
                list.
  letters       the first pages of last year's filings on new business — orders, agreements, joint ventures,
                acquisitions, new subsidiaries, press releases and general updates (LETTER_SUBJECTS, LETTER_DAYS).
  filings       the first pages of filings under the subjects in FIRST_PAGES (product launch, new line of
                business, start of commercial production, change in management or directors, …), whose
                headline is often only the subject repeated; and of the appointments, resignations and
                press releases whose headline names a managing director or chief executive.

Documents are PDFs on NSE's archive; each is reduced to text with `pdftotext` and the PDF is not kept. A
scanned PDF has no text and is recorded as such (nothing is read by OCR). A run adds what is new and never
reads a document twice.

OUTPUTS (Universe/)
  _filings.csv.gz      one row per filing: date, time, symbol, company, category, headline, attachment,
                       ann_id, file_size
  _documents.csv       one row per document read or tried: kind, symbol, date, id, url, status, pages,
                       chars, file
  text/{kind}/{SYMBOL}/{date}_{id}.txt.gz
  _fetch_log.csv
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import csv
import datetime as dt
import gzip
import io
import json
import re
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDIA = HERE.parent
OUT = HERE / "Universe"
TEXT = OUT / "text"
FILINGS = OUT / "_filings.csv.gz"
DOCS = OUT / "_documents.csv"
LOG = OUT / "_fetch_log.csv"
UNIVERSE = INDIA / "PriceVolume" / "NiftyTotalMarket" / "_universe.csv"

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
NSE_API = ("https://www.nseindia.com/api/corporate-announcements"
           "?index=equities&from_date={frm}&to_date={to}")
NSE_REPORTS = "https://www.nseindia.com/api/annual-reports?index=equities&symbol={symbol}"

DAYS = 760                      # two years and a month: a company's last eight quarterly calls are inside
PRESENTATIONS_EACH = 4          # the latest presentations read for a company
REPORTS_EACH = 2                # the latest annual reports read for a company
MAX_MB = {"transcript": 40, "presentation": 40, "report": 80, "filing": 15}
MAX_PAGES = {"transcript": 80, "presentation": 80, "report": 400, "filing": 4}
FIRST_PAGES = (                 # subjects whose filing's first pages are read
    "Product launch", "Adoption of new line(s) of business",
    "Commencement of commercial production/operations", "Capacity addition",
    "Change in Management", "Change in Director(s)", "Public Announcement-Open Offer", "Open Offer",
    "Diversification/Disinvestment",
    "Arrangements for strategic, technical, manufacturing, or marketing tie up",
    "Granting/withdrawal/surrender/cancellation/suspension of key licenses/ regulatory approvals")
FILING_FIELDS = ["date", "time", "symbol", "company", "category", "headline", "attachment", "ann_id",
                 "file_size"]
DOC_FIELDS = ["kind", "symbol", "date", "id", "url", "status", "pages", "chars", "file"]

# … and, for the last LETTER_DAYS, of the filings in which a company tells of new business: orders, agreements, joint
# ventures, acquisitions, new subsidiaries, press releases and its general updates (stage "letters")
LETTER_SUBJECTS = ("Bagging/Receiving of orders/contracts", "Awarding of order(s)/contract(s)", "Agreements",
                   "Memorandum of Understanding/Agreements", "Acquisition", "Incorporation", "Press Release",
                   "Press Release (Revised)", "Updates", "General Updates", "Amalgamation/Merger", "Scheme of Arrangement",
                   "Sale or disposal", "Monthly Business Updates", "Disclosure of material issue",
                   "Diversification/Disinvestment", "Joint Venture")
LETTER_DAYS = 400
TOP_SEAT = ("Appointment", "Resignation", "Cessation", "Retirement", "Demise", "Press Release")
TOP_SEAT_RX = re.compile(r"\bmanaging director\b|\bchief executive\b|\bCEO\b|\bMD\b|\bCMD\b|\bexecutive chair|"
                         r"\bleadership (?:transition|change|succession)", re.I)   # … and filings on who runs the company
TRANSCRIPT_RX = re.compile(r"\btranscripts?\b", re.I)
NOT_TRANSCRIPT_RX = re.compile(r"\b(will be|shall be|would be) (made |uploaded |available )", re.I)
PRESENTATION_RX = re.compile(r"\bpresentation\b", re.I)
SCHEDULE_RX = re.compile(r"\bschedule\b|\bintimation of\b.*\bmeet", re.I)


# ------------------------------------------------------------------ small helpers

def get(url: str, timeout: int = 90, headers: dict | None = None, retries: int = 3) -> tuple[int, bytes]:
    h = {"User-Agent": UA, "Accept": "*/*", "Accept-Language": "en-US,en;q=0.9"}
    h.update(headers or {})
    last = 0
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=timeout) as resp:
                return resp.status, resp.read()
        except urllib.error.HTTPError as e:
            last = e.code
            if e.code in (404, 410):
                return e.code, b""
        except Exception:                      # noqa: BLE001 — retried
            last = 0
        time.sleep(1.5 * (attempt + 1))
    return last, b""


def month_windows(end: dt.date, days: int) -> list[tuple[dt.date, dt.date]]:
    """Consecutive windows of at most half a month covering [end - days, end]."""
    out, a = [], end - dt.timedelta(days=days)
    while a <= end:
        if a.day <= 15:
            b = a.replace(day=15)
        else:
            b = (a.replace(day=1) + dt.timedelta(days=32)).replace(day=1) - dt.timedelta(days=1)
        b = min(b, end)
        out.append((a, b))
        a = b + dt.timedelta(days=1)
    return out


def nse_date(s: str) -> tuple[str, str]:
    """'08-Oct-2025 23:59:43' -> ('2025-10-08', '23:59:43')."""
    try:
        d = dt.datetime.strptime(s.strip()[:20], "%d-%b-%Y %H:%M:%S")
        return d.date().isoformat(), d.time().isoformat()
    except ValueError:
        return s[:10], ""


def size_mb(s: str) -> float:
    m = re.match(r"([\d.]+)\s*(KB|MB|GB)", s or "", re.I)
    if not m:
        return 0.0
    v, u = float(m.group(1)), m.group(2).upper()
    return v / 1024 if u == "KB" else v * 1024 if u == "GB" else v


def clean(s: str) -> str:
    return re.sub(r"\s+", " ", s or "").strip()


def universe() -> tuple[dict[str, str], dict[str, str]]:
    """({symbol: company}, {isin: symbol})."""
    names, isins = {}, {}
    with open(UNIVERSE, newline="") as f:
        for r in csv.DictReader(f):
            names[r["symbol"]] = r["company"]
            if r.get("isin"):
                isins[r["isin"]] = r["symbol"]
    return names, isins


def read_rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_rows(path: Path, rows: list[dict], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(tmp, "wt", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    tmp.replace(path)


def note(stage: str, detail: str) -> None:
    print(f"[filings] {stage}: {detail}", flush=True)
    new = not LOG.exists()
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["stage", "detail", "at"])
        w.writerow([stage, detail, dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")])


# ------------------------------------------------------------------ the feed

def feed_rows(feed: list[dict], names: dict[str, str], isins: dict[str, str]) -> list[dict]:
    """The universe's rows of one window of the feed, in the stored form."""
    out = []
    for r in feed:
        sym = (r.get("symbol") or "").strip()
        if sym not in names:
            sym = isins.get((r.get("sm_isin") or "").strip(), "")
        if not sym:
            continue
        day, clock = nse_date(r.get("an_dt") or "")
        out.append({"date": day, "time": clock, "symbol": sym, "company": names[sym],
                    "category": clean(r.get("desc")), "headline": clean(r.get("attchmntText")),
                    "attachment": (r.get("attchmntFile") or "").strip(),
                    "ann_id": str(r.get("seq_id") or r.get("dt") or ""),
                    "file_size": r.get("attFileSize") or ""})
    return out


def merge(old: list[dict], new: list[dict]) -> list[dict]:
    """Old and new rows, one per (symbol, ann_id); the newer reading of a filing wins."""
    by = {(r["symbol"], r["ann_id"]): r for r in old}
    for r in new:
        by[(r["symbol"], r["ann_id"])] = r
    return sorted(by.values(), key=lambda r: (r["date"], r["time"], r["symbol"], r["ann_id"]))


def fetch_feed(end: dt.date, days: int, names, isins) -> list[dict]:
    old = read_rows(FILINGS)
    last = max((r["date"] for r in old), default="")
    start = end - dt.timedelta(days=days)
    have_from = min((r["date"] for r in old), default="9999")
    # what is on file is kept; only the days after it (and any earlier days not yet covered) are read
    frm = start if (not old or have_from > (start + dt.timedelta(days=20)).isoformat()) \
        else max(start, dt.date.fromisoformat(last) - dt.timedelta(days=3))
    new, failed = [], []
    for a, b in month_windows(end, (end - frm).days):
        url = NSE_API.format(frm=a.strftime("%d-%m-%Y"), to=b.strftime("%d-%m-%Y"))
        code, body = get(url, timeout=180, headers={
            "Accept": "application/json",
            "Referer": "https://www.nseindia.com/companies-listing/corporate-filings-announcements"})
        try:
            data = json.loads(body) if code == 200 and body else None
        except ValueError:
            data = None
        if not isinstance(data, list):
            failed.append(f"{a}→{b}:http{code}")
            continue
        rows = feed_rows(data, names, isins)
        new += rows
        print(f"[filings] feed {a} → {b}: {len(data)} filings on the exchange, {len(rows)} for the universe",
              flush=True)
        time.sleep(0.6)
    if failed:
        raise RuntimeError("the feed could not be read for " + ", ".join(failed))
    rows = [r for r in merge(old, new) if r["date"] >= start.isoformat() or r in old]
    write_rows(FILINGS, rows, FILING_FIELDS)
    note("feed", f"{len(new)} rows read from {frm} to {end}; {len(rows)} filings on file for "
                 f"{len({r['symbol'] for r in rows})} companies, {rows[0]['date']} to {rows[-1]['date']}")
    return rows


def fetch_feed_of(symbols: list[str], end: dt.date, days: int, names, isins) -> list[dict]:
    """The feed of a few companies, asked for by symbol over the whole window — for a company added to the
    universe after the feed was read (the feed on file holds only the companies that were in it then)."""
    old = read_rows(FILINGS)
    new, failed = [], []
    for sym in symbols:
        got = 0
        for a, b in month_windows(end, days):
            url = NSE_API.format(frm=a.strftime("%d-%m-%Y"), to=b.strftime("%d-%m-%Y")) + "&symbol=" + sym
            code, body = get(url, timeout=180, headers={
                "Accept": "application/json",
                "Referer": "https://www.nseindia.com/companies-listing/corporate-filings-announcements"})
            try:
                data = json.loads(body) if code == 200 and body else None
            except ValueError:
                data = None
            if not isinstance(data, list):
                failed.append(f"{sym} {a}→{b}:http{code}")
                continue
            rows = [r for r in feed_rows(data, names, isins) if r["symbol"] == sym]
            new += rows
            got += len(rows)
            time.sleep(0.6)
        print(f"[filings] feed of {sym}: {got} filings from {end - dt.timedelta(days=days)} to {end}", flush=True)
    if failed:
        raise RuntimeError("the feed could not be read for " + ", ".join(failed))
    rows = merge(old, new)
    write_rows(FILINGS, rows, FILING_FIELDS)
    note("feed", f"{len(new)} rows read for {', '.join(symbols)}; {len(rows)} filings on file")
    return rows


# ------------------------------------------------------------------ documents

def is_transcript(r: dict) -> bool:
    h = r["headline"]
    return bool(TRANSCRIPT_RX.search(h)) and not NOT_TRANSCRIPT_RX.search(h) \
        and r["attachment"].lower().endswith(".pdf")


def is_presentation(r: dict) -> bool:
    if not r["attachment"].lower().endswith(".pdf") or TRANSCRIPT_RX.search(r["headline"]):
        return False
    if r["category"] == "Investor Presentation":
        return True
    return r["category"].startswith("Analysts/Institutional") and bool(PRESENTATION_RX.search(r["headline"])) \
        and not SCHEDULE_RX.search(r["headline"])


def pdf_to_text(data: bytes, pages: int) -> tuple[str, int]:
    """(text, pages in the PDF) with `pdftotext`; ('', 0) when it cannot be read."""
    with tempfile.TemporaryDirectory(prefix="filing_pdf_") as d:
        p = Path(d) / "doc.pdf"
        p.write_bytes(data)
        try:
            out = subprocess.run(["pdftotext", "-l", str(pages), "-enc", "UTF-8", str(p), "-"],
                                 capture_output=True, timeout=240)
        except (subprocess.TimeoutExpired, OSError):
            return "", 0
        text = out.stdout.decode("utf-8", "ignore")
        n = text.count("\f")
    text = re.sub(r"[\x00-\x08\x0b\x0e-\x1f]", "", text)
    return text, n


def doc_path(kind: str, symbol: str, date: str, ident: str) -> Path:
    safe = re.sub(r"[^A-Za-z0-9_-]", "_", ident)[:60]
    return TEXT / kind / symbol / f"{date}_{safe}.txt.gz"


def read_document(job: dict) -> dict:
    """Download one document and store its text; the row for `_documents.csv`."""
    kind, row = job["kind"], dict(job)
    row.update(status="", pages="", chars="", file="")
    path = doc_path(kind, job["symbol"], job["date"], job["id"])
    if size_mb(job.get("file_size", "")) > MAX_MB[kind]:
        row["status"] = f"skipped:size>{MAX_MB[kind]}MB"
        return row
    code, body = get(job["url"], timeout=300, headers={"Referer": "https://www.nseindia.com/",
                                                       "Accept": "application/pdf,*/*"})
    if code != 200 or body[:4] != b"%PDF":
        row["status"] = f"failed:http{code}" if code != 200 else "failed:not-a-pdf"
        return row
    if len(body) > MAX_MB[kind] * 1024 * 1024:
        row["status"] = f"skipped:size>{MAX_MB[kind]}MB"
        return row
    text, pages = pdf_to_text(body, MAX_PAGES[kind])
    row["pages"] = pages
    if len(re.sub(r"\s", "", text)) < 200:
        row["status"] = "no-text"
        return row
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt", encoding="utf-8") as f:
        f.write(text)
    row.update(status="read", chars=len(text), file=str(path.relative_to(OUT)))
    return row


def report_jobs(symbols: list[str], end: dt.date, each: int, workers: int) -> list[dict]:
    """The latest annual reports of each company, from NSE's list."""
    def one(sym: str) -> list[dict]:
        code, body = get(NSE_REPORTS.format(symbol=urllib.request.quote(sym)), timeout=60, headers={
            "Accept": "application/json",
            "Referer": "https://www.nseindia.com/companies-listing/corporate-filings-annual-reports"})
        try:
            data = json.loads(body).get("data") or [] if code == 200 and body else []
        except (ValueError, AttributeError):
            data = []
        seen, out = set(), []
        for r in data:                                   # NSE lists the newest first; a revision first
            yr, url = str(r.get("toYr") or ""), (r.get("fileName") or "").strip()
            if not yr.isdigit() or yr in seen or not url.lower().endswith(".pdf"):
                continue
            if int(yr) < end.year - each:
                continue
            seen.add(yr)
            out.append({"kind": "report", "symbol": sym, "date": f"{yr}-03-31", "id": f"AR{yr}", "url": url,
                        "file_size": r.get("attFileSize") or ""})
            if len(out) >= each:
                break
        time.sleep(0.25)
        return out
    jobs = []
    with cf.ThreadPoolExecutor(max_workers=min(workers, 4)) as ex:
        for i, got in enumerate(ex.map(one, symbols), 1):
            jobs += got
            if i % 200 == 0:
                print(f"[filings] annual-report lists: {i}/{len(symbols)}", flush=True)
    return jobs


def jobs_for(rows: list[dict], stages: set[str], symbols: list[str], end: dt.date, workers: int) -> list[dict]:
    jobs = []
    def job(kind, r):
        return {"kind": kind, "symbol": r["symbol"], "date": r["date"], "id": r["ann_id"],
                "url": r["attachment"], "file_size": r["file_size"]}
    want = set(symbols)
    rows = [r for r in rows if r["symbol"] in want]
    if "transcripts" in stages:
        jobs += [job("transcript", r) for r in rows if is_transcript(r)]
    if "presentations" in stages:
        by: dict[str, list[dict]] = {}
        for r in rows:
            if is_presentation(r):
                by.setdefault(r["symbol"], []).append(r)
        for rs in by.values():
            rs.sort(key=lambda r: (r["date"], r["time"]), reverse=True)
            months, kept = set(), []
            for r in rs:                                 # one presentation a month is enough
                if r["date"][:7] in months:
                    continue
                months.add(r["date"][:7])
                kept.append(r)
            jobs += [job("presentation", r) for r in kept[:PRESENTATIONS_EACH]]
    if "filings" in stages:
        jobs += [job("filing", r) for r in rows
                 if (r["category"] in FIRST_PAGES or (r["category"] in TOP_SEAT and TOP_SEAT_RX.search(r["headline"])))
                 and r["attachment"].lower().endswith(".pdf")]
    if "letters" in stages:
        first = (end - dt.timedelta(days=LETTER_DAYS)).isoformat()
        jobs += [job("filing", r) for r in rows
                 if r["category"] in LETTER_SUBJECTS and r["date"] >= first and r["attachment"].lower().endswith(".pdf")]
    if "reports" in stages:
        jobs += report_jobs(symbols, end, REPORTS_EACH, workers)
    return jobs


def fetch_documents(jobs: list[dict], workers: int) -> list[dict]:
    done = {(r["kind"], r["symbol"], r["id"]): r for r in read_rows(DOCS)}
    final = ("read", "no-text", "skipped")
    def settled(j: dict) -> bool:                      # read (and its text still on disk), unreadable, or too large
        d = done.get((j["kind"], j["symbol"], j["id"]), {})
        return d.get("status", "").startswith(final) and (d["status"] != "read" or (OUT / d["file"]).exists())
    todo = [j for j in jobs if not settled(j)]
    seen, uniq = set(), []
    for j in todo:
        if (j["kind"], j["url"]) not in seen:
            seen.add((j["kind"], j["url"]))
            uniq.append(j)
    note("documents", f"{len(jobs)} wanted, {len(jobs) - len(todo)} on file, {len(uniq)} to read")
    lock, n = threading.Lock(), 0
    t0 = time.time()

    def save():
        write_rows(DOCS, sorted(done.values(), key=lambda r: (r["kind"], r["symbol"], r["date"], r["id"])),
                   DOC_FIELDS)
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for row in ex.map(read_document, uniq):
            with lock:
                done[(row["kind"], row["symbol"], row["id"])] = row
                n += 1
                if n % 250 == 0:
                    save()
                    print(f"[filings] documents: {n}/{len(uniq)} in {time.time() - t0:.0f}s", flush=True)
    save()
    counts: dict[str, int] = {}
    for r in done.values():
        k = f"{r['kind']}:{r['status'].split(':')[0]}"
        counts[k] = counts.get(k, 0) + 1
    note("documents", "; ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    return list(done.values())


def run(days: int, stages: set[str], only: list[str], workers: int, end: dt.date | None = None) -> None:
    end = end or dt.date.today()
    names, isins = universe()
    if "feed" not in stages:
        rows = read_rows(FILINGS)
    elif only:
        rows = fetch_feed_of([s for s in only if s in names], end, days, names, isins)
    else:
        rows = fetch_feed(end, days, names, isins)
    symbols = only or sorted(names)
    if stages - {"feed"}:
        fetch_documents(jobs_for(rows, stages, symbols, end, workers), workers)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=DAYS)
    ap.add_argument("--stages", default="feed,transcripts,presentations,reports,filings,letters")
    ap.add_argument("--only", default="")
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    run(a.days, set(s for s in a.stages.split(",") if s), [s for s in a.only.split(",") if s], a.workers)


if __name__ == "__main__":
    sys.exit(main())
