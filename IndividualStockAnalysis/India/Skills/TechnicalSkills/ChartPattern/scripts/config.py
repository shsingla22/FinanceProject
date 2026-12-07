"""
config.py — every number the chart-pattern rules use, in one place, each
beside the sentence of the source document it comes from
(`Common_chart_patterns.docx`). A number the document does not give is
marked SKILL: it is this skill's own reading of a qualitative rule, and the
report says so wherever it is used.
"""

# ------------------------------------------------------------ the window
ANALYSIS_DAYS = 365          # "run the skill on the last year": a base whose handle forms within the last year
SESSIONS_PER_WEEK = 5
SESSIONS_PER_MONTH = 21

# ------------------------------------------- general rules for strong price patterns
PRIOR_UPTREND_MIN = 0.30     # "Look for at least 30% increase in prior uptrend."
PRIOR_LOOKBACK = 252         # SKILL: the uptrend is measured from the lowest low of the year before the left peak
PRIOR_LOOKBACK_MIN = 63      # SKILL: with under three months of history before the peak the rule cannot be judged
PEAK_NEAR_HIGH = 0.10        # SKILL: "clear and definite" — the left peak is within 10% of the highest high of the year before it
                             #        (a lower high under an earlier top is a base in a downtrend, not after an uptrend) …
PRIOR_MA_WEEKS = 30          # SKILL: … and the 30-week average is rising into the left peak
PRIOR_MA_RISE_WEEKS = 10     #        (higher than ten weeks earlier)
TIGHT_REL = 0.60             # SKILL: "small price variation from high to low of a week" — a week whose range is at most
                             #        60% of the stock's median weekly range of the year before the base
TIGHT_MIN_WEEKS = 2          # SKILL: at least two such weeks in the last six weeks of the base
TIGHT_LAST_WEEKS = 6
DRYUP_RATIO = 0.75           # SKILL: "volume dry-ups near the lows" — volume at most 75% of normal
ACCUM_VOL = 1.50             # SKILL: "big volume increases" — a week's volume at least 1.5x its 10-week average

# --------------------------------------------------------------- cup with handle
CUP_DEPTH_MIN = 0.12         # "The usual correction from the top to bottom varies from 12-15% range …"
CUP_DEPTH_USUAL_MAX = 0.33   # "… to upwards of 33%."
CUP_DEPTH_MAX = 0.50         # "Deep 50% cuts generally don't work."
MARKET_MULT = 2.5            # "The stock downturn that exceeds 2.5 times the average market decline are too wide and loose."
BASE_MONTHS = (3.0, 6.0)     # "The base length or bottom can be 3-6 months."
BASE_MONTHS_TOLERANCE = 0.25 # SKILL: a quarter of a month either side, for calendar rounding
ROUND_LOWER_PART = 1 / 3     # SKILL: "rounded rather than narrow V" — the cup spends at least 40% of its weeks in its lower
ROUND_MIN_SHARE = 0.40       #        third, and at least three weeks (a straight V spends a third of its time there; a U with
ROUND_MIN_WEEKS = 3          #        a month-long bottom over half)

# ------------------------------------------------------------------ the handle
HANDLE_MIN_SESSIONS = 5      # "Generally takes more than 1 or 2 weeks to form …"
HANDLE_MAX_SESSIONS = 30     # "… Can take up to 6 weeks also."
HANDLE_UPPER_HALF = 0.50     # "Form in the upper half of the base structure."
HANDLE_MA_WEEKS = 10         # "Form above the 10 week moving average line."
HANDLE_MAX_DROP = 0.12       # "Price drop in a handle should be contained within 10-12% …"
HANDLE_MAX_DROP_BIG = 0.15   # SKILL: "… unless stock forms a very big cup" — 15% when the cup is 33% deep or more,
BIG_CUP_DEPTH = 0.33         #        or longer than six months
SHAKEOUT_UNDERCUT = 0.005    # SKILL: "has a downward shakeout" — the handle's low undercuts its first days' low by 0.5%+

# ------------------------------------------------------ pivot and breakout
PIVOT_BELOW_PEAK = (0.05, 0.10)  # "Pivot points usually happen 5-10% below stock's previous peak."
BREAKOUT_VOL_MIN = 0.40      # "Volume should be at least 40-50% above normal."
BREAKOUT_VOL_MAJOR = 2.00    # "Major breakouts volume up 200%, 500%, 1000%."
NORMAL_VOL_SESSIONS = 50     # SKILL: "normal" volume = the average of the 50 sessions before

# ------------------------------------------------------ detection (SKILL)
LIP_WINDOW = 15              # a left peak is the highest high within three weeks either side
DETECT_MIN_DEPTH = 0.10      # a decline smaller than this is not looked at as a cup at all (the rules then judge 12%)
RIGHT_SIDE_NEAR = 0.12       # the right side is back when within 12% of the left peak (pivots are "usually 5-10% below"
                             # it — the rule then judges where it formed) and in the upper half of the base
RIGHT_SIDE_OVER = 0.03       # the right side running 3%+ above the left peak with no handle: a cup without a handle
MAX_CUP_SESSIONS = 260       # a cup is not followed beyond a year
HANDLE_TRACK_MAX = 60        # a handle is not followed beyond twelve weeks
RECENT_BREAKOUT_SESSIONS = 21  # a breakout in the last month is "recent"
NEAR_PIVOT = 0.05            # a forming handle within 5% of its pivot is "near the pivot"
