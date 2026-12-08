# SOUTHBANK — South Indian Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-10-15 over the pivot ₹50.68 on volume +604.5% vs normal; last close ₹56.58, +11.6% from the pivot (the same base also meets the base on top of base and flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/SOUTHBANK.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +41.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹56.58 | ₹62.57 | ₹33.38 | 9.6% | ₹55.56 | ₹49.07 | 20,431,104 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-03 | ₹43.60 |
| top +9% | 2026-06-12 | ₹47.50 |
| 2nd base low | 2026-07-08 | ₹43.01 |
| Pivot | 2026-09-25 | ₹50.68 |
| Breakout | 2026-10-15 | ₹51.48 |
| Last close | 2026-12-07 | ₹56.58 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-07): the left peak is 7.4% under the year's high ₹46.84 (2026-01-22); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-07): up 82.3% from ₹23.80 (2025-05-09) to ₹43.38 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 5.4%, 7.3%, 11.7%, 7.1%, 5.4%, 9.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 115.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-12, 2026-09-25, 2026-10-16); 1 such down week(s) (2026-07-10) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-06-03 over ₹43.38 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +9.5% over that pivot, to ₹47.50 on 2026-06-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹43.01 is 0.9% under the first base's pivot ₹43.38 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 86 sessions (17.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 7 new three-month low(s) during the second base (the last on 2026-10-08) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-10-15 the stock closed at a 52-week high; the Nifty 500 stood 8.0% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +604.5% against the 50-day average on 2026-10-15 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹51.48, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-11 | Second base forming for 18 sessions; pivot ₹62.57 is 10.6% above the last close ₹56.58 (the same base also meets the flat base rules) | no | short advance, second length, market new lows |
| Cup with handle | 2026-07-07 | Breakout on 2026-09-24 over the pivot ₹48.44 on volume +450.3% vs normal; last close ₹56.58, +16.8% from the pivot | no | vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-07-07 | Breakout on 2026-09-24 over the pivot ₹48.44 on volume +450.3% vs normal; last close ₹56.58, +16.8% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk |
| Flat base | 2026-05-07 | Breakout on 2026-06-03 over the pivot ₹43.38 on volume +97.7% vs normal; last close ₹56.58, +30.4% from the pivot | no | flat length |
| Double bottom | 2025-11-20 | Breakout on 2026-01-06 over the pivot ₹41.06 on volume +205.3% vs normal; last close ₹56.58, +37.8% from the pivot | no | depth, vs market, base length |
| Base on top of base | 2025-11-19 | Breakout on 2026-01-06 over the pivot ₹41.65 on volume +205.3% vs normal; last close ₹56.58, +35.8% from the pivot (the same base also meets the flat base rules) | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
