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
