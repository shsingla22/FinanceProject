# TechnicalSkills

Skills that screen stocks by rule — what the price and volume show, and what the reported earnings show.

| Skill | What it does |
|---|---|
| [ChartPattern](ChartPattern/SKILL.md) | Finds the seven chart patterns of *Common chart patterns* — cup with handle, saucer with handle, double bottom, flat base, high tight flag, base on top of base, ascending base — in the NiftyTotalMarket companies, and judges each by its own rules, the document's general rules and the general market. |
| [EarningsGrowth](EarningsGrowth/SKILL.md) | Judges the same companies by the rules of *Earnings growth* — quarterly EPS and sales growth on a year earlier (one-offs out, margins, PAT against sales, dilution, acceleration and deceleration, another strong company in the industry) and annual EPS growth, ROE and stability; marks each a growth stock, a cyclical or a turnaround, fails annual growth that has dropped to half an earlier rate, dates the market's bull and bear markets, and shows the P/E without judging by it. |
| [TechnicalAnalysis](TechnicalAnalysis/SKILL.md) | Combines the two: runs both skills as they are on every company, draws the price, the chart patterns and the quarterly earnings on one weekly time axis over the same window, places each quarter's results on the day NSE published them, and measures the connections the two documents draw — the earnings known at each breakout, breakouts on results, drastic earnings and tight bases (§9), time to sell against hold on (§11), earnings warnings under a pattern, newer stocks (§12), the market cycle by kind of stock, the P/E a move begins from, price trend against earnings trend. |

## Refresh first, every time

An analysis is only as current as the files it reads: prices three days old give a last close three days old. Run
everything through `run_all.py`, which brings the data up to date and then runs the three skills and their
evaluations:

```bash
cd IndividualStockAnalysis/India/Skills/TechnicalSkills
python3 run_all.py                    # refresh prices, result dates and the financials that can have changed; then all three skills
python3 run_all.py --financials all   # also read every company's financials again (about 2 hours)
python3 run_all.py --no-refresh       # the skills only, on the data as it is (its last line says how old the prices are)
```

It refreshes, in order: the prices, indices and corporate actions up to today (`PriceVolume/fetch_price_volume.py`);
NSE's results announcements since the last read (`QuarterlyResults/fetch_result_dates.py`); and the financials of the
companies whose figures can have changed — a results filing since the last read, a latest quarter behind the others',
or a split or bonus after the latest quarter (`QuarterlyResults/fetch_financials.py --only …`). Every report states
the day its prices run to.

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
