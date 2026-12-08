# WAKEFIT — Wakefit Innovations Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹142.12 is 5.4% above the last close ₹134.88.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/WAKEFIT.png)

**The market around it.** It ranks 869 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -29.9%, Nifty 500 +2.2%, Nifty Microcap 250 +11.8%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹134.88 | ₹224.00 | ₹111.40 | 39.8% | ₹135.56 | ₹133.40 | 268,129 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹142.12 | 2026-11-12 | ₹142.12 |
| low −8% | 2026-11-13 | ₹131.41 |
| Pivot | 2026-11-12 | ₹142.12 |
| Last close | 2026-12-07 | ₹134.88 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 36.6% under the year's high ₹224.00 (2026-02-12) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.6% from ₹111.40 (2026-06-08) to ₹142.12 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 5 (range ≤ 6.0%; the stock's usual weekly range 9.9%); ranges 7.9%, 4.1%, 5.8%, 5.5%, 5.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 23.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 7.5% from the base's high ₹142.12 to its low ₹131.41 (2026-11-13) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 7.5% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-22 | Second base forming for 95 sessions; pivot ₹159.95 is 18.6% above the last close ₹134.88 | no | clear uptrend, prior uptrend |
| Ascending base | 2026-06-10 | Breakout on 2026-07-22 over the pivot ₹137.45 on volume +1515.7% vs normal; last close ₹134.88, -1.9% from the pivot | no | clear uptrend, prior uptrend, market pullbacks |
| Flat base | 2026-06-19 | Breakout on 2026-07-13 over the pivot ₹132.29 on volume -7.0% vs normal; last close ₹134.88, +2.0% from the pivot | no | clear uptrend, prior uptrend, flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
