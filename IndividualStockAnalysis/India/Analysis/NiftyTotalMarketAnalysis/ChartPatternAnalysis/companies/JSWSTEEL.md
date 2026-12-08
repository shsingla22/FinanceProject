# JSWSTEEL — JSW Steel Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-05 over the pivot ₹1,351.00 on volume +115.6% vs normal; last close ₹1,346.90, -0.3% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/JSWSTEEL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +15.3%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,346.90 | ₹1,370.00 | ₹1,073.20 | 1.7% | ₹1,282.36 | ₹1,276.16 | 2,248,839 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,351.00 | 2026-08-27 | ₹1,351.00 |
| low −14% | 2026-10-14 | ₹1,158.00 |
| Pivot | 2026-08-27 | ₹1,351.00 |
| Breakout | 2026-11-05 | ₹1,355.60 |
| Last close | 2026-12-07 | ₹1,346.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.2% from ₹1,022.30 (2025-08-29) to ₹1,351.00 (2026-08-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 5.2%, 8.4%, 6.0%, 6.7%, 6.4%, 9.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 87.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16, 2026-11-08); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 47 sessions (9.4 weeks) from 2026-08-27 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 14.3% from the base's high ₹1,351.00 to its low ₹1,158.00 (2026-10-14) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +15.5% from the double bottom pivot ₹1,170.10 (breakout 2026-04-08) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +115.6% against the 50-day average on 2026-11-05 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,355.60, +0.3% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-27 | Handle forming for 20 sessions; pivot ₹1,370.00 is 1.7% above the last close ₹1,346.90 | no | rounded |
| Base on top of base | 2026-11-05 | Second base forming for 22 sessions; pivot ₹1,370.00 is 1.7% above the last close ₹1,346.90 (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-08-27 | Breakout on 2026-11-02 over the pivot ₹1,304.00 on volume +148.5% vs normal; last close ₹1,346.90, +3.3% from the pivot | no | base length, second bottom |
| Base on top of base | 2026-08-05 | Breakout on 2026-08-26 over the pivot ₹1,335.00 on volume +13.3% vs normal; last close ₹1,346.90, +0.9% from the pivot | no | second length, market new lows, breakout volume |
| Cup with handle | 2026-02-25 | Breakout on 2026-08-05 over the pivot ₹1,328.00 on volume +36.2% vs normal; last close ₹1,346.90, +1.4% from the pivot | no | handle length, above 10wk, breakout volume |
| Base on top of base | 2026-04-21 | Breakout on 2026-08-05 over the pivot ₹1,328.00 on volume +36.2% vs normal; last close ₹1,346.90, +1.4% from the pivot (the same base also meets the ascending base and flat base rules) | no | market new lows, breakout volume |
| Double bottom | 2026-02-25 | Breakout on 2026-04-08 over the pivot ₹1,170.10 on volume +34.8% vs normal; last close ₹1,346.90, +15.1% from the pivot | no | base length, second bottom, upper half, above 10wk, breakout volume |
| Base on top of base | 2026-01-29 | Breakout on 2026-02-25 over the pivot ₹1,264.00 on volume +32.4% vs normal; last close ₹1,346.90, +6.6% from the pivot | no | market new lows, breakout volume |
| Flat base | 2025-10-29 | Breakout on 2026-01-29 over the pivot ₹1,232.00 on volume +36.9% vs normal; last close ₹1,346.90, +9.3% from the pivot | no | breakout volume |
| Cup with handle | 2025-10-29 | Breakout on 2026-01-27 over the pivot ₹1,201.90 on volume +121.0% vs normal; last close ₹1,346.90, +12.1% from the pivot | no | vs market, rounded |
| Base on top of base | 2026-01-05 | Breakout on 2026-01-27 over the pivot ₹1,201.90 on volume +121.0% vs normal; last close ₹1,346.90, +12.1% from the pivot | no | second length |
| Double bottom | 2025-10-29 | Breakout on 2026-01-05 over the pivot ₹1,185.00 on volume -41.6% vs normal; last close ₹1,346.90, +13.7% from the pivot | no | vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
