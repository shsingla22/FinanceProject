# ARVINDFASN — Arvind Fashions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 235 sessions; pivot ₹495.00 is 39.9% above the last close ₹353.75.** Does not qualify — fails base length, second bottom.

![weekly chart with the general market](../charts/ARVINDFASN.png)

**The market around it.** It ranks 790 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -29.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹353.75 | ₹530.50 | ₹333.95 | 33.3% | ₹363.38 | ₹421.91 | 426,319 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹530.50 | 2025-12-24 | ₹530.50 |
| 1st bottom | 2026-03-30 | ₹366.20 |
| middle of the W | 2026-05-06 | ₹495.00 |
| 2nd bottom +2.0% | 2026-10-01 | ₹373.35 |
| Pivot | 2026-05-06 | ₹495.00 |
| Last close | 2026-12-07 | ₹353.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.4% under the year's high ₹579.00 (2025-09-17); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 65.7% from ₹320.20 (2025-04-07) to ₹530.50 (2025-12-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 9.3%, 4.8%, 9.1%, 5.3%, 10.3%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-20) traded 56.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-08, 2026-11-08, 2026-11-20, 2026-12-04); 2 such down week(s) (2026-07-24, 2026-11-13) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 31.0% from the peak ₹530.50 (2025-12-24) to the low ₹366.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.0% against the Nifty 500's 14.8% over the same weeks: 2.1x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.4 months, 2025-12-24 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹373.35 (2026-10-01) is +2.0% against the first ₹366.20 (2026-03-30) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹495.00 (2026-05-06) is 6.7% below the peak ₹530.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹495.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-06 | Breakout on 2026-06-17 over the pivot ₹479.85 on volume -1.5% vs normal; last close ₹353.75, -26.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
