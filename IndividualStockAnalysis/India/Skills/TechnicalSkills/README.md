# TechnicalSkills

Skills that screen stocks by rule — what the price and volume show, and what the reported earnings show.

| Skill | What it does |
|---|---|
| [ChartPattern](ChartPattern/SKILL.md) | Finds the seven chart patterns of *Common chart patterns* — cup with handle, saucer with handle, double bottom, flat base, high tight flag, base on top of base, ascending base — in the NiftyTotalMarket companies, and judges each by its own rules, the document's general rules and the general market. |
| [EarningsGrowth](EarningsGrowth/SKILL.md) | Judges the same companies by the rules of *Earnings growth* — quarterly EPS and sales growth on a year earlier (one-offs out, margins, PAT against sales, dilution, acceleration and deceleration, another strong company in the industry) and annual EPS growth, ROE and stability; marks each a growth stock, a cyclical or a turnaround, fails annual growth that has dropped to half an earlier rate, dates the market's bull and bear markets, and shows the P/E without judging by it. |
| [TechnicalAnalysis](TechnicalAnalysis/SKILL.md) | Combines the two: runs both skills as they are on every company, draws the price, the chart patterns and the quarterly earnings on one weekly time axis over the same window, places each quarter's results on the day NSE published them, and measures the connections the two documents draw — the earnings known at each breakout, breakouts on results, drastic earnings and tight bases (§9), time to sell against hold on (§11), earnings warnings under a pattern, newer stocks (§12), the market cycle by kind of stock, the P/E a move begins from, price trend against earnings trend. |
| [SupplyDemand](SupplyDemand/SKILL.md) | Section 15 of *Supply and demand, Leaders, Institutional sponsorship*: daily volume against the 3-month average at the key points (up against down days, pullbacks that dry up, breakouts 40–50% above normal), the supply of stock, management's stake, entrepreneurial management or caretakers (judged by Opus 5.5 from the shareholding, the management changes and the latest call), splits and buybacks. |
| [Leaders](Leaders/SKILL.md) | Section 16: RS rating among the universe and the RS line, the company's place among the best 2–3 of its industry group on the document's measures with Opus 5.5 judging leader or sympathy stock, a sound base, its fall in the last correction against the market's and how soon it came back, strength on weak days, not at the bottom. |
| [InstitutionalSponsorship](InstitutionalSponsorship/SKILL.md) | Section 17: twelve months of FII/DII ownership from NSE's shareholding patterns, the latest quarter's change in shares held, the document's growth investors and new positions among the named holders (names read by Opus 5.5), bulk and block deals, over-ownership; the document's assertion on large purchases in the daily data checked on a random sample. |
| [NewSkill](NewSkill/SKILL.md) | Rates the same companies on what is new about them, by the points of *New*: something new — a new product that sells rapidly, a new management, new industry conditions (shortages, price increases, a new technology) — a newer company, and a new high off a properly formed chart base; a mammoth older company's new product counts half. Reads two years of each company's NSE filings, call transcripts, investor presentations and annual reports, and the EarningsGrowth and ChartPattern scans. Sentences are found by patterns over words and printed on each company's page. |

## Refresh first, every time

An analysis is only as current as the files it reads: prices three days old give a last close three days old. Run
everything through `run_all.py`, which brings the data up to date and then runs the three skills and their
evaluations:

```bash
cd IndividualStockAnalysis/India/Skills/TechnicalSkills
python3 run_all.py                    # refresh prices, result dates, the financials that can have changed and the filings; then all four skills
python3 run_all.py --financials all   # also read every company's financials again (about 2 hours)
python3 run_all.py --no-refresh       # the skills only, on the data as it is (its last line says how old the prices are)
python3 run_all.py --no-filings       # leave the exchange filings and the NewSkill out
```

It refreshes, in order: the prices, indices and corporate actions up to today (`PriceVolume/fetch_price_volume.py`);
NSE's results announcements since the last read (`QuarterlyResults/fetch_result_dates.py`); and the financials of the
companies whose figures can have changed — a results filing since the last read, a latest quarter behind the others',
or a split or bonus after the latest quarter (`QuarterlyResults/fetch_financials.py --only …`); and every filing with
NSE since the last read, with the transcripts, presentations and annual reports filed since
(`ExchangeFilings/fetch_filings.py`). Every report states the day its prices run to.

ChartPattern reads the exchanges' own daily price and volume files, kept in
`IndividualStockAnalysis/India/PriceVolume/` and refreshed by
`PriceVolume/fetch_price_volume.py`.

EarningsGrowth reads the quarterly results, profit and loss and balance sheets in
`IndividualStockAnalysis/India/QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/`,
refreshed by `QuarterlyResults/fetch_financials.py`, and from the price store its list of companies,
corporate actions, daily closes (for the P/E), listing dates and the Nifty 500's closes (for the market's cycle).

TechnicalAnalysis reads both stores, and the day and time each quarter's results were announced —
`QuarterlyResults/NiftyTotalMarket/_result_dates.csv`, collected from NSE's corporate-announcement and
board-meeting feeds by `QuarterlyResults/fetch_result_dates.py`.

NewSkill reads `ExchangeFilings/Universe/` — every filing of the 1,254 companies with NSE over two years, and the text
of the call transcripts, investor presentations, annual reports and letters filed — collected by
`ExchangeFilings/fetch_filings.py`; the latest ChartPattern and EarningsGrowth scans; and the listing dates in the
price store.
