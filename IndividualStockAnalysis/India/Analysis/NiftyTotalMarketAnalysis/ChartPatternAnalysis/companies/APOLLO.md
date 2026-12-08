# APOLLO — Apollo Micro Systems Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹478.00 is 8.2% above the last close ₹441.75.** Does not qualify — fails flat length.

![weekly chart with the general market](../charts/APOLLO.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +64.6%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹441.75 | ₹478.00 | ₹179.50 | 7.6% | ₹424.16 | ₹407.86 | 10,996,600 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹478.00 | 2026-11-13 | ₹478.00 |
| low −14% | 2026-11-25 | ₹413.20 |
| Pivot | 2026-11-13 | ₹478.00 |
| Last close | 2026-12-07 | ₹441.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 166.3% from ₹179.50 (2026-03-30) to ₹478.00 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 6.2%; the stock's usual weekly range 10.4%); ranges 15.6%, 12.0%, 6.3%, 7.0%, 5.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 68.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.6% from the base's high ₹478.00 to its low ₹413.20 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +15.3% from the cup with handle pivot ₹414.40 (breakout 2026-10-07) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-16 | Breakout on 2026-11-11 over the pivot ₹447.00 on volume +207.6% vs normal; last close ₹441.75, -1.2% from the pivot | no | on top, second length, market new lows |
| Cup with handle | 2026-09-09 | Breakout on 2026-10-07 over the pivot ₹414.40 on volume +48.2% vs normal; last close ₹441.75, +6.6% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk |
| Double bottom | 2026-07-03 | Breakout on 2026-10-07 over the pivot ₹414.40 on volume +48.2% vs normal; last close ₹441.75, +6.6% from the pivot | no | vs market, shakeout, upper half, above 10wk |
| Cup with handle | 2026-06-03 | Breakout on 2026-07-03 over the pivot ₹444.40 on volume +49.1% vs normal; last close ₹441.75, -0.6% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, handle drop |
| Double bottom | 2026-06-03 | Breakout on 2026-07-03 over the pivot ₹444.40 on volume +49.1% vs normal; last close ₹441.75, -0.6% from the pivot | no | clear uptrend, vs market, base length |
| High tight flag | 2026-06-03 | Breakout on 2026-07-03 over the pivot ₹446.90 on volume +49.1% vs normal; last close ₹441.75, -1.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, flag volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
