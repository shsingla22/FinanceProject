# OFSS — Oracle Financial Services Software Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹10,358.00 is 6.3% above the last close ₹9,744.00.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/OFSS.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +19.6%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹9,744.00 | ₹12,540.00 | ₹6,234.50 | 22.3% | ₹9,882.95 | ₹10,638.58 | 204,761 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹10,358.00 | 2026-11-05 | ₹10,358.00 |
| low −11% | 2026-11-25 | ₹9,200.50 |
| Pivot | 2026-11-05 | ₹10,358.00 |
| Last close | 2026-12-07 | ₹9,744.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.4% under the year's high ₹12,540.00 (2026-08-31) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 66.1% from ₹6,234.50 (2026-03-17) to ₹10,358.00 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 6.1%, 3.2%, 4.5%, 8.1%, 7.0%, 3.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 22.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 11.2% from the base's high ₹10,358.00 to its low ₹9,200.50 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -11.4% from the cup with handle pivot ₹11,695.00 (breakout 2026-08-05) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-05 | Breakout on 2026-08-28 over the pivot ₹12,060.00 on volume +17.9% vs normal; last close ₹9,744.00, -19.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | second length, market new lows, breakout volume |
| Cup with handle | 2026-07-20 | Breakout on 2026-08-05 over the pivot ₹11,695.00 on volume -38.1% vs normal; last close ₹9,744.00, -16.7% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume |
| Base on top of base | 2026-06-25 | Breakout on 2026-07-10 over the pivot ₹11,360.00 on volume +50.5% vs normal; last close ₹9,744.00, -14.2% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows |
| Base on top of base | 2026-05-27 | Breakout on 2026-06-25 over the pivot ₹10,584.50 on volume +215.0% vs normal; last close ₹9,744.00, -7.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Flat base | 2026-05-04 | Breakout on 2026-05-27 over the pivot ₹9,999.00 on volume +50.1% vs normal; last close ₹9,744.00, -2.6% from the pivot | no | clear uptrend, flat length |
| Flat base | 2026-03-11 | Breakout on 2026-04-07 over the pivot ₹7,062.00 on volume -11.3% vs normal; last close ₹9,744.00, +38.0% from the pivot | no | clear uptrend, prior uptrend, flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
