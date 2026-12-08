# CIPLA — Cipla Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-11-25 over the pivot ₹1,421.00 on volume +126.5% vs normal; last close ₹1,488.00, +4.7% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/CIPLA.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -2.3%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,488.00 | ₹1,539.70 | ₹1,165.70 | 3.4% | ₹1,395.35 | ₹1,406.50 | 1,564,432 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,491.20 | 2026-07-29 | ₹1,491.20 |
| 1st bottom | 2026-09-16 | ₹1,344.30 |
| middle of the W | 2026-09-25 | ₹1,421.00 |
| 2nd bottom -3.9% | 2026-10-08 | ₹1,292.00 |
| Pivot | 2026-09-25 | ₹1,421.00 |
| Breakout | 2026-11-25 | ₹1,433.20 |
| Last close | 2026-12-07 | ₹1,488.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.9% under the year's high ₹1,673.00 (2025-10-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.9% from ₹1,165.70 (2026-04-02) to ₹1,491.20 (2026-07-29) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.2%; the stock's usual weekly range 3.6%); ranges 3.2%, 4.5%, 3.7%, 2.1%, 3.8%, 5.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 70.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08, 2026-11-20); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.4% from the peak ₹1,491.20 (2026-07-29) to the low ₹1,292.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.4% against the Nifty 500's 9.2% over the same weeks: 1.5x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.9 months, 2026-07-29 to 2026-11-25 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,292.00 (2026-10-08) is -3.9% against the first ₹1,344.30 (2026-09-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,421.00 (2026-09-25) is 4.7% below the peak ₹1,491.20 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,421.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +126.5% against the 50-day average on 2026-11-25 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,433.20, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-01-06 | Breakout on 2026-05-14 over the pivot ₹1,379.50 on volume +403.3% vs normal; last close ₹1,488.00, +7.9% from the pivot | no | prior uptrend, rounded, upper half, above 10wk |
| Flat base | 2026-02-26 | Breakout on 2026-05-14 over the pivot ₹1,379.50 on volume +403.3% vs normal; last close ₹1,488.00, +7.9% from the pivot | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
