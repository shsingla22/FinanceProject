# SANOFICONR — Sanofi Consumer Healthcare India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 27 sessions; pivot ₹3,771.90 is 3.5% above the last close ₹3,643.30.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/SANOFICONR.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -21.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,643.30 | ₹5,255.00 | ₹3,168.20 | 30.7% | ₹3,513.02 | ₹4,123.25 | 28,723 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹3,771.90 | 2026-10-29 | ₹3,771.90 |
| low −12% | 2026-10-30 | ₹3,313.20 |
| Pivot | 2026-10-29 | ₹3,771.90 |
| Last close | 2026-12-07 | ₹3,643.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.2% under the year's high ₹5,255.00 (2026-05-14) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.1% from ₹3,168.20 (2026-10-26) to ₹3,771.90 (2026-10-29) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 5.3%, 6.9%, 6.0%, 5.8%, 10.4%, 2.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 24.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-27); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 27 sessions (5.4 weeks) from 2026-10-29 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 12.2% from the base's high ₹3,771.90 to its low ₹3,313.20 (2026-10-30) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +3.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -23.9% from the cup with handle pivot ₹4,955.60 (breakout 2026-05-14) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-29 | Breakout on 2026-12-03 over the pivot ₹3,643.50 on volume -39.9% vs normal; last close ₹3,643.30, -0.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume |
| Cup with handle | 2025-11-14 | Breakout on 2026-05-14 over the pivot ₹4,955.60 on volume -4.4% vs normal; last close ₹3,643.30, -26.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, breakout volume |
| Double bottom | 2025-08-05 | Breakout on 2026-05-14 over the pivot ₹4,955.60 on volume -4.4% vs normal; last close ₹3,643.30, -26.5% from the pivot — since fallen below the base's last low | no | vs market, base length, upper half, breakout volume |
| Base on top of base | 2026-02-26 | Breakout on 2026-05-14 over the pivot ₹4,955.60 on volume -4.4% vs normal; last close ₹3,643.30, -26.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume |
| Double bottom | 2026-02-03 | Breakout on 2026-02-26 over the pivot ₹4,399.90 on volume +26046.0% vs normal; last close ₹3,643.30, -17.2% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom |
| Flat base | 2026-02-03 | Breakout on 2026-02-26 over the pivot ₹4,433.90 on volume +26046.0% vs normal; last close ₹3,643.30, -17.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
