# ALOKINDS — Alok Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 41 sessions; pivot ₹8.64 is 9.1% above the last close ₹7.92.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/ALOKINDS.png)

**The market around it.** It ranks 943 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -52.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹7.92 | ₹17.69 | ₹6.92 | 55.2% | ₹8.20 | ₹10.03 | 16,217,882 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹9.47 | 2026-10-08 | ₹9.47 |
| 1st bottom | 2026-10-23 | ₹7.81 |
| middle of the W | 2026-11-05 | ₹8.64 |
| 2nd bottom -1.9% | 2026-11-25 | ₹7.66 |
| Pivot | 2026-11-05 | ₹8.64 |
| Last close | 2026-12-07 | ₹7.92 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 48.7% under the year's high ₹18.45 (2025-10-16) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 36.8% from ₹6.92 (2026-10-01) to ₹9.47 (2026-10-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.2%; the stock's usual weekly range 7.1%); ranges 4.9%, 5.4%, 1.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 4.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 19.1% from the peak ₹9.47 (2026-10-08) to the low ₹7.66 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.1% against the Nifty 500's 3.8% over the same weeks: 5.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.0 months, 2026-10-08 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹7.66 (2026-11-25) is -1.9% against the first ₹7.81 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹8.64 (2026-11-05) is 8.8% below the peak ₹9.47 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹8.64 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-08 | Flat base forming for 41 sessions; pivot ₹9.47 is 19.6% above the last close ₹7.92 | no | clear uptrend, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
