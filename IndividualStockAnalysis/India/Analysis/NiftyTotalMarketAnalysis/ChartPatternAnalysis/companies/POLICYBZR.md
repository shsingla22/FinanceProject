# POLICYBZR — PB Fintech Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-13 over the pivot ₹1,092.00 on volume +80.9% vs normal; last close ₹1,209.00, +10.7% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/POLICYBZR.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -35.1%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,209.00 | ₹1,964.20 | ₹916.00 | 38.5% | ₹1,079.43 | ₹1,432.73 | 6,167,373 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,092.00 | 2026-10-16 | ₹1,092.00 |
| low −16% | 2026-11-03 | ₹916.00 |
| Pivot | 2026-10-16 | ₹1,092.00 |
| Breakout | 2026-11-13 | ₹1,105.00 |
| Last close | 2026-12-07 | ₹1,209.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 44.4% under the year's high ₹1,964.20 (2025-12-09) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.5% from ₹945.10 (2026-10-05) to ₹1,092.00 (2026-10-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 7.7%, 7.1%, 6.2%, 10.5%, 15.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 137.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-10-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.1% from the base's high ₹1,092.00 to its low ₹916.00 (2026-11-03) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -32.7% from the double bottom pivot ₹1,622.00 (breakout 2026-08-03) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +80.9% against the 50-day average on 2026-11-13 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,105.00, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-26 | Breakout on 2026-09-23 over the pivot ₹1,875.00 on volume +75.4% vs normal; last close ₹1,209.00, -35.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length |
| Cup with handle | 2026-05-20 | Breakout on 2026-08-11 over the pivot ₹1,711.30 on volume +45.6% vs normal; last close ₹1,209.00, -29.4% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| Double bottom | 2026-05-20 | Breakout on 2026-08-11 over the pivot ₹1,711.30 on volume +45.6% vs normal; last close ₹1,209.00, -29.4% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Double bottom | 2026-06-22 | Breakout on 2026-08-03 over the pivot ₹1,622.00 on volume -71.6% vs normal; last close ₹1,209.00, -25.5% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume |
| Base on top of base | 2026-04-24 | Breakout on 2026-05-18 over the pivot ₹1,735.00 on volume +32.0% vs normal; last close ₹1,209.00, -30.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume |
| Flat base | 2026-03-18 | Breakout on 2026-04-16 over the pivot ₹1,546.70 on volume +144.4% vs normal; last close ₹1,209.00, -21.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
