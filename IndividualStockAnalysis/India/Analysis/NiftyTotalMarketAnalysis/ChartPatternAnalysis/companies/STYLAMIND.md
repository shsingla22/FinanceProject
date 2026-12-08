# STYLAMIND — STYLAM INDUSTRIES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-05-07 over the pivot ₹2,430.00 on volume +1079.6% vs normal; last close ₹3,362.60, +38.4% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/STYLAMIND.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 785). It ranks 785 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +62.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,362.60 | ₹4,150.00 | ₹2,052.50 | 19.0% | ₹3,201.63 | ₹3,264.99 | 39,419 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −13% | 2025-12-26 | ₹2,113.70 |
| base high ₹2,430.00 | 2025-12-26 | ₹2,430.00 |
| Pivot | 2025-12-26 | ₹2,430.00 |
| Breakout | 2026-05-07 | ₹2,634.80 |
| Last close | 2026-12-07 | ₹3,362.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.7% under the year's high ₹2,549.30 (2024-12-20); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 66.0% from ₹1,464.25 (2025-03-03) to ₹2,430.00 (2025-12-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 5 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 1.6%, 4.0%, 2.3%, 1.6%, 0.9%, 19.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-16) traded 47.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2025-12-26, 2026-04-10, 2026-04-17, 2026-05-08); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 87 sessions (17.4 weeks) from 2025-12-26 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 13.0% from the base's high ₹2,430.00 to its low ₹2,113.70 (2025-12-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +36.6% from the double bottom pivot ₹1,779.00 (breakout 2025-10-06) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +1079.6% against the 50-day average on 2026-05-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,634.80, +8.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-18 | Breakout on 2026-07-20 over the pivot ₹3,350.00 on volume +26.0% vs normal; last close ₹3,362.60, +0.4% from the pivot | no | depth, vs market, base length, second bottom, breakout volume |
| Base on top of base | 2026-06-04 | Breakout on 2026-07-20 over the pivot ₹3,410.10 on volume +26.0% vs normal; last close ₹3,362.60, -1.4% from the pivot (the same base also meets the flat base rules) | no | short advance, market new lows, breakout volume |
| Double bottom | 2025-12-26 | Breakout on 2026-05-06 over the pivot ₹2,290.00 on volume +47.0% vs normal; last close ₹3,362.60, +46.8% from the pivot | no | handle length, upper half, above 10wk, no wedge |
| Base on top of base | 2025-11-25 | Breakout on 2025-12-12 over the pivot ₹2,214.00 on volume -22.3% vs normal; last close ₹3,362.60, +51.9% from the pivot | no | clear uptrend, second length, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
