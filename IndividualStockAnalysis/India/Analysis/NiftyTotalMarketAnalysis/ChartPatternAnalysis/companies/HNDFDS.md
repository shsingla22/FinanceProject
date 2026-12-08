# HNDFDS — HINDUSTAN FOODS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹590.00 is 7.0% above the last close ₹551.60.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/HNDFDS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 692). Its size segment is the Nifty Microcap 250. Over the last year: the stock +4.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹551.60 | ₹677.75 | ₹442.00 | 18.6% | ₹553.74 | ₹568.62 | 62,974 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −11% | 2026-11-18 | ₹527.00 |
| base high ₹590.00 | 2026-12-01 | ₹590.00 |
| Pivot | 2026-12-01 | ₹590.00 |
| Last close | 2026-12-07 | ₹551.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.1% under the year's high ₹677.75 (2026-08-19) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 33.3% from ₹442.00 (2026-01-30) to ₹589.00 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.6%); ranges 11.7%, 3.7%, 5.9%, 5.9%, 6.6%, 2.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 73.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.7% from the base's high ₹590.00 to its low ₹527.00 (2026-11-18) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +10.0% from the cup with handle pivot ₹535.30 (breakout 2026-05-06) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-15 | Breakout on 2026-08-12 over the pivot ₹595.00 on volume +42.8% vs normal; last close ₹551.60, -7.3% from the pivot | no | clear uptrend, prior uptrend, market new lows |
| Base on top of base | 2026-05-06 | Breakout on 2026-06-15 over the pivot ₹553.45 on volume +144.2% vs normal; last close ₹551.60, -0.3% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2025-11-24 | Breakout on 2026-05-06 over the pivot ₹535.30 on volume +189.6% vs normal; last close ₹551.60, +3.0% from the pivot | no | clear uptrend, vs market, rounded, handle length, upper half, above 10wk, no wedge, handle drop |
| Flat base | 2026-02-12 | Breakout on 2026-05-06 over the pivot ₹535.30 on volume +189.6% vs normal; last close ₹551.60, +3.0% from the pivot | no | clear uptrend, prior uptrend |
| Base on top of base | 2026-04-15 | Breakout on 2026-05-06 over the pivot ₹533.00 on volume +189.6% vs normal; last close ₹551.60, +3.5% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-02-12 | Breakout on 2026-04-15 over the pivot ₹516.50 on volume +45.5% vs normal; last close ₹551.60, +6.8% from the pivot | no | clear uptrend, prior uptrend, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
