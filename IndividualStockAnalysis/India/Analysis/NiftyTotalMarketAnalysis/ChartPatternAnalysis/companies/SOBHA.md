# SOBHA — Sobha Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 227 sessions; pivot ₹1,577.00 is 21.0% above the last close ₹1,303.20.** Does not qualify — fails base length, second bottom.

![weekly chart with the general market](../charts/SOBHA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -14.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,303.20 | ₹1,601.80 | ₹1,112.10 | 18.6% | ₹1,236.39 | ₹1,305.98 | 210,105 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,601.80 | 2026-01-06 | ₹1,601.80 |
| 1st bottom | 2026-04-02 | ₹1,130.00 |
| middle of the W | 2026-05-05 | ₹1,577.00 |
| 2nd bottom +1.3% | 2026-10-12 | ₹1,145.00 |
| Pivot | 2026-05-05 | ₹1,577.00 |
| Last close | 2026-12-07 | ₹1,303.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.5% under the year's high ₹1,732.50 (2025-07-22); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 49.0% from ₹1,075.30 (2025-04-07) to ₹1,601.80 (2026-01-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 16.6%, 5.7%, 6.4%, 6.0%, 7.1%, 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-27) traded 58.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 6 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-10, 2026-10-16, 2026-11-08, 2026-12-04); 4 such down week(s) (2026-05-08, 2026-07-24, 2026-10-09, 2026-10-23) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 29.5% from the peak ₹1,601.80 (2026-01-06) to the low ₹1,130.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.5% against the Nifty 500's 14.5% over the same weeks: 2.0x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.0 months, 2026-01-06 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,145.00 (2026-10-12) is +1.3% against the first ₹1,130.00 (2026-04-02) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,577.00 (2026-05-05) is 1.5% below the peak ₹1,601.80 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,577.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Breakout on 2026-11-30 over the pivot ₹1,329.90 on volume +451.8% vs normal; last close ₹1,303.20, -2.0% from the pivot | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
