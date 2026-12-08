# IDEA — Vodafone Idea Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹13.15 is 9.3% above the last close ₹12.03.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/IDEA.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +21.1%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹12.03 | ₹15.79 | ₹8.13 | 23.8% | ₹12.18 | ₹13.43 | 368,191,329 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹13.15 | 2026-11-12 | ₹13.15 |
| low −13% | 2026-11-30 | ₹11.50 |
| Pivot | 2026-11-12 | ₹13.15 |
| Last close | 2026-12-07 | ₹12.03 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.7% under the year's high ₹15.79 (2026-09-09) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 61.7% from ₹8.13 (2026-04-02) to ₹13.15 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 5.4%, 7.2%, 5.8%, 6.4%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 26.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 12.5% from the base's high ₹13.15 to its low ₹11.50 (2026-11-30) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -8.1% from the cup with handle pivot ₹14.31 (breakout 2026-08-25) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-15 | Breakout on 2026-09-07 over the pivot ₹15.37 on volume +74.0% vs normal; last close ₹12.03, -21.7% from the pivot — since fallen below the base's last low | no | flat depth |
| Cup with handle | 2026-06-15 | Breakout on 2026-08-25 over the pivot ₹14.31 on volume +298.6% vs normal; last close ₹12.03, -15.9% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half |
| Flat base | 2025-11-14 | Breakout on 2025-12-11 over the pivot ₹11.08 on volume +25.7% vs normal; last close ₹12.03, +8.6% from the pivot | no | flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
