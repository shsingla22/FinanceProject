# RAMRAT — RAM RATNA WIRES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-10-01 over the pivot ₹602.45 on volume +165.3% vs normal; last close ₹508.85, -15.5% from the pivot.** Does not qualify — fails flat length, flat depth.

![weekly chart with the general market](../charts/RAMRAT.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 810). It ranks 810 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +67.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹508.85 | ₹662.85 | ₹268.00 | 23.2% | ₹528.67 | ₹488.51 | 187,382 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹602.45 | 2026-08-28 | ₹602.45 |
| low −17% | 2026-09-16 | ₹500.10 |
| Pivot | 2026-08-28 | ₹602.45 |
| Breakout | 2026-10-01 | ₹616.55 |
| Last close | 2026-12-07 | ₹508.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 124.8% from ₹268.00 (2026-01-20) to ₹602.45 (2026-08-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 21.5%, 10.9%, 10.3%, 11.7%, 7.0%, 9.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 36.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-08-28 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.0% from the base's high ₹602.45 to its low ₹500.10 (2026-09-16) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +84.0% from the cup with handle pivot ₹327.50 (breakout 2026-03-02) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +165.3% against the 50-day average on 2026-10-01 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹616.55, +2.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-29 | Breakout on 2026-08-12 over the pivot ₹471.00 on volume +253.9% vs normal; last close ₹508.85, +8.0% from the pivot | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-06-23 | Breakout on 2026-07-29 over the pivot ₹447.40 on volume +167.9% vs normal; last close ₹508.85, +13.7% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| Flat base | 2026-06-23 | Breakout on 2026-07-29 over the pivot ₹447.40 on volume +167.9% vs normal; last close ₹508.85, +13.7% from the pivot | no | clear uptrend |
| Base on top of base | 2026-03-06 | Breakout on 2026-04-17 over the pivot ₹356.45 on volume +2814.9% vs normal; last close ₹508.85, +42.8% from the pivot | no | clear uptrend, on top |
| Flat base | 2025-10-10 | Breakout on 2026-03-06 over the pivot ₹350.00 on volume +4.4% vs normal; last close ₹508.85, +45.4% from the pivot | no | clear uptrend, flat depth, breakout volume |
| Cup with handle | 2025-12-29 | Breakout on 2026-03-05 over the pivot ₹339.25 on volume +137.4% vs normal; last close ₹508.85, +50.0% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge |
| Cup with handle | 2026-02-10 | Breakout on 2026-03-02 over the pivot ₹327.50 on volume +128.8% vs normal; last close ₹508.85, +55.4% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
