# BulkBlockDeals

NSE's bulk deals (one client, 0.5% of a company's shares or more in a day) and block deals (single trades of ₹10 crore
or more in the block window), with the client's name — who bought and sold on the big days.

    python3 fetch_deals_nse.py --only SONACOMS,ETERNAL     # these companies, the last 760 days

NSE's historical-deals service answers at most 70 rows a request, so deals are asked company by company in half-year
windows (a full window is split and asked again). `NSE/_bulk.csv.gz`, `NSE/_block.csv.gz`: date, symbol, security,
client, side, quantity, price, remarks. `NSE/_fetch_log.csv`: each window read. Used by the InstitutionalSponsorship skill.
