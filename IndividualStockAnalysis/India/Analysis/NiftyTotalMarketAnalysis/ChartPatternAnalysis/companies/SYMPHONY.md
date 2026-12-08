# SYMPHONY — SYMPHONY LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-02-04 over the pivot ₹940.50 on volume -25.8% vs normal; last close ₹521.30, -44.6% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, vs market, breakout volume.

![weekly chart with the general market](../charts/SYMPHONY.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 914). It ranks 914 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -39.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹521.30 | ₹970.45 | ₹476.05 | 46.3% | ₹527.07 | ₹610.17 | 72,406 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹963.15 | 2025-11-06 | ₹963.15 |
| 1st bottom | 2025-12-19 | ₹838.10 |
| middle of the W | 2026-01-08 | ₹940.50 |
| 2nd bottom -2.8% | 2026-01-29 | ₹815.00 |
| Pivot | 2026-01-08 | ₹940.50 |
| Breakout | 2026-02-04 | ₹946.00 |
| Last close | 2026-12-07 | ₹521.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 41.4% under the year's high ₹1,644.25 (2024-11-07) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.3% from ₹865.60 (2025-10-15) to ₹963.15 (2025-11-06) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.9%; the stock's usual weekly range 6.4%); ranges 13.7%, 8.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-05) traded 53.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-01); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.4% from the peak ₹963.15 (2025-11-06) to the low ₹815.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.4% against the Nifty 500's 5.8% over the same weeks: 2.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.0 months, 2025-11-06 to 2026-02-04 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹815.00 (2026-01-29) is -2.8% against the first ₹838.10 (2025-12-19) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹940.50 (2026-01-08) is 2.4% below the peak ₹963.15 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹940.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | -25.8% against the 50-day average on 2026-02-04 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹946.00, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
