# SUNTECK — Sunteck Realty Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 157 sessions; pivot ₹343.00 is 6.9% above the last close ₹320.95.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/SUNTECK.png)

**The market around it.** It ranks 908 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -23.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹320.95 | ₹443.30 | ₹258.50 | 27.6% | ₹301.03 | ₹300.81 | 660,738 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹382.40 | 2026-04-22 | ₹382.40 |
| 1st bottom | 2026-06-11 | ₹272.50 |
| middle of the W | 2026-07-06 | ₹343.00 |
| 2nd bottom -0.2% | 2026-09-16 | ₹272.00 |
| Pivot | 2026-07-06 | ₹343.00 |
| Last close | 2026-12-07 | ₹320.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.1% under the year's high ₹478.75 (2025-06-09) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.2% from ₹270.75 (2026-03-30) to ₹382.40 (2026-04-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 8.8%, 6.5%, 5.5%, 7.3%, 5.0%, 4.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 13.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 1 such down week(s) (2026-10-23) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 28.9% from the peak ₹382.40 (2026-04-22) to the low ₹272.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.9% against the Nifty 500's 5.6% over the same weeks: 5.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.5 months, 2026-04-22 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹272.00 (2026-09-16) is -0.2% against the first ₹272.50 (2026-06-11) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹343.00 (2026-07-06) is 10.3% below the peak ₹382.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹343.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-09-18 | Breakout on 2026-11-08 over the pivot ₹299.30 on volume -92.3% vs normal; last close ₹320.95, +7.2% from the pivot | no | clear uptrend, prior uptrend, higher lows, market pullbacks, breakout volume |
| Double bottom | 2026-08-25 | Breakout on 2026-11-06 over the pivot ₹298.00 on volume -79.9% vs normal; last close ₹320.95, +7.7% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
