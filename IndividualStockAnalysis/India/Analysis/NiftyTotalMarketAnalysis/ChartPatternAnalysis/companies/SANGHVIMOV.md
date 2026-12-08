# SANGHVIMOV — SANGHVI MOVERS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-08-05 over the pivot ₹465.00 on volume +107.5% vs normal; last close ₹387.00, -16.8% from the pivot.** Does not qualify — fails vs market, base length, second bottom.

![weekly chart with the general market](../charts/SANGHVIMOV.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 920). It ranks 920 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +15.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹387.00 | ₹528.00 | ₹223.80 | 26.7% | ₹372.61 | ₹410.80 | 584,079 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹473.00 | 2026-07-09 | ₹473.00 |
| 1st bottom | 2026-07-17 | ₹413.90 |
| middle of the W | 2026-07-27 | ₹465.00 |
| 2nd bottom -4.9% | 2026-07-31 | ₹393.45 |
| Pivot | 2026-07-27 | ₹465.00 |
| Breakout | 2026-08-05 | ₹474.20 |
| Last close | 2026-12-07 | ₹387.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 111.3% from ₹223.80 (2026-03-16) to ₹473.00 (2026-07-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.9%; the stock's usual weekly range 9.9%); ranges 17.5%, 16.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 112.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 16.8% from the peak ₹473.00 (2026-07-09) to the low ₹393.45 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.8% against the Nifty 500's 1.9% over the same weeks: 8.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.9 months, 2026-07-09 to 2026-08-05 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹393.45 (2026-07-31) is -4.9% against the first ₹413.90 (2026-07-17) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹465.00 (2026-07-27) is 1.7% below the peak ₹473.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹465.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +107.5% against the 50-day average on 2026-08-05 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹474.20, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-09 | Breakout on 2026-08-05 over the pivot ₹473.00 on volume +107.5% vs normal; last close ₹387.00, -18.2% from the pivot — since fallen below the base's last low | no | flat length, flat depth |
| Base on top of base | 2026-05-26 | Breakout on 2026-06-15 over the pivot ₹399.50 on volume +235.0% vs normal; last close ₹387.00, -3.1% from the pivot | no | second length, market new lows |
| Cup with handle | 2025-12-23 | Breakout on 2026-05-21 over the pivot ₹345.60 on volume +2723.6% vs normal; last close ₹387.00, +12.0% from the pivot | no | vs market, rounded, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
