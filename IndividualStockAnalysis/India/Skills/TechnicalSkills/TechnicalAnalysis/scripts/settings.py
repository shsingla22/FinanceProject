"""Every number the TechnicalAnalysis skill adds, with where it comes from.

The patterns and their rules are the ChartPattern skill's (its config.py); the earnings rules are the EarningsGrowth
skill's (its config.py). This file holds only what is needed to lay the one over the other.

DOCUMENT — the number is in *Common chart patterns* or *Earnings growth* and is used as written.
SKILL    — the documents state the link in words only; the number is this skill's reading of it.
"""

# ---------------------------------------------------------------- the one time frame and window

SHOW_WEEKS = 116               # SKILL: every panel of the chart is weekly and shows the same 116 weeks (2¼ years) —
                               #        the price store's history, and the window in which the nine quarters with a
                               #        year-earlier quarter on file (13 quarters are kept) were announced
MARKET_CLOSE = "15:30:00"      # NSE's close: results published before it can move that day's price; later, the next day's

# ---------------------------------------------------------------- a result and the price

NORMAL_VOL_SESSIONS = 50       # the day's volume against the 50-session average before it (the ChartPattern skill's "normal")
BEFORE_SESSIONS = 20           # the month into the results
AFTER_SESSIONS = (20, 60)      # the month and the quarter after them
RESULT_LAG_QUARTER = 45        # results are due 45 days after a quarter and 60 after the financial year (SEBI's listing
RESULT_LAG_YEAR = 60           # regulations): a quarter with no announcement on file is placed there, marked *estimated*

# ---------------------------------------------------------------- a pattern and the earnings

ON_RESULTS_SESSIONS = 5        # SKILL: a breakout "on the results" — within a week (5 sessions) of their announcement
DRASTIC_EPS = "EPS_BIG_GROWTH" # SKILL: §9 "the drastic increase in earnings is one of the indicators of such a change
                               #        from loose to tight patterns" — the EarningsGrowth skill's 40% ("40% to 400% or
                               #        more … when the stocks show the biggest moves"), or a loss turned into a profit
BREAKOUT_GAIN = 0.20           # the ChartPattern report's own marks for what followed a breakout: 20%+ above the pivot
BREAKOUT_LOSS = -0.08          # at some point, 8%+ below it at some point

# ---------------------------------------------------------------- the price trend (as the ChartPattern skill reads the market's)

MA_SESSIONS = 150              # the 30-week average …
SLOPE_SESSIONS = 25            # … against its value five weeks earlier: above it and rising = uptrend; below and falling = downtrend

# ---------------------------------------------------------------- the report

SMALL_SAMPLE = 20              # a row of a study with fewer cases than this is marked as too few to read much into

# Breakouts of one stock within this many sessions of each other are one breakout seen as several patterns (a cup and a
# flat base over the same weeks): the studies count it once, by the pattern that passes most core rules.
SAME_BREAKOUT_SESSIONS = 5

# ---------------------------------------------------------------- volume now (for "what a breakout will take")

VOLUME_RECENT = 10             # SKILL: the last two weeks' average daily volume …
VOLUME_BEFORE = 50             # … against the 50 sessions before them (the ChartPattern skill's "normal" span)
VOLUME_WEEKS = 13              # SKILL: up weeks and down weeks on big volume (that skill's 1.5x the 10-week average) over the last quarter
VOLUME_RISING = 1.25           # SKILL: volume is "rising" when the last two weeks average 25%+ over the sessions before (and "drying up" at the
                               #        ChartPattern skill's own 75%); up days carry "more" volume than down days at the same 25%
BREAKING_OUT_SESSIONS = 5      # SKILL: a breakout within the last week of sessions is "breaking out now"; the ChartPattern skill's
                               #        own RECENT_BREAKOUT_SESSIONS (a month) is "broken out recently"

# ---------------------------------------------------------------- ratings
# A rating is a score from 0 to 100 and a grade. Pass and fail stay the two skills' own; the rating says how far a
# company is from each rule, so that sales up 19.7% against a 20% rule counts for nearly as much as 20%.
# Each measure is read off a line through the points below (value → score), flat beyond the ends. DOCUMENT: the value
# is a figure of the two documents; SKILL: this skill's.

GRADES = ((85, "A+"), (75, "A"), (65, "B+"), (55, "B"), (40, "C"), (25, "D"), (0, "E"))     # SKILL: score at or above → grade

# ---- earnings: six parts (weights add to 100)
RATE_EARNINGS = (("growth", "Latest quarter's growth", 30), ("quality", "Quality of the earnings", 15), ("trend", "Trend of quarterly growth", 15),
                 ("annual", "Annual record", 25), ("roe", "Return on equity", 10), ("group", "Industry group", 5))
RATE_EPS = ((0.0, 0), (0.25, 60), (0.40, 80), (0.70, 100))      # DOCUMENT: 25% the minimum, 40% where the biggest moves begin, 70% three of four winners
RATE_SALES = ((0.0, 0), (0.20, 70), (0.40, 100))                # SKILL: 20% is the EarningsGrowth skill's reading of "insist on sales growth"
RATE_TURNAROUND = 80                                            # SKILL: a loss turned to profit — no rate; counted as growth at 40%
RATE_OPERATING = ((-0.20, 0), (0.0, 60), (0.25, 100))           # SKILL: the rule asks only that operating profit is higher than a year ago
RATE_MARGIN = ((-0.05, 0), (-0.01, 60), (0.0, 75), (0.03, 100))  # SKILL: change in the operating margin; the rule fails beyond 1 point down
RATE_PAT_SALES = ((-0.20, 0), (0.0, 70), (0.20, 100))           # SKILL: profit growth less sales growth; the rule asks for 0 or more
RATE_PAT_TURNAROUND = 85
RATE_DILUTION = ((0.05, 60), (0.25, 0))                         # SKILL: the share count up over 5% without a drastic rise in EPS
RATE_TREND = {"two": 0, "one": 35, "none": 65, "accelerating": 85, "hold": 100}   # SKILL: deceleration (two quarters, one), neither, accelerating, "hold on"
RATE_YEARS_UP = (0, 25, 55, 100)                                # SKILL: EPS higher in 0, 1, 2, 3 of the last 3 years (the rule asks for 3)
RATE_ANNUAL = ((0.0, 0), (0.25, 65), (0.36, 85), (0.50, 100))   # DOCUMENT: 25% the minimum, 36% the winners' median, 50% the top of "25-50%"
RATE_ANNUAL_TURNAROUND = 75
RATE_SLOWING = ((0.0, 0), (0.25, 60))                           # SKILL: the latest year's growth, where the growth-slowing rule fails
RATE_STABILITY = ((0.10, 100), (0.40, 0))                       # SKILL: deviation of log EPS from its trend; the rule passes at 0.10
RATE_ROE = ((0.0, 0), (0.17, 65), (0.25, 85), (0.50, 100))      # DOCUMENT: 17% the minimum, 25-50% the superior situations
RATE_GROUP = ((0, 0), (1, 75), (3, 100))                        # DOCUMENT: "at least one other" strong company in the industry
RATE_STALE = 0.5                                                # SKILL: results out of date: the earnings rating is halved

# ---- chart: four parts (weights add to 100). The pattern stays pass or fail; the rating reads how near it is, the
# price trend, the relative strength and the volume.
RATE_CHART = (("pattern", "Pattern", 35), ("trend", "Price trend", 20), ("rs", "Relative strength", 25), ("volume", "Volume", 20))
RATE_PATTERN_POWER = 2                                          # SKILL: the share of core rules passed, squared (1 of 14 failed: 86; 7 of 14: 25)
RATE_FAILED_BREAKOUT = ((-0.08, 0.4), (0.0, 1.0))               # SKILL: a breakout back under its pivot keeps this share of the pattern's score
RATE_TREND_PRICE = {"uptrend": 70, "sideways": 40, "downtrend": 10}   # SKILL: … plus up to 30 for nearness to the 52-week high
RATE_NEAR_HIGH = ((0.0, 30), (0.25, 0))
RATE_RS_CHANGE = ((-0.25, 0), (0.0, 50), (0.25, 100))           # SKILL: the RS line's change over 26 weeks
RATE_RS_HIGH = ((0.02, 100), (0.25, 0))                         # SKILL: the RS line below its 52-week high (within 2%: at the high, as §11 reads it)
RATE_VOLUME_3W = {"buying — heavier volume as the price rises": 100, "heavier volume with the price flat": 65,
                  "selling drying up — lighter volume as the price falls": 65, "quiet — lighter volume with the price flat": 55,
                  "volume about the same as before": 50, "rising on lighter volume": 40,
                  "selling — heavier volume as the price falls": 0}      # SKILL: the ChartPattern skill's reading of the last 3 weeks
RATE_UP_DOWN = ((0.5, 0), (1.0, 50), (2.0, 100))                # SKILL: volume on up days ÷ volume on down days, 50 sessions
RATE_ACCUMULATION = ((-2, 0), (0, 50), (2, 100))                # SKILL: up weeks less down weeks on 1.5x+ volume, 13 weeks
