# BHARATFORG — Bharat Forge Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹1,884.70 is 2.3% above the last close ₹1,842.00.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/BHARATFORG.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +28.5%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,842.00 | ₹2,295.00 | ₹1,323.80 | 19.7% | ₹1,773.94 | ₹1,954.28 | 1,266,298 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,884.70 | 2026-11-05 | ₹1,884.70 |
| low −11% | 2026-11-06 | ₹1,680.10 |
| Pivot | 2026-11-05 | ₹1,884.70 |
| Last close | 2026-12-07 | ₹1,842.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.9% under the year's high ₹2,295.00 (2026-08-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.5% from ₹1,295.70 (2025-10-29) to ₹1,884.70 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 11.8%, 4.7%, 5.0%, 4.6%, 4.6%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 68.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-11-20) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.9% from the base's high ₹1,884.70 to its low ₹1,680.10 (2026-11-06) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +5.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -5.2% from the cup with handle pivot ₹1,988.50 (breakout 2026-06-15) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-05 | Breakout on 2026-11-30 over the pivot ₹1,794.40 on volume +213.5% vs normal; last close ₹1,842.00, +2.7% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Base on top of base | 2026-06-29 | Breakout on 2026-08-07 over the pivot ₹2,238.00 on volume +1.6% vs normal; last close ₹1,842.00, -17.7% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | market new lows, breakout volume |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-22 over the pivot ₹2,059.50 on volume +43.6% vs normal; last close ₹1,842.00, -10.6% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-15 over the pivot ₹1,988.50 on volume +41.7% vs normal; last close ₹1,842.00, -7.4% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2026-05-08 | Breakout on 2026-06-15 over the pivot ₹1,988.50 on volume +41.7% vs normal; last close ₹1,842.00, -7.4% from the pivot | no | depth, vs market, base length, second bottom |
| Base on top of base | 2026-02-26 | Breakout on 2026-05-07 over the pivot ₹1,949.90 on volume +389.5% vs normal; last close ₹1,842.00, -5.5% from the pivot (the same base also meets the base on top of base and flat base rules) | no | short advance |
| Double bottom | 2026-03-06 | Breakout on 2026-04-15 over the pivot ₹1,812.00 on volume +5.6% vs normal; last close ₹1,842.00, +1.7% from the pivot | no | base length, breakout volume |
| Base on top of base | 2025-11-19 | Breakout on 2026-02-03 over the pivot ₹1,506.50 on volume +631.8% vs normal; last close ₹1,842.00, +22.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
