# TRANSRAILL — Transrail Lighting Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 46 sessions; pivot ₹466.90 is 11.7% above the last close ₹417.85.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length.

![weekly chart with the general market](../charts/TRANSRAILL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -33.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹417.85 | ₹644.90 | ₹400.65 | 35.2% | ₹437.82 | ₹463.91 | 820,780 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹498.00 | 2026-09-30 | ₹498.00 |
| 1st bottom | 2026-10-30 | ₹420.00 |
| middle of the W | 2026-11-05 | ₹466.90 |
| 2nd bottom +0.0% | 2026-11-25 | ₹420.00 |
| Pivot | 2026-11-05 | ₹466.90 |
| Last close | 2026-12-07 | ₹417.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 36.4% under the year's high ₹783.00 (2025-09-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.3% from ₹400.65 (2026-09-16) to ₹498.00 (2026-09-30) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 4.9%, 5.4%, 1.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 26.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.7% from the peak ₹498.00 (2026-09-30) to the low ₹420.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.7% against the Nifty 500's 3.8% over the same weeks: 4.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.2 months, 2026-09-30 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹420.00 (2026-11-25) is +0.0% against the first ₹420.00 (2026-10-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹466.90 (2026-11-05) is 6.2% below the peak ₹498.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹466.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-30 | Flat base forming for 46 sessions; pivot ₹498.00 is 19.2% above the last close ₹417.85 | no | clear uptrend, prior uptrend, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
