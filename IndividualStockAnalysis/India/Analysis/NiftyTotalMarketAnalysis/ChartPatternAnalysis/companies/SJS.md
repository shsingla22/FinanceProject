# SJS — SJS ENTERPRISES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-07-27 over the pivot ₹2,365.50 on volume +62.0% vs normal; last close ₹2,086.30, -11.8% from the pivot — since fallen below the base's last low.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/SJS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 682). Its size segment is the Nifty Microcap 250. Over the last year: the stock +24.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,086.30 | ₹2,590.00 | ₹1,503.00 | 19.4% | ₹2,057.95 | ₹2,198.66 | 160,530 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −11% | 2026-07-17 | ₹2,104.00 |
| base high ₹2,365.50 | 2026-07-24 | ₹2,365.50 |
| Pivot | 2026-07-24 | ₹2,365.50 |
| Breakout | 2026-07-27 | ₹2,419.30 |
| Last close | 2026-12-07 | ₹2,086.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 102.5% from ₹1,129.30 (2025-06-13) to ₹2,286.70 (2026-06-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 6.8%, 6.5%, 6.8%, 6.3%, 4.4%, 9.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 51.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 27 sessions (5.4 weeks) from 2026-06-17 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 11.1% from the base's high ₹2,365.50 to its low ₹2,104.00 (2026-07-17) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +32.3% from the double bottom pivot ₹1,728.80 (breakout 2025-12-23) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +62.0% against the 50-day average on 2026-07-27 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,419.30, +2.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-01-02 | Breakout on 2026-02-12 over the pivot ₹1,869.00 on volume +71.7% vs normal; last close ₹2,086.30, +11.6% from the pivot (the same base also meets the flat base rules) | no | on top |
| Cup with handle | 2026-01-02 | Breakout on 2026-02-05 over the pivot ₹1,779.00 on volume -22.3% vs normal; last close ₹2,086.30, +17.3% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Base on top of base | 2025-11-04 | Breakout on 2026-01-02 over the pivot ₹1,814.00 on volume +177.5% vs normal; last close ₹2,086.30, +15.0% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2025-11-19 | Breakout on 2025-12-23 over the pivot ₹1,728.80 on volume -25.1% vs normal; last close ₹2,086.30, +20.7% from the pivot | no | depth, vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
