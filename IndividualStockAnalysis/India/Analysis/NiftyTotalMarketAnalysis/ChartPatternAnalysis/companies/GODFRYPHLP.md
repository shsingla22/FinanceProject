# GODFRYPHLP — Godfrey Phillips India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 196 sessions; pivot ₹2,491.70 is 40.6% above the last close ₹1,772.00.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/GODFRYPHLP.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -37.6%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,772.00 | ₹2,938.00 | ₹1,641.20 | 39.7% | ₹1,776.42 | ₹2,018.39 | 388,035 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹2,635.00 | 2026-02-19 | ₹2,635.00 |
| 1st bottom | 2026-03-23 | ₹1,832.10 |
| middle of the W | 2026-05-18 | ₹2,491.70 |
| 2nd bottom -3.4% | 2026-10-08 | ₹1,770.00 |
| Pivot | 2026-05-18 | ₹2,491.70 |
| Last close | 2026-12-07 | ₹1,772.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 33.2% under the year's high ₹3,947.00 (2025-09-16) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 63.5% from ₹1,611.85 (2025-02-12) to ₹2,635.00 (2026-02-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.9%; the stock's usual weekly range 9.9%); ranges 8.0%, 6.9%, 4.7%, 4.4%, 12.2%, 1.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 5.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 1 such down week(s) (2026-12-04) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 32.8% from the peak ₹2,635.00 (2026-02-19) to the low ₹1,770.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 32.8% against the Nifty 500's 12.6% over the same weeks: 2.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 9.6 months, 2026-02-19 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,770.00 (2026-10-08) is -3.4% against the first ₹1,832.10 (2026-03-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹2,491.70 (2026-05-18) is 5.4% below the peak ₹2,635.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹2,491.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
