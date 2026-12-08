# SUNCLAY — SUNDARAM CLAYTON LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 300 sessions; pivot ₹1,573.40 is 58.6% above the last close ₹992.30.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, middle.

![weekly chart with the general market](../charts/SUNCLAY.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,060). It ranks 1,060 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -20.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹992.30 | ₹1,573.40 | ₹985.00 | 36.9% | ₹1,070.51 | ₹1,225.85 | 14,918 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,942.00 | 2025-09-19 | ₹1,942.00 |
| 1st bottom | 2026-01-27 | ₹1,112.80 |
| middle of the W | 2026-04-22 | ₹1,573.40 |
| 2nd bottom -2.3% | 2026-10-09 | ₹1,087.00 |
| Pivot | 2026-04-22 | ₹1,573.40 |
| Last close | 2026-12-07 | ₹992.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 33.8% under the year's high ₹2,934.00 (2025-01-09) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.0% from ₹1,617.80 (2025-08-29) to ₹1,942.00 (2025-09-19) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 6.6%; the stock's usual weekly range 11.0%); ranges 14.7%, 4.2%, 5.5%, 9.2%, 5.6%, 3.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-09, 2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 44.0% from the peak ₹1,942.00 (2025-09-19) to the low ₹1,087.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 44.0% against the Nifty 500's 14.8% over the same weeks: 3.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 14.6 months, 2025-09-19 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,087.00 (2026-10-09) is -2.3% against the first ₹1,112.80 (2026-01-27) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,573.40 (2026-04-22) is 19.0% below the peak ₹1,942.00 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,573.40 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-31 | Right side of the W forming for 67 sessions; pivot ₹1,185.00 is 19.4% above the last close ₹992.30 | no | clear uptrend, prior uptrend, vs market |
| Flat base | 2026-11-04 | Flat base forming for 23 sessions; pivot ₹1,185.00 is 19.4% above the last close ₹992.30 | no | clear uptrend, prior uptrend, flat length, flat depth, sideways |
| Double bottom | 2026-02-27 | Breakout on 2026-04-16 over the pivot ₹1,400.50 on volume -29.2% vs normal; last close ₹992.30, -29.1% from the pivot | no | clear uptrend, base length, breakout volume |
| Cup with handle | 2026-01-16 | Breakout on 2026-02-26 over the pivot ₹1,432.60 on volume +226.8% vs normal; last close ₹992.30, -30.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, no wedge |
| Double bottom | 2025-11-06 | Breakout on 2026-02-26 over the pivot ₹1,432.60 on volume +226.8% vs normal; last close ₹992.30, -30.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, second bottom, shakeout, upper half, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
