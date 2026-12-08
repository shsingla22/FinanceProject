# HINDZINC — Hindustan Zinc Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2025-12-12 over the pivot ₹532.00 on volume +546.0% vs normal; last close ₹552.80, +3.9% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/HINDZINC.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +10.6%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹552.80 | ₹733.00 | ₹482.00 | 24.6% | ₹536.57 | ₹560.05 | 3,990,383 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −15% | 2025-11-24 | ₹453.50 |
| base high ₹532.00 | 2025-12-11 | ₹532.00 |
| Pivot | 2025-12-11 | ₹532.00 |
| Breakout | 2025-12-12 | ₹561.65 |
| Last close | 2026-12-07 | ₹552.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.6% under the year's high ₹575.40 (2024-10-30); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 39.0% from ₹378.15 (2025-03-03) to ₹525.80 (2025-10-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 4.5%, 5.7%, 6.8%, 7.4%, 3.9%, 15.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-11-07) traded 29.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2025-12-12); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 41 sessions (8.2 weeks) from 2025-10-14 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 14.8% from the base's high ₹532.00 to its low ₹453.50 (2025-11-24) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +12.4% from the double bottom pivot ₹467.90 (breakout 2025-06-03) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +546.0% against the 50-day average on 2025-12-12 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹561.65, +5.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-01-27 | Right side of the W forming for 214 sessions; pivot ₹678.25 is 22.7% above the last close ₹552.80 | no | vs market, base length, second bottom |
| Double bottom | 2026-05-14 | Right side of the W forming for 142 sessions; pivot ₹632.00 is 14.3% above the last close ₹552.80 | no | vs market, base length, second bottom |
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹582.60 is 5.4% above the last close ₹552.80 | no | clear uptrend, prior uptrend, flat length |
| Base on top of base | 2025-12-26 | Breakout on 2026-01-20 over the pivot ₹670.95 on volume +371.8% vs normal; last close ₹552.80, -17.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | short advance, second length, market new lows |
| Base on top of base | 2025-06-10 | Breakout on 2025-12-12 over the pivot ₹546.80 on volume +546.0% vs normal; last close ₹552.80, +1.1% from the pivot | no | clear uptrend, prior uptrend, on top, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
