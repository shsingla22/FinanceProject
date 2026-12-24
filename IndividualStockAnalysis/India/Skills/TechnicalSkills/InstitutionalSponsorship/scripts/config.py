"""
config.py — every number the InstitutionalSponsorship skill uses. DOCUMENT: section 17 of the document ("Institutional
Sponsorship"); SKILL: this skill's reading of it, where the document gives no figure.
"""

# ---------------------------------------------------------------- the growth investors the document names
# DOCUMENT: "Look for growth investors like Ashish Kacholia, Ajay Agarwal, Mukul Mahavir Agarwal, Dolly Khana, Vijay Kedia,
# 3P India fund (by Prashant Jain), Ashish Dhawan, Stallion Asset managers, Vanaja Sundar Iyer, Madhusudan Kela,
# Niveshaay, Carnellian etc."
GROWTH_INVESTORS = ("Ashish Kacholia", "Ajay Agarwal", "Mukul Mahavir Agarwal", "Dolly Khanna", "Vijay Kedia", "3P India Fund (Prashant Jain)",
                    "Ashish Dhawan", "Stallion Asset", "Vanaja Sundar Iyer", "Madhusudan Kela", "Niveshaay", "Carnelian")

# ---------------------------------------------------------------- the quarterly trend
# DOCUMENT: "Check the Last 12 months of institutional ownership and it should be increasing. Give a quarterly trend."
TREND_QUARTERS = 5             # SKILL: the latest quarter and the four before it: twelve months of change
RATE_TREND = {"rising": 100, "up": 70, "flat": 40, "down": 0}
FLAT = 0.005                   # SKILL: within half a point of the share of all shares is flat

# ---------------------------------------------------------------- the most recent quarter
# DOCUMENT: "Most recent quarter should show a material increase in institutional ownership … The DII and FII ownership has
# increased materially … Materially means that at least 30% above what they used to hold in the previous quarter."
MATERIAL = 0.30                # SKILL: counted in shares held, so a new issue of shares does not hide a purchase
RATE_LATEST = ((-0.05, 0), (0.0, 20), (0.10, 50), (0.30, 100))

# ---------------------------------------------------------------- the growth investors' purchases
# DOCUMENT: "look into their new purchases mostly, in which companies they have bought new stake, or increased the stake by a
# good percentage like at least 30% more than the previous one. The more number of investors the better."
RATE_INVESTOR = {"new": 100, "increased": 90, "held": 50, "reduced": 15, "exited": 0}
MORE_INVESTORS = 10            # SKILL: each further listed investor buying adds 10, to 100

# ---------------------------------------------------------------- large purchases in the daily data
# DOCUMENT: "Dont only look at year end, in the daily volume and price information try to find more than 1000 to 10,000 or
# more stock purchases, they are mostly big growth investors or funds. Try to verify this assertion before implementing."
# SKILL: the daily data gives each day's volume and number of trades, so the average size of a trade. A day whose average
# trade is LARGE_LOT× its usual size, on LARGE_VOLUME× the usual volume, is a large-lot day. The assertion is checked against
# NSE's bulk and block deals, which name the buyer: how many large-lot days had a deal by a fund or a growth investor.
DEALS_DAYS = 365
LARGE_LOT = 3.0
LARGE_VOLUME = 1.5
LOT_BASE = 63                  # SKILL: the usual: the median of the 63 sessions before
VERIFY_MIN = 0.5               # SKILL: the assertion holds if half or more of the large-lot days with a deal were funds'
RATE_BUYING = ((-1.0, 0), (0.0, 30), (0.5, 100))      # SKILL: (bought − sold) ÷ (bought + sold) by funds and growth investors

# ---------------------------------------------------------------- over-owned
# DOCUMENT: "Overownership by institutions is also a risk. Excessive ownership might translate into large potential selling
# … if the ownership is too high that usually signals a top."
OVER_PCT = 0.90                # SKILL: institutions own more than at 90% of the companies on file …
OVER_SHARE = 0.50              # … or half the shares or more: over-owned
OVER_POINTS = 20
CROWDED_PCT = 0.80             # SKILL: more than at 80%: crowded, 10 off
CROWDED_POINTS = 10

# ---------------------------------------------------------------- rights issues
# DOCUMENT: "Check for rights issue as well. The ownership of these investors might also increase through right issue."
RIGHTS_SUBJECTS = ("rights issue",)

# ---------------------------------------------------------------- the rating
WEIGHTS = (("trend", "Twelve months of institutional ownership", 25), ("latest", "The latest quarter's increase", 25),
           ("investors", "The growth investors", 25), ("buying", "Big buyers in the daily data", 15), ("new_positions", "New positions", 10))
RATE_NEW_POSITIONS = ((0, 0), (1, 60), (3, 100))       # SKILL: new named holders (funds or investors) in the latest quarter
GRADES = ((85, "A+"), (75, "A"), (65, "B+"), (55, "B"), (40, "C"), (25, "D"), (0, "E"))
VERIFY_SAMPLE = 120            # SKILL: the assertion is checked on a fixed random sample of the universe …
VERIFY_SEED = 17               # … drawn with this seed (assertion.py)
