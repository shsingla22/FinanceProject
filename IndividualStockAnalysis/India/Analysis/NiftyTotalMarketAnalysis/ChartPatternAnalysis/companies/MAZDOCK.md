# MAZDOCK — Mazagoan Dock Shipbuilders Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-08-26 over the pivot ₹2,597.00 on volume +105.1% vs normal; last close ₹1,940.00, -25.3% from the pivot.** Does not qualify — fails clear uptrend, vs market.

![weekly chart with the general market](../charts/MAZDOCK.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -27.4%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,940.00 | ₹2,810.00 | ₹1,687.50 | 31.0% | ₹1,902.28 | ₹2,243.81 | 923,157 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹2,810.00 | 2026-04-29 | ₹2,810.00 |
| 1st bottom | 2026-06-11 | ₹2,315.10 |
| middle of the W | 2026-07-03 | ₹2,597.00 |
| 2nd bottom -1.9% | 2026-07-30 | ₹2,270.10 |
| Pivot | 2026-07-03 | ₹2,597.00 |
| Breakout | 2026-08-26 | ₹2,625.00 |
| Last close | 2026-12-07 | ₹1,940.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.6% under the year's high ₹3,775.00 (2025-05-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 36.6% from ₹2,057.40 (2026-03-30) to ₹2,810.00 (2026-04-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 5.5%, 8.2%, 4.6%, 3.2%, 5.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 45.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 19.2% from the peak ₹2,810.00 (2026-04-29) to the low ₹2,270.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.2% against the Nifty 500's 4.7% over the same weeks: 4.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.9 months, 2026-04-29 to 2026-08-26 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹2,270.10 (2026-07-30) is -1.9% against the first ₹2,315.10 (2026-06-11) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹2,597.00 (2026-07-03) is 7.6% below the peak ₹2,810.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹2,597.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +105.1% against the 50-day average on 2026-08-26 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,625.00, +1.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-11-20 | Breakout on 2026-04-21 over the pivot ₹2,635.90 on volume +3.3% vs normal; last close ₹1,940.00, -26.4% from the pivot | no | clear uptrend, vs market, breakout volume |
| Double bottom | 2026-02-01 | Breakout on 2026-04-16 over the pivot ₹2,560.00 on volume -9.1% vs normal; last close ₹1,940.00, -24.2% from the pivot | no | clear uptrend, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
