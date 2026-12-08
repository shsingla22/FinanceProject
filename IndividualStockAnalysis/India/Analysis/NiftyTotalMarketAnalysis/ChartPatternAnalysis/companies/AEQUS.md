# AEQUS — Aequs Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹248.80 is 5.3% above the last close ₹236.33.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/AEQUS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +56.2%, Nifty 500 +3.5%, Nifty Smallcap 250 +12.2%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹236.33 | ₹294.70 | ₹113.30 | 19.8% | ₹237.92 | ₹233.33 | 5,602,888 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹248.80 | 2026-11-13 | ₹248.80 |
| low −14% | 2026-11-25 | ₹214.74 |
| Pivot | 2026-11-13 | ₹248.80 |
| Last close | 2026-12-07 | ₹236.33 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.6% under the year's high ₹294.70 (2026-10-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 119.6% from ₹113.30 (2026-03-16) to ₹248.80 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 6.0%; the stock's usual weekly range 10.1%); ranges 10.8%, 9.9%, 6.4%, 12.2%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 86.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.7% from the base's high ₹248.80 to its low ₹214.74 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -8.3% from the double bottom pivot ₹271.21 (breakout 2026-09-29) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-09 | Breakout on 2026-09-29 over the pivot ₹271.21 on volume +230.1% vs normal; last close ₹236.33, -12.9% from the pivot | no | vs market, base length |
| High tight flag | 2026-04-27 | Breakout on 2026-06-22 over the pivot ₹225.45 on volume +307.9% vs normal; last close ₹236.33, +4.8% from the pivot (the same base also meets the high tight flag rules) | no | pole gain, flag volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
