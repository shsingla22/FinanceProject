# INDIAGLYCO — India Glycols Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-10-07 over the pivot ₹326.00 on volume +710.7% vs normal; last close ₹278.00, -14.7% from the pivot.** Does not qualify — fails short advance, second length.

![weekly chart with the general market](../charts/INDIAGLYCO.png)

**The market around it.** It ranks 1,164 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +27.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹278.00 | ₹399.00 | ₹160.40 | 30.3% | ₹300.27 | ₹255.48 | 1,843,756 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-03 | ₹248.00 |
| top +28% | 2026-09-10 | ₹316.30 |
| 2nd base low | 2026-09-17 | ₹245.00 |
| Pivot | 2026-09-28 | ₹326.00 |
| Breakout | 2026-10-07 | ₹382.70 |
| Last close | 2026-12-07 | ₹278.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-27): the left peak is 1.9% under the year's high ₹247.33 (2025-11-20); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-27): up 51.3% from ₹160.40 (2026-01-27) to ₹242.69 (2026-07-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 15.0%, 17.7%, 22.8%, 12.0%, 31.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 73.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-09); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-09-03 over ₹246.73 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +28.2% over that pivot, to ₹316.30 on 2026-09-10 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹245.00 is 0.7% under the first base's pivot ₹246.73 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 17 sessions (3.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-10-07 the stock closed at a 52-week high; the Nifty 500 stood 8.5% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +710.7% against the 50-day average on 2026-10-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹382.70, +17.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-27 | Breakout on 2026-09-03 over the pivot ₹246.73 on volume -98.8% vs normal; last close ₹278.00, +12.7% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, handle drop, breakout volume |
| Saucer with handle | 2025-11-20 | Breakout on 2026-09-03 over the pivot ₹246.73 on volume -98.8% vs normal; last close ₹278.00, +12.7% from the pivot | no | saucer shallow, vs market, above 10wk, breakout volume |
| Base on top of base | 2026-05-08 | Breakout on 2026-09-03 over the pivot ₹246.73 on volume -98.8% vs normal; last close ₹278.00, +12.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume |
| Flat base | 2026-02-10 | Breakout on 2026-04-29 over the pivot ₹203.14 on volume +333.7% vs normal; last close ₹278.00, +36.9% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
