# WABAG — Va Tech Wabag Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹2,129.00 is 15.4% above the last close ₹1,844.60.** Does not qualify — fails flat length, flat depth, sideways.

![weekly chart with the general market](../charts/WABAG.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +36.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,844.60 | ₹2,319.00 | ₹1,033.00 | 20.5% | ₹1,874.66 | ₹1,922.36 | 484,778 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,129.00 | 2026-11-12 | ₹2,129.00 |
| low −17% | 2026-11-27 | ₹1,760.10 |
| Pivot | 2026-11-12 | ₹2,129.00 |
| Last close | 2026-12-07 | ₹1,844.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.2% under the year's high ₹2,319.00 (2026-09-11); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 106.1% from ₹1,033.00 (2026-01-27) to ₹2,129.00 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 5.6%; the stock's usual weekly range 9.3%); ranges 8.7%, 6.8%, 6.6%, 3.8%, 1.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 13.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.3% from the base's high ₹2,129.00 to its low ₹1,760.10 (2026-11-27) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -10.3% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +34.3% from the cup with handle pivot ₹1,584.90 (breakout 2026-06-05) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-13 | Breakout on 2026-09-11 over the pivot ₹2,253.50 on volume +204.2% vs normal; last close ₹1,844.60, -18.1% from the pivot — since fallen below the base's last low | no | flat depth |
| Ascending base | 2024-10-25 | Breakout on 2026-07-10 over the pivot ₹2,217.00 on volume +100.0% vs normal; last close ₹1,844.60, -16.8% from the pivot — since fallen below the base's last low | no | three pullbacks, market pullbacks |
| Cup with handle | 2026-04-28 | Breakout on 2026-06-05 over the pivot ₹1,584.90 on volume +7.6% vs normal; last close ₹1,844.60, +16.4% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, no wedge, breakout volume |
| Saucer with handle | 2025-09-22 | Breakout on 2026-06-05 over the pivot ₹1,584.90 on volume +7.6% vs normal; last close ₹1,844.60, +16.4% from the pivot | no | clear uptrend, saucer shallow, rounded, vs market, shakeout, no wedge, breakout volume |
| Base on top of base | 2026-04-21 | Breakout on 2026-06-05 over the pivot ₹1,584.90 on volume +7.6% vs normal; last close ₹1,844.60, +16.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume |
| Flat base | 2026-02-12 | Breakout on 2026-04-10 over the pivot ₹1,346.50 on volume -14.4% vs normal; last close ₹1,844.60, +37.0% from the pivot | no | clear uptrend, flat depth, breakout volume |
| Cup with handle | 2026-02-12 | Breakout on 2026-04-08 over the pivot ₹1,318.80 on volume +21.0% vs normal; last close ₹1,844.60, +39.9% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop, breakout volume |
| Double bottom | 2026-03-11 | Breakout on 2026-04-08 over the pivot ₹1,290.00 on volume +21.0% vs normal; last close ₹1,844.60, +43.0% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
