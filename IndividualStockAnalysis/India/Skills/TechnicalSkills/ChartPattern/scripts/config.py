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
RECENT_VOL_WEEKS = 3         # the volume of the last 3 weeks (the one in progress included), each week and together …
RECENT_VOL_BASE_WEEKS = 10   # SKILL: … against the 10 weeks before them (the span of the skill's weekly-volume average),
                             #        as average volume a day, so that a short or unfinished week compares fairly
RECENT_VOL_HEAVY = 1.25      # SKILL: heavier — 25%+ above the earlier weeks' (lighter: at or under DRYUP_RATIO, 75%)
RECENT_PRICE_FLAT = 0.02     # SKILL: a price change within 2% over the three weeks is flat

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

# ------------------------------------------------------------ saucer with handle
SAUCER_MAX_DEPTH = 0.25      # SKILL: "stretches over a longer period of time, making the pattern shallower" — no deeper than 25%
SAUCER_MAX_MONTHS = 15.0     # SKILL: a base longer than 6¼ months is a saucer (a cup's is 3–6), followed up to 15 months

# ------------------------------------------------------------ double bottom
W_MATCH_ABOVE = 0.01         # "Second bottom … matches the first bottom …" — up to 1% above it counts as matching (SKILL)
W_UNDERCUT_MAX = 0.04        # "… or slightly undercuts it by 1-2 points" — points on a US stock; here up to 4% under (SKILL)
W_MIDDLE_BELOW_PEAK = 0.15   # "The middle of the W should stop somewhere a little below the pattern's peak price" — within 15% (SKILL)
W_MIN_LEG_SESSIONS = 10      # SKILL: the two bottoms at least two weeks apart
W_RIGHT_NEAR_MIDDLE = 0.05   # SKILL: the right side is back when within 5% of the middle of the W

# ------------------------------------------------------------ flat base
FLAT_MIN_SESSIONS = 25       # "Moves straight sideways … for at least 5 or 6 weeks"
FLAT_MAX_DEPTH = 0.15        # "It does not correct more than 10% or 15%."
FLAT_USUAL_DEPTH = 0.10
FLAT_PRIOR_ADVANCE = 0.20    # "after the stock has advanced 20% or more off a cup with handle, saucer with handle or double bottom"
FLAT_PRIOR_SESSIONS = 130    # SKILL: that earlier breakout within the six months before
FLAT_MAX_SESSIONS = 130      # SKILL: a flat base is followed up to six months

# ------------------------------------------------------------ high tight flag
HTF_POLE_MIN = 1.00          # "moving 100%-120% in a very short period of time"
HTF_POLE_WEEKS = (4, 8)      # "(4-8 weeks)"
HTF_FLAG_MAX_DEPTH = 0.25    # "It then corrects sideways no more than 10%-25% …"
HTF_FLAG_WEEKS = (3, 5)      # "… usually in 3, 4, 5 weeks"
HTF_TIGHT_CLOSES = 0.10      # SKILL: "tight closes at the flag" — the flag's weekly closes within 10% of one another

# ------------------------------------------------------------ base on top of base
BOB_ADVANCE_MAX = 0.20       # "unable to increase the normal 20-30%" — it advanced less than 20% off the first base
BOB_ON_TOP = 0.10            # SKILL: "just on top of its previous base" — the second base's low no more than 10% under the first pivot
BOB_MIN_SESSIONS = 20        # SKILL: a second consolidation of at least four weeks
BOB_MAX_SESSIONS = 130
BOB_MARKET_LOWS = 2          # SKILL: "the general market averages keep making new lows" — two or more new three-month lows
BOB_LEADER_GAP = 0.05        # SKILL: "first to emerge to new highs" — at the breakout the Nifty 500 is still 5%+ under its high

# ------------------------------------------------------------ ascending base
ASC_PULLBACK = (0.10, 0.20)  # "Three 10%-20% pullbacks"
ASC_ZIGZAG = 0.08            # SKILL: a swing of 8% or more makes a high or a low (finds the pullbacks)
ASC_WEEKS = (9, 18)          # SKILL: the examples are 11- and 13-week bases
ASC_MARKET_DOWN = 0.02       # SKILL: "each pull back occurs due to the general market declining" — the Nifty 500 fell 2%+ in it

# ============================================================ sections 9–12 of the updated document, laid over every pattern
# (overlay.py) — the seven patterns' own rules above are unchanged

# ---------------------------------------------- 9. wide and loose structures are failure prone
WIDE_LOOSE_DEPTH = 0.40      # "… declining 40% from the top is too excessive" …
WIDE_LOOSE_MONTHS = 6.0      # "… taking 6 months to form second bottom" — both together: declining too much AND taking too long
RS_INDEX = "Nifty 500"       # SKILL: the relative strength line is the stock's close divided by the Nifty 500's
RS_RECOVERY_FALL = 0.15      # SKILL: "the RS improvement period should be proportional to the declining RS period" — judged when
RS_NEAR_HIGH = 0.05          #        the RS line fell 15%+ from its 52-week high and is still more than 5% under it; then it must
                             #        have been improving at least as many weeks as it was declining ("3 months … not enough to
                             #        offset the decline of 7 months")
RS_IMPROVING_WEEKS = 6       # SKILL: "improving relative price strength should be looked for" — the RS line higher than six weeks before

# ---------------------------------------------- 10. detecting faulty patterns and base structures
MIN_CONSOLIDATION_WEEKS = 7  # "the most reliable patterns must have 7-8 weeks of price consolidation" — except …
FLAT_MIN_WEEKS = 5           # "… flat bases of five or six weeks …"
BOX_WEEKS = (4, 7)           # "… and square box of 4-7 weeks" (and high tight flags, "tough to interpret")
BOX_MAX_DEPTH = 0.15         # SKILL: a square box is a 4–7 week base no deeper than a flat base (15%)
HEAVY_SELL_VOL = 2.0         # SKILL: "heavy selling volume in base is a red flag" — a down week on twice its 10-week average volume …
HEAVY_SELL_WEEKS = 2         #        … two or more of them, outnumbering the up weeks on such volume
BOTTOM_ZONE = 0.25           # SKILL: "3 bottoms is a red flag" — on weekly bars, a bottom is a week trading in the lowest quarter of
BOTTOM_RALLY = 0.50          #        the base; the next counts only after a week closes back above the base's midpoint …
BOTTOM_MIN_WEEKS = 3         #        … and at least three weeks after the one before
HS_SHOULDERS_MATCH = 0.05    # SKILL: "head and shoulders is a weaker pattern" — three lows, the middle lowest, the outer two within 5%
HS_HEAD_BELOW = 0.03         #        of each other and 3%+ above the middle one
HS_SWING = 0.05              #        (swing lows found with a 5% zigzag); the head is the base's low and each shoulder at
HS_MIN_WEEKS = 2             #        least two weeks from it

# ---------------------------------------------- 11. use relative price strength correctly
RS_OUTPERFORM_SESSIONS = 126 # SKILL: "stocks performing better than the general market" — over the six months to the pivot
EXTENDED = 0.20              # SKILL: "time to sell is when the stock … is extended materially from its base and is showing high RS"
                             #        — 20%+ above the pivot with the RS line at a 52-week high

# ---------------------------------------------- 12. newer stocks
NEW_ISSUE_YEARS = 15         # "Track all the new issues that have emerged in the last 10-15 years."
YOUNG_YEARS = (5, 10)        # "Young growth stocks tend to enjoy fastest earnings between 5-10 years in business" (read as years listed)
BOUNCE_FROM_LOW = 0.25       # SKILL: "… retreat to new price lows in the bear market … keep an eye on them when they bounce back" —
                             #        a 52-week low made while the Nifty 500 was in a correction, and the close now 25%+ above it and
                             #        above a rising 10-week average
BOUNCE_PRIOR_FALL = 0.15     # SKILL: "retreat to new price lows" — the low comes after a fall of 15%+ from the high before it
BOUNCE_MIN_HISTORY = 20      # SKILL: … and 20+ sessions after listing (a listing day's low is not a retreat to new lows)
