# MANORAMA — Manorama Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹2,161.00 is 18.0% above the last close ₹1,831.00.** Does not qualify — fails flat length, flat depth.

![weekly chart with the general market](../charts/MANORAMA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +36.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,831.00 | ₹2,161.00 | ₹1,060.60 | 15.3% | ₹1,885.91 | ₹1,758.35 | 156,825 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,161.00 | 2026-11-12 | ₹2,161.00 |
| low −19% | 2026-12-07 | ₹1,746.00 |
| Pivot | 2026-11-12 | ₹2,161.00 |
| Last close | 2026-12-07 | ₹1,831.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 103.8% from ₹1,060.60 (2026-01-22) to ₹2,161.00 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 12.1%, 6.8%, 3.6%, 8.7%, 5.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 29.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 19.2% from the base's high ₹2,161.00 to its low ₹1,746.00 (2026-12-07) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +31.6% from the cup with handle pivot ₹1,641.70 (breakout 2026-07-27) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-17 | Breakout on 2026-09-08 over the pivot ₹2,043.00 on volume +16.0% vs normal; last close ₹1,831.00, -10.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, breakout volume |
| Double bottom | 2026-08-17 | Breakout on 2026-09-04 over the pivot ₹1,988.70 on volume +1.3% vs normal; last close ₹1,831.00, -7.9% from the pivot | no | vs market, base length, second bottom, breakout volume |
| Cup with handle | 2026-05-05 | Breakout on 2026-08-14 over the pivot ₹1,706.90 on volume +4493.8% vs normal; last close ₹1,831.00, +7.3% from the pivot | no | clear uptrend, vs market, rounded, shakeout |
| Base on top of base | 2026-07-27 | Breakout on 2026-08-14 over the pivot ₹1,706.90 on volume +4493.8% vs normal; last close ₹1,831.00, +7.3% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows |
| Cup with handle | 2026-07-01 | Breakout on 2026-07-27 over the pivot ₹1,641.70 on volume +71.3% vs normal; last close ₹1,831.00, +11.5% from the pivot | no | depth, vs market, rounded, base length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
