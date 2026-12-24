# ShareholdingPattern

- `NiftyTotalMarket/{SYMBOL}.csv` — screener.in's summary (promoters, FIIs, DIIs, public by quarter), for the SpinOffSkill.
- `NSE/` — each quarter's shareholding pattern as filed with NSE, read from its XBRL (`fetch_shareholding_nse.py`):
  `_categories.csv.gz` (every category's shares, share and number of holders), `_holders.csv.gz` (the named holders —
  above 1% of the shares, by SEBI's format), `_index.csv` (the filings read), `xbrl/{SYMBOL}/{quarter_end}.xml.gz`.
  Percentages are kept as fractions (some filings state them as percents). Used by the SupplyDemand and
  InstitutionalSponsorship skills.

      python3 fetch_shareholding_nse.py --quarters 1                       # every company, the latest quarter
      python3 fetch_shareholding_nse.py --only SONACOMS --quarters 6      # one company, six quarters
