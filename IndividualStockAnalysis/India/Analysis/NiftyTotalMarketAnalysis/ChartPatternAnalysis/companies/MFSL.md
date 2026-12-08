# MFSL — Max Financial Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-02-09 over the pivot ₹1,752.20 on volume +45.6% vs normal; last close ₹1,387.00, -20.8% from the pivot — since fallen below the base's last low.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/MFSL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -19.0%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,387.00 | ₹1,892.50 | ₹1,172.60 | 26.7% | ₹1,335.40 | ₹1,485.78 | 1,408,634 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,752.20 | 2026-01-07 | ₹1,752.20 |
| low −11% | 2026-01-30 | ₹1,561.40 |
| Pivot | 2026-01-07 | ₹1,752.20 |
| Breakout | 2026-02-09 | ₹1,753.20 |
| Last close | 2026-12-07 | ₹1,387.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 84.4% from ₹950.00 (2025-03-17) to ₹1,751.40 (2025-11-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.2%; the stock's usual weekly range 5.3%); ranges 3.9%, 6.5%, 5.0%, 5.1%, 5.2%, 7.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-23) traded 70.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 50 sessions (10.0 weeks) from 2025-11-27 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 10.9% from the base's high ₹1,752.20 to its low ₹1,561.40 (2026-01-30) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +10.6% from the double bottom pivot ₹1,582.90 (breakout 2025-08-12) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +45.6% against the 50-day average on 2026-02-09 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,753.20, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-21 | Handle forming for 9 sessions; pivot ₹1,538.80 is 10.9% above the last close ₹1,387.00 | no | clear uptrend, prior uptrend, vs market, base length, upper half, handle drop |
| Cup with handle | 2026-02-23 | Breakout on 2026-05-25 over the pivot ₹1,722.40 on volume -40.1% vs normal; last close ₹1,387.00, -19.5% from the pivot — since fallen below the base's last low | no | rounded, upper half, above 10wk, breakout volume |
| Flat base | 2026-04-16 | Breakout on 2026-05-25 over the pivot ₹1,722.40 on volume -40.1% vs normal; last close ₹1,387.00, -19.5% from the pivot — since fallen below the base's last low | no | breakout volume |
| Double bottom | 2026-01-07 | Breakout on 2026-02-03 over the pivot ₹1,667.60 on volume -8.3% vs normal; last close ₹1,387.00, -16.8% from the pivot | no | depth, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
