# HUDCO — Housing & Urban Development Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 261 sessions; pivot ₹235.50 is 55.9% above the last close ₹151.04.** Does not qualify — fails base length.

![weekly chart with the general market](../charts/HUDCO.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -36.7%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹151.04 | ₹240.90 | ₹141.81 | 37.3% | ₹156.19 | ₹181.32 | 3,459,889 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹246.85 | 2025-11-18 | ₹246.85 |
| 1st bottom | 2026-03-30 | ₹159.00 |
| middle of the W | 2026-05-08 | ₹235.50 |
| 2nd bottom -2.0% | 2026-10-06 | ₹155.80 |
| Pivot | 2026-05-08 | ₹235.50 |
| Last close | 2026-12-07 | ₹151.04 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 6.0% under the year's high ₹262.70 (2024-12-17); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 55.4% from ₹158.85 (2025-03-03) to ₹246.85 (2025-11-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 13.5%, 8.7%, 5.9%, 6.9%, 9.3%, 1.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 5.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 1 such down week(s) (2026-10-09) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 36.9% from the peak ₹246.85 (2025-11-18) to the low ₹155.80 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 36.9% against the Nifty 500's 14.8% over the same weeks: 2.5x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 12.6 months, 2025-11-18 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹155.80 (2026-10-06) is -2.0% against the first ₹159.00 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹235.50 (2026-05-08) is 4.6% below the peak ₹246.85 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹235.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-11 | Right side of the W forming for 18 sessions; pivot ₹167.30 is 10.8% above the last close ₹151.04 | no | clear uptrend, prior uptrend, vs market, base length, second bottom |
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹175.21 is 16.0% above the last close ₹151.04 | no | clear uptrend, prior uptrend, flat length, sideways |
| Double bottom | 2026-01-05 | Breakout on 2026-04-23 over the pivot ₹202.94 on volume +59.3% vs normal; last close ₹151.04, -25.6% from the pivot | no | vs market, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
