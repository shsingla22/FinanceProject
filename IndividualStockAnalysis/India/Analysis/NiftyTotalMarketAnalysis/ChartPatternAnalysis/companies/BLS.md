# BLS — BLS International Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 36 sessions; pivot ₹244.62 is 5.5% above the last close ₹231.89.** Does not qualify — fails clear uptrend, prior uptrend, flat depth.

![weekly chart with the general market](../charts/BLS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -30.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹231.89 | ₹340.40 | ₹203.15 | 31.9% | ₹222.05 | ₹239.30 | 1,157,018 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −17% | 2026-10-23 | ₹203.15 |
| base high ₹244.62 | 2026-12-04 | ₹244.62 |
| Pivot | 2026-12-04 | ₹244.62 |
| Last close | 2026-12-07 | ₹231.89 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 33.1% under the year's high ₹359.00 (2025-10-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.2% from ₹212.00 (2026-10-01) to ₹240.00 (2026-10-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 9.3%, 5.7%, 4.5%, 5.3%, 12.0%, 2.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 57.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 36 sessions (7.2 weeks) from 2026-10-15 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.0% from the base's high ₹244.62 to its low ₹203.15 (2026-10-23) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +4.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -13.3% from the double bottom pivot ₹276.80 (breakout 2026-08-14) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-15 | Breakout on 2026-12-04 over the pivot ₹232.93 on volume +605.0% vs normal; last close ₹231.89, -0.4% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-04-16 | Breakout on 2026-08-14 over the pivot ₹276.80 on volume +111.7% vs normal; last close ₹231.89, -16.2% from the pivot | no | clear uptrend, vs market, second bottom, handle length, upper half, above 10wk, handle drop |
| Flat base | 2026-06-22 | Breakout on 2026-08-14 over the pivot ₹276.80 on volume +111.7% vs normal; last close ₹231.89, -16.2% from the pivot | no | clear uptrend, prior uptrend, flat depth |
| Cup with handle | 2025-11-13 | Breakout on 2025-12-19 over the pivot ₹324.25 on volume +143.6% vs normal; last close ₹231.89, -28.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2025-11-13 | Breakout on 2025-12-19 over the pivot ₹324.25 on volume +143.6% vs normal; last close ₹231.89, -28.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
