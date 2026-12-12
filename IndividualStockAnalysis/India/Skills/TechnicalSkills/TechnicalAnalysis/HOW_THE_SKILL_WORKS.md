# How the TechnicalAnalysis skill works

The ChartPattern skill answers *what does the chart show?* and the EarningsGrowth skill *what do the earnings show?*
This skill puts the two answers on one time axis and measures how they connect. It adds no pattern and no earnings
rule of its own: every pattern, pivot, breakout and rule result on its pages is produced by the two skills' own code.

- [Using the two skills as they are](#using-the-two-skills-as-they-are)
- [One time frame, one window](#one-time-frame-one-window)
- [When a result was announced](#when-a-result-was-announced)
- [The first session that could trade on it](#the-first-session-that-could-trade-on-it)
- [The earnings as they were known on a day](#the-earnings-as-they-were-known-on-a-day)
- [The two verdicts side by side](#the-two-verdicts-side-by-side)
- [The connections](#the-connections)
- [Counting: one base, once](#counting-one-base-once)
- [The chart](#the-chart)
- [How it is tested](#how-it-is-tested)
- [Worked example](#worked-example)
- [What it does not do](#what-it-does-not-do)

## Using the two skills as they are

Each skill is a folder of scripts that import one another by plain names — `config`, `data`, `rules`, `scan`,
`chart` — and both use the same names. `scripts/skills.py` keeps each skill's modules in its own object and swaps them
in for the length of a `with` block:

```python
from skills import CP, EG, load
load()
with CP:                                   # the ChartPattern skill's modules are the ones `import config` finds
    bars = CP.D.load("TDPOWERSYS", "2026-12-08")
    patterns = CP.S.detect_all(bars, CP.S._MKT, "2025-12-08")
with EG:                                   # now the EarningsGrowth skill's
    company = EG.D.load("TDPOWERSYS")
```

Nothing is copied. Two small changes were made to the skills so that they could be called rather than re-written, and
neither changes what they produce (their tests pass unchanged; the ChartPattern charts are byte-for-byte the same):

- `EarningsGrowth/scripts/scan.py` — `judge_all(as_of)` returns every company with its record (the industry-group rule
  needs all of them); `run()` now starts from it.
- `ChartPattern/scripts/chart.py` — `draw()` is split into `first_week`, `shade_corrections`, `price_panels`,
  `market_panel` and `time_axis`, so that this skill's chart draws the same price, volume and market panels.

`verify.py` then checks that what this skill reports is what the two skills' own scans report (T2, T3 below).

## One time frame, one window

Every panel of a company's chart is **weekly** and covers the **same weeks**: the last 116 (`SHOW_WEEKS`; 27 September
2024 to 8 December 2026 in the present run), the same for every company with that much history. 116 weeks is what the
price store holds once the 30-week average exists, and is the span in which the nine quarters that have a year-earlier
quarter on file (Sep 2024 → Sep 2026) were announced. A newer listing shows the weeks it has; a company whose leading
pattern began before the window starts a little earlier, as on its ChartPattern chart.

A quarter's results are drawn at the week of the first session that could trade on them — not at the quarter's end.
The quarter that ended on 30 September sits in mid-November, where the price met it.

## When a result was announced

The quarterly tables say what a company earned, not when it said so. `QuarterlyResults/fetch_result_dates.py` reads
NSE's own two feeds for every company of the universe, in ten-day windows from 1 July 2024:

- the **corporate-announcements feed** — every filing, with the time NSE published it. A results filing reads "… has
  submitted to the Exchange, the financial results for the period ended September 30, 2026"; many companies file the
  results under a bare "Outcome of Board Meeting" that names no period;
- the **board-meetings feed** — each board meeting's date and purpose ("to consider and approve the financial results
  for the period ended …").

For each quarter the *named filings* are those that name its financial results (not a newspaper copy, an analyst call,
a clarification or the notice of the meeting), and the *results meetings* are the board meetings called for them. The
quarter is dated by the first of these that applies:

| | Rule | Recorded as |
|---|---|---|
| a | a day that is a results meeting and has a named filing: the time of the first of the named filing and the board's outcome filing that day | *results filing* or *board meeting outcome* |
| b | else a results meeting whose outcome was filed that day (a named filing days later is a resubmission); the later meeting when the first was postponed | *board meeting outcome* |
| c | else the earliest named filing | *results filing* |
| d | else the day of the results meeting, with no time | *board meeting date* |

A filing that names two periods (the quarter, and the year it is compared with) is about the later. A filing counts for
a quarter only from the day after the quarter's end to 120 days after it.

The present file dates 11,523 quarters of 1,250 companies: 8,698 from a results filing, 2,814 from a board meeting's
outcome, 11 from the meeting's day alone. Where a quarter has both a named filing and a meeting's outcome, the two
fall on the same day in 99.3% of cases (`verify.py`, T4).

**No filing on file.** 16 companies have results inside their price history that NSE's feeds do not carry (Abbott
India, Bayer CropScience, MCX and others file with BSE only; some listed part-way through). Such a quarter is placed
at the company's usual gap after a quarter's end — the regulations' 45 days (60 after the financial year) when it has
no dated quarter — marked **estimated**, drawn as a hollow square, and left out of every measurement that depends on
the day: no price reaction is taken for it, and a breakout whose nearest result is estimated is left out of the
studies. That is 67 of the 11,590 results inside the price histories.

## The first session that could trade on it

NSE's market closes at 15:30. `results.first_session`:

| The filing was published | First session that could trade on it |
|---|---|
| before 15:30 on a trading day | that day |
| at or after 15:30, or on a day with no trading | the next session |
| on a known day, time not on file | the session after that day — the first on which it was certainly known |

Most results are published after the close: TD Power Systems' September 2026 quarter came at 17:11 on 12 November
2026, so the first session is 13 November.

The **reaction** (`results.reaction`) is measured on that session: its close against the close before, the same less
the Nifty 500's move, the opening gap, volume against the 50-session average, and the stock's move less the index's
over the 20 sessions before and the 20 and 60 sessions after.

## The earnings as they were known on a day

To read a breakout of May against the earnings, only the results published by that day in May may be used.
`results.as_known(company, k)` is the company with its first *k* quarters only; `results.view(company, k)` runs the
EarningsGrowth skill's own quarterly functions on it — `yoy`, `eps_latest`, `strong_now`, `accelerating`,
`both_accelerating`, `decelerating` — and returns, for the latest quarter then known: EPS and sales growth on a year
earlier, whether the quarter was *strong* (EPS up 25%+ or a loss turned to profit, on sales up 20%+ — that skill's own
definition), whether EPS growth was *drastic* (40%+ or a loss turned to profit), 70%+, accelerating, sales and
earnings both accelerating for three quarters (*hold*), one or two quarters of major deceleration, and *earnings
without sales* (EPS up 25%+ with sales under 20%).

`results.known(timeline, session)` is how many quarters had been announced by a session: the run of quarters, from the
first, whose first tradable session is on or before it.

Two limits, both stated on the pages' method table: the figures are those the source gives **today** (a later
restatement is in them), and only the quarterly rules are re-run in time — the annual rules (3 years of EPS, ROE) are
the EarningsGrowth skill's verdict as of the run.

## The two verdicts side by side

`connect.chart_state` (from the ChartPattern skill's patterns of the last year):

| State | |
|---|---|
| A qualifying pattern now | a pattern passing every core rule that is still forming, or broke out within the last 21 sessions (that skill's own "recent") |
| A qualifying breakout earlier in the year | a qualifying pattern that broke out before that |
| One core rule short | no qualifying pattern, but one failing exactly one core rule |
| A pattern failing more rules | |
| No pattern in the year | |

`connect.earnings_state` (from the EarningsGrowth skill's record): *qualifies* · *one core rule short* · *strong latest
quarter only* (EPS up 25%+ on sales up 20%+, but more than one core rule fails — usually the annual ones) · *not
strong* · *no results*.

The report's first table is the 5 × 5 count; its section 2 lists the cells worth reading: both qualify; a qualifying
pattern on earnings that are strong or one rule short; and earnings that qualify where the chart does not yet. A
company is listed under its newest qualifying pattern (one still forming first); with none, its newest pattern one
rule short; else the ChartPattern skill's own leading pattern.

## The connections

Everything about a pattern is read **as of its breakout** — or, if it is still forming, as of the last day
(`connect.pattern_link`).

### 1. Earnings before the advance

*Earnings growth* §1: "Large percentage earnings increase per share each winner reported in the latest quarter or the
2 before its major price advance … three out of 4 showed more than 70% earnings increase in the latest quarter before
they took off. Those that did not show the earnings increase did so in the very next quarter."

For every breakout: the latest quarter known that day, graded in the document's own steps — 70%+ (three of four
winners), 40–70% (the biggest moves), 25–40% (the minimum), 0–25%, down, a loss, a loss turned to profit — and the
first result announced after the breakout. The report sets beside each grade what the price did afterwards, using the
ChartPattern report's own marks: the best close since against the pivot, the last close against the pivot, the share
that rose 20%+ above the pivot, the share that fell 8%+ below it, and how many sessions ago the breakouts were (a row
of recent breakouts has had less time to move).

### 2. Results as the trigger

A breakout within **5 sessions** of a results announcement is *on the results* (Skill: one week). The report compares
the share of breakouts that came on results with the share of all trading sessions of the year that lie within 5
sessions of one — what chance alone would give. It also tables the price's move on every dated result by the EPS
growth it showed.

### 3. From loose to tight (§9)

*Common chart patterns* §9: "the pattern can tighten later, tight bases, with less volume at the base and improving
relative price strength should be looked for. The drastic increase in earnings is one of the indicators of such a
change from loose to tight patterns." The ChartPattern skill reads prices only and said it could not measure this. Here
a *drastic increase* is EPS up 40%+ on a year earlier, or a loss turned to profit, in the latest quarter known at the
base's end (Skill: 40% is the EarningsGrowth skill's figure for "when the stocks show the biggest moves"). It is set
beside the ChartPattern skill's tight-weeks rule, its §9 wide-and-loose rule, the base's depth and whether the pattern
passes every core rule. The report lists the bases forming now that are tight, sit on a drastic increase and are at
most one core rule short.

### 4. Hold or sell (§11)

§11: "Time to sell is when the stock has advanced rapidly, is extended materially from its base and is showing high
relative price strength." *Earnings growth*: "If both sales and earnings growth have accelerated for the last 3
quarters you should not get impatient and sell, hold on." The ChartPattern skill's §11 signal on a breakout (20%+
above the pivot with the RS line at its 52-week high) is set beside the EarningsGrowth skill's *hold*: **hold on** when
both sales and EPS growth rose in each of the last three quarters; **time to sell** otherwise; and marked when two
quarters of major earnings deceleration stand beside the sell signal.

### 5. Warnings under a qualifying pattern

For companies with a qualifying pattern: two quarters of major earnings deceleration ("can be trouble for the
stock"), one quarter ("wait for 2 quarters"), and earnings without sales — EPS up 25%+ with sales under 20% ("insist
on sales growth and also earnings growth"; the document's Waste Management).

### 6. Newer stocks (§12)

§12: "Young growth stocks tend to enjoy fastest earnings between 5-10 years in business." Years in business are not
on file; years since the NSE listing are (the ChartPattern skill's listing file), and are used in their place: under
5, 5–10, 10–15, over 15, against the latest quarter's EPS growth, the 3-year rate, strong quarters and qualifying
patterns.

### 7. The price trend and the earnings trend

The stock's own trend on the last day, read as the ChartPattern skill reads an index's phase: **uptrend** — the close
above the 30-week (150-session) average and that average higher than five weeks (25 sessions) before; **downtrend** —
below it and it lower; else **sideways**. Beside a strong latest quarter this gives four cases: *price and earnings
both rising*; *earnings ahead of the price* (a strong quarter the price trend does not show — where a base may be
forming); *price ahead of the earnings*; *neither*.

### 8. The market cycle: growth, cyclical and turnaround stocks

*Earnings growth* (the passages added to §2): "Most bull markets last 2-4 years and are followed by a bear market.
Growth companies lead the initial phase of bull market … Cyclical stocks like steel, chemicals, paper, rubber, autos
and machinery usually lack in initial bull market … Three of the 4 big market winners were growth stocks, one in four
was a cyclical or turnaround. Rallies in cyclical stocks tend to be more short lived and falter on the first hint of
recession or earnings slowdown."

The EarningsGrowth skill marks every company a **growth stock, a cyclical, a turnaround or other**, and reads the
**Nifty 500's cycle** (bear markets as falls of 20%+ from a high; every fall of 10%+; the age of the present advance)
— see its `HOW_THE_SKILL_WORKS.md`. Both are taken as they are. What this skill adds is the price:

- **Since the market's last low.** `connect.since_low`: each stock's change from the close of the day the Nifty 500
  made the low of its last fall of 10%+ to the last close (no figure for a stock not on file that early). The report
  gives the median by kind, with the share of each kind in an uptrend today and with a qualifying pattern in the year,
  and says which of growth stocks and cyclicals has led since the low.
- **The year's breakouts by kind** (`studies.kind_study`): the same outcome table as connection 1, by kind; and each
  kind's share of the breakouts that rose 20%+ above the pivot beside its share of all breakouts — the document's
  "three of 4".
- **Cyclicals in a rally with the first hint of a slowdown.** A *rally*: the stock in an uptrend, or above the pivot
  of a breakout of the year. The *hint* is the EarningsGrowth skill's: the latest quarter's EPS lower than a year
  earlier, or its growth below both the quarter before's and the average of the three before.
- **Young growth stocks** (a growth stock listed within 8 years) with a pattern that qualifies or is one rule short.

### 9. The P/E a move begins from

"Beginning P/Es of most biggest winners ranged from 25-50, and P/E expansion varied from 60-115. Primary
consideration should be given to rate of increase of earnings (earnings growth) and not P/E."

The EarningsGrowth skill's P/E is a close ÷ the EPS of the last four quarters with exceptional items taken out, and no
rule reads it. Here it is worked **as it stood on a day**: `results.pe_known(c, k, close)` is that skill's own
four-quarter EPS on the company with only its first *k* quarters — those announced by the day (the same truncation as
the earnings known on a day) — under that day's close. Each pattern carries the P/E on its breakout day (a base still
forming: today's). There is none on a loss over the four quarters known, with under four known, or where a split fell
after the latest quarter.

- **Breakouts by the P/E they began from** (`studies.pe_study`): the outcome table by the document's ranges — under
  25, 25–50, 50–60, 60–115, over 115, none.
- **P/E expansion**: for each company whose price stands 20%+ above the pivot of a breakout of the year, the P/E at
  its earliest such breakout beside the P/E today; their medians, and the share for which it is higher.
- **Earnings rising, the P/E compressed — and the chart**: the EarningsGrowth skill's list (EPS up in each of the last
  four quarters, a strong latest quarter, a P/E lower than a year ago: "it compresses the P/E ratio of the stocks to
  the extent that it attracts institutions") with each company's price trend and the base it is forming.
- **The two wrong uses under a qualifying pattern**: a low P/E that decelerating earnings explain, and the lowest P/E
  of an industry group — the EarningsGrowth skill's marks, for the companies with a qualifying pattern.

The same skill's **annual growth slowing** — a core earnings rule: EPS compounding 25%+ a year over the two years
before the latest, then half that rate or less — is carried in every table of failed earnings rules and listed with
the other warnings under a qualifying pattern. It is judged on the annual figures as they stand today, not as of each
day.

## Ratings

The two skills say pass or fail. That hides how near a company is: eMudhra's sales rose 19.7% against the 20% the
EarningsGrowth skill asks, and failed the rule as fully as a company whose sales fell. `scripts/rating.py` therefore
gives every company a **rating** beside the verdicts — a score from 0 to 100 and a grade — for its earnings, its chart
and overall. The verdicts themselves are not changed, and nothing is measured again: a rating is made only from what
the two skills measured.

**A measure becomes a score** by reading it off a line through a few points, flat beyond the ends (`rating.scale`).
Where the documents give figures, those are the points; elsewhere the points are this skill's. All are in
`settings.py`.

| Measure | Points (value → score) | Whose |
|---|---|---|
| A quarter's EPS on a year earlier (also without one-offs) | 0% → 0, 25% → 60, 40% → 80, 70% → 100; a loss turned to profit: 80; a loss: 0 | Document: the minimum, where the biggest moves begin, three of four winners |
| Sales | 0% → 0, 20% → 70, 40% → 100 | Skill (20% is the EarningsGrowth skill's reading) |
| Operating profit | −20% → 0, 0% → 60, 25% → 100 | Skill |
| Operating margin, change | −5 points → 0, −1 → 60, 0 → 75, +3 → 100 | Skill |
| Profit growth less sales growth | −20 points → 0, 0 → 70, +20 → 100 | Skill |
| Dilution | passes → 100; else shares up 5% → 60, 25% → 0 | Skill |
| The last three quarters at 25%+ | the share of them | Document |
| Acceleration and deceleration | two quarters of major deceleration 0 · one 35 · neither 65 · accelerating 85 · sales and earnings both accelerating 100 | Skill |
| EPS higher in each of the last 3 years | 0, 1, 2, 3 years → 0, 25, 55, 100 | Skill |
| EPS a year over 3 years | 0% → 0, 25% → 65, 36% → 85, 50% → 100; a loss turned into a rising profit: 75 | Document: the minimum, the winners' median, the top of "25-50%" |
| Growth against its earlier rate | passes → 100; where it fails, the latest year's growth 0% → 0, 25% → 60 | Skill |
| Stability | deviation 0.10 → 100, 0.40 → 0 | Skill |
| Return on equity | 0% → 0, 17% → 65, 25% → 85, 50% → 100 | Document |
| Other strong companies in the industry | 0 → 0, 1 → 75, 3 → 100 | Document: "at least one other" |

**The earnings rating** is six parts — the latest quarter's growth (30%: EPS 40, EPS without one-offs 25, sales 35),
the quality of the earnings (15%: operating profit 30, margin 30, profit against sales 25, dilution 15), the trend of
quarterly growth (15%: three quarters 35, acceleration 65), the annual record (25%: each year 30, the 3-year rate 40,
growth against its earlier rate 15, stability 15), return on equity (10%) and the industry group (5%). A measure that
cannot be judged (a bank has no operating margin) is left out of its part and the rest re-weighted; the rules a company
cannot qualify without (three years of EPS, the 3-year rate, return on equity, the industry group) score 0 when they
cannot be judged. Results out of date halve the rating. A company standing exactly on every minimum scores 73 (B+);
one that misses the sales rule at 19.7% scores a tenth of a point less; sales flat costs seven points.

**The chart rating** keeps the pattern pass or fail and reads four parts:

- **Pattern (35%)** — the pattern the company is listed under: the share of its core rules that pass, squared (every
  rule: 100; 13 of 14: 86; 7 of 14: 25), less for a breakout that has fallen back under its pivot (at the pivot all of
  it is kept; 8% or more below, 40%). No pattern in the year: 0.
- **Price trend (20%)** — above a rising 30-week average 70, sideways 40, below a falling one 10; plus up to 30 for
  nearness to the 52-week high (at the high 30; 25% below, none).
- **Relative strength (25%)** — the relative-strength line against the Nifty 500 (the ChartPattern skill's): its change
  over 26 weeks (−25% → 0, 0 → 50, +25% → 100; weight 60) and how far it stands below its own 52-week high (within 2%
  → 100, 25% below → 0; weight 40).
- **Volume (20%)** — the last 3 weeks against the 10 before, as the ChartPattern skill reads them with the price
  (buying 100 · heavier with the price flat 65 · selling drying up 65 · quiet 55 · about the same 50 · rising on
  lighter volume 40 · selling 0; weight 40); volume on up days ÷ down days over 50 sessions (0.5 → 0, 1 → 50, 2 → 100;
  weight 30); up weeks less down weeks on 1.5x+ volume over 13 weeks (−2 → 0, 0 → 50, +2 → 100; weight 30).

A part that cannot be read (a stock too newly listed for a 30-week average or a relative-strength line) is left out and
the rest re-weighted.

**Overall** is the average of the two; a company with no price history has an earnings rating only. **Grades**: A+
85 and over, A 75, B+ 65, B 55, C 40, D 25, E below.

Each company's page gives its rating part by part, every measure with what was measured and its score. The report's
first section adds the count of each grade (overall, earnings, chart — and how the earnings qualifiers and the
qualifying patterns are graded), the highest rated companies, and the companies rated A or better on earnings that do
not pass every rule, with each rule they fail and what was measured; every table of companies carries the rating.

## The two closer looks

Sections 3 and 4 of the report take what one skill finds and read it with the other (`scripts/focus.py`, from the
records; nothing is judged again).

**The stocks breaking out — and their earnings (section 3).** A company is in it when the ChartPattern skill shows a
breakout in the last 21 sessions — that skill's own `RECENT_BREAKOUT_SESSIONS`, the span its report calls a recent
breakout; a breakout of the last 5 sessions is *breaking out now* (this skill's `BREAKING_OUT_SESSIONS`, one week). Where
the month holds several — one base read as several patterns, or two bases — the company is listed once, under the one
that passes most core rules, then the newest. For each, the EarningsGrowth skill's record is set beside
the breakout: the verdict; the latest quarter's EPS, sales and margin; the last quarters' growth; the 3-year rate and
ROE; and every core rule that fails, by a short name the section's first table explains (*EPS growth*, *one-offs*,
*operating profit*, *margin*, *profit vs sales*, *sales growth*, *deceleration*, *industry group*, *EPS each year*,
*3-year growth*, *ROE*). That table also sets the breaking-out stocks against all companies: the share whose earnings
qualify, the share with a strong latest quarter, and the share failing each rule. The breakouts that pass every core
chart rule or miss by one, and those on earnings that qualify or miss by one, are written out — each failing rule with
what the EarningsGrowth skill measured, and the earnings known on the day of the breakout (`results.view`, so nothing
announced later); every other breakout has its row in the table.

**The stocks whose earnings qualify — their charts (section 4).** Every company whose earnings pass every core rule,
and after them those that pass all but one (with the rule and what was measured). Those nearest a breakout come first:
breaking out now; then a base forming, the nearest to its pivot first; then a breakout earlier in the month; then the
rest by distance from the 52-week high. Each is written out in five lines, all from the ChartPattern skill's record:

- *where the price is* — the last close against the 52-week high and the 10- and 30-week averages, the trend, the
  six-month change in the relative-strength line;
- *the base forming* — that skill's own sentence for the pattern (stage, pivot, distance), its start, depth and low,
  and each core rule it fails with what was measured; other readings of the same weeks are named;
- *breakouts* — the year's, each base once, the newest with its volume against normal (enough, or short of the 40% a
  breakout needs), the best and the last close against the pivot, and §11's extension; whether one is happening now;
- *volume* — `connect.volume_trend`, the ChartPattern skill's measures taken on the last day: normal volume (the
  average of the last 50 sessions); the last 3 weeks against the 10 before them, week by week with the price's move
  (that skill's own sentence); the last 10 sessions against the 50 before them (*rising* at 1.25x — Skill —
  *drying up* at that skill's 0.75x); the volume of up days against down days over the 50 sessions; the up weeks and
  the down weeks on 1.5x+ the 10-week average over the last 13 weeks; and, inside the base, that skill's dry-up,
  accumulation and heavy-selling rules as measured;
- *what a breakout will take* — a close above the pivot (how far above the last close; within 5% is *near the
  pivot*, that skill's `NEAR_PIVOT`); on at least 1.4 times normal volume, given as a number of shares ("volume should
  be at least 40-50% above normal"; a major breakout 200%+ above); and the core rules the base fails as it stands, so
  that a breakout would or would not qualify. Normal volume moves each day, so the number is today's. With no base
  forming the line says so: the stock has either broken out already or has nothing to break out of yet. The Nifty
  500's phase today closes the line.

## Counting: one base, once

The ChartPattern skill can read the same weeks as several patterns — a cup with handle and a double bottom that break
out the same day. For its own report that is right: each pattern is judged by its own rules. For counting what
followed breakouts it would count one event several times. `studies.events` therefore takes a company's breakouts
within 5 sessions of each other as one breakout, and its patterns still forming as one base, each represented by the
pattern that passes most core rules (a qualifying one if there is one). In the present run 5,539 patterns that broke
out are 3,940 breakouts.

## The chart

`scripts/figure.py`, seven panels on one weekly axis:

| Panel | Shows |
|---|---|
| results | a square at the week each quarter's results could first be traded on, with the quarter and its EPS growth: blue — EPS up 25%+ on sales up 20%+; grey — less; red — a loss; hollow — date estimated. A dotted line runs down from each through every panel |
| price | the ChartPattern skill's own panel: weekly bars, the 10- and 30-week averages, the leading pattern drawn on it (base, handle, pivot, breakout) |
| patterns | every pattern of the year that skill judged: the base as a line, the breakout as a triangle; dark blue if it passes every core rule, grey if not |
| volume | weekly volume and its 10-week average (the ChartPattern skill's) |
| growth | EPS growth and sales growth on a year earlier as steps: each moves to the new figure the week the results came out, so the line shows what was known at any week. A dashed line marks the 25% minimum |
| EPS | the quarter's EPS, a bar at the week it was announced |
| market | Nifty 50, Midcap 150, Smallcap 250 and the stock against the Nifty 500 (the ChartPattern skill's) |

The weeks the Nifty 500 was in a correction are shaded in every panel. One measure per panel — no panel has two
scales. The growth panel is clipped at +300% and −100% so that one extreme quarter does not flatten the rest; a value
beyond is written at the edge. The two growth colours were checked as a pair for separation under colour-blindness
(`evals/palette.txt`); every growth figure is also in the page's table.

## How it is tested

Three layers, as in the other two skills.

**Tests** — `scripts/test_skill.py`, 90 offline tests:

- *the loader*: each skill keeps its own `config`, `data`, `rules`; nesting and leaving restore what was there;
- *first tradable session*: 13:26 → that day; 15:29:59 → that day; 15:30:00 and 17:11 → the next; a Saturday → Monday;
  a day without a time → the session after; before the first bar; after the last;
- *reaction*: a made-up price and index where every figure is known by hand;
- *timeline*: quarters placed on their sessions; a missing date estimated at the company's usual gap; no date at all →
  the 45- and 60-day deadlines; a filing dated after the day examined is not used;
- *the earnings as known*: on the EarningsGrowth skill's own made-up company — after 5 quarters the view is Sep 2024's
  growth, after 13 it equals that skill's rules on the whole company; two quarters of deceleration appear only once
  the second is known; earnings without sales;
- *pattern and earnings*: a result announced after the breakout is not in the earnings read at the breakout and is the
  "next" result; 5 sessions after results is *on the results*, 6 is not; a pattern still forming is never on the
  results; an estimated date marks the link;
- *states, grades, trend*: each at its threshold (70%, 40%, 25%; one rule short; 21 sessions; the average judged
  against 25 sessions earlier, not 5);
- *studies*: one base counted once; estimated dates left out; the 20% and 8% marks at their edges; chance; the next
  quarter;
- *result dates*: each of the four routes, a postponed meeting, a resubmission, a newspaper copy, another quarter's
  filing, a filing 150 days late, a meeting nearer the next quarter;
- *the two closer looks*: a breakout 21 sessions ago is recent, one 31 ago is not; several in the month → the one
  passing most rules, then the newest; 5 sessions is *now*, 6 is not; the order of the earnings qualifiers; the volume
  measures on made-up bars where every figure is known by hand (a busy week 1.8 times its ten weeks counts, and would
  not at 2x; a busy week outside the 13 does not); what a breakout will take at 5.00% and 5.01% from the pivot, with
  and without failing rules, already broken out, and with nothing to break out of; the earnings in words;
- *kinds, cycle, P/E*: the P/E with 13, 9, 4 and 3 quarters known, with a one-off in a known quarter, on a loss and
  after a late split; the change since the market's low from a session, a weekend and a day before the stock's first;
  breakouts by kind with an estimated date left out; the breakouts that rose 20%+ by kind; breakouts by the P/E they
  began from, and a company's earliest breakout taken for the expansion; a cyclical in an uptrend, above a pivot, and
  below one; the order of the compressed-P/E list;
- *ratings*: a score at each point of a line, between points and beyond the ends; each grade at its edge; a company
  exactly on every minimum (73.3, B+), the same with sales at 19.7% (a tenth of a point less) and with sales flat
  (seven less), and one at the top of every measure (100); a turnaround, a loss, a lender without a margin, each state
  of the trend, each count of rising years, a stale result; a qualifying pattern (100), 12 of 14 core rules, a
  breakout 4% and 20% under its pivot; each part of the trend, relative strength and volume; a new listing with only
  the pattern to rate;
- *end to end*: three real companies run through `analyse.py`; the patterns equal the ChartPattern skill's own, the
  earnings the EarningsGrowth skill's; no pattern is read against a later result; the page and chart are written; and
  the evaluation's checks fail on a record tampered with in each way they guard against.

**Mutation check** — `evals/mutate.py` changes each number and each rule in turn (240 changes: every setting, the close
of the market, the truncation to known quarters, each state's threshold, the de-duplication, the dating routes, which
stocks are breaking out, each volume measure, each edge of what a breakout will take, the P/E as it stood on a day,
the change since the market's low, each count by kind and by P/E, what a rally is, every point and weight of the
ratings and each of their special cases, the evaluation's own comparisons) in a copy of the scripts and runs the tests. A test fails on every change.

**Evaluation** — `scripts/verify.py` on the real run, writing `TECHNICAL_ANALYSIS_EVAL.md`:

| | Check | Present run |
|---|---|---|
| T1 | a record, a page and a non-blank chart for every company | 1,254 of 1,254 |
| T2 | the patterns equal the ChartPattern skill's last scan (pattern, stage, pivot, dates, verdict, rules failed) | 7,094 patterns, none differ |
| T3 | the earnings verdicts equal the EarningsGrowth skill's last scan | 1,254 companies, none differ |
| T4 | each dated result falls 1–120 days after its quarter's end, and in order; the two dating routes agree | 0 out of range, 0 out of order; 99.3% the same day |
| T5 | no pattern is read against a result not yet announced — re-worked from the announcement times by separate code | 7,094 patterns, none |
| T6 | the earnings as known today equal the EarningsGrowth record | 1,254 companies, none differ |
| T7 | each price reaction re-worked from the bars and the index | 11,511 results, none differ |
| T8 | the report's counts and `_technical.csv` equal a recount of the records | agree |
| T9 | sections 3 and 4 list exactly the companies with a breakout in the last 21 sessions, and those whose earnings qualify or miss by one rule (recounted without the report's code); normal volume and the volume a breakout needs re-worked from the price files | 324 breaking out, 27 qualify, 77 one rule short; 1,254 volumes, none differ |
| T10 | the P/E on every pattern's day re-worked by separate code (that day's close ÷ the four quarters whose results could be traded on by then, exceptional items out), and each stock's change since the market's low re-worked from the bars | 7,094 patterns and 1,109 stocks, none differ |
| T11 | every rating added up again from its parts and its parts from their measures; each grade against its score; the EPS, sales, 3-year rate, return on equity, pattern, relative strength and 3-week volume scores worked again from the record by separate code; the report's count of each grade | 1,254 companies rated, none differ |

## Worked example

**TD Power Systems** (`companies/TDPOWERSYS.md`), prices to 8 December 2026.

*The two verdicts.* The EarningsGrowth skill: September 2026 EPS +104.1% on sales +86.1%, EPS +35.1% a year over 3
years, ROE 24.7% — qualifies, every core rule passes. The ChartPattern skill: four patterns in the year, none passing
every core rule; the nearest is a base on top of base that broke out on 16 April 2026 and fails one (a clear uptrend
before the base). So the company sits in *a pattern one core rule short × earnings qualify* — section 2.4 of the
report, "earnings qualify; the chart does not (yet)".

*A result and the price.* The December 2025 quarter (EPS +25.0%, sales +26.6%) was published at 16:30 on 29 January
2026 — after the close, so 30 January is the first session. That day the stock rose 8.0% more than the Nifty 500 on
6.4 times its normal volume.

*A breakout on the results.* The ChartPattern skill finds a flat base from 22 December 2025 to 2 February 2026 that
broke out on 3 February — 3 sessions after those results: **a breakout on the results**. The earnings known at the
breakout are the December quarter's, +25.0% — the document's minimum, not its 40% or 70%. The March 2026 results that
followed (+35.9%) and June's (+72.5%) were not known then and are not used to judge that breakout; they appear as what
came next. The best close since stands 115% above that pivot.

*The latest pattern.* A double bottom broke out on 11 September 2026, 22 sessions after the June results (EPS +72.5%,
a drastic increase by §9's measure) — but the base is 0.8 months long and not tight, and fails five core rules. The
September results (+104.1%) came 42 sessions later.

*Trend against trend.* The price is above its rising 30-week average; the latest quarter is strong, with sales and
earnings growth both higher in each of the last three quarters (*hold on*): **price and earnings both rising**.

On the chart all of this is one picture: the squares along the top are the nine results; the dotted line from
"Dec '25" meets the price just before the February breakout triangle in the patterns strip; the blue EPS-growth step
climbs from +25% to +104% under the advance.

## What it does not do

- It does not forecast, and its studies are not a backtest: they count what followed the breakouts of one year in one
  market, with the earnings known at the time.
- It does not re-run the annual earnings rules in time (the figures as first published are not on file); only the
  quarterly rules are read as of each day, on today's figures.
- It does not date results NSE's feeds do not carry; those are estimated and kept out of every day-dependent measure.
- "Years in business" (§12) is approximated by years since the NSE listing.
- The two rules *Earnings growth* states that cannot be measured from reported results (looking ahead 2–3 quarters,
  "maintainer" managements) stay unmeasured, as in that skill.
