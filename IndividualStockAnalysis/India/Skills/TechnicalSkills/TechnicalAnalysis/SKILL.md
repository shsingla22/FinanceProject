---
name: technical-analysis
description: Combine the ChartPattern skill and the EarningsGrowth skill for the NiftyTotalMarket companies (and the 1,250 largest outside the index) — one chart per company with the price, the chart patterns (bases, pivots, breakouts) and the quarterly earnings on the same weekly time axis and the same window; each quarter's results placed on the day NSE published them; and the connections between the two — the earnings known at each breakout, breakouts on results, the price's move on each result, drastic earnings and tight bases (§9), time to sell against hold on (§11), deceleration and earnings-without-sales warnings under a pattern, newer stocks (§12), price trend against earnings trend. One report, a page and a chart per company.
---

# TechnicalAnalysis skill

*Every connection, exactly how it is measured, and a worked example: [HOW_THE_SKILL_WORKS.md](HOW_THE_SKILL_WORKS.md).*

Two skills judge the same companies: [ChartPattern](../ChartPattern/SKILL.md) reads prices and volume and finds the
seven patterns of *Common chart patterns*; [EarningsGrowth](../EarningsGrowth/SKILL.md) reads the reported results and
judges them by *Earnings growth*. This skill runs both **as they are** — their code, their rules, their verdicts — puts
what they find on **one time axis**, and measures the links the two documents themselves draw between a chart and the
earnings behind it.

## What it adds

| | What | Where it comes from |
|---|---|---|
| **One chart** | Seven panels sharing one weekly axis over the same 116 weeks: the results (at the week each was announced), the price with the leading pattern drawn on it, every pattern of the year (base as a line, breakout as a triangle), volume, EPS and sales growth as the market knew them, quarterly EPS, and the market | the ChartPattern skill's own price, volume and market panels; the EarningsGrowth skill's growth figures |
| **When results were announced** | The day and time NSE published each quarter's results, and the first session that could trade on them | NSE's corporate-announcements and board-meetings feeds (`QuarterlyResults/fetch_result_dates.py`) |
| **The earnings known on a day** | The EarningsGrowth skill's quarterly rules run on only the quarters announced by that day — so a breakout is read against what was known then, never a later result | `scripts/results.py` |
| **Both verdicts side by side** | Every company by chart (a qualifying pattern now · earlier in the year · one rule short · failing more · none) and by earnings (qualify · one rule short · strong quarter only · not strong) | the two skills' own records |

## Ratings

Pass and fail are the two skills' verdicts and stay as they are. Beside them every company carries a **rating** — a
score from 0 to 100 and a grade (A+ 85+, A 75+, B+ 65+, B 55+, C 40+, D 25+, E below) — for its earnings, for its
chart, and overall (`scripts/rating.py`). A rating says how far a company is from each rule: sales up 19.7% against a
20% rule fails the rule and scores 69, a point less than 20%.

| Rating | Parts (weight) | How each measure is scored |
|---|---|---|
| **Earnings** | the latest quarter's growth (30) · the quality of the earnings (15) · the trend of quarterly growth (15) · the annual record (25) · return on equity (10) · the industry group (5) | every rule of the EarningsGrowth skill, read off a line through the document's own figures: a quarter's EPS up 25% → 60, 40% → 80, 70% → 100; the 3-year rate 25% → 65, 36% → 85, 50% → 100; return on equity 17% → 65, 25% → 85, 50% → 100; the skill's own points where the document gives none |
| **Chart** | the pattern (35) · the price trend (20) · relative strength (25) · volume (20) | the pattern stays pass or fail — its part is the share of its core rules that pass, squared, less for a breakout back under its pivot; the stock against its 30-week average and its 52-week high; the relative-strength line against the Nifty 500 over 26 weeks and against its own 52-week high; the last 3 weeks' volume against the 10 before (the ChartPattern skill's reading), volume on up days against down days, and up weeks against down weeks on big volume |
| **Overall** | earnings and chart, averaged | — |

Every point is in `scripts/settings.py`, marked *Document* or *Skill*. Each company's page shows its rating part by
part with what was measured; the report opens with the grades across the companies, the highest rated, and the
companies rated A or better on earnings that fail a rule narrowly.

## The two closer looks

Each skill's finds, read by the other skill (`scripts/focus.py`; sections 3 and 4 of the report):

| | Which stocks | What is said of each |
|---|---|---|
| **The stocks breaking out — and their earnings** | every company with a breakout in the last 21 sessions (the ChartPattern skill's own span for a *recent* breakout); those of the last 5 sessions are marked *breaking out now* (Skill: one week). A base read as several patterns is counted once | the EarningsGrowth verdict, the latest quarter, the last three quarters, margin, 3-year growth, ROE, every core earnings rule that fails, whether the breakout came on the results, and when the next results are due — in a table for all of them, and written out (each failing rule with what was measured; the earnings known on the breakout day) for the breakouts that pass the chart rules or miss by one, and for those on earnings that qualify or miss by one |
| **The stocks whose earnings qualify — their charts** | every company whose earnings pass every core rule of the EarningsGrowth skill, and after them those that miss by one core rule | where the price is (52-week high, 10- and 30-week averages, trend, relative strength); the base forming, in the ChartPattern skill's words, with each core rule it fails and what was measured; the year's breakouts and whether one is happening now; the volume trends; and **what a breakout will take** — a close above the pivot, on volume 40% above normal (the number of shares, as normal volume stands today), and the core rules the base still fails |

*Volume trends* are the ChartPattern skill's own measures taken on the last day: normal volume (the 50-session
average); the last 3 weeks against the 10 before them, week by week with the price's move (that skill's
`recent_volume`); the last 10 sessions against the 50 before them (Skill: *rising* at 1.25x, *drying up* at that skill's
0.75x); the volume of up days against down days over the 50 sessions; and the up weeks and down weeks on 1.5x+ the
10-week average over the last 13 weeks (that skill's accumulation weeks).

## The connections

Each is a link one of the two documents states; the number is the document's where it gives one, else this skill's
reading (marked *Skill*; all are in `scripts/settings.py`).

| Connection | The documents | Measured as |
|---|---|---|
| Earnings before the advance | *Earnings growth* §1: "large percentage earnings increase per share each winner reported in the latest quarter or the 2 before its major price advance"; "three out of 4 showed more than 70% … before they took off. Those that did not … did so in the very next quarter" | for every breakout: the EPS growth of the latest quarter known that day (70%+ · 40–70% · 25–40% · less), what the price did after, and the first result after it |
| Results as the trigger | (the same passage: the advance follows the results) | a breakout within 5 sessions of a results announcement is *on the results* (Skill: one week), against the share of all sessions that close to one; the price's move on each result's first tradable session, less the Nifty 500's |
| From loose to tight | *Common chart patterns* §9: "the drastic increase in earnings is one of the indicators of such a change from loose to tight patterns" — the one rule the ChartPattern skill could not measure | at a base's end: EPS up 40%+ or a loss turned to profit in the latest quarter known (Skill: 40%, the EarningsGrowth figure for the biggest moves), beside that skill's tight-weeks rule |
| Hold or sell | §11: "time to sell is when the stock has advanced rapidly, is extended materially from its base and is showing high relative price strength"; *Earnings growth*: "if both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on" | the ChartPattern skill's §11 signal (20%+ above the pivot, RS line at its 52-week high) beside the EarningsGrowth skill's *hold* |
| Warnings under a pattern | "2 quarters of major earnings deceleration can be trouble"; "insist on sales growth and also earnings growth" | the EarningsGrowth skill's deceleration rule, and EPS up 25%+ with sales under 20%, for companies with a qualifying pattern |
| Newer stocks | §12: "young growth stocks tend to enjoy fastest earnings between 5-10 years in business" | years since the NSE listing against the latest EPS growth and the 3-year rate |
| Price trend and earnings trend | (both documents: buy strength confirmed by earnings) | the stock above a rising 30-week average (as the ChartPattern skill reads an index's phase) beside a strong latest quarter: both rising · earnings ahead · price ahead · neither |
| The market cycle; growth, cyclical and turnaround stocks | *Earnings growth* §2: "Growth companies lead the initial phase of bull market … cyclical stocks … usually lack in initial bull market … three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround" | the EarningsGrowth skill's kind of each stock and its reading of the Nifty 500's cycle; here each stock's change since the market's last low by kind, and the year's breakouts by kind — each kind's share of the breakouts that rose 20%+ beside its share of all |
| A cyclical's rally | "Rallies in cyclical stocks tend to be more short lived and falter on the first hint of recession or earnings slowdown" | a cyclical in an uptrend, or above the pivot of a breakout of the year, with that skill's first hint of a slowdown |
| The P/E a move begins from | "Beginning P/Es of most biggest winners ranged from 25-50, and P/E expansion varied from 60-115. Primary consideration should be given to … earnings growth and not P/E" | the P/E on the day of each breakout — that day's close ÷ the EPS of the four quarters known that day — against what followed; the P/E since; earnings rising on a compressed P/E beside the chart. Shown: no rule reads it |
| Annual growth slowing | "If the growth rates drop from the earlier rates that is a red flag" | the EarningsGrowth skill's core rule, listed under qualifying patterns |

The studies count what happened in the one window on file — a year of patterns in one market. They are counts, not a
backtest, and each table says how many cases it rests on (rows with fewer than 20 are marked).

## Data

| Folder | What | Refreshed by |
|---|---|---|
| `PriceVolume/NiftyTotalMarket/` | daily prices and volume, the indices, corporate actions, listing dates | `PriceVolume/fetch_price_volume.py` (the ChartPattern skill's data) |
| `QuarterlyResults/`, `ProfitStatement/`, `BalanceSheet/` | quarterly and annual results | `QuarterlyResults/fetch_financials.py` (the EarningsGrowth skill's data) |
| `QuarterlyResults/NiftyTotalMarket/_result_dates.csv` | when each quarter's results were announced: day, time, and how it was dated | `QuarterlyResults/fetch_result_dates.py` |
| `QuarterlyResults/NiftyTotalMarket/_result_filings.csv.gz` | the filings those dates are derived from | the same |

A quarter with no results filing on NSE's feeds (16 companies file with BSE only or listed part-way; 67 of 11,590
results inside the price history) is placed by the company's usual gap after a quarter's end, marked *estimated*, and
left out of every measurement that depends on the day.

## Running it

**Refresh first.** `python3 ../run_all.py` (in `Skills/TechnicalSkills/`) brings the prices, the results dates and the
changed financials up to today, then runs the three skills and their evaluations in order. The commands below are the
single steps.

```bash
cd IndividualStockAnalysis/India/QuarterlyResults
python3 fetch_result_dates.py                # the days not yet read from NSE's feeds, then the dates again
python3 fetch_result_dates.py --derive       # only work the dates out again from the filings on file (no network)

cd ../Skills/TechnicalSkills/TechnicalAnalysis/scripts
python3 -m pytest -q test_skill.py           # 90 tests, offline
python3 analyse.py                           # every company → the report, a page and a chart each (about 4 minutes)
python3 analyse.py --only TDPOWERSYS,RUBICON # just these pages and charts (the report still covers everyone)
python3 verify.py                            # checks of the run (exit 1 on a hard failure)
python3 ../evals/mutate.py                   # change each rule in turn: a test must fail on every change
```

The two skills' own scans need not be run first: `analyse.py` runs their code itself. `verify.py` compares the result
with their last scans when those are of the same day.

Output, in `Analysis/NiftyTotalMarketAnalysis/TechnicalAnalysis/`:

- `TECHNICAL_ANALYSIS_REPORT.md` — both verdicts side by side, and the ratings; where the two skills agree (both qualify; a qualifying
  pattern on strong earnings; earnings that qualify without a chart yet); the stocks breaking out, with their earnings;
  the stocks whose earnings qualify or miss by one rule, with their charts; one section per connection (among them the
  market cycle by kind of stock, and the P/E a move begins from); every company with its kind and P/E.
- `companies/{SYMBOL}.md` — the chart; the rating, part by part; the pattern and the earnings in sentences; each result and the price; price trend
  against earnings trend; every pattern of the year with the earnings known at the time; then the ChartPattern verdict
  (with the volume now and what a breakout will take) and the EarningsGrowth verdict, rule by rule.
- `charts/{SYMBOL}.png` — the chart.
- `_technical.csv` — one row per company; `technical_latest.json.gz` — the full record.
- `TECHNICAL_ANALYSIS_EVAL.md`, `_eval.json` — the evaluation.

## Testing

- `scripts/test_skill.py` (90 tests, offline): the two skills loaded side by side without their same-named modules
  colliding; the first tradable session for a filing before the close, at it, after it, on a weekend, with no time;
  the reaction arithmetic on made-up bars; the earnings as known after each quarter, on the EarningsGrowth skill's own
  made-up company; that a pattern is never read against a result announced after its breakout; the five-session
  boundary of *on the results*; each state and grade at its threshold; the counting of the studies (one base counted
  once, estimated dates left out); the dating of results from filings (each of the four routes, a postponed meeting, a
  newspaper copy, another quarter's filing); the two closer looks (which stocks are breaking out; the order of the
  earnings qualifiers; the volume measures on made-up bars; what a breakout will take, at each of its edges); the P/E
  as it stood with only the quarters known; the change since the market's low; the breakouts by kind and by the P/E
  they began from; cyclicals in a rally; the ratings (a company exactly on every minimum, one that misses a rule by a
  hair, a turnaround, a loss, rules that cannot be judged; each part of the chart rating; the grades at their edges);
  and one
  run end to end on three companies, compared with the two skills' own output.
- `evals/mutate.py` changes each number and each rule in turn (240 changes) in a copy of the scripts; a test fails on
  every one.
- `scripts/verify.py` checks a run against things its code did not decide: a page and a chart for every company; the
  patterns equal the ChartPattern skill's last scan and the earnings the EarningsGrowth skill's; every dated result
  falls after its quarter's end and in order; no pattern is read against a result not yet announced (re-worked from
  the announcement times by separate code); today's view equals the EarningsGrowth record; each price reaction
  re-worked from the bars; the report's counts against a recount; that the two closer looks list the right
  companies, with the volume a breakout needs re-worked from the price files; and the P/E on every pattern's day and
  each stock's change since the market's low, re-worked by separate code; and every rating added up again from its
  parts, with its main measures scored again from the record.
- The chart's two growth colours are checked as a pair for colour-blind separation (`evals/palette.txt`).
