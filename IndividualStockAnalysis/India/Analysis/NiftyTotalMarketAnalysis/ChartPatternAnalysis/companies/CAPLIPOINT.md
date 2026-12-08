# CAPLIPOINT — Caplin Point Laboratories Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-09-01 over the pivot ₹2,699.00 on volume +1548.3% vs normal; last close ₹2,064.50, -23.5% from the pivot — since fallen below the base's last low.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/CAPLIPOINT.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +8.1%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,064.50 | ₹2,990.00 | ₹1,500.30 | 30.9% | ₹2,235.77 | ₹2,416.49 | 165,891 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,699.00 | 2026-07-15 | ₹2,699.00 |
| low −12% | 2026-08-13 | ₹2,382.50 |
| Pivot | 2026-07-15 | ₹2,699.00 |
| Breakout | 2026-09-01 | ₹2,711.20 |
| Last close | 2026-12-07 | ₹2,064.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 79.9% from ₹1,500.30 (2026-03-30) to ₹2,699.00 (2026-07-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 8.1%, 4.6%, 11.7%, 6.2%, 5.5%, 13.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 39.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 34 sessions (6.8 weeks) from 2026-07-15 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 11.7% from the base's high ₹2,699.00 to its low ₹2,382.50 (2026-08-13) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -3.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +50.0% from the cup with handle pivot ₹1,799.80 (breakout 2026-05-06) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +1548.3% against the 50-day average on 2026-09-01 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,711.20, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-15 | Breakout on 2026-09-01 over the pivot ₹2,600.00 on volume +1548.3% vs normal; last close ₹2,064.50, -20.6% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-07-15 | Breakout on 2026-09-01 over the pivot ₹2,600.00 on volume +1548.3% vs normal; last close ₹2,064.50, -20.6% from the pivot — since fallen below the base's last low | no | depth, vs market, base length, upper half, above 10wk, no wedge |
| Cup with handle | 2026-02-05 | Breakout on 2026-05-06 over the pivot ₹1,799.80 on volume +233.1% vs normal; last close ₹2,064.50, +14.7% from the pivot | no | clear uptrend, prior uptrend, rounded, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
