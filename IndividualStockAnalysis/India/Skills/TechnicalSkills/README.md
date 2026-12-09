# TechnicalSkills

Skills that screen stocks by rule — what the price and volume show, and what the reported earnings show.

| Skill | What it does |
|---|---|
| [ChartPattern](ChartPattern/SKILL.md) | Finds the seven chart patterns of *Common chart patterns* — cup with handle, saucer with handle, double bottom, flat base, high tight flag, base on top of base, ascending base — in the NiftyTotalMarket companies, and judges each by its own rules, the document's general rules and the general market. |
| [EarningsGrowth](EarningsGrowth/SKILL.md) | Judges the same companies by the rules of *Earnings growth* — quarterly EPS and sales growth on a year earlier (one-offs out, margins, PAT against sales, dilution, acceleration and deceleration, another strong company in the industry) and annual EPS growth, ROE and stability. |

ChartPattern reads the exchanges' own daily price and volume files, kept in
`IndividualStockAnalysis/India/PriceVolume/` and refreshed by
`PriceVolume/fetch_price_volume.py`.

EarningsGrowth reads the quarterly results, profit and loss and balance sheets in
`IndividualStockAnalysis/India/QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/`,
refreshed by `QuarterlyResults/fetch_financials.py`, and the price store's list of companies and
corporate actions.
