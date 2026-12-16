"""Every number the NewSkill uses, with where it comes from.

DOCUMENT — it is in *New* (the document the skill is built from) and is used as written.
REQUEST  — it was asked for when the skill was commissioned.
SKILL    — the document states the point in words only; the number is this skill's reading of it.

The document gives no numbers of its own to judge a company by: it says what to look for. So nearly every number
below is the skill's, and is set out here in one place to be changed.
"""

WINDOW_DAYS = 730              # REQUEST: "using last 2 years of their available data"

# ---------------------------------------------------------------- what the reading model is given
READ_DAYS = 400                # REQUEST: "go through the company filing for last 1 year … club them with the earning calls and
                               #          presentations" — a year and a month, so that four quarterly calls fall inside
CALLS_READ = 5                 # SKILL: the calls of the year, whole (four quarters, and a fifth when one falls just inside)
CALL_CHARS = 140_000           # SKILL: … each up to 140,000 characters (the longest ordinary call; an all-day meet is cut)
PRESENTATIONS_READ = 2         # SKILL: the two latest presentations (a presentation repeats most of the one before)
PRESENTATION_CHARS = 60_000
REPORT_CHARS = 220_000         # SKILL: with no call and no presentation, the opening of the latest annual report
FILINGS_LISTED = 320           # SKILL: the year's filings that are not housekeeping, the newest 320
LETTER_CHARS = 1_400           # SKILL: the opening of a letter on new business
FILINGS_CHARS = 90_000         # SKILL: … letters are opened, the most telling subjects first, until 90,000 characters
PACK_CHARS = 560_000           # SKILL: the whole pack stays under about 150,000 tokens

# ---------------------------------------------------------------- 1. something new
# DOCUMENT: "It takes something new to produce a startling advance in the price of a stock": a new product that sells
# rapidly; a new management; new industry conditions. "More than 95% of successful growth stocks … fell into the above
# 3 categories" — one of the three is enough, so the best of the three counts most.
NEW_WEIGHTS = (0.60, 0.25, 0.15)   # SKILL: the best of the three parts, the second and the third

# ---- 1a. new business and products: what the reading model found, graded by tables
# The model reads the documents and says, for each new thing, how large it can become against the company's sales,
# how far along it is, and how new it is to the company (reader.py). The score is these three, multiplied.
# DOCUMENT: "If a mammoth older company creates a new product it might not help the stock as the new product's
# contribution to the overall sales might be less" — which is why size is judged against the company's own sales.
POTENTIAL = {"over_25": 100,       # SKILL: the share of the company's sales it can reach in about three years
             "10_to_25": 80,
             "5_to_10": 55,
             "2_to_5": 35,
             "under_2": 15,
             "unclear": 25}        # … nothing in the documents to size it by: counted as small, not as nothing
STAGE = {"significant": 1.00,      # SKILL: already a meaningful part of sales
         "scaling": 1.00,          # growing fast and visible in the numbers — "a new product that sells rapidly"
         "launched": 0.85,         # selling, still small
         "first_orders": 0.80,     # first customers, an order book, little revenue yet
         "developing": 0.65,       # investing, building, awaiting approvals
         "announced": 0.50}        # stated intent only
NEWNESS = {"new_to_company": 1.00,  # SKILL: a business, market or technology the company was not in
           "adjacent": 0.90,        # an extension next to what it does
           "more_of_the_same": 0.50}   # more capacity or volume of the same thing
ITEM_WEIGHTS = (1.00, 0.30, 0.15)  # SKILL: the company's best new thing in full, its second and third in part (capped at 100)
ITEMS_SHOWN = 8                    # the new things set out in full on a company's page
BIG_ORDER = 0.05                   # SKILL: an order is marked large at 5% of the last four quarters' sales

# ---- 1b. a new management: the ManagementChange skill's findings
# DOCUMENT: "a new management that brings new vigor, ideas."
RATE_MANAGEMENT = {"control": 100,          # SKILL: a new controlling owner (that skill's "change of control")
                   "chief_outside": 100,    # a new chief executive from outside: another company, the group, a government posting
                   "chief_inside": 80,      # a new chief executive from inside the company or the promoter family
                   "co_promoter": 70,       # a new promoter beside one who stays
                   "family": 60,            # a hand-over inside the promoter family
                   "promoter_exit": 50,     # a promoter leaving with nobody arriving
                   "cfo": 25,               # a new chief financial officer
                   # … and, for the companies that skill does not follow, what this skill's own reading of filings finds:
                   "chief": 100,            # an appointment to the chief's seat after someone else left it
                   "owner": 70,             # an open offer for the company's shares
                   "chief_unconfirmed": 50,   # an appointment to the seat with nobody seen leaving it
                   "chairman": 40}          # a new non-executive chairman
OUTSIDE = ("external", "group company", "government appointee")     # that skill's words for where a chief came from
SEAT_SUBJECTS = ("Appointment", "Resignation", "Cessation", "Retirement", "Demise", "Change in Management",
                 "Change in Director(s)", "Outcome of Board Meeting", "Press Release", "Updates", "General Updates")
                               # NSE's subjects whose headline, and whose letter when it was read, is searched for a
                               # move of a top seat (the reading of filings, for companies outside that skill)
OFFER_SUBJECTS = ("Public Announcement-Open Offer", "Open Offer")
SEVERAL_MDS = 4                # SKILL: where 4 or more people took or left a plain "Managing Director" seat in the window the
                               #        company has several managing directors under a chairman or chief executive (LIC, SBI):
                               #        none of them is the chief, and those moves are left out
SUCCESSION_DAYS = 365          # SKILL: the outgoing chief leaves within a year either side of the appointment

# ---- 1c. new industry conditions: what the reading model found
# DOCUMENT: "New industry conditions such as supply shortages, price increases, introduction of a revolutionary
# technology."
TAILWIND = {"strong": 100, "moderate": 60, "weak": 30}    # SKILL: the strongest condition working FOR the company
HEADWIND_FACTOR = 0.60         # SKILL: … counted at 60% when a condition at least as strong works against it
INDUSTRY_MIN = 3               # SKILL: an industry's breadth is read from at least 3 other companies that were read
BREADTH_STRENGTHS = ("strong", "moderate")   # SKILL: a peer "has a tailwind" when one of its conditions is at least moderate
RATE_BREADTH = ((0.0, 0), (0.25, 50), (0.50, 100))        # SKILL: share of the industry's other companies with a tailwind
CONDITION_WEIGHTS = (0.60, 0.40)   # SKILL: the company's own conditions, the breadth across its industry

# ---------------------------------------------------------------- 2. a newer company
# DOCUMENT: "Newer companies". SKILL: by years since the shares were listed — 8 years is the Earnings growth
# document's "young" (two bull-and-bear cycles of the market).
RATE_NEWER = ((2, 100), (8, 60), (15, 0))
HISTORY_EDGE_DAYS = 10         # SKILL: NSE's listing date is not always when the shares first traded (a company long on BSE
                               #        lists on NSE years later). Where the price history on file starts before the listing
                               #        date, the first day of prices is used; where it starts within 10 days of the day the
                               #        history itself begins (January 2020), the shares are older than the history: not newer

# ---------------------------------------------------------------- 3. new highs off properly formed chart bases
# DOCUMENT: "New Highs Off properly formed chart bases." The bases and their rules are the ChartPattern skill's.
BREAKOUT_SESSIONS = 40         # SKILL: a breakout of the last 8 weeks is "new"
NEAR_HIGH = 0.05               # SKILL: a close within 5% of the 52-week high is at a new high
RATE_HIGH = {"breakout": 100,          # a recent breakout from a base that passes every core rule, holding, at a new high
             "breakout_flawed": 60,    # … from a base that fails a core rule — scaled by the share of rules it passes
             "forming": 70,            # a base that passes every core rule, still forming
             "forming_flawed": 35,     # … a base that fails a core rule, still forming, within reach of its pivot
             "extended": 45,           # an older breakout still holding above its pivot, at a new high
             "high_no_base": 25,       # at a new high with no base under it
             "none": 0}
NOT_AT_HIGH = 0.70             # SKILL: a recent breakout that is not at a new high (a double bottom breaks out under the
                               #        old high) counts 70% of one that is
PIVOT_REACH = 0.10             # SKILL: a forming base counts while the close is within 10% under its pivot
FLAWED_POWER = 2               # SKILL: a flawed base's share of rules passed is squared (as the TechnicalAnalysis rating does)

# ---------------------------------------------------------------- the rating
WEIGHTS = (("new", "Something new", 55), ("high", "New high off a proper base", 30), ("newer", "Newer company", 15))
GRADES = ((85, "A+"), (75, "A"), (65, "B+"), (55, "B"), (40, "C"), (25, "D"), (0, "E"))     # SKILL: score at or above → grade
TOP = 50                       # REQUEST: "a list of the top 50 companies which rate the best"
THEME_MIN = 3                  # SKILL: a theme across companies is listed when 3 or more companies share it
