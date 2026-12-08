# NYKAA — FSN E-Commerce Ventures Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 15 sessions; pivot ₹368.85 is 1.6% above the last close ₹363.00.** Does not qualify — fails flat length.

![weekly chart with the general market](../charts/NYKAA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +37.0%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹363.00 | ₹368.85 | ₹232.00 | 1.6% | ₹350.56 | ₹326.82 | 5,646,716 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −5% | 2026-11-30 | ₹349.30 |
| base high ₹368.85 | 2026-12-03 | ₹368.85 |
| Pivot | 2026-12-03 | ₹368.85 |
| Last close | 2026-12-07 | ₹363.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.8% from ₹232.00 (2026-01-27) to ₹368.30 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 4.5%, 4.7%, 5.5%, 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 67.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 5.3% from the base's high ₹368.85 to its low ₹349.30 (2026-11-30) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 5.3% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +29.0% from the cup with handle pivot ₹285.60 (breakout 2026-06-18) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-29 | Breakout on 2026-11-13 over the pivot ₹363.40 on volume -9.5% vs normal; last close ₹363.00, -0.1% from the pivot | no | second length, market new lows, breakout volume |
| Double bottom | 2026-08-31 | Breakout on 2026-10-29 over the pivot ₹348.40 on volume +84.3% vs normal; last close ₹363.00, +4.2% from the pivot | no | depth, base length |
| Base on top of base | 2026-08-31 | Breakout on 2026-10-29 over the pivot ₹349.55 on volume +84.3% vs normal; last close ₹363.00, +3.8% from the pivot (the same base also meets the flat base rules) | no | on top |
| Flat base | 2026-08-05 | Breakout on 2026-08-31 over the pivot ₹348.00 on volume +5.4% vs normal; last close ₹363.00, +4.3% from the pivot | no | flat length, breakout volume |
| Base on top of base | 2026-07-10 | Breakout on 2026-08-03 over the pivot ₹338.00 on volume -23.5% vs normal; last close ₹363.00, +7.4% from the pivot | no | second length, market new lows, breakout volume |
| Cup with handle | 2026-02-11 | Breakout on 2026-06-18 over the pivot ₹285.60 on volume +540.5% vs normal; last close ₹363.00, +27.1% from the pivot | no | upper half, above 10wk, no wedge |
| Ascending base | 2026-01-05 | Breakout on 2026-06-18 over the pivot ₹285.60 on volume +540.5% vs normal; last close ₹363.00, +27.1% from the pivot (the same base also meets the flat base rules) | no | three pullbacks |
| Base on top of base | 2025-11-17 | Breakout on 2026-02-06 over the pivot ₹273.22 on volume +969.8% vs normal; last close ₹363.00, +32.9% from the pivot (the same base also meets the flat base rules) | no | on top |
| Base on top of base | 2026-01-05 | Breakout on 2026-02-06 over the pivot ₹272.95 on volume +969.8% vs normal; last close ₹363.00, +33.0% from the pivot | no | on top |
| Double bottom | 2025-11-18 | Breakout on 2025-12-26 over the pivot ₹259.30 on volume -59.2% vs normal; last close ₹363.00, +40.0% from the pivot | no | depth, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
