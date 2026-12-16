# ExchangeFilings

What every company of the universe (the Nifty Total Market and the 1,250 largest by market value: 1,254 companies)
told NSE over the last two years, and the text of the documents it filed. Collected by `fetch_filings.py`; read by the
[NewSkill](../Skills/TechnicalSkills/NewSkill/SKILL.md).

```bash
python3 fetch_filings.py                     # everything; adds what is new since the last run
python3 fetch_filings.py --stages feed       # only the list of filings
python3 fetch_filings.py --only GREAVESCOT   # one company's documents
```

## What is in `Universe/`

| File | What |
|---|---|
| `_filings.csv.gz` | one row per filing: date, time, symbol, company, **category** (NSE's own subject for it), headline, attachment (the PDF on NSE's archive), ann_id, file_size |
| `_documents.csv` | one row per document read or tried: kind, symbol, date, id, url, status (`read`, `no-text`, `skipped:size>…`, `failed:…`), pages, chars, file |
| `text/transcript/{SYMBOL}/{date}_{id}.txt.gz` | every filing whose headline says it is a transcript of a call |
| `text/presentation/…` | the latest 4 investor presentations of a company (one a month at most) |
| `text/report/…` | the latest 2 annual reports of a company, from NSE's annual-reports list (dated to the year's end, id `AR2026`) |
| `text/filing/…` | the first 4 pages of filings under subjects whose headline says little — product launch, new line of business, start of commercial production, capacity addition, change in management or directors, open offers — and of appointments, resignations and press releases whose headline names a managing director or chief executive |
| `_fetch_log.csv` | what each run did |

## How it is read

- **The feed**: NSE's corporate-announcements feed for the whole exchange, half a month at a time over 760 days; the
  rows of the universe's companies are kept, matched on symbol or ISIN. A later run reads only the days since the last
  filing on file.
- **Documents**: each is a PDF on NSE's archive, downloaded once, reduced to text with `pdftotext` (up to 80 pages of a
  transcript or presentation, 400 of an annual report, 4 of a letter) and stored gzipped. **The PDF is not kept.** A
  scanned PDF has no text and is recorded `no-text`; nothing is read by OCR. A document over the size limit (40 MB;
  80 MB for an annual report) is recorded `skipped`.
- Everything comes from NSE. A company that files a transcript only on its own website, or only with BSE, has none
  here.
