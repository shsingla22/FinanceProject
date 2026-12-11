"""Every number the EarningsGrowth skill uses, with where it comes from.

DOCUMENT — the number is in *Earnings growth* and is used as written.
SKILL    — the document states the rule in words only; the number is this skill's reading of it.
"""

# ---------------------------------------------------------------- 1. quarterly earnings per share and sales

EPS_MIN_GROWTH = 0.25          # DOCUMENT: "Minimum growth should be between 25%-50%" — the latest quarter's EPS vs the
                               #           same quarter of the last year
EPS_BIG_GROWTH = 0.40          # DOCUMENT: "40% to 400% or more is the earnings per share increase when the stocks show
                               #           the biggest moves"
EPS_WINNER_GROWTH = 0.70       # DOCUMENT: "three out of 4 showed more than 70% earnings increase in the latest quarter
                               #           before they took off" (shown, and counted in the report)
RECENT_QUARTERS = 3            # DOCUMENT: "the latest quarter or the 2 before" / "accelerated for the last 3 quarters"
SALES_MIN_GROWTH = 0.20        # SKILL: "Insist on sales growth and also earnings growth" — the document gives no number;
                               #        its counter-example grew sales 5% while earnings grew 75%. 20%: sales growing
                               #        strongly, if not as fast as the 25% asked of earnings
MARGIN_DROP = 0.01             # SKILL: "Deteriorating profit margin is a red flag" — a margin lower than a year ago by
                               #        more than one percentage point (smaller moves are rounding: the source gives
                               #        OPM in whole percent and profits in whole crores)
DILUTION = 0.05                # SKILL: "If the company is diluting share holders and the earnings per share dont
                               #        increase drastically" — the share count up more than 5% from a year ago
ACCEL_MIN_STEP = 0.0           # SKILL: "a company growing at 15% suddenly starts growing at 40-50%" — the latest
                               #        quarter's growth above the average growth of the three quarters before it
DECEL_FROM = 0.40              # SKILL: "If a company was growing at 50% and suddenly reports 15% growth": a major
DECEL_TO_SHARE = 0.50          #        deceleration is growth that was 40%+ (the best of the 4 quarters before) and is
DECEL_MIN_DROP = 0.20          #        now under half of it, at least 20 points lower and under the 25% minimum (EPS_MIN_GROWTH)
DECEL_QUARTERS = 2             # DOCUMENT: "2 quarters of major earnings deceleration can be trouble … wait for 2 quarters"
GROUP_MIN_OTHERS = 1           # DOCUMENT: "If you can't find at least one other impressive stock displaying strong
                               #           earnings in the group chances are you have chosen a wrong stock"
GROUP_STRONG_GROWTH = 0.25     # SKILL: "impressive … strong earnings" — another company of the industry whose latest
                               #        quarter's EPS grew 25%+ (the document's minimum) on sales up 20%+
MIN_PROFIT_FOR_SHARES = 5.0    # SKILL: the share count is read as profit ÷ EPS only when |profit| ≥ ₹5 crore (the source
                               #        rounds profits to whole crores) — enough to see a split's 1.5x+ jump
DILUTION_MIN_PROFIT = 20.0     # SKILL: … and ≥ ₹20 crore to read a 5% change in it (rounding then moves it under 2.5%)

# ---------------------------------------------------------------- 2. annual earnings

ANNUAL_YEARS = 3               # DOCUMENT: "Look for earnings per share that have increased in each of the last 3 years"
ANNUAL_MIN_GROWTH = 0.25       # DOCUMENT: "Select stocks with 25-50% and higher annual earnings growth rate" — the
                               #           compound annual growth of EPS over the last 3 years
ANNUAL_MEDIAN_WINNER = 0.36    # DOCUMENT: "The median annual earnings growth rate of all outstanding stocks has been
                               #           around 36% at their early emerging stages" (shown)
ROE_MIN = 0.17                 # DOCUMENT: "All the really great stocks had ROE of at least 17%"
ROE_SUPERIOR = 0.25            # DOCUMENT: "the really superior situations had ROE of 25-50%"
STABILITY_MAX = 0.10           # SKILL: "Stability of the past 3 years earnings" — log EPS of the last 4 years against
                               #        its straight-line trend: mean absolute deviation at most 0.10 (about ±10%)

# ---------------------------------------------------------------- 2. the market cycle; growth, cyclical and turnaround stocks

BULL_YEARS = (2, 4)            # DOCUMENT: "Most bull markets last 2-4 years and are followed by a bear market"
BEAR_MARKET_FALL = 0.20        # SKILL: "a bear market" — the Nifty 500's closes down 20% or more from a high (the usual
                               #        convention; the document gives no number)
CORRECTION_FALL = 0.10         # SKILL: … and its falls of 10%+ are listed beside them, so a fall just short of 20% is seen
MARKET_INDEX = "Nifty 500"
LONG_INDEX_STORE = "Backtest2022to2025"   # the price store with the longer index history (from 2020), read before the main one
# DOCUMENT: "Cyclical stocks like steel, chemicals, paper, rubber, autos and machinery". SKILL: the source's own
# industry names for those six — a broad industry (all its industries), or one industry inside another broad industry.
CYCLICAL_BROAD = ("Ferrous Metals",                                    # steel
                  "Chemicals & Petrochemicals",                        # chemicals
                  "Paper, Forest & Jute Products",                     # paper
                  "Automobiles", "Auto Components", "Agricultural, Commercial & Construction Vehicles",   # autos
                  "Industrial Manufacturing")                          # machinery
CYCLICAL_INDUSTRIES = ("Iron & Steel Products",                        # steel
                       "Rubber",                                       # rubber (tyres are under Auto Components)
                       "Compressors, Pumps & Diesel Engines")          # machinery
YOUNG_CYCLES = 2               # DOCUMENT: "Young growth stocks will typically dominate for atleast 2 bull market cycles".
                               # SKILL: young = listed on NSE within 2 cycles of the longest usual bull market
                               #        (2 × 4 = 8 years); the listing date stands in for the company's age
# ---------------------------------------------------------------- 2. weeding out the losers

SLOW_FROM = 0.25               # DOCUMENT: "YoY annual growth of 30% if drops to 10-15% that is a red flag". SKILL: the
SLOW_TO_SHARE = 0.50           #        earlier rate (EPS compounded over the two years before the latest) was a growth
                               #        stock's 25%+ (ANNUAL_MIN_GROWTH), and the latest year's growth is half of it or
                               #        less (30% → 15%) and under that 25%
WEED_OUT_SHARE = 0.80          # DOCUMENT: "Insisting on 3 years of earnings growth will help weed out 80% of the stocks" (shown)

# ---------------------------------------------------------------- 2. P/E — shown, never a rule

PE_BEGIN = (25, 50)            # DOCUMENT: "Beginning P/Es of most biggest winners ranged from 25-50"
PE_EXPANDED = (60, 115)        # DOCUMENT: "and P/E expansion varied from 60-115"
PE_QUARTERS = 4                # SKILL: P/E = the last close ÷ the EPS of the last four quarters
PE_GROUP_MIN = 3               # SKILL: "the stock in an industry group with the lowest P/E" — named where at least 3
                               #        companies of the industry have a P/E

# ---------------------------------------------------------------- data

SPLIT_RATIO_MIN = 1.5          # SKILL: a share count up 1.5x or more between two quarters, with a split or bonus of
                               #        about that ratio in between (the price store's corporate actions), is a quarter
                               #        the source did not restate: its EPS is divided by the ratio
SPLIT_RATIO_TOL = 0.15         #        … "about": within 15% of the action's ratio
LISTING_RATIO_MIN = 1.8        # SKILL: results from before a company listed are put on the listed share count when their
                               #        share count differs from it 1.8x or more (a pre-IPO bonus is usually 2x or more,
                               #        a demerged business's shell capital far more); an IPO's fresh issue — real
                               #        dilution of those who buy — is rarely that large and is left alone
STALE_QUARTER_DAYS = 200       # SKILL: a latest quarter ending more than 200 days before the run is reported as stale
                               #        (results are due 45 days after a quarter, 60 after the year)
