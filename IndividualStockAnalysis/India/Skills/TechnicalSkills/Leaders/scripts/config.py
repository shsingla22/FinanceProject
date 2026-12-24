"""
config.py — every number the Leaders skill uses. DOCUMENT: section 16 of the document ("Leader stocks — buy the leader stocks
of the industry"); SKILL: this skill's reading of it, where the document gives no figure.
"""

# ---------------------------------------------------------------- relative price strength
# DOCUMENT: "The price performance of a stock relative to the market for the past 52 weeks - relative price strength. Find
# out how many percentage of stocks has the stock outperformed … A RS rating of say 70 is lagging … the RS rating of best
# performing stocks before the major runup was 87 … Dont buy stocks with relative strength in the 40s, 50s or 60s … The real
# big money is made in stocks with relative price strength of 90 or more."
RS_SESSIONS = 250              # SKILL: 52 weeks of sessions
RS_MIN_SESSIONS = 120          # SKILL: a company with less history is ranked on what it has, and said so
RATE_RS = ((60, 0), (70, 30), (80, 70), (87, 90), (90, 100))
# DOCUMENT: "If the stocks relative strength line is plotted on a chart. If it is sinking for 7 months. Or there is an
# abnormally sharp decline for 4 months or more, the stocks price behavior is highly questionable."
MONTH = 21                     # SKILL: sessions in a month
SINK_MONTHS = 7
SINK_DOWN_MONTHS = 5           # SKILL: sinking = lower than 7 months ago, and down in 5 or more of the 7 months
SHARP_MONTHS = 4
SHARP_FALL = 0.20              # SKILL: abnormally sharp = the line down 20% or more over the last 4 months
RS_LINE_POINTS = 15            # points off for each

# ---------------------------------------------------------------- the best 2 or 3 in the group
# DOCUMENT: "Buy among the best 2 or 3 stocks among the group … By strongest it doesn't mean the best brand it means: Best
# quarterly and annual earnings growth. Highest return on equity. Widest profit margin. Strongest sales growth. Most
# dynamic stock price action."
MEASURES = (("eps_growth", "Quarterly EPS growth"), ("annual_latest", "Annual EPS growth"), ("roe", "Return on equity"),
            ("opm", "Operating margin"), ("sales_growth", "Sales growth"), ("rs", "Price action (RS)"))
GROUP_MIN = 4                  # SKILL: an industry of fewer than 4 companies is judged within its broader industry
RATE_POSITION = {1: 100, 2: 90, 3: 80}
RATE_POSITION_REST = ((0.0, 60), (0.25, 60), (0.5, 30), (1.0, 10))    # SKILL: by the share of the group ahead of it
# DOCUMENT: "Avoid sympathy stocks buy new innovative leaders — stocks in the same market space as the leader stock but not
# showing the same market gains or profit gains." SKILL: the reading model judges, from the group's figures and what each
# company does, whether this one is the leader of its field or a follower in the leader's space.
RATE_VERDICT = {"leader": 100, "co_leader": 85, "follower": 30, "laggard": 0}
GROUP_SPLIT = (0.5, 0.5)       # SKILL: the figures' ranking and the model's verdict count equally
PEERS_SHOWN = 12

# ---------------------------------------------------------------- a sound base
# DOCUMENT: "Pick 80s and 90s that are in sound and proper base patterns … Make sure that it is coming out of a sound base."
RATE_BASE = {"breakout": 100, "forming": 90, "extended": 60, "breakout_flawed": 40, "forming_flawed": 30, "high_no_base": 20, "none": 0}

# ---------------------------------------------------------------- new leaders in market corrections
# DOCUMENT: "The more desirable growth stocks usually correct 1.5 to 2.5 times the general market averages … in a correction
# in a bull market the growth stocks that come down the least usually perform the best … The other one declining 3.5 or more
# times is a flashing warning signal."
MIN_CORRECTION = 0.08          # SKILL: a fall of the Nifty 500 of 8% or more is a correction
RATE_DECLINE = ((1.5, 100), (2.5, 80), (3.5, 0))      # SKILL: the stock's fall ÷ the market's
WARNING_MULTIPLE = 3.5
# DOCUMENT: "Once the general market decline is over the first stocks that bounce back to the highs are the market leaders.
# These chart breakouts continue week by week for about 13 weeks. The best usually come out in the first 3-4 weeks."
NEAR_HIGH = 0.05               # SKILL: back to within 5% of its high before the correction
RATE_BOUNCE = ((4, 100), (13, 70), (26, 30), (52, 0))  # SKILL: weeks after the market's low

# ---------------------------------------------------------------- abnormal strength on weak market days
# DOCUMENT: "The stocks that soar on a weak day, weak week or weak month of a general market should be paid attention to."
WEAK_SESSIONS = 63             # SKILL: the last three months
WEAK_DAY = -0.01               # SKILL: a weak day: the Nifty 500 down 1% or more
WEAK_WEEK = -0.02              # SKILL: a weak week: down 2% or more (shown, not scored)
RATE_WEAK = ((0.0, 0), (0.25, 60), (0.5, 100))        # SKILL: the share of weak days the stock closed higher

# ---------------------------------------------------------------- not at the bottom
# DOCUMENT: "Don't buy a stock that has fallen and is at bottom, there is usually a reason why that is the case."
BOTTOM_NEAR_LOW = 0.10         # SKILL: within 10% of its 52-week low …
BOTTOM_BELOW_HIGH = 0.25       # … and 25% or more under its 52-week high
BOTTOM_POINTS = 20

# ---------------------------------------------------------------- the rating
WEIGHTS = (("rs", "Relative price strength", 30), ("group", "Among the best 2–3 of its group", 25), ("base", "A sound base", 15),
           ("correction", "In the last correction", 20), ("weak_days", "Strength on weak days", 10))
GRADES = ((85, "A+"), (75, "A"), (65, "B+"), (55, "B"), (40, "C"), (25, "D"), (0, "E"))
