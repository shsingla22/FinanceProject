# GOODLUCK — GOODLUCK INDIA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-06-22 over the pivot ₹491.67 on volume +392.9% vs normal; last close ₹498.90, +1.5% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/GOODLUCK.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 815). It ranks 815 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +26.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹498.90 | ₹615.00 | ₹305.00 | 18.9% | ₹527.59 | ₹499.15 | 798,274 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹491.67 | 2026-05-08 | ₹491.67 |
| low −15% | 2026-05-18 | ₹418.33 |
| Pivot | 2026-05-08 | ₹491.67 |
| Breakout | 2026-06-22 | ₹494.43 |
| Last close | 2026-12-07 | ₹498.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 115.1% from ₹228.57 (2025-05-09) to ₹491.67 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 11.2%, 15.0%, 14.5%, 9.1%, 6.0%, 10.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 42.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-22); 1 such down week(s) (2026-05-29) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 30 sessions (6.0 weeks) from 2026-05-08 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 14.9% from the base's high ₹491.67 to its low ₹418.33 (2026-05-18) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +31.8% from the double bottom pivot ₹373.13 (breakout 2026-01-12) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +392.9% against the 50-day average on 2026-06-22 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹494.43, +0.6% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-15 | Handle forming for 14 sessions; pivot ₹576.80 is 15.6% above the last close ₹498.90 | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| Double bottom | 2026-10-15 | Right side of the W forming for 36 sessions; pivot ₹576.80 is 15.6% above the last close ₹498.90 | no | vs market, base length, second bottom |
| Base on top of base | 2026-06-22 | Breakout on 2026-07-09 over the pivot ₹512.97 on volume +91.8% vs normal; last close ₹498.90, -2.7% from the pivot | no | second length, market new lows |
| Double bottom | 2026-05-08 | Breakout on 2026-06-22 over the pivot ₹490.33 on volume +392.9% vs normal; last close ₹498.90, +1.7% from the pivot | no | vs market, base length |
| Base on top of base | 2026-01-13 | Breakout on 2026-02-04 over the pivot ₹384.97 on volume +86.0% vs normal; last close ₹498.90, +29.6% from the pivot | no | on top, second length |
| Double bottom | 2025-12-01 | Breakout on 2026-01-12 over the pivot ₹373.13 on volume +163.1% vs normal; last close ₹498.90, +33.7% from the pivot | no | vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
