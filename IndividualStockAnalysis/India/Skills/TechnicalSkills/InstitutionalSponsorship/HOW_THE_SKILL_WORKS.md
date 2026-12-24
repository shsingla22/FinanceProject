# How the InstitutionalSponsorship skill works

Section 17 of the document, *Institutional Sponsorship*. Every number is in `scripts/config.py`, marked DOCUMENT or SKILL.

## The data

- **Shareholding patterns** (`ShareholdingPattern/NSE/`, `fetch_shareholding_nse.py`): each quarter's filing with NSE,
  read from its XBRL — every category's shares and share (promoter group, mutual funds, insurance, alternative investment
  funds, pension funds, foreign portfolio investors …, totalled as foreign and domestic institutions) and the **named
  holders**, which SEBI's format lists only above 1% of the shares. A holding under 1% is not seen; the pages say so. Share
  counts are brought to the latest quarter's shares across a split or bonus. The latest quarter is on file for every
  company (for the over-ownership rank); six quarters for the companies run.
- **Bulk and block deals** (`BulkBlockDeals/NSE/`, `fetch_deals_nse.py`): NSE names the client of every bulk deal (0.5%
  of the shares or more in a day) and block deal (one trade of ₹10 crore or more). NSE answers at most 70 rows a request,
  so deals are asked company by company, in half-year windows split further when full.
- **Daily prices**: each day's volume and number of trades, so the size of the average trade.
- **Filings**: rights issues of the year.

## The trend and the latest quarter

*"Check the Last 12 months of institutional ownership and it should be increasing. Give a quarterly trend."* The page sets
out five quarter-ends: foreign and domestic institutions, mutual funds, insurance, AIFs, pension funds, the promoters.
Rising: the institutions' share up over the year by more than half a point and up in 3 or more of the 4 quarters (100);
up overall (70); flat (40); down (0).

*"Most recent quarter should show a material increase … at least 30% above what they used to hold in the previous
quarter."* Counted in **shares held**, so new shares issued do not hide or fake a purchase: foreign, domestic and both.
The score is on both: +30% 100, +10% 50, nil 20, −5% 0.

## The growth investors

*"Look for growth investors like Ashish Kacholia, Ajay Agarwal, Mukul Mahavir Agarwal, Dolly Khana, Vijay Kedia, 3P India
fund (by Prashant Jain), Ashish Dhawan, Stallion Asset managers, Vanaja Sundar Iyer, Madhusudan Kela, Niveshaay,
Carnellian etc."* Names in filings vary (spellings, initials, the investor's firm), so the **reading model (Opus 5.5)** is
given the company's named public shareholders of the five quarters (H1…) and the clients of its deals of the year (D1…),
and says what kind each is — fund, growth investor, trading firm, promoter, company, person — and which names are a listed
investor: *direct* (the investor's own name) or *associated* (a firm the investor is publicly known to run). Ids not given
and investors not on the list are dropped (`scripts/judge.py`). Beside the model, each investor is also looked for by its
name spelled out. For each one found: its holding in each quarter and its deals, and its status — a new position,
raised 30%+, held, cut, exited. The part scores the best (new 100, raised 90, held 50, cut 15) plus 10 for each further
investor buying.

*"Check for all new stock positions bought in the last quarter."* Every named public holder new in the latest quarter or
up 30%+, with its kind; funds and investors among them score (1 → 60, 3+ → 100). Index funds and ETFs are shown but not
counted: they buy because the stock entered an index. A holder gone from the named list may only have fallen under 1%.

*"Check for rights issue as well."* Rights issues of the year are listed beside the quarter's changes.

## Large purchases in the daily data — the assertion checked

*"In the daily volume and price information try to find more than 1000 to 10,000 or more stock purchases, they are
mostly big growth investors or funds. Try to verify this assertion before implementing."* The daily data has no buyer's
name and no trade sizes, only each day's volume and number of trades; so a **large-lot day** is one whose average trade
was 3× its usual size (the median of the 63 sessions before) on 1.5× the usual volume. A fixed 1,000–10,000 shares is not
used: 1,000 shares is ₹10 lakh at ₹1,000 and ₹1 lakh at ₹100.

`scripts/assertion.py` checks the assertion on a fixed random sample of 120 companies: their large-lot days of the year,
and the bulk and block deals of those days, whose clients the model classifies. If half or more of the large-lot days
with a named deal had a fund or a growth investor in it, the assertion holds. Either way the score counts **only the buying
the deals name** — funds' and growth investors' buying less selling over the year — and each page shows its large-lot
days beside the deals of the day for what they are. The result is in `ASSERTION_CHECK.md`.

## Over-owned

*"Overownership by institutions is also a risk … if the ownership is too high that usually signals a top."* The
institutions' share is ranked among every company's latest quarter: above 90% of them, or half the shares or more,
over-owned (−20); above 80%, crowded (−10).

## The checks

`scripts/evaluate.py`: I1 pages; I2 ratings redone; I3 each quarter's institutional share and the trend redone from the
shareholding file read again; I4 every investor found is the document's, under names in the company's holders or deals;
I5 every deal shown is in the deals file. `scripts/test_skill.py`: each rule on made-up data; the model's answer held to
the ids given.
