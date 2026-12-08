# SANGAMIND — SANGAM (INDIA) LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-18 over the pivot ₹670.00 on volume +2883.7% vs normal; last close ₹740.75, +10.6% from the pivot (another base of the same kind, from 2026-07-13, broke out the same day).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/SANGAMIND.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,006). It ranks 1,006 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +72.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹740.75 | ₹745.00 | ₹410.10 | 0.6% | ₹648.83 | ₹600.23 | 87,422 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-25 | ₹619.90 |
| top +8% | 2026-09-29 | ₹658.90 |
| 2nd base low | 2026-10-23 | ₹570.00 |
| Pivot | 2026-10-05 | ₹670.00 |
| Breakout | 2026-11-18 | ₹682.20 |
| Last close | 2026-12-07 | ₹740.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-20): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-20): up 96.9% from ₹341.55 (2025-08-28) to ₹672.50 (2026-07-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 4.8%, 6.7%, 8.3%, 11.7%, 7.3%, 11.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 14.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-09-25 over ₹609.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.1% over that pivot, to ₹658.90 on 2026-09-29 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹570.00 is 6.5% under the first base's pivot ₹609.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 34 sessions (6.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-18 the stock closed at a 52-week high; the Nifty 500 stood 1.9% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +2883.7% against the 50-day average on 2026-11-18 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹682.20, +1.8% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-05 | Breakout on 2026-11-18 over the pivot ₹647.00 on volume +2883.7% vs normal; last close ₹740.75, +14.5% from the pivot | no | vs market, base length |
| Double bottom | 2026-07-20 | Breakout on 2026-09-25 over the pivot ₹609.50 on volume +850.8% vs normal; last close ₹740.75, +21.5% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk |
| Base on top of base | 2026-04-22 | Breakout on 2026-07-13 over the pivot ₹576.95 on volume +8066.7% vs normal; last close ₹740.75, +28.4% from the pivot (the same base also meets the flat base rules) | no | on top, market new lows |
| Flat base | 2026-01-01 | Breakout on 2026-04-22 over the pivot ₹524.00 on volume +3675.4% vs normal; last close ₹740.75, +41.4% from the pivot | no | flat depth |
| Base on top of base | 2025-11-06 | Breakout on 2025-12-31 over the pivot ₹494.90 on volume +378.7% vs normal; last close ₹740.75, +49.7% from the pivot (the same base also meets the flat base rules) | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
