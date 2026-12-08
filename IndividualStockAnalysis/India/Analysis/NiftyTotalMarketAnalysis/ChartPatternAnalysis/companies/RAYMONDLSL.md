# RAYMONDLSL — Raymond Lifestyle Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2025-12-10 over the pivot ₹1,173.80 on volume +127.1% vs normal; last close ₹533.95, -54.5% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/RAYMONDLSL.png)

**The market around it.** It ranks 905 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -52.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹533.95 | ₹1,210.00 | ₹472.50 | 55.9% | ₹544.40 | ₹663.64 | 217,979 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,246.40 | 2025-10-23 | ₹1,246.40 |
| 1st bottom | 2025-11-11 | ₹1,119.60 |
| middle of the W | 2025-11-14 | ₹1,173.80 |
| 2nd bottom -3.4% | 2025-11-25 | ₹1,081.80 |
| Pivot | 2025-11-14 | ₹1,173.80 |
| Breakout | 2025-12-10 | ₹1,181.60 |
| Last close | 2026-12-07 | ₹533.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 50.1% under the year's high ₹2,496.00 (2024-10-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 36.8% from ₹911.35 (2025-05-07) to ₹1,246.40 (2025-10-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 6.3%; the stock's usual weekly range 10.4%); ranges 7.2%, 11.1%, 18.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-11-21) traded 48.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2025-12-12); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.2% from the peak ₹1,246.40 (2025-10-23) to the low ₹1,081.80 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.2% against the Nifty 500's 1.8% over the same weeks: 7.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.6 months, 2025-10-23 to 2025-12-10 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,081.80 (2025-11-25) is -3.4% against the first ₹1,119.60 (2025-11-11) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,173.80 (2025-11-14) is 5.8% below the peak ₹1,246.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,173.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +127.1% against the 50-day average on 2025-12-10 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,181.60, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
