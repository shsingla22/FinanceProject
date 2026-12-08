# ORISSAMINE — ORISSA MIN DEV CO LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 290 sessions; pivot ₹5,199.00 is 63.8% above the last close ₹3,173.60.** Does not qualify — fails clear uptrend, depth, vs market, base length, middle.

![weekly chart with the general market](../charts/ORISSAMINE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,133). It ranks 1,133 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -35.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,173.60 | ₹5,285.90 | ₹3,026.60 | 40.0% | ₹3,327.96 | ₹3,815.09 | 6,077 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹6,138.90 | 2025-10-06 | ₹6,138.90 |
| 1st bottom | 2026-03-30 | ₹3,100.50 |
| middle of the W | 2026-08-12 | ₹5,199.00 |
| 2nd bottom -2.4% | 2026-10-23 | ₹3,026.60 |
| Pivot | 2026-08-12 | ₹5,199.00 |
| Last close | 2026-12-07 | ₹3,173.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 36.8% under the year's high ₹9,721.05 (2024-10-10) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 42.4% from ₹4,310.00 (2025-04-07) to ₹6,138.90 (2025-10-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 9.8%, 6.7%, 4.6%, 3.5%, 5.5%, 2.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 4.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 50.7% from the peak ₹6,138.90 (2025-10-06) to the low ₹3,026.60 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 50.7% against the Nifty 500's 14.8% over the same weeks: 3.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 14.0 months, 2025-10-06 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹3,026.60 (2026-10-23) is -2.4% against the first ₹3,100.50 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹5,199.00 (2026-08-12) is 15.3% below the peak ₹6,138.90 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹5,199.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹3,600.00 is 13.4% above the last close ₹3,173.60 | no | clear uptrend, prior uptrend, flat length |
| Double bottom | 2026-04-16 | Breakout on 2026-08-11 over the pivot ₹4,478.10 on volume -23.1% vs normal; last close ₹3,173.60, -29.1% from the pivot | no | clear uptrend, vs market, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
