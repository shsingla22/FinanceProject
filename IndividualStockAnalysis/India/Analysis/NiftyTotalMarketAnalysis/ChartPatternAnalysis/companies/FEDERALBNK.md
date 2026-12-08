# FEDERALBNK — Federal Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-20 over the pivot ₹371.70 on volume +20.8% vs normal; last close ₹358.50, -3.6% from the pivot.** Does not qualify — fails flat depth, breakout volume.

![weekly chart with the general market](../charts/FEDERALBNK.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +39.7%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹358.50 | ₹378.05 | ₹242.30 | 5.2% | ₹349.42 | ₹337.69 | 8,548,849 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹371.70 | 2026-08-03 | ₹371.70 |
| low −16% | 2026-10-01 | ₹313.75 |
| Pivot | 2026-08-03 | ₹371.70 |
| Breakout | 2026-11-20 | ₹373.50 |
| Last close | 2026-12-07 | ₹358.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 100.8% from ₹185.11 (2025-08-04) to ₹371.70 (2026-08-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 6.0%, 10.0%, 4.0%, 3.7%, 9.0%, 4.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 83.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16, 2026-10-23); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 76 sessions (15.2 weeks) from 2026-08-03 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 15.6% from the base's high ₹371.70 to its low ₹313.75 (2026-10-01) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -3.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +35.7% from the double bottom pivot ₹273.90 (breakout 2026-04-07) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +20.8% against the 50-day average on 2026-11-20 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹373.50, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-03 | Breakout on 2026-11-11 over the pivot ₹355.50 on volume +106.2% vs normal; last close ₹358.50, +0.8% from the pivot | no | rounded, shakeout, upper half, above 10wk |
| Base on top of base | 2026-06-30 | Breakout on 2026-07-17 over the pivot ₹336.50 on volume +261.8% vs normal; last close ₹358.50, +6.5% from the pivot | no | second length, market new lows |
| Base on top of base | 2026-01-29 | Breakout on 2026-06-05 over the pivot ₹303.80 on volume -30.1% vs normal; last close ₹358.50, +18.0% from the pivot (the same base also meets the base on top of base and flat base rules) | no | breakout volume |
| Ascending base | 2025-12-22 | Breakout on 2026-06-05 over the pivot ₹302.00 on volume -30.1% vs normal; last close ₹358.50, +18.7% from the pivot | no | three pullbacks, market pullbacks, breakout volume |
| Double bottom | 2026-02-27 | Breakout on 2026-04-07 over the pivot ₹273.90 on volume -8.0% vs normal; last close ₹358.50, +30.9% from the pivot | no | base length, second bottom, shakeout, upper half, above 10wk, breakout volume |
| Flat base | 2025-12-22 | Breakout on 2026-01-19 over the pivot ₹278.40 on volume +242.3% vs normal; last close ₹358.50, +28.8% from the pivot | no | flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
