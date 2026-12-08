# PNB — Punjab National Bank

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-01-14 over the pivot ₹128.24 on volume +125.5% vs normal; last close ₹151.80, +18.4% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/PNB.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +21.1%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹151.80 | ₹156.49 | ₹98.50 | 3.0% | ₹134.76 | ₹118.94 | 29,027,321 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −10% | 2025-12-09 | ₹115.13 |
| base high ₹128.24 | 2026-01-05 | ₹128.24 |
| Pivot | 2026-01-05 | ₹128.24 |
| Breakout | 2026-01-14 | ₹128.68 |
| Last close | 2026-12-07 | ₹151.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 49.5% from ₹85.46 (2025-03-04) to ₹127.80 (2025-12-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 5.9%); ranges 5.6%, 2.8%, 2.6%, 7.3%, 4.9%, 8.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-19) traded 84.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 30 sessions (6.0 weeks) from 2025-12-02 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 10.2% from the base's high ₹128.24 to its low ₹115.13 (2025-12-09) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +5.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +21.8% from the double bottom pivot ₹104.95 (breakout 2025-05-30) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +125.5% against the 50-day average on 2026-01-14 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹128.68, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-19 | Second base forming for 12 sessions; pivot ₹156.49 is 3.1% above the last close ₹151.80 | no | short advance, second length, market new lows |
| Saucer with handle | 2026-02-23 | Breakout on 2026-11-05 over the pivot ₹125.22 on volume +94.7% vs normal; last close ₹151.80, +21.2% from the pivot | no | saucer shallow, no wedge |
| Base on top of base | 2026-10-19 | Breakout on 2026-11-05 over the pivot ₹125.22 on volume +94.7% vs normal; last close ₹151.80, +21.2% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Base on top of base | 2026-08-12 | Breakout on 2026-10-19 over the pivot ₹119.64 on volume +465.9% vs normal; last close ₹151.80, +26.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Flat base | 2026-04-22 | Breakout on 2026-08-12 over the pivot ₹115.60 on volume +173.2% vs normal; last close ₹151.80, +31.3% from the pivot | no | clear uptrend, prior uptrend |
| Base on top of base | 2026-07-21 | Breakout on 2026-08-12 over the pivot ₹115.37 on volume +173.2% vs normal; last close ₹151.80, +31.6% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-04-22 | Breakout on 2026-07-20 over the pivot ₹110.50 on volume +510.0% vs normal; last close ₹151.80, +37.4% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk |
| Double bottom | 2026-04-22 | Breakout on 2026-07-20 over the pivot ₹107.55 on volume +510.0% vs normal; last close ₹151.80, +41.1% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, shakeout, upper half, above 10wk |
| Double bottom | 2026-01-19 | Breakout on 2026-02-20 over the pivot ₹129.01 on volume +67.4% vs normal; last close ₹151.80, +17.7% from the pivot | no | vs market, base length |
| Ascending base | 2025-06-09 | Breakout on 2026-01-14 over the pivot ₹127.80 on volume +125.5% vs normal; last close ₹151.80, +18.8% from the pivot | no | clear uptrend, three pullbacks, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
