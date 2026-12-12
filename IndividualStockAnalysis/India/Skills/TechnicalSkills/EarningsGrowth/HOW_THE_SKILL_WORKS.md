# How the EarningsGrowth skill works

The document *Earnings growth* has two sections: **§1 quarterly earnings per share and sales** and **§2 annual
earnings**. This page goes through every rule in them — what the document says, exactly how the skill measures it, and
where a number is the document's or the skill's reading of a rule the document states in words — then the data, the
tests and a worked example.

- [The data](#the-data)
- [Growth, and what counts as growth](#growth-and-what-counts-as-growth)
- [§1 Quarterly earnings per share and sales](#1-quarterly-earnings-per-share-and-sales)
- [§2 Annual earnings](#2-annual-earnings)
- [Qualifying, and what the report lists](#qualifying-and-what-the-report-lists)
- [How it is tested](#how-it-is-tested)
- [Worked example](#worked-example)

## The data

`QuarterlyResults/fetch_financials.py` reads each company's page on screener.in — the 1,254 companies of the price
store (`PriceVolume/NiftyTotalMarket/_universe.csv`): the Nifty Total Market members and the 1,250 largest companies
outside it. One company at a time, three at once at most, 0.4 seconds between requests, backing off when asked to. It
writes three wide tables per company (line items down, periods across, oldest first) and the breakdowns the page
offers under a parent line:

| Table | Periods | Lines the skill reads |
|---|---|---|
| `QuarterlyResults/NiftyTotalMarket/{SYMBOL}.csv` | 13 quarters (Sep 2023 → Sep 2026) | Sales, Operating Profit, OPM %, Other Income, Profit before tax, Net Profit, EPS in Rs; under Net Profit: Exceptional items AT, Profit excl Excep, Profit for EPS |
| `ProfitStatement/NiftyTotalMarket/{SYMBOL}.csv` | up to 12 years (to Mar 2026) | the same, by year |
| `BalanceSheet/NiftyTotalMarket/{SYMBOL}.csv` | up to 12 years | Equity Capital, Reserves |

A bank's or finance company's table calls its lines **Revenue**, **Financing Profit** and **Financing Margin %**; the
skill reads them as Sales, Operating Profit and OPM % (`data.lender_lines`). Figures are ₹ crore, EPS ₹, margins in whole
percent, as the source gives them.

**Consolidated or standalone.** Consolidated figures are used, as a group's results are what its shares earn. The
fetcher also reads the standalone page when the consolidated table has fewer than 8 quarters or 4 years, or its latest
quarter is over 200 days old (some companies stop filing a consolidated table), and keeps the view with the newest
results (then the longer history; consolidated on a tie). `_companies.csv` records the basis of each table and why.
The industry comes from whichever view carries it (a stub consolidated page has none). A company the source has
renamed (ICICIPRULI is now its ICICILIFE, MAHSCOOTER its BAJAJNIV) is found by a search on its BSE code, when that
gives exactly one company; `_companies.csv` names the page read.

**EPS across splits and bonuses.** EPS a year ago must be on today's share count. The source normally restates it.
The skill checks: the share count implied by Profit for EPS ÷ EPS should not jump. Where it jumps 1.5x or more across a
split or bonus in the price store's corporate actions, and the jump is within 15% of the action's ratio, the earlier EPS
is divided by the ratio and the company's page says so (`data.restate_eps`). A jump from shares *issued* (a merger, a
placement) is left alone — that is dilution, which §1 asks about.

**EPS from before the listing.** A company's results from before it listed are on the capital it had then: a demerged
business's shell (Vedanta Oil and Gas reports its pre-listing quarters on 4.7 crore shares; it lists with 390 crore), the
capital before a pre-IPO bonus (ICICI Prudential AMC: 17.7 crore, then 49.4), the other side of a reverse merger
(Piramal Finance). Compared with the listed quarters, that EPS would fake a collapse or a surge. Where the share count
before NSE's listing date differs 1.8x or more from the listed one, the earlier EPS is put on the listed share count
(profit ÷ listed shares) and noted. The listed count must be borne out by the first two listed quarters agreeing within
15% (one figure can be the source's slip), and the annual table uses the quarterly table's. An IPO's own fresh issue —
real dilution of those who buy — is smaller than 1.8x and is left alone.

## Growth, and what counts as growth

Every growth figure is **year on year**: a quarter against the same quarter a year earlier, a year against the year
before. A rate is only defined on a positive base (`rules.growth`):

| Then | Now | Result |
|---|---|---|
| profit | profit | the rate, now ÷ then − 1 |
| loss or nil | profit | a **turnaround** — no rate; it counts as an increase |
| profit | loss | a **loss**, with its (negative) rate |
| loss | loss | a **loss** |

The **latest quarter** is the latest with results whose same quarter a year earlier is also on file.

## §1 Quarterly earnings per share and sales

**The latest results** (core; the skill's). The rules judge the latest reported results, so the latest quarter must
have ended within 200 days of the run (results are due 45 days after a quarter, 60 after the year). A company that has
stopped reporting is failed here rather than judged on old figures.

**Large EPS increase in the latest quarter** (core). *"Minimum growth should be between 25%–50%"* on the same quarter of
the last year. The latest quarter's EPS ≥ 25% above the same quarter a year earlier; a turnaround passes.

**40% to 400% in the biggest moves; 70% for three of four of the best 600** (strengthens). ≥ 40%. 70% or more is marked
and listed in the report.

**In the latest quarter or the 2 before** (strengthens). Each of the last 3 quarters ≥ 25% (or a turnaround).

**Profit after tax per share, one-offs eliminated** (core). The owners' profit (Profit for EPS) less exceptional items
after tax, divided by the same share count as EPS, ≥ 25% above a year earlier. A company whose EPS jumped on a one-off
gain fails here although it passes the EPS rule.

**The operations earnings as well** (core). Operating profit — before other income, so a treasury gain or a dividend
does not count — higher than a year earlier. The page shows other income against profit before tax.

**The operating margin should keep increasing** (strengthens). OPM above the same quarter's a year earlier.

**A deteriorating margin is a red flag** (core; the 1 point is the skill's). OPM no more than 1 percentage point below a
year earlier. The source gives OPM in whole percent, so a 1-point move can be rounding; 2 points is a fall.

**PAT at least as much as sales** (core). Net profit growth ≥ sales growth: the PAT margin holds. A turnaround passes;
a loss fails.

**EPS, not just total earnings** (strengthens; the 5% is the skill's). Shares (owners' profit ÷ EPS) up no more than 5%
on a year earlier — unless EPS still grew 25%+, the document's "drastic" increase. Read only when the quarterly profit is
₹20 crore or more, as the source's rounding to whole crores moves a smaller company's implied share count by more than 5%.

**Compare with the same quarter of the last year, not the previous quarter.** How every figure is worked.

**Accelerating growth** (strengthens). *"A company growing at 15% suddenly starts growing at 40–50%."* The latest
quarter's EPS growth above the average of the 3 quarters before it.

**Insist on sales growth** (core; the 20% is the skill's). Sales (a lender's revenue) up 20% or more. The document
gives no number; its counter-example, Waste Management, grew earnings 75% on sales up 5% and fell 50% within months.
20% asks for sales growing strongly, if not as fast as the 25% asked of earnings.

**Sales and earnings both accelerating for 3 quarters: hold on** (strengthens; marked *hold*). EPS growth and sales
growth each higher in each of the last 3 quarters than in the one before (4 quarters of growth rates, rising).

**Two quarters of major deceleration** (core; the thresholds are the skill's reading of *"growing at 50% and suddenly
reports 15%"*). A quarter decelerates majorly when the best growth of the 4 quarters before was 40% or more and this
quarter's is under half of it, at least 20 points lower, and under the 25% minimum (a loss counts; a turnaround does
not). Both of the last 2 quarters doing so fails the rule. One such quarter is reported, not failed — *"wait for 2
quarters before turning negative; 1 quarter can go bad for anyone"*.

**Check other stocks in the group** (core). *"If you can't find at least one other impressive stock displaying strong
earnings in the group, chances are you have chosen the wrong stock."* At least one other company of the same industry
(the source's industry; its broad industry when the company is alone in its industry) whose latest quarter's EPS rose
25%+ (or turned around) on sales up 20%+. The others are named on the page.

**Look ahead 2–3 quarters** and **avoid maintainer managements**. Not measured: the data holds reported results, not
estimates, and nothing about management. The company's market-value rank is shown.

## §2 Annual earnings

**EPS up in each of the last 3 years** (core). The last 4 *consecutive* years' EPS, each above the year before. A
table that skips years (one company's runs Mar 2017, then Mar 2024 on) is not read as four years in a row.

**25–50% and higher annual growth** (core). EPS compounded 25% a year or more over those 3 years (first year to last);
the document's median of 36% for winners is shown in the report. A loss in the first year turned into a profit that is
higher every year has no rate but counts, as a quarter's turnaround does.

**ROE of at least 17%** (core). The latest year's owners' profit ÷ the average of its opening and closing equity
(Equity Capital + Reserves). Negative equity fails: there is no return on equity to speak of.

**ROE of 25–50% in superior situations** (strengthens). ≥ 25%.

**Stability** (strengthens; the 0.10 is the skill's). The log of EPS over the 4 years against its straight-line trend:
a mean absolute deviation of 0.10 or less (EPS within about ±10% of a steady path). A loss year fails it.

**Growth rates dropping from the earlier rates** (core; the half is the skill's, from the example). "A growth stock of
the previous cycle might not remain a growth stock of this cycle. If the growth rates drop from the earlier rates that
is a red flag. Example YoY annual growth of 30% if drops to 10-15%." Of the same four years, the *earlier rate* is EPS
compounded over the two years before the latest year; the rule fails when that rate was a growth stock's 25% or more
and the latest year's growth is half of it or less **and** under 25% (30% → 15% fails, 30% → 16% does not; 60% → 26%
does not: it is still growing at a growth stock's rate). An earlier rate under 25% passes — there is no growth stock's
rate to drop from — and a loss in the earlier years leaves no rate: the rule is then not judged, and is not one a
company must have judged to qualify. A company can pass the 25%-compounded rule and fail this one: +50%, +50%, +15% is
37.6% a year over the three years.

**3 years of earnings growth weeds out 80% of the stocks.** This is the each-year rule above; the report sets the share
it fails here beside the document's 80%.

## §2 The market cycle: growth, cyclical and turnaround stocks

**Every company is one of four kinds**, decided in this order:

1. **Cyclical** — its industry is one the document names: "steel, chemicals, paper, rubber, autos and machinery". The
   mapping to the source's own industry names is the skill's and is in `config.py`: the broad industries Ferrous
   Metals, Chemicals & Petrochemicals, Paper, Forest & Jute Products, Automobiles, Auto Components, Agricultural,
   Commercial & Construction Vehicles and Industrial Manufacturing; and the industries Iron & Steel Products, Rubber,
   and Compressors, Pumps & Diesel Engines. The document says "like": the six it names are mapped and no others.
2. **Turnaround** — a loss turned to profit: the latest quarter's EPS against a loss in the same quarter a year
   earlier, or a loss in one of the three years before the latest year's profit.
3. **Growth** — neither, and EPS compounding 25%+ a year over 3 years.
4. **Other** — none of these.

**A growth stock** (strengthens). "Three of the 4 big market winners were growth stocks, one in four was a cyclical or
turnaround." It passes for a growth stock and fails for the other three kinds; it is not judged without four years of
EPS. A cyclical or a turnaround can still qualify — one winner in four was one.

**A cyclical's first hint of a slowdown** (marked, not a rule). "Rallies in cyclical stocks tend to be more short lived
and falter on the first hint of recession or earnings slowdown." The hint, read from earnings only: the latest
quarter's EPS lower than a year earlier, or its growth below both the quarter before's and the average of the three
before. For other stocks the document waits for two quarters of major deceleration; for a cyclical the first hint is
marked on its page and listed in the report. The price is not read here — the TechnicalAnalysis skill sets it beside
the chart.

**A young growth stock** (marked). "Young growth stocks will typically dominate for atleast 2 bull market cycles." A
growth stock listed on NSE within 8 years — two cycles of the longest usual bull market (2 × 4 years); the listing
date stands in for the company's age.

**The market's own cycle** (shown). "Most bull markets last 2-4 years and are followed by a bear market." From the
Nifty 500's closes since 2020 (`rules.market_cycle`): a **bear market** is a fall of 20% or more from a high — the
usual convention; the document gives no number — and it ends when the index has risen 20% from its low; the present
advance is dated from that low and its age set beside the 2–4 years. Every fall of 10% or more is listed as well, so
a fall just short of 20% is seen, with the age of the advance from the last such low. In the present run: one bear
market (17 January → 23 March 2020, down 38.3%); the advance from that low is 6.7 years old; falls of 18.5% (to June
2022), 11.2% (to March 2023) and 18.8% (to 28 February 2025) stopped short; from the last of those lows the index is
up 22.2% in 1.8 years.

## §2 The P/E — shown, never a rule

"Beginning P/Es of most biggest winners ranged from 25-50, and P/E expansion varied from 60-115. Primary consideration
should be given to rate of increase of earnings (earnings growth) and not P/E. If you were not willing to buy growth
stocks at 25-50 times earnings, you automatically eliminated biggest winners."

**The P/E** is the last close on or before the run ÷ the EPS of the last four quarters, each quarter's exceptional
items (after tax) taken out — "eliminate any one offs from the earnings". The closes are the price store's, adjusted
for splits and bonuses as that store adjusts them, so a close of a year ago is on today's share count, the count the
(restated) EPS is on. **A year ago**: the close a year before that last close ÷ the four quarters ending a year before the latest (a year
before the last price on file, not before the day of the run, so the figure does not move with the calendar).
There is no P/E on a loss over the four quarters, with under four consecutive quarters on file, or where a split or
bonus fell after the latest quarter (its EPS may not yet be on today's shares) — the page says which.

**No rule reads it.** No company passes or fails on its P/E, and it is not a strengthener. It is shown with the range
it falls in — under 25; 25–50, where most of the biggest winners began; 50–60; 60–115, where their P/Es expanded to;
over 115 — and the report counts the qualifiers a limit of 25 times earnings would drop.

**The two wrong uses the document names are marked:**

- *A low P/E that the earnings explain* — "Gillete and Coca-Cola looked attractive buys because [the] P/Es looked more
  attractive but the earnings at both were showing a material decelartion. So low P/E was justified." A P/E under 25,
  or lower than a year ago, on a company with one or two quarters of major deceleration or annual growth dropped to
  half its earlier rate.
- *The lowest P/E of its industry group* — "Another wrong use of P/E ratio is for buying the stock in an industry group
  with the lowest p/E. The difference is because of a reason." The lowest P/E of an industry in which at least 3
  companies have one; the report sets each beside the core rules it fails — the reason.

**Earnings rising, the P/E compressed** (listed). "Growth companies lead the initial phase of bull market, these are the
companies whose profits have risen quarter [on] quarter but they are held by the general bear market. It compresses the
P/E ratio of the stocks to the extent that it attracts institutions." EPS up on a year earlier in each of the last
four quarters, a strong latest quarter, and a P/E lower than a year ago.

**"Cyclical stocks usually have lower P/E"; "high P/Es signal a bull market"** (shown): the median P/E of each kind and
of all companies, today and a year ago.

## Qualifying, and what the report lists

A company **qualifies** when no core rule fails and the rules a company cannot qualify without are judged: the latest
quarter's EPS, the EPS of each of the last 3 years, its growth rate, the return on equity and the industry group. A
company does not qualify on rules that could not be measured (too short a history, no balance sheet, no industry). Other
rules that cannot be judged — no operating margin for a bank — are shown as such and neither pass nor fail.

`EARNINGS_GROWTH_REPORT.md` lists, besides the qualifiers: the **near misses** (one core rule short, grouped by the rule);
the **70% club** (EPS up 70%+ on sales up 20%+); **acceleration and deceleration** (hold-ons, two quarters of major
deceleration, one quarter); **industry groups** with the most strong companies; **why companies fail** (each core rule's
failures); the **market cycle** and the companies by kind, with the cyclicals showing a first hint of slowdown and the
young growth stocks; **weeding out** (the share three years of growth removes, and the companies whose annual growth
has dropped); the **P/E** (its ranges, the medians by kind, earnings rising on a compressed P/E, the low P/Es that the
earnings explain, the lowest P/E of each industry); the **method** table; and **every company** with its kind, latest
growth, 3-year EPS growth, ROE and P/E.

`scan.judge_all(as_of)` returns every company with its record without writing anything; `scan.run` writes the pages
and the report from it, and the TechnicalAnalysis skill (`../TechnicalAnalysis/`) calls it to lay these verdicts beside
the chart patterns.

## How it is tested

**Rules** (`scripts/test_skill.py`, 48 tests, offline). A made-up company is built to pass every rule; each test then
breaks one thing and checks that exactly the right rule fails — EPS growth under 25% (and a turnaround passing), a
seasonal business that a quarter-on-quarter reading would misjudge, a one-off gain, a falling operating profit, a margin
1 point lower (passes) against 2 points (fails), PAT growing slower than sales, Waste Management's 75% on 5%, one and two
quarters of major deceleration and a fast but not major slowdown, an industry with and without another strong company,
annual EPS dipping one year, ROE at 17% and 25%, out-of-date results, dilution, acceleration, stability, a split the source
did not restate, EPS from before a listing (and an IPO's fresh issue left alone), annual years that are not consecutive,
an annual turnaround, negative equity, a rule that cannot be judged keeping a company out, a lender's line names, the
stored files, the fetcher's reading of a page, its choice of the newest view, its finding of a renamed company and of the
industry on a stub page; annual growth of 30% dropping to 14% (fails), to 16% and from 60% to 26% (pass), from an
earlier 24% (nothing to drop from) and after a loss (not judged, and not blocking); each of the nine cyclical
industries, a turnaround by the quarter and by the year, a cyclical that is also a turnaround, a company at exactly 25%
a year; the first hint of a slowdown at each of its two conditions; a listing 8 years less a day ago; a made-up index
with a 25% bear market, a 12% fall and two bear markets with a bull of known length between, read at five dates; the
P/E with a one-off taken out, on a loss, across a gap in the quarters, after a late split, a year ago, and at each edge
of the document's ranges; a company at thousands of times earnings still qualifying; the lowest P/E of an industry of
three and of two — and the evaluation's own checks.

**Mutations** (`evals/mutate.py`). Each threshold and each rule's logic is changed in turn in a copy of the scripts —
94 changes: the 25%, 20%, 17%, 1-point and 1.8x numbers; the one-off, operating profit, PAT-vs-sales, group, freshness,
each-year, consecutive-year, annual turnaround, negative equity, deceleration, acceleration, hold-on, stability and
dilution logic; the qualifying gate; the split and listing restatements; the lender lines; the quarters read; the
fetcher's column offset, choice of view, renamed pages and industry; the half and the 25% of the growth-slowing rule
and each of its conditions; the bear market's 20% and its end; each cyclical list, the order of the kinds, both
turnarounds; each condition of the slowdown hint; the P/E's close, its four quarters, its one-offs, its year-ago
figure and each range's edge; the two marks on the P/E; eight of the evaluation's checks — and the tests
are run on each. Every one is caught by at least one test; the unchanged copy must pass first.

**Data and scan** (`scripts/evaluate.py` → `EARNINGS_GROWTH_EVAL.md`):

| Check | What | Hard |
|---|---|---|
| E1 coverage | each company has its three tables (a table the source does not have — a new listing — is listed, not failed) | yes |
| E2 freshness | the latest quarter within 200 days | no (the rules fail these) |
| E3 margins | the source's OPM % = Operating Profit ÷ Sales, within rounding | yes |
| E4 periods | the YoY profit growth worked out here = the source's own "YOY Profit Growth %" line, within rounding — every figure under the right quarter | yes |
| E5 four quarters | the four quarters add to the year | no (restated quarters, mergers) |
| E6 share count | no jump in profit ÷ EPS across a split, a bonus or the listing date left unrestated; other jumps — shares issued in a merger, a preferential or rights issue, a debt conversion — are listed (the price store's own checks leave no split or bonus unrecorded) | yes |
| E7 restatements | each EPS restatement and its action | no |
| E8 basis | consolidated or standalone, and why | no |
| E9 qualifiers | each qualifier re-worked from the raw files by separate code (now with the growth-slowing rule) | yes |
| E10 P/E and kind | every P/E re-worked from the raw price file and the quarterly table (within 0.5%); every cyclical in an industry of the list as the source's own file names it, and no other company | yes |

A hard check's exception that a person has read and explained goes in `evals/reviewed_exceptions.csv`.

What the checks found, and what changed because of them: E3 caught the old stored annual files with the OPM row a year
out of place (KPITTECH, JUBLINGREA, TIINDIA — the refresh replaced them); E4 showed the source's growth line is worked
from its "Profit for PE", and that figures must be allowed their rounding to ₹1 crore; E6 found the pre-listing share
counts that led to the listing restatement, and confirmed the rest (IDEA's conversion of government dues, RBL Bank's
issue to Emirates NBD, the Network18, EMBDL, Aster DM and Cohance mergers, Bajaj Hindusthan's debt conversion, Sigma
Advanced Systems' issues) as shares issued; reading the qualifiers found the gap in a company's annual years, negative
equity let through as "cannot be judged", and 118 companies whose industry was missing because the fetcher read it from
a stub consolidated page.

## Worked example

TD Power Systems (TDPOWERSYS), the first qualifier of the 9 December 2026 run —
[its page](../../../Analysis/NiftyTotalMarketAnalysis/EarningsGrowthAnalysis/companies/TDPOWERSYS.md).

| Quarter | Sales | vs a year earlier | OPM | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|
| Sep 2025 | ₹452 cr | +47.7% | 18% | ₹1.93 | +46.2% |
| Dec 2025 | ₹443 cr | +26.6% | 18% | ₹1.80 | +25.0% |
| Mar 2026 | ₹589 cr | +69.3% | 17% | ₹2.31 | +35.9% |
| Jun 2026 | ₹640 cr | +72.0% | 19% | ₹2.76 | +72.5% |
| Sep 2026 | ₹841 cr | +86.1% | 21% | ₹3.94 | +104.1% |

**§1.** The latest quarter, Sep 2026, ended 70 days before the run (fresh). EPS ₹3.94 against ₹1.93 a year earlier:
**+104.1%** — over the 25% minimum, over 40%, and over the 70% of three of four winners. The last three quarters were
+35.9%, +72.5% and +104.1%, each 25%+. No exceptional items: profit without them per share is the same +104.1%.
Operating profit ₹174 crore against ₹83 crore (+109.6%); other income only ₹2 crore of the ₹168 crore before tax. The
operating margin 21% against 18% — rising, so not deteriorating. PAT +106.7% against sales +86.1%: the PAT margin rose
from 13.3% to 14.7%. Shares (profit ÷ EPS) 31.5 crore against 31.1 crore: +1.2%, no dilution. Sales **+86.1%**, over
20%. Accelerating: +104.1% against an average of +44.5% over the 3 quarters before. EPS growth +25.0% → +35.9% → +72.5%
→ +104.1% and sales growth +26.6% → +69.3% → +72.0% → +86.1%, each higher than the one before: **hold on**. No
deceleration: the best of the 4 quarters before was +46.2%, and the last two are higher. Its industry, Heavy Electrical
Equipment, has 11 other companies strong now (EPS 25%+ on sales 20%+), among them TARIL, BHEL and QPOWER.

**§2.** EPS Mar 2023 ₹3.10 → Mar 2024 ₹3.79 → Mar 2025 ₹5.59 → Mar 2026 ₹7.64: up each year, compounding **+35.1%** a
year (the winners' median: 36%). ROE: ₹239 crore on average equity of ₹966 crore = **24.7%** — over 17%, just under the
25% of superior situations (the one strengthener it misses). Log EPS deviates 0.034 on average from its trend: stable.

**§2, the newer passages.** Growth against its earlier rate: +34.3% a year from Mar 2023 to Mar 2025, then +36.7% in
Mar 2026 — no drop. Heavy Electrical Equipment is not one of the document's cyclical industries, there is no loss
turned to profit, and EPS compounds 35.1%: **a growth stock** (listed in 2011, so not a young one). P/E: ₹687.25 ÷
₹10.81 (the four quarters to Sep 2026, no exceptional items) = **63.6** — in the 60–115 the winners' P/Es expanded to;
a year ago 50.9. Its industry's median P/E is 52.8 (27 companies), and it is not the lowest. None of this is judged.

**Result.** Every core rule passes: it qualifies, with 8 of 9 strengtheners. The chart
(`charts/TDPOWERSYS.png`) shows the three series, each bar coloured by its growth on a year earlier.
