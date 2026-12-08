# FORTIS — Fortis Healthcare Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-06-09 over the pivot ₹977.40 on volume +6.5% vs normal; last close ₹871.00, -10.9% from the pivot.** Does not qualify — fails base length, second bottom, breakout volume.

![weekly chart with the general market](../charts/FORTIS.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -3.7%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹871.00 | ₹1,010.10 | ₹704.95 | 13.8% | ₹793.00 | ₹883.47 | 1,970,027 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,104.30 | 2025-10-17 | ₹1,104.30 |
| 1st bottom | 2026-02-02 | ₹812.60 |
| middle of the W | 2026-02-27 | ₹977.40 |
| 2nd bottom -4.1% | 2026-03-23 | ₹779.55 |
| Pivot | 2026-02-27 | ₹977.40 |
| Breakout | 2026-06-09 | ₹989.75 |
| Last close | 2026-12-07 | ₹871.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 93.1% from ₹572.00 (2024-10-25) to ₹1,104.30 (2025-10-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.1%); ranges 4.4%, 3.9%, 5.0%, 6.9%, 7.5%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 41.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-12); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 29.4% from the peak ₹1,104.30 (2025-10-17) to the low ₹779.55 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.4% against the Nifty 500's 14.3% over the same weeks: 2.1x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.7 months, 2025-10-17 to 2026-06-09 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹779.55 (2026-03-23) is -4.1% against the first ₹812.60 (2026-02-02) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹977.40 (2026-02-27) is 11.5% below the peak ₹1,104.30 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹977.40 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +6.5% against the 50-day average on 2026-06-09 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹989.75, +1.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-01-06 | Breakout on 2026-02-26 over the pivot ₹943.00 on volume +68.9% vs normal; last close ₹871.00, -7.6% from the pivot — since fallen below the base's last low | no | clear uptrend, base length, shakeout, no wedge |
| Flat base | 2026-01-06 | Breakout on 2026-02-26 over the pivot ₹950.45 on volume +68.9% vs normal; last close ₹871.00, -8.4% from the pivot | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
