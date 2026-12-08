# ORCHPHARMA — ORCHID PHARMA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-07-09 over the pivot ₹1,029.90 on volume +295.2% vs normal; last close ₹1,151.00, +11.8% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/ORCHPHARMA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 807). It ranks 807 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +35.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,151.00 | ₹1,182.75 | ₹480.00 | 2.7% | ₹951.50 | ₹957.69 | 112,500 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,094.00 | 2026-06-16 | ₹1,094.00 |
| 1st bottom | 2026-06-22 | ₹950.00 |
| middle of the W | 2026-06-24 | ₹1,029.90 |
| 2nd bottom -3.5% | 2026-07-07 | ₹916.75 |
| Pivot | 2026-06-24 | ₹1,029.90 |
| Breakout | 2026-07-09 | ₹1,050.95 |
| Last close | 2026-12-07 | ₹1,151.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 127.9% from ₹480.00 (2026-03-30) to ₹1,094.00 (2026-06-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 5.1%; the stock's usual weekly range 8.6%); ranges 15.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-03) traded 20.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-10); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 16.2% from the peak ₹1,094.00 (2026-06-16) to the low ₹916.75 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.2% against the Nifty 500's 1.1% over the same weeks: 14.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.8 months, 2026-06-16 to 2026-07-09 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹916.75 (2026-07-07) is -3.5% against the first ₹950.00 (2026-06-22) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,029.90 (2026-06-24) is 5.9% below the peak ₹1,094.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,029.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +295.2% against the 50-day average on 2026-07-09 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,050.95, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
