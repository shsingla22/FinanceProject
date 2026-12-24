"""
config.py — every number the SupplyDemand skill uses. DOCUMENT: the document's own words (section 15, "Supply and demand —
big volume demand at key points"); SKILL: this skill's reading of them, where the document gives no figure.
"""

# ---------------------------------------------------------------- evaluating supply and demand: the daily volume
# DOCUMENT: "Best way is to watch daily volumes. Daily stock volume + percentage up or down as compared to the daily
# average volume of the last 3 months."
AVG_SESSIONS = 63              # SKILL: three months of sessions
DAILY_SHOWN = 15               # SKILL: the last sessions set out day by day on the page
LOOKBACK = 50                  # SKILL: the sessions the up- and down-day volumes are weighed over (ten weeks)
MOVE = 0.005                   # SKILL: a day counts as up or down when the close moves 0.5% or more
# DOCUMENT: "In most cases when stock rise in price you must see volume rising indicating buying by institutions."
RATE_UPDOWN = ((0.7, 0), (1.0, 50), (1.5, 100))      # SKILL: volume on up days ÷ volume on down days
RATE_RALLY = ((0.8, 0), (1.0, 40), (1.3, 100))       # SKILL: an up day's volume ÷ the 3-month average, on average
# DOCUMENT: "When stock pulls back in price at some point of time the volume should dry up indicating no more selling."
PULLBACK_WINDOW = 40           # SKILL: the latest pullback is looked for in the last 40 sessions
PULLBACK_MIN = 0.03            # SKILL: … a fall of 3% or more from a closing high …
PULLBACK_SESSIONS = 3          # SKILL: … over at least 3 sessions
RATE_DRYUP = ((0.7, 100), (1.0, 60), (1.3, 0))       # SKILL: the pullback's average volume ÷ the 3-month average
# DOCUMENT: "When a stock breaks out of price consolidation the trading volume should jump 40% or 50% above normal."
BREAKOUT_SESSIONS = 40         # SKILL: a breakout of the ChartPattern skill within the last 8 weeks is weighed
RATE_BREAKOUT = ((1.0, 0), (1.4, 80), (1.5, 100))    # DOCUMENT: 40% above normal is the floor, 50% the mark

# ---------------------------------------------------------------- big or small supply of stock
# DOCUMENT: "Hard to move a stock up which has 5 billion shares … It takes a relatively less volume to move a stock up
# with less shares … The smaller number of outstanding shares will be a better performer all other factors equal."
# SKILL: shares outstanding, ranked among the universe — the fewest score 100, the most 0.
# DOCUMENT: "But the smaller ones can come down as fast as well because of the same reason." — said on the page.

# ---------------------------------------------------------------- floating supply; management's own stake
# DOCUMENT: "You should also look at floating supply … Companies where the management owns a large percentage of stock
# are better." SKILL: the promoter group's stake and the directors' and key managers' own, together.
RATE_STAKE = ((0.0, 0), (0.10, 25), (0.25, 55), (0.50, 90), (0.65, 100))
STAKE_FALL = -0.02             # SKILL: the promoters' stake down 2 points or more over the last four quarters …
STAKE_FALL_POINTS = 10         # … takes 10 points off

# ---------------------------------------------------------------- entrepreneurial management, not caretakers
# DOCUMENT: "Pick entrepreneurial managements rather than caretakers. Large companies are often run by conservative and
# caretaker management. In most cases top management of large companies don't have significant stake."
# SKILL: the reading model judges, from the shareholders, the management and the company's own words, which kind of
# management runs the company.
RATE_MANAGEMENT = {"founder_led": 100,            # the founder runs it
                   "promoter_family_led": 85,     # the promoter family runs it, with a large stake
                   "professional_with_stake": 65,  # a professional chief who owns a meaningful stake
                   "promoter_owned_professional_run": 55,   # the promoters own a large stake, a hired chief with none runs it
                   "professional_caretaker": 25,  # a professional chief, little or no stake, a widely held company
                   "mnc_subsidiary": 30,          # run for a foreign parent
                   "government": 15}              # a public-sector company
STAKE_FOR_FALLBACK = 0.25      # SKILL: with no verified reading: promoters of 25%+ with individuals among them → family-led

# ---------------------------------------------------------------- stock splits
# DOCUMENT: "Excessive stock split might hurt. Oversized splits create more supply. 2-1 or 3-2 splits are better as
# compared to 5-1 or 10-1 splits. Unwise for a company whose stock has gone up substantially to declare a stock split at
# the end of the bull market." SKILL: bonus issues add shares the same way and count with splits.
SPLIT_YEARS = 2
OVERSIZED = 4.0                # SKILL: a split or bonus that multiplies the shares 4 times or more (5-1, 10-1) is oversized
OVERSIZED_POINTS = 10
LATE_RUN = 1.0                 # SKILL: the price had doubled or more in the year before the split …
LATE_RUN_POINTS = 10           # … takes 10 points off

# ---------------------------------------------------------------- buybacks
# DOCUMENT: "Look for companies doing buybacks. 10% buyback is considered big and good … The companies should be growth
# companies."
BUYBACK_SUBJECTS = ("buyback", "buy back", "buy-back")
BIG_BUYBACK = 0.10
GROWTH_EPS_CAGR = 0.15         # SKILL: a growth company: earnings per share up 15% a year over three years …
GROWTH_EPS_LATEST = 0.20       # … or up 20% in the latest year
BUYBACK_POINTS = {"big_growth": 10, "growth": 6, "not_growth": 2}

# ---------------------------------------------------------------- the rating
WEIGHTS = (("volume", "Daily volume at key points", 40), ("stake", "Management's own stake", 20),
           ("management", "Entrepreneurial management", 20), ("supply", "Small supply of stock", 20))
GRADES = ((85, "A+"), (75, "A"), (65, "B+"), (55, "B"), (40, "C"), (25, "D"), (0, "E"))
WINDOW_DAYS = 730
