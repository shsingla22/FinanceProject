# ASIANHOTNR — ASIAN HOTELS (NORTH) LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 22 sessions; pivot ₹338.90 is 7.6% above the last close ₹314.95.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/ASIANHOTNR.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,244). It ranks 1,244 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -4.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹314.95 | ₹423.80 | ₹247.50 | 25.7% | ₹317.00 | ₹320.80 | 20,033 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹346.95 | 2026-11-05 | ₹346.95 |
| 1st bottom | 2026-11-16 | ₹305.00 |
| middle of the W | 2026-11-30 | ₹338.90 |
| 2nd bottom +0.9% | 2026-12-07 | ₹307.65 |
| Pivot | 2026-11-30 | ₹338.90 |
| Last close | 2026-12-07 | ₹314.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.1% under the year's high ₹423.80 (2026-09-08) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 40.2% from ₹247.50 (2026-02-13) to ₹346.95 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 5.5%; the stock's usual weekly range 9.1%); ranges 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 26.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 1 such down week(s) (2026-12-04) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 12.1% from the peak ₹346.95 (2026-11-05) to the low ₹305.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.1% against the Nifty 500's 0.6% over the same weeks: 21.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-05 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹307.65 (2026-12-07) is +0.9% against the first ₹305.00 (2026-11-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹338.90 (2026-11-30) is 2.3% below the peak ₹346.95 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹338.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Flat base forming for 22 sessions; pivot ₹346.95 is 10.2% above the last close ₹314.95 | no | clear uptrend, flat length, flat depth |
| Base on top of base | 2026-07-06 | Breakout on 2026-09-08 over the pivot ₹402.55 on volume +71.6% vs normal; last close ₹314.95, -21.8% from the pivot | no | clear uptrend, prior uptrend, on top, market new lows |
| Cup with handle | 2026-04-06 | Breakout on 2026-07-03 over the pivot ₹319.00 on volume +547.0% vs normal; last close ₹314.95, -1.3% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, upper half, above 10wk |
| Base on top of base | 2026-05-27 | Breakout on 2026-07-03 over the pivot ₹319.00 on volume +547.0% vs normal; last close ₹314.95, -1.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2026-04-06 | Breakout on 2026-05-26 over the pivot ₹308.55 on volume -1.4% vs normal; last close ₹314.95, +2.1% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
