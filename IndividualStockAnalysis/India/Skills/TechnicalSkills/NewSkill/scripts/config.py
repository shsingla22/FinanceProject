"""Every number the NewSkill uses, with where it comes from.

DOCUMENT — it is in *New* (the document the skill is built from) and is used as written.
REQUEST  — it was asked for when the skill was commissioned.
SKILL    — the document states the point in words only; the number is this skill's reading of it.

The document gives no numbers of its own to judge a company by: it says what to look for. So nearly every number
below is the skill's, and is set out here in one place to be changed.
"""

WINDOW_DAYS = 730              # REQUEST: "using last 2 years of their available data"
TALK_DAYS = 400                # SKILL: what a company says now — its calls, presentations and report of the last year
                               #        (a year and a month, so that four quarterly calls fall inside)

# ---------------------------------------------------------------- 1. something new
# DOCUMENT: "It takes something new to produce a startling advance in the price of a stock": a new product that sells
# rapidly; a new management; new industry conditions. "More than 95% of successful growth stocks … fell into the above
# 3 categories" — one of the three is enough, so the best of the three counts most.
NEW_WEIGHTS = (0.60, 0.25, 0.15)   # SKILL: the best of the three parts, the second and the third

# ---- 1a. a new product that sells rapidly
LAUNCH_SUBJECTS = ("Product launch", "Adoption of new line(s) of business")     # NSE's own subjects for a filing
LAUNCH_TITLES = ("Press Release", "Press Release (Revised)", "Updates", "General Updates")   # … read by their title
RATE_LAUNCHES = ((0, 0), (1, 45), (3, 75), (6, 100))      # SKILL: launches told to the exchange in the 2 years → score
# SKILL: how much a company speaks of new products: sentences in a document, averaged over the last year's documents
# of the kind. Each line runs from none through the middle company to the few that speak of little else.
RATE_TALK = {"transcript": ((0, 0), (1, 30), (3, 55), (6, 80), (12, 100)),       # the middle call has 1, one in ten has 6
             "presentation": ((0, 0), (1, 40), (3, 80), (6, 100)),               # a presentation is shorter: one in ten has 3
             "report": ((0, 0), (4, 30), (10, 55), (18, 80), (36, 100))}         # the middle report has 4, one in ten has 18
TALK_KINDS = ("transcript", "presentation", "report")      # read in this order: the first kind on file is used
# DOCUMENT: "a new product that sells rapidly". SKILL: the latest quarter's sales against a year earlier scale the
# evidence — 25% is the growth the Earnings growth document asks of a quarter's earnings, 40% its "biggest moves".
SELLS = ((0.0, 0.30), (0.10, 0.50), (0.25, 0.85), (0.40, 1.00))
SELLS_UNKNOWN = 0.50           # SKILL: no year-on-year sales figure on file
# DOCUMENT: "If a mammoth older company creates a new product it might not help the stock as the new product's
# contribution to the overall sales might be less."
MAMMOTH_RANK = 100             # SKILL: "mammoth" — among the 100 largest of the universe by market value
OLDER_YEARS = 15               # SKILL: "older" — listed more than 15 years ago
MAMMOTH_FACTOR = 0.50          # SKILL: … its new-product score is halved
SHARE_SHOWN = 5                # the sentences shown that say what new products add to sales (never scored: a figure
                               # in a sentence cannot be tied to the right product by a pattern)

# ---- 1b. a new management
# DOCUMENT: "a new management that brings new vigor, ideas."
RATE_MANAGEMENT = {"chief": 100,        # SKILL: a new chief executive (MD, CEO, chairman & MD, executive chairman) who
                                        #        took over from someone else, or a new owner in control
                   "chief_unconfirmed": 50,   # … an appointment to the chief's seat with nobody seen leaving it: a new
                                        #        post, or the same person under a new title — the filings do not say
                   "owner": 70,         # … an open offer for the company's shares: control, or a large stake, changing hands
                   "chairman": 40,      # … a new non-executive chairman
                   "cfo": 25}           # … a new chief financial officer
SEAT_SUBJECTS = ("Appointment", "Resignation", "Cessation", "Retirement", "Demise", "Change in Management",
                 "Change in Director(s)", "Outcome of Board Meeting", "Press Release", "Updates", "General Updates")
                               # NSE's subjects whose headline, and whose letter when it was read, is searched for a
                               # move of a top seat
OFFER_SUBJECTS = ("Public Announcement-Open Offer", "Open Offer")
SEVERAL_MDS = 4                # SKILL: where 4 or more people took or left a plain "Managing Director" seat in the window the
                               #        company has several managing directors under a chairman or chief executive (LIC, SBI):
                               #        none of them is the chief, and those moves are left out
SUCCESSION_DAYS = 365          # SKILL: the outgoing chief leaves within a year either side of the appointment

# ---- 1c. new industry conditions
# DOCUMENT: "New industry conditions such as supply shortages, price increases, introduction of a revolutionary
# technology."
CONDITIONS = ("shortage", "price", "technology")
CONDITION_SENTENCES = 2        # SKILL: a document "speaks of" a condition when 2 or more of its sentences do (one sentence
                               #        on prices is in most calls; a condition that matters is returned to)
RATE_CONDITION = ((0, 0), (1, 25), (2, 50), (3, 75), (4, 100))   # SKILL: of the last year's calls (else presentations),
                               #        those that speak of it — a condition spoken of in every quarter's call scores in full
RATE_CONDITION_REPORT = ((0, 0), (2, 25), (4, 50), (8, 75), (15, 100))   # SKILL: with only an annual report to read, the
                               #        sentences in it on the condition (one report in ten has 2 on prices, three in a hundred 4)
MARGIN_DROP_FACTOR = 0.50      # SKILL: a shortage or a price rise that helps a company shows in its margin; with the
                               #        operating margin lower than a year ago the company's own statements count half
MARGIN_TOLERANCE = 1.0         # SKILL: … lower by more than one point (margins are on file in whole percent)
INDUSTRY_MIN = 3               # SKILL: an industry's breadth is read from at least 3 other companies with documents
SAYS_SO = 50                   # SKILL: a peer "says so" when its own score on the condition is 50 or more: 2 of its calls
                               #        speak of it, or 4 sentences of its annual report
RATE_BREADTH = ((0.0, 0), (0.25, 50), (0.50, 100))        # SKILL: share of the industry's other companies that say so
CONDITION_WEIGHTS = (0.60, 0.40)   # SKILL: the company's own statements, the breadth across its industry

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
QUOTES = 6                     # sentences printed for each kind of evidence on a company's page
