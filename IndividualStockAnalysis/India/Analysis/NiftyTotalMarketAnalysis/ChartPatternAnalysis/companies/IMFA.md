# IMFA — Indian Metals & Ferro Alloys Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹1,176.90 is 18.4% above the last close ₹993.70.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth, sideways.

![weekly chart with the general market](../charts/IMFA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -28.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹993.70 | ₹1,679.90 | ₹980.00 | 40.8% | ₹1,078.71 | ₹1,268.95 | 93,696 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,176.90 | 2026-11-04 | ₹1,176.90 |
| low −17% | 2026-11-30 | ₹980.00 |
| Pivot | 2026-11-04 | ₹1,176.90 |
| Last close | 2026-12-07 | ₹993.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.9% under the year's high ₹1,679.90 (2026-04-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 12.0% from ₹1,051.10 (2026-10-26) to ₹1,176.90 (2026-11-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 5.6%; the stock's usual weekly range 9.3%); ranges 8.6%, 4.5%, 9.7%, 5.2%, 4.1%, 1.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 15.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-04 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.7% from the base's high ₹1,176.90 to its low ₹980.00 (2026-11-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -16.0% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-01-05 | Breakout on 2026-04-16 over the pivot ₹1,477.70 on volume +824.5% vs normal; last close ₹993.70, -32.8% from the pivot — since fallen below the base's last low | no | vs market, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
