# Quarterly results — the price store's companies

**Universe:** the 1,254 companies of `../../PriceVolume/NiftyTotalMarket/_universe.csv` — the Nifty Total Market
members, the rest of the 1,250 largest Indian companies by market value, and any company added by hand.

## Files

- `{NSE_SYMBOL}.csv` (`&` written `_AND_`) — one per company, wide format. Rows are the Quarterly Results line items
  (Sales, Expenses, Operating Profit, OPM %, Other Income, Interest, Depreciation, Profit before tax, Tax %, Net Profit,
  EPS in Rs; a bank or finance company: Revenue, Financing Profit, Financing Margin %, and its NPA lines), then the
  breakdowns with their parent in `parent_line_item` (Expenses; Other Income; Net Profit: Exceptional items AT,
  Profit excl Excep, Profit for PE, Profit for EPS, Minority share, YOY Profit Growth %). Columns are the 13 quarters
  shown, oldest first (`Sep 2023 … Sep 2026`). ₹ crore; EPS ₹; percentages as percent.
- `_companies.csv` — one row per company: the read's status and time, the source page read when the source has renamed
  the company (`source_page`: ICICIPRULI → ICICILIFE, MAHSCOOTER → BAJAJNIV, found by BSE code), the basis of each table
  (`consolidated` / `standalone`, with why), its number of periods, the broad industry and industry (with the source's
  codes), and which breakdowns were read.
- `_all_quarterly_results_long.csv` — every company in long format: `nse_symbol, year, line_item, parent_line_item, value` (`year` holds the quarter, named as in the other folders' long files).
- `_fetch_log.csv` — per-company status.
- `_result_dates.csv` — when each quarter's results were announced: `symbol, quarter, period_end, announced, how, id, text`.
  `announced` is the day and time NSE published the results (`2026-11-12T17:11:42`), or the day alone when only the
  board meeting's date is on file; `how` is `results filing`, `board meeting outcome` or `board meeting date`; `id` and
  `text` identify the filing it rests on. 11,523 quarters of 1,250 companies, June 2024 → September 2026.
- `_result_filings.csv.gz` — the filings those dates are derived from: every results-related announcement and every
  board meeting of the universe's companies since 1 July 2024 (`at, symbol, feed, category, meeting_date, id, text`).
- `_result_dates_log.csv` — each ten-day window read from the feeds, and when.

## Source

screener.in's company page (the Quarterly Results table) and its schedules endpoint for the breakdowns, read by
`../fetch_financials.py`, which refreshes `../../ProfitStatement/NiftyTotalMarket/` and
`../../BalanceSheet/NiftyTotalMarket/` from the same page in the same pass. Screener's terms allow personal,
non-commercial use.

**Announcement dates.** `../fetch_result_dates.py` reads NSE's corporate-announcements feed and its board-meetings feed
(through `../../Announcements/fetch_announcements.py`) and dates each quarter from the filing that names its
financial results and the board meeting called for them — the rules are in that script's header. Companies whose
results NSE's feeds do not carry (those that file with BSE only) have no row; the TechnicalAnalysis skill places such
quarters by estimate and marks them.

## Reproducibility

```
python3 ../fetch_financials.py                  # all companies (resumes: a company read today is not read again)
python3 ../fetch_financials.py --only CENTUM    # some companies
python3 ../fetch_financials.py --again          # every company again
```

```
python3 ../fetch_result_dates.py                # the days not yet read (the last 10 again), then the dates
python3 ../fetch_result_dates.py --derive       # the dates again from the filings on file (no network)
```

Read by the EarningsGrowth skill (`Skills/TechnicalSkills/EarningsGrowth/`), whose `evaluate.py` checks these files:
margins against profit ÷ sales, the growth line against the figures, four quarters against the year, the implied share
count.
The announcement dates are read by the TechnicalAnalysis skill (`Skills/TechnicalSkills/TechnicalAnalysis/`), whose
`verify.py` checks that each falls 1–120 days after its quarter's end, that a company's come in order, and how often
the two ways of dating a quarter agree.
