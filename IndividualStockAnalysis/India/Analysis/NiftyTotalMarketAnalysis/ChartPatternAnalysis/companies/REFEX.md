# REFEX — Refex Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹240.99 is 15.2% above the last close ₹209.24.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth, sideways.

![weekly chart with the general market](../charts/REFEX.png)

**The market around it.** It ranks 922 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -37.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹209.24 | ₹371.40 | ₹188.00 | 43.7% | ₹224.56 | ₹278.26 | 520,559 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹240.99 | 2026-11-12 | ₹240.99 |
| low −17% | 2026-11-26 | ₹200.51 |
| Pivot | 2026-11-12 | ₹240.99 |
| Last close | 2026-12-07 | ₹209.24 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 36.9% under the year's high ₹382.00 (2025-11-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 28.2% from ₹188.00 (2026-03-23) to ₹240.99 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 6.0%; the stock's usual weekly range 10.0%); ranges 6.5%, 10.5%, 8.5%, 9.9%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 24.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.8% from the base's high ₹240.99 to its low ₹200.51 (2026-11-26) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -14.0% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-27 | Breakout on 2026-06-29 over the pivot ₹352.95 on volume +36.8% vs normal; last close ₹209.24, -40.7% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, flat depth, breakout volume |
| Ascending base | 2026-03-18 | Breakout on 2026-05-15 over the pivot ₹274.70 on volume +847.9% vs normal; last close ₹209.24, -23.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
