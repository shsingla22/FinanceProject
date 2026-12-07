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
# new shares and new money can pass control with no open offer and no word of 'promoter' (CG Power to Tube Investments, 2020)
OWN_LINE2_RX = re.compile(r"preferential\s+(?:issue|allotment|basis)|pursuant\s+to\s+preferential|(?:securities|share)\s+subscription\s+agreement|"
                          r"investment\s+agreement|(?:potential|proposed|strategic)\s+investment\s+in\s+the\s+company|regulation\s+10\s*\(\s*[567]\s*\)|"
                          r"(?:majority|controlling)\s+(?:stake|shareholding)|shareholders?['’]?\s+agreement", re.I)
BEFORE_DAYS, AFTER_DAYS = 150, 240
STEP_PTS, REG29_PROMOTER_PCT, REG29_OUTSIDER_PCT, DEAL_PCT = 1.0, 1.0, 10.0, 2.0


def log(msg: str) -> None:
    print(f"[history] {msg}", file=sys.stderr, flush=True)


def aliases(members: dict[str, str], since: str = "2018-01-01") -> dict[str, tuple[str, str]]:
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
        if n:                                            # the feed's own rows replace the archive's summaries of the same days
            rows = {k: v for k, v in rows.items() if not (k.startswith("an") and a.isoformat() <= v["date"] <= b.isoformat())}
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


# ------------------------------------------- when the exchange's site will not answer
#
# Two other public sources carry the older years. Neither is the site's API:
#   - the exchange's ARCHIVE of each trading day (`An<ddmmyy>.txt` inside the
#     daily price bundle): every announcement of the day — company, symbol,
#     subject and the exchange's own summary of it. No attachment.
#   - the regulator's list of TAKEOVER FILINGS (SEBI: letters of offer and
#     draft letters of offer of every open offer), each with its document.

AN_RX = re.compile(r"^(?P<name>\S.*?)\s{2,}(?P<sym>[A-Z0-9&\-]{1,20})\s*:\s*(?P<cat>[^:]{2,90}?)\s+(?P=sym)\s*:\s*(?P<text>.*)$")
SUMMARY_DIR = MF.TEXT_DIR / "an"
SEBI_LIST = MF.OUT_DIR / "_sebi_takeovers.csv"
SEBI_FIELDS = ["date", "title", "url", "symbol", "pdf"]
SEBI_PAGE = "https://www.sebi.gov.in/sebiweb/ajax/home/getnewslistinfo.jsp"
SEBI_HOME = "https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListing=yes&sid=3&ssid=20&smid=0"


def archive_day(zpath: Path) -> list[dict]:
    """The announcements of one trading day from the exchange's archive bundle: [{'name', 'symbol', 'category', 'text'}]."""
    import zipfile
    try:
        with zipfile.ZipFile(zpath) as z:
            name = next((n for n in z.namelist() if n.lower().startswith("an") and n.lower().endswith(".txt")), None)
            raw = z.read(name).decode("utf-8", "replace") if name else ""
    except (zipfile.BadZipFile, OSError):
        return []
    out, cur = [], None
    for line in raw.splitlines():
        m = AN_RX.match(line)
        if m:
            cur = {"name": m.group("name").strip(), "symbol": m.group("sym"), "category": m.group("cat").strip(), "text": m.group("text").strip()}
            out.append(cur)
        elif cur is not None and line.strip():           # a summary runs over several lines
            cur["text"] += " " + line.strip()
    return out


def _bundle_day(p: Path) -> str:
    n = p.name
    return f"20{n[6:8]}-{n[4:6]}-{n[2:4]}"


def fetch_archive_index(today: dt.date, years: int, members: dict[str, str]) -> dict:
    """The index of the days the site's feed has not given us, from the
    archive bundles on disk; and the companies' names of those days, for
    matching the regulator's list."""
    import hashlib
    import demerger_ground_truth as DG
    start = span(today, years)[0].isoformat()
    rows = {r["ann_id"]: r for r in MF.read_csv(INDEX)}
    have_days = {r["date"] for r in rows.values() if not r["ann_id"].startswith("an")}
    store_from = min((r["date"] for r in DR.load_all().values()), default=today.isoformat())
    al = aliases(members)
    names: dict[str, set] = defaultdict(set)
    added = days = 0
    for p in sorted(DG.BUNDLES.glob("PR*.zip"), key=_bundle_day):
        day = _bundle_day(p)
        if day < start or day >= store_from or day in have_days:
            continue
        days += 1
        for a in archive_day(p):
            sym = a["symbol"]
            if sym in al and day < al[sym][1]:
                sym = al[sym][0]
            if sym not in members:
                continue
            names[sym].add(a["name"])
            text = re.sub(r"\s+", " ", a["text"]).strip()
            aid = f"an{day.replace('-', '')}-{sym}-{hashlib.md5((a['category'] + text).encode('utf-8', 'replace')).hexdigest()[:10]}"
            if aid not in rows:
                added += 1
            rows[aid] = {"date": day, "symbol": sym, "company": members[sym], "category": a["category"], "headline": text[:6000],
                         "attachment": "", "ann_id": aid, "file_size": "", "filed_as": a["symbol"]}
    MF.write_csv(INDEX, sorted(rows.values(), key=lambda r: (r["date"], r["symbol"], r["ann_id"])), INDEX_FIELDS)
    old = {r["symbol"]: set(filter(None, r["names"].split(" | "))) for r in MF.read_csv(MF.OUT_DIR / "_history_names.csv")}
    for s, v in names.items():
        old.setdefault(s, set()).update(v)
    MF.write_csv(MF.OUT_DIR / "_history_names.csv", [{"symbol": s, "names": " | ".join(sorted(v))} for s, v in sorted(old.items())], ["symbol", "names"])
    return {"archive_days": days, "added": added, "index": len(rows)}


def summaries(today: dt.date, years: int, members: dict[str, str]) -> dict:
    """The archive's own summary of an announcement is its text where there
    is no attachment to read: kept for every announcement in an ownership
    or takeover category, and for any other whose summary speaks of
    promoters, control, an open offer or reclassification."""
    start = span(today, years)[0].isoformat()
    mine = {r["ann_id"]: r for r in MF.read_csv(MF.FILINGS)}
    SUMMARY_DIR.mkdir(parents=True, exist_ok=True)
    n = 0
    for r in MF.read_csv(INDEX):
        if r.get("attachment") or r["date"] < start or r["ann_id"] in mine or r["symbol"] not in members:
            continue
        cat = (r["category"] or "").strip().lower()
        line = f"{r['category']}: {r['headline']}"
        if not (cat in OWN_CATEGORIES or cat == "disclosure under sebi takeover regulations" or OWN_LINE_RX.search(line) or OWN_LINE2_RX.search(line)):
            continue
        if len(r["headline"]) < 40:
            continue
        path = SUMMARY_DIR / f"{r['symbol'].replace('&', '_')}_{r['ann_id']}.txt"
        path.write_text(f"[The exchange's summary of this announcement, {r['date']} — the attachment itself was not read]\n{line}\n", encoding="utf-8")
        mine[r["ann_id"]] = {"date": r["date"], "symbol": r["symbol"], "company": r["company"], "category": r["category"],
                             "headline": r["headline"][:400], "attachment": "", "ann_id": r["ann_id"], "file_size": "",
                             "read_status": "read", "text_file": str(path.relative_to(MF.OUT_DIR)), "pages": "1",
                             "chars": str(len(line)), "method": "exchange summary"}
        n += 1
    MF.write_csv(MF.FILINGS, sorted(mine.values(), key=lambda r: (r["date"], r["symbol"], r["ann_id"])), MF.FILING_FIELDS)
    return {"summaries_kept": n}


def _key(name: str) -> str:
    n = re.sub(r"\b(limited|ltd\.?|the|company|co\.?|india|corporation|corp\.?|industries|enterprises)\b", " ", (name or "").lower())
    return re.sub(r"[^a-z0-9]", "", n)


def sebi_list(start: str, end: str, pages: int = 60) -> list[dict]:
    """The regulator's takeover filings dated in [start, end]: date, title, url."""
    import html as H
    known = {r["url"]: r for r in MF.read_csv(SEBI_LIST)}
    mon = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
    row_rx = re.compile(r"<tr[^>]*>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>\s*<a[^>]*href=['\"]([^'\"]+)['\"][^>]*>(.*?)</a>", re.S)
    for pg in range(0, pages):
        if pg == 0:
            code, body = FA._get(SEBI_HOME, timeout=60)
        else:
            data = (f"nextValue={pg}&next=n&search=&fromDate=&toDate=&fromYear=&toYear=&deptId=-1&sid=3&ssid=20&smid=0&ssidhidden=20"
                    f"&intmid=-1&sText=Filings&ssText=Takeovers&smText=&doDirect={pg}").encode()
            import urllib.request
            code, body = 0, b""
            for attempt in range(3):
                try:
                    req = urllib.request.Request(SEBI_PAGE, data=data, headers={"User-Agent": FA.UA, "Referer": SEBI_HOME,
                                                                               "Content-Type": "application/x-www-form-urlencoded"})
                    with urllib.request.urlopen(req, timeout=60) as resp:
                        code, body = resp.status, resp.read()
                    break
                except Exception:                        # noqa: BLE001
                    time.sleep(3 * (attempt + 1))
        if code != 200 or not body:
            log(f"sebi list page {pg}: HTTP {code}")
            continue
        got, oldest = 0, "9999"
        for d, u, n in row_rx.findall(body.decode("utf-8", "replace")):
            d = re.sub(r"\s+", " ", re.sub("<.*?>", "", d)).strip()
            m = re.match(r"([A-Za-z]{3})\w*\s+(\d{1,2}),\s*(\d{4})", d)
            if not m or m.group(1).lower() not in mon:
                continue
            iso = f"{m.group(3)}-{mon[m.group(1).lower()]:02d}-{int(m.group(2)):02d}"
            oldest = min(oldest, iso)
            title = re.sub(r"\s+", " ", H.unescape(re.sub("<.*?>", "", n))).replace("\u200b", "").strip()
            if start <= iso <= end and u.startswith("https://www.sebi.gov.in/"):
                known.setdefault(u, {"date": iso, "title": title, "url": u, "symbol": "", "pdf": ""})
                got += 1
        log(f"sebi list page {pg}: {got} in range (oldest on page {oldest})")
        if oldest < start:
            break
        time.sleep(1.2)
    rows = sorted(known.values(), key=lambda r: (r["date"], r["url"]))
    MF.write_csv(SEBI_LIST, rows, SEBI_FIELDS)
    return rows


def fetch_sebi(today: dt.date, years: int, members: dict[str, str], workers: int = 4) -> dict:
    """Open-offer documents of universe companies from the regulator's list,
    for the days the exchange's own filings were not read with their
    attachments. The target is matched by name — today's and the names the
    company carried in the archive of those years."""
    start = span(today, years)[0].isoformat()
    first_api = min((r["date"] for r in MF.read_csv(INDEX) if not r["ann_id"].startswith("an")), default=today.isoformat())
    rows = sebi_list(start, first_api)
    by_key: dict[str, str] = {}
    for s, co in members.items():
        by_key[_key(co)] = s
    for r in MF.read_csv(MF.OUT_DIR / "_history_names.csv"):
        for nm in r["names"].split(" | "):
            if len(_key(nm)) >= 5:
                by_key.setdefault(_key(nm), r["symbol"])
    mine = {r["ann_id"]: r for r in MF.read_csv(MF.FILINGS)}
    todo = []
    for r in rows:
        target = re.split(r"\s+[-–—]\s+|\s*\(", r["title"])[0]
        target = re.sub(r"^(open offer (?:to the (?:public )?shareholders )?(?:of|for)|letter of offer (?:of|for|-)|in the matter of)\s+", "", target, flags=re.I)
        r["symbol"] = by_key.get(_key(target), "")
        if not r["symbol"]:
            continue
        if not r.get("pdf"):
            # an entry carries the offer's documents: the public announcement, the detailed statement, the letter of offer,
            # the addenda, the pre- and post-offer advertisements
            code, body = FA._get(r["url"], timeout=60)
            page = body.decode("utf-8", "replace") if body else ""
            found = []
            for m in re.finditer(r"""(?:href|src|file)=["']?((?:https://www\.sebi\.gov\.in)?/sebi_data/(?:attachdocs|commondocs)/[^"'<>]+?\.pdf)""", page, re.I):
                u = m.group(1)
                u = ("https://www.sebi.gov.in" + u if u.startswith("/") else u).replace(" ", "%20")
                if u not in found:
                    found.append(u)
            r["pdf"] = " | ".join(found[:10])
            time.sleep(1.0)
        ident = re.sub(r"[^0-9]", "", r["url"].rsplit("_", 1)[-1])[:12]
        for k, u in enumerate(filter(None, r["pdf"].split(" | "))):
            aid = f"sebi-{ident}-{k}"
            mm = re.search(r"/(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)-(\d{4})/", u)
            month = f"{mm.group(2)}-{['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec'].index(mm.group(1)) + 1:02d}-01" if mm else r["date"]
            doc = re.sub(r"_p$", "", re.sub(r"%20", " ", u.rsplit("/", 1)[-1][:-4]))
            if aid not in mine or not mine[aid].get("read_status"):
                todo.append({"date": max(r["date"], month), "symbol": r["symbol"], "company": members[r["symbol"]], "category": "Open Offer",
                             "headline": f"Takeover filing with SEBI — {r['title']}: {doc}", "attachment": u, "ann_id": aid, "file_size": "",
                             "read_status": "", "text_file": "", "pages": "", "chars": "", "method": ""})
    MF.write_csv(SEBI_LIST, sorted(rows, key=lambda r: (r["date"], r["url"])), SEBI_FIELDS)
    log(f"sebi: {len(rows)} filings in range; {sum(1 for r in rows if r['symbol'])} of universe companies; {len(todo)} documents to read")
    with cf.ProcessPoolExecutor(max_workers=workers) as ex:
        for res in ex.map(MF.read_one, todo):
            mine[res["ann_id"]] = res
    MF.write_csv(MF.FILINGS, sorted(mine.values(), key=lambda r: (r["date"], r["symbol"], r["ann_id"])), MF.FILING_FIELDS)
    return {"sebi_in_range": len(rows), "universe": sum(1 for r in rows if r["symbol"]), "read": sum(1 for x in todo if mine[x["ann_id"]].get("read_status") == "read"),
            "not_read": [mine[x["ann_id"]].get("read_status") for x in todo if mine[x["ann_id"]].get("read_status") != "read"][:20]}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--years", type=int, default=5)
    ap.add_argument("--as-of", dest="as_of", default=None)
    ap.add_argument("--stage", default="registers", help="registers | plan | read | archive (index and summaries from the exchange's "
                                                         "daily archive, when its site will not answer) | sebi (takeover filings)")
    ap.add_argument("--workers", type=int, default=8)
    args = ap.parse_args()
    today = dt.date.fromisoformat(args.as_of) if args.as_of else dt.date.today()
    members = FA.universe()
    if args.stage == "registers":
        print(json.dumps(fetch_registers(today, args.years, members)))
    elif args.stage == "archive":
        out = fetch_archive_index(today, args.years, members)
        print(json.dumps(out | summaries(today, args.years, members)))
    elif args.stage == "sebi":
        print(json.dumps(fetch_sebi(today, args.years, members)))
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
