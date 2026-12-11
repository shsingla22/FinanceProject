# Listed universe — every listed Indian company

**Generated:** 2026-12-11T09:06:46+00:00
**Rows:** 5,088 companies — BSE 1,471, BSE-SME 387, NSE 2,646, NSE-SME 584

## What is here
- `listed_universe.csv` — `symbol, company_name, exchange, series, isin, bse_code, ticker, listing_date`. One row per company
  (per ISIN). `exchange` is where the row's `symbol` trades: `NSE` (main
  board), `NSE-SME` (Emerge), `BSE`, `BSE-SME`. A company on both
  exchanges keeps its NSE symbol and carries `bse_code`; a BSE-only
  company is keyed by its BSE scrip code, with its BSE ticker in `ticker`.
- `onboarded_companies.csv` — the companies outside the NiftyTotalMarket
  stores whose statements, calls, reports and filings have been brought
  INTO those stores by `onboard_companies.py`, with what was found for each.
- `_fetch_log.csv`, `_onboard_log.csv` — what each run did.

## Sources
- `nse_main`: ok, 2,646 rows — https://nsearchives.nseindia.com/content/equities/EQUITY_L.csv
- `nse_sme`: ok, 584 rows — https://nsearchives.nseindia.com/emerge/corporates/content/SME_EQUITY_L.csv
- `bse_bhavcopy`: ok, 4,317 rows — https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261210_F_0000.CSV

BSE's scrip-list API refuses scripted clients, so BSE is read from its
daily equity bhavcopy: every equity that traded that day. A BSE company
that did not trade that day is absent until a later run. Exchange-traded
funds, government securities and investment trusts are left out.

## Reproducibility
`python3 fetch_listed_universe.py` · `python3 onboard_companies.py --only QUICKHEAL,TAC`
