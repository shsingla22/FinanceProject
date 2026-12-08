# RTNINDIA — RattanIndia Enterprises Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 18 sessions; pivot ₹25.70 is 10.7% above the last close ₹23.22.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length.

![weekly chart with the general market](../charts/RTNINDIA.png)

**The market around it.** It ranks 942 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -45.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹23.22 | ₹44.10 | ₹22.52 | 47.3% | ₹24.46 | ₹29.25 | 1,149,148 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹26.77 | 2026-11-11 | ₹26.77 |
| 1st bottom | 2026-11-19 | ₹23.91 |
| middle of the W | 2026-11-26 | ₹25.70 |
| 2nd bottom -3.4% | 2026-12-07 | ₹23.10 |
| Pivot | 2026-11-26 | ₹25.70 |
| Last close | 2026-12-07 | ₹23.22 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 49.2% under the year's high ₹52.66 (2025-11-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.9% from ₹22.52 (2026-10-23) to ₹26.77 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 5.5%; the stock's usual weekly range 9.2%); ranges 4.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 26.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.7% from the peak ₹26.77 (2026-11-11) to the low ₹23.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.7% against the Nifty 500's 1.4% over the same weeks: 9.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.9 months, 2026-11-11 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹23.10 (2026-12-07) is -3.4% against the first ₹23.91 (2026-11-19) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹25.70 (2026-11-26) is 4.0% below the peak ₹26.77 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹25.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹26.77 is 15.3% above the last close ₹23.22 | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
