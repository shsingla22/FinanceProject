# ARTEMISMED — ARTEMIS MED SERVICE LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-07-29 over the pivot ₹295.00 on volume +1303.6% vs normal; last close ₹338.60, +14.8% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/ARTEMISMED.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 787). It ranks 787 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +21.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹338.60 | ₹378.80 | ₹203.35 | 10.6% | ₹317.07 | ₹304.49 | 683,759 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹295.00 | 2026-05-26 | ₹295.00 |
| low −14% | 2026-06-11 | ₹253.20 |
| Pivot | 2026-05-26 | ₹295.00 |
| Breakout | 2026-07-29 | ₹298.60 |
| Last close | 2026-12-07 | ₹338.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 0.8% under the year's high ₹297.50 (2025-11-18); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.1% from ₹203.35 (2026-03-30) to ₹295.00 (2026-05-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 7.2%, 3.6%, 8.1%, 6.2%, 4.6%, 11.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-03) traded 41.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-10, 2026-07-31); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 44 sessions (8.8 weeks) from 2026-05-26 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 14.2% from the base's high ₹295.00 to its low ₹253.20 (2026-06-11) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +3.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +1303.6% against the 50-day average on 2026-07-29 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹298.60, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-25 | Handle forming for 14 sessions; pivot ₹350.40 is 3.5% above the last close ₹338.60 | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| Cup with handle | 2026-11-17 | Handle forming for 5 sessions; pivot ₹342.15 is 1.0% above the last close ₹338.60 | no | vs market, rounded, base length, shakeout, upper half, no wedge |
| Base on top of base | 2026-08-05 | Breakout on 2026-09-07 over the pivot ₹339.30 on volume +119.6% vs normal; last close ₹338.60, -0.2% from the pivot | no | market new lows |
| Cup with handle | 2026-05-26 | Breakout on 2026-07-29 over the pivot ₹284.00 on volume +1303.6% vs normal; last close ₹338.60, +19.2% from the pivot | no | vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
