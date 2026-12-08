# SPARC — Sun Pharma Advanced Research Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 19 sessions; pivot ₹219.49 is 20.6% above the last close ₹182.05.** Does not qualify — fails clear uptrend, flat length, flat depth, sideways.

![weekly chart with the general market](../charts/SPARC.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +35.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹182.05 | ₹289.00 | ₹108.00 | 37.0% | ₹186.45 | ₹205.19 | 1,572,934 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹219.49 | 2026-11-09 | ₹219.49 |
| low −18% | 2026-12-04 | ₹179.00 |
| Pivot | 2026-11-09 | ₹219.49 |
| Last close | 2026-12-07 | ₹182.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.1% under the year's high ₹289.00 (2026-07-08) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 103.2% from ₹108.00 (2026-03-23) to ₹219.49 (2026-11-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 5 (range ≤ 6.1%; the stock's usual weekly range 10.1%); ranges 11.2%, 9.4%, 3.0%, 6.0%, 3.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 7.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-09 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 18.4% from the base's high ₹219.49 to its low ₹179.00 (2026-12-04) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -15.9% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -1.4% from the cup with handle pivot ₹222.59 (breakout 2026-06-12) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-16 | Breakout on 2026-07-06 over the pivot ₹253.17 on volume +36.9% vs normal; last close ₹182.05, -28.1% from the pivot — since fallen below the base's last low (the same base also meets the high tight flag and high tight flag rules) | no | second length, market new lows, breakout volume |
| Cup with handle | 2026-05-26 | Breakout on 2026-06-12 over the pivot ₹222.59 on volume +17.5% vs normal; last close ₹182.05, -18.2% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume |
| Base on top of base | 2026-05-08 | Breakout on 2026-05-22 over the pivot ₹189.45 on volume +739.7% vs normal; last close ₹182.05, -3.9% from the pivot | no | clear uptrend, second length, market new lows |
| Base on top of base | 2026-04-09 | Breakout on 2026-05-07 over the pivot ₹163.20 on volume +228.5% vs normal; last close ₹182.05, +11.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, second length, market new lows |
| Cup with handle | 2026-02-03 | Breakout on 2026-04-08 over the pivot ₹133.70 on volume +82.0% vs normal; last close ₹182.05, +36.2% from the pivot | no | clear uptrend, rounded, base length, shakeout, upper half, above 10wk, no wedge, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
