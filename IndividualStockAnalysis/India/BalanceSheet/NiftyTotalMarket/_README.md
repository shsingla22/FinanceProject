# Balance Sheets — NIFTY Total Market constituents

## Refreshed December 2026 — 1,254 companies

The folder now covers the 1,254 companies of the price store
(`../../PriceVolume/NiftyTotalMarket/_universe.csv`: the Nifty Total Market members, the rest
of the 1,250 largest companies and any added by hand), refreshed by
`../../QuarterlyResults/fetch_financials.py`, which reads each company's page once and writes
this folder, the ProfitStatement folder and `QuarterlyResults/NiftyTotalMarket/` (quarterly results)
from it. Same source, same wide format; files of companies no longer in the universe are kept as
they were. The basis of each table (consolidated, or standalone when the consolidated table is
missing, short or out of date) and the company's industry are in
`../../QuarterlyResults/NiftyTotalMarket/_companies.csv`. `_fetch_log.csv` now gives
`nse_symbol, status, read_at`.

```
python3 ../../QuarterlyResults/fetch_financials.py            # all, resumes
python3 ../../QuarterlyResults/fetch_financials.py --only SYM  # some
```

The sections below describe the folder's first build.

**Universe:** the ~750 cos that comprise the NSE NIFTY TOTAL MARKET
index (Nifty 500 ∪ Nifty Microcap 250). The exact constituent list
is in `../../NiftyTotalMarket/niftytotalmarket_constituents.csv`
(742 cos as of the latest scrape).

## Files

- `{NSE_SYMBOL}.csv` — one per company, wide format. Rows are
  balance-sheet line items (headline + sub-component breakdown of
  Fixed Assets / Borrowings / Other Liabilities / Other Assets);
  columns are fiscal year-end strings (e.g. `Mar 2015 … Mar 2026`,
  or `Dec` / `Jun` / `Sep` etc. for non-Mar fiscal-year reporters).
  Same schema as `../Nifty500/{NSE_SYMBOL}.csv`.
- `_all_balance_sheets_long.csv` — consolidated long-format combining
  all companies. Cols: `nse_symbol, year, line_item,
  parent_line_item, value_rs_cr`.
- `_fetch_log.csv` — per-co status (ok / skip:existing / error).

## Data source

screener.in's per-company balance-sheet section + the documented
schedules API for sub-item breakdowns. Same fetcher as Nifty500
(`../fetch_balance_sheets.py`), invoked with
`--universe NiftyTotalMarket`.

## Reproducibility

```
python3 ../fetch_balance_sheets.py --universe NiftyTotalMarket
```

To skip re-fetching cos whose CSV is already present (useful for
incremental updates), add `--skip-existing`. To avoid duplicate
HTTP fetches for the 493 cos that already exist in
`../Nifty500/`, the initial bootstrap of this folder was done by
copying those 493 CSVs first, then HTTP-fetching the remaining
249 (the Microcap 250 segment).
