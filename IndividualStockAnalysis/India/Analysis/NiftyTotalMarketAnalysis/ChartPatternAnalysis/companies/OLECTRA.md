# OLECTRA — Olectra Greentech Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 19 sessions; pivot ₹1,098.60 is 6.4% above the last close ₹1,032.75.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/OLECTRA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -17.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,032.75 | ₹1,556.00 | ₹866.60 | 33.6% | ₹1,013.87 | ₹1,210.70 | 381,122 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,098.60 | 2026-11-09 | ₹1,098.60 |
| low −12% | 2026-11-25 | ₹970.15 |
| Pivot | 2026-11-09 | ₹1,098.60 |
| Last close | 2026-12-07 | ₹1,032.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.5% under the year's high ₹1,557.90 (2025-11-03) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.8% from ₹866.60 (2026-03-16) to ₹1,098.60 (2026-11-09) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 7.4%, 5.4%, 6.2%, 4.9%, 6.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 76.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-09 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 11.7% from the base's high ₹1,098.60 to its low ₹970.15 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -21.1% from the cup with handle pivot ₹1,393.00 (breakout 2026-06-18) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-08 | Breakout on 2026-06-18 over the pivot ₹1,393.00 on volume +255.6% vs normal; last close ₹1,032.75, -25.9% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge |
| Saucer with handle | 2025-10-31 | Breakout on 2026-06-18 over the pivot ₹1,397.90 on volume +255.6% vs normal; last close ₹1,032.75, -26.1% from the pivot — since fallen below the base's last low | no | saucer shallow, rounded, vs market, upper half, above 10wk, no wedge, handle drop |
| Ascending base | 2026-03-10 | Breakout on 2026-06-18 over the pivot ₹1,397.90 on volume +255.6% vs normal; last close ₹1,032.75, -26.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
