# NAZARA — Nazara Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 15 sessions; pivot ₹435.25 is 10.8% above the last close ₹392.85.** Does not qualify — fails flat length, sideways.

![weekly chart with the general market](../charts/NAZARA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +61.1%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹392.85 | ₹435.25 | ₹215.70 | 9.7% | ₹400.04 | ₹352.65 | 1,508,144 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹435.25 | 2026-11-16 | ₹435.25 |
| low −14% | 2026-11-25 | ₹372.55 |
| Pivot | 2026-11-16 | ₹435.25 |
| Last close | 2026-12-07 | ₹392.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 101.8% from ₹215.70 (2026-03-23) to ₹435.25 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 5.8%, 11.8%, 4.7%, 3.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 20.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.4% from the base's high ₹435.25 to its low ₹372.55 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -10.8% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +47.4% from the double bottom pivot ₹295.20 (breakout 2026-05-15) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-28 | Breakout on 2026-09-29 over the pivot ₹384.50 on volume +3.4% vs normal; last close ₹392.85, +2.2% from the pivot | no | breakout volume |
| Saucer with handle | 2025-08-13 | Breakout on 2026-08-28 over the pivot ₹365.00 on volume +223.1% vs normal; last close ₹392.85, +7.6% from the pivot | no | saucer shallow, rounded, vs market, no wedge |
| Base on top of base | 2026-08-04 | Breakout on 2026-08-28 over the pivot ₹365.00 on volume +223.1% vs normal; last close ₹392.85, +7.6% from the pivot | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-05-15 | Breakout on 2026-07-31 over the pivot ₹315.00 on volume +865.8% vs normal; last close ₹392.85, +24.7% from the pivot | no | clear uptrend, vs market, rounded, base length |
| Base on top of base | 2026-05-15 | Breakout on 2026-07-31 over the pivot ₹315.00 on volume +865.8% vs normal; last close ₹392.85, +24.7% from the pivot (the same base also meets the flat base rules) | no | on top, market new lows |
| Double bottom | 2025-08-13 | Breakout on 2026-05-15 over the pivot ₹295.20 on volume +3093.7% vs normal; last close ₹392.85, +33.1% from the pivot | no | vs market, base length, middle |
| Base on top of base | 2026-04-17 | Breakout on 2026-05-15 over the pivot ₹279.39 on volume +3093.7% vs normal; last close ₹392.85, +40.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Flat base | 2026-03-18 | Breakout on 2026-04-16 over the pivot ₹260.00 on volume +48.0% vs normal; last close ₹392.85, +51.1% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
