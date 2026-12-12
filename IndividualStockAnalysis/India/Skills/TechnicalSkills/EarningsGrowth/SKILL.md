---
name: earnings-growth
description: Judge the NiftyTotalMarket companies (and the 1,250 largest outside the index) by the rules of "Earnings growth" — §1 quarterly EPS and sales (25%+ EPS growth on the same quarter a year earlier, one-offs excluded, operating profit and margin, PAT growing as fast as sales, sales up 20%+, dilution, acceleration and deceleration, other strong companies in the industry) and §2 annual earnings (EPS up in each of the last 3 years, 25%+ a year compounded, ROE 17%+, stability; annual growth not dropping to half an earlier rate; growth, cyclical and turnaround stocks and the market's cycle; the P/E shown but never judged). Reads the quarterly results, profit and loss and balance sheet refreshed into QuarterlyResults/, ProfitStatement/ and BalanceSheet/; a page and a chart per company, and one report.
---

# EarningsGrowth skill

*Every rule, exactly how it is measured, and a worked example: [HOW_THE_SKILL_WORKS.md](HOW_THE_SKILL_WORKS.md).*

The document *Earnings growth* gives the earnings a stock should show before a big move: **§1 quarterly earnings per
share and sales** and **§2 annual earnings** — with, under §2, the market's cycle, how to weed out the losers, and how
to read the P/E. Each rule is a check; a **core** rule must pass for a company to qualify, a **strengthener** adds to
the case, some passages are **shown** beside the verdict without judging (the P/E above all: "primary consideration
should be given to rate of increase of earnings and not P/E"), and two rules the document states (looking ahead 2–3
quarters, avoiding "maintainer managements") cannot be measured from reported results and are said so.

| Rule | Measured as | |
|---|---|---|
| The latest results | the latest quarter ended within 200 days of the run | core |
| §1 EPS up 25–50%+ on the same quarter last year | latest quarter's EPS ≥ 25% above the same quarter a year earlier (a loss turned to profit counts) | core |
| §1 40–400% in the biggest moves; 70% for three of four winners | ≥ 40%; 70%+ is marked | strengthens |
| §1 … the latest quarter or the 2 before | each of the last 3 quarters ≥ 25% | strengthens |
| §1 Profit after tax per share, one-offs out | owners' profit less exceptional items, per share, ≥ 25% up | core |
| §1 Operations earnings as well | operating profit (before other income) up on a year earlier | core |
| §1 Operating margin keeps increasing | OPM above the same quarter's a year earlier | strengthens |
| §1 Deteriorating margin is a red flag | OPM no more than 1 point below a year earlier | core |
| §1 PAT up at least as much as sales | net profit growth ≥ sales growth | core |
| §1 EPS, not just total earnings (dilution) | shares (profit ÷ EPS) up ≤ 5%, unless EPS still grew 25%+ | strengthens |
| §1 Year on year, not quarter on quarter | every growth figure is on the same quarter a year earlier | — |
| §1 Accelerating growth | latest EPS growth above the average of the 3 quarters before | strengthens |
| §1 Insist on sales growth | sales (a lender's revenue) up 20%+ | core |
| §1 Sales and earnings both accelerating 3 quarters: hold on | each higher in each of the last 3 quarters | strengthens, marked *hold* |
| §1 Two quarters of major deceleration | both of the last 2 quarters under half the best of the 4 before (when that was 40%+), 20+ points lower and under 25%; one such quarter is reported, not failed | core |
| §1 Another strong stock in the group | another company of the same industry with EPS up 25%+ on sales up 20%+ | core |
| §2 EPS up in each of the last 3 years | the last 4 consecutive years' EPS each above the year before | core |
| §2 25–50%+ annual growth (median 36%) | EPS compounded 25%+ a year over 3 years (a loss turned into a rising profit counts) | core |
| §2 ROE of at least 17% | latest year's owners' profit ÷ average equity (capital + reserves); negative equity fails | core |
| §2 ROE 25–50% in superior situations | ≥ 25% | strengthens |
| §2 Stability | log EPS of 4 years within 0.10 on average of its trend | strengthens |
| §2 Growth rates dropping from the earlier rates (30% → 10–15%) is a red flag | EPS compounded 25%+ a year over the two years before the latest, then half that rate or less — and under 25% — in the latest year | core |
| §2 Three of the 4 big winners were growth stocks; one in four a cyclical or turnaround | a growth stock: not in a cyclical industry, no loss turned to profit, EPS compounding 25%+. Every company is marked growth · cyclical · turnaround · other | strengthens |
| §2 Cyclicals (steel, chemicals, paper, rubber, autos, machinery) falter on the first hint of an earnings slowdown | a cyclical by the source's industry; the hint: latest EPS down on a year earlier, or its growth below both the quarter before's and the average of the three before | marked |
| §2 Young growth stocks dominate for at least 2 bull market cycles | a growth stock listed on NSE within 8 years | marked |
| §2 Most bull markets last 2–4 years, then a bear market | the Nifty 500's bear markets (20%+ falls) and 10%+ falls since 2020, and the age of the present advance | shown |
| §2 3 years of growth weeds out 80% of the stocks | the share of companies the each-year rule fails, beside the 80% | shown |
| §2 Beginning P/Es of 25–50, expanding to 60–115; earnings growth first, not P/E | P/E = last close ÷ the last four quarters' EPS (exceptional items out), today and a year ago, and its range | shown — never a rule |
| §2 A low P/E on decelerating earnings is justified; the lowest P/E of a group is low for a reason | a P/E under 25 or lower than a year ago with a major deceleration; the lowest P/E of an industry of 3+ | marked |

Every number, and whether it is the document's or this skill's reading of a rule stated in words, is in
`scripts/config.py`.

**Qualifying.** A company qualifies when no core rule fails and the latest quarter's EPS, the 3 years of EPS, their
growth, the ROE and the industry group can all be judged — a company does not qualify on rules that could not be
measured. The report also lists the near misses (one core rule short), the 70% club, the accelerating and
decelerating, the industries with the most strong companies, the market's cycle with the companies by kind (and the
cyclicals showing a first hint of slowdown, the young growth stocks), the companies whose annual growth has dropped,
and the P/E: its ranges, the qualifiers a P/E limit would drop, the companies whose earnings rose while the P/E
compressed, the low P/Es that decelerating earnings explain, and the lowest P/E of each industry beside the rules it
fails.

## Data

| Folder | What | Refreshed by |
|---|---|---|
| `QuarterlyResults/NiftyTotalMarket/{SYMBOL}.csv` | 13 quarters: Sales (lenders: Revenue), Operating Profit, OPM %, Other Income, PBT, Net Profit, EPS, and Net Profit's breakdown (exceptional items, profit for EPS) | `QuarterlyResults/fetch_financials.py` |
| `ProfitStatement/NiftyTotalMarket/{SYMBOL}.csv` | the same lines by year (12 years) | the same |
| `BalanceSheet/NiftyTotalMarket/{SYMBOL}.csv` | Equity Capital and Reserves (for ROE), by year | the same |
| `QuarterlyResults/NiftyTotalMarket/_companies.csv` | each company's basis (consolidated or standalone) and industry | the same |
| `PriceVolume/NiftyTotalMarket/_corporate_actions.csv` | splits and bonuses, to check EPS is restated for them | `PriceVolume/fetch_price_volume.py` |
| `PriceVolume/NiftyTotalMarket/{SYMBOL}.csv` | the daily closes, for the P/E (adjusted for splits and bonuses as the price store adjusts them) | the same |
| `PriceVolume/Backtest2022to2025/_indices.csv`, `PriceVolume/NiftyTotalMarket/_indices.csv` | the Nifty 500's closes from 2020, for the market's cycle | the same |
| `PriceVolume/NiftyTotalMarket/_listings.csv` | NSE's listing dates (a young stock) | the same |

The financials are read from screener.in's company pages, a company at a time at a polite pace. Its terms allow
personal, non-commercial use. Consolidated figures are used; the standalone table is used instead when the company
has no consolidated one, too little history in it, or an out-of-date one (the newest table wins).

EPS is restated where the source has not: where the share count implied by profit ÷ EPS jumps 1.5x or more across a
split or bonus of about that ratio, the earlier EPS is divided by the ratio; and EPS from before a company listed (a
demerged business's shell, the capital before a pre-IPO bonus) is put on the listed share count when the two differ
1.8x or more. Each restatement is noted on the company's page and in the evaluation.

## Running it

**Refresh first:** `python3 ../run_all.py` (in `Skills/TechnicalSkills/`) brings the data up to today and then runs the three skills; the commands below are the single steps.

```bash
cd IndividualStockAnalysis/India/QuarterlyResults
python3 fetch_financials.py                 # refresh all 1,254 companies (about 2 hours; resumes; --only SYM,SYM)

cd ../Skills/TechnicalSkills/EarningsGrowth/scripts
python3 -m pytest -q test_skill.py           # the rules on made-up companies with known answers
python3 scan.py                              # every company → the report, a page and a chart each
python3 scan.py --only CENTUM,SGFIN          # just these pages and charts (the report still covers everyone)
python3 evaluate.py                          # checks of the data and of the qualifiers (exit 1 on a hard failure)
python3 ../evals/mutate.py                   # change each rule in turn: a test must fail on every change
```

Output, in `Analysis/NiftyTotalMarketAnalysis/EarningsGrowthAnalysis/`:

- `EARNINGS_GROWTH_REPORT.md` — the qualifiers, near misses, the 70% club, acceleration and deceleration, industry
  groups, the market cycle and the kinds of stock, weeding out the losers, the P/E, why companies fail, the method,
  and every company.
- `companies/{SYMBOL}.md` — each rule with its measured figures; the company's kind, its annual growth against its
  earlier rate and its P/E in sentences; the quarterly and annual tables.
- `charts/{SYMBOL}.png` — quarterly EPS, quarterly sales and annual EPS, coloured by year-on-year growth.
- `_earnings.csv` — one row per company, every rule's result; `earnings_latest.json.gz` — the full record.
- `EARNINGS_GROWTH_EVAL.md`, `_eval.json` — the evaluation.

## Testing

- `scripts/test_skill.py` (48 tests, offline) builds made-up companies whose answer is known — the textbook qualifier,
  then one company per broken core rule, the seasonal business a quarter-on-quarter reading would misjudge, a one-off
  gain, the document's Waste Management (earnings up 75% on sales up 5%), one and two quarters of deceleration, an
  industry with and without another strong company, annual years with a gap, an annual turnaround, negative equity, a
  split the source did not restate, EPS from before a listing, a lender's line names; annual growth of 30% dropping to
  14% and to 16%; each cyclical industry, both kinds of turnaround and their precedence; the first hint of a slowdown;
  a made-up index with a 25% bear market and a 12% fall; the P/E with a one-off, a loss, a gap in the quarters and a
  late split, and at each edge of the document's ranges — and checks the fetcher's reading
  of a page laid out like the source's, its choice of the newest view, a renamed company and the industry on a stub
  page, and the evaluation's own checks.
- `evals/mutate.py` changes each threshold and each rule's logic in turn (94 changes) in a copy of the scripts; a test
  fails on every one.
- `scripts/evaluate.py` checks the data and the scan apart from the rules: coverage, freshness, OPM against Operating
  Profit ÷ Sales, the source's own YoY profit growth against the figures (each figure under the right quarter), four
  quarters against the year, the implied share count, the restatements, each qualifier re-worked from the raw
  files by separate code, and every P/E re-worked from the price file and every cyclical checked against the
  source's own industry names. Exceptions a person has read and explained are in `evals/reviewed_exceptions.csv`.
