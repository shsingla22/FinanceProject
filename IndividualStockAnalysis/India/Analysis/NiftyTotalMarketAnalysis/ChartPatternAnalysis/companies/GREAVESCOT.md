# GREAVESCOT — Greaves Cotton Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-11-17 over the pivot ₹240.40 on volume +487.3% vs normal; last close ₹351.55, +46.2% from the pivot.** Does not qualify — fails vs market, second bottom.

![weekly chart with the general market](../charts/GREAVESCOT.png)

**The market around it.** It ranks 799 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +79.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹351.55 | ₹366.20 | ₹119.99 | 4.0% | ₹251.47 | ₹223.52 | 6,294,565 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹271.90 | 2026-07-14 | ₹271.90 |
| 1st bottom | 2026-09-16 | ₹178.71 |
| middle of the W | 2026-09-30 | ₹240.40 |
| 2nd bottom -4.0% | 2026-10-29 | ₹171.52 |
| Pivot | 2026-09-30 | ₹240.40 |
| Breakout | 2026-11-17 | ₹243.50 |
| Last close | 2026-12-07 | ₹351.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 126.6% from ₹119.99 (2026-03-30) to ₹271.90 (2026-07-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 18.1%, 7.5%, 12.3%, 22.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 25.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-20); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 36.9% from the peak ₹271.90 (2026-07-14) to the low ₹171.52 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 36.9% against the Nifty 500's 10.0% over the same weeks: 3.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.1 months, 2026-07-14 to 2026-11-17 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹171.52 (2026-10-29) is -4.0% against the first ₹178.71 (2026-09-16) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹240.40 (2026-09-30) is 11.6% below the peak ₹271.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹240.40 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +487.3% against the 50-day average on 2026-11-17 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹243.50, +1.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-03-25 | Breakout on 2026-06-19 over the pivot ₹195.95 on volume +115.8% vs normal; last close ₹351.55, +79.4% from the pivot | no | clear uptrend, prior uptrend, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
