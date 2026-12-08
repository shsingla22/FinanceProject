# BIOCON — Biocon Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-05-15 over the pivot ₹424.95 on volume +97.4% vs normal; last close ₹380.10, -10.6% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/BIOCON.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -3.7%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹380.10 | ₹447.15 | ₹318.40 | 15.0% | ₹358.87 | ₹394.94 | 3,275,743 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-10-30 | ₹376.60 |
| top +13% | 2025-11-13 | ₹423.10 |
| 2nd base low | 2026-04-07 | ₹337.70 |
| Pivot | 2025-11-18 | ₹424.95 |
| Breakout | 2026-05-15 | ₹430.10 |
| Last close | 2026-12-07 | ₹380.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-07-18): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-07-18): up 39.5% from ₹291.00 (2025-03-03) to ₹406.00 (2025-07-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 6.7%, 5.8%, 4.7%, 4.9%, 9.8%, 14.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-24) traded 56.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2025-11-14, 2026-05-15); 3 such down week(s) (2025-11-21, 2025-12-05, 2026-04-10) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2025-10-30 over ₹373.85 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.2% over that pivot, to ₹423.10 on 2025-11-13 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹337.70 is 9.7% under the first base's pivot ₹373.85 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 123 sessions (24.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 13 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-05-15 the stock closed at a 52-week high; the Nifty 500 stood 6.5% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +97.4% against the 50-day average on 2026-05-15 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹430.10, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-09 | Breakout on 2026-12-03 over the pivot ₹375.45 on volume +89.8% vs normal; last close ₹380.10, +1.2% from the pivot | no | clear uptrend, prior uptrend, flat length |
| Double bottom | 2026-05-26 | Breakout on 2026-07-14 over the pivot ₹432.15 on volume +1819.6% vs normal; last close ₹380.10, -12.0% from the pivot | no | depth, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
