# CSBBANK — CSB Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 161 sessions; pivot ₹376.55 is 29.1% above the last close ₹291.75.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/CSBBANK.png)

**The market around it.** It ranks 779 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -30.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹291.75 | ₹574.40 | ₹286.00 | 49.2% | ₹302.83 | ₹327.26 | 480,142 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹417.20 | 2026-04-16 | ₹417.20 |
| 1st bottom | 2026-06-29 | ₹317.35 |
| middle of the W | 2026-07-15 | ₹376.55 |
| 2nd bottom -1.4% | 2026-08-18 | ₹312.95 |
| Pivot | 2026-07-15 | ₹376.55 |
| Last close | 2026-12-07 | ₹291.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.4% under the year's high ₹574.40 (2026-01-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.1% from ₹287.55 (2025-04-07) to ₹417.20 (2026-04-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 6.1%, 5.5%, 11.4%, 10.2%, 7.2%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 21.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-18, 2026-12-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.0% from the peak ₹417.20 (2026-04-16) to the low ₹312.95 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.0% against the Nifty 500's 4.7% over the same weeks: 5.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.7 months, 2026-04-16 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹312.95 (2026-08-18) is -1.4% against the first ₹317.35 (2026-06-29) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹376.55 (2026-07-15) is 9.7% below the peak ₹417.20 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹376.55 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-15 | Right side of the W forming for 100 sessions; pivot ₹340.90 is 16.8% above the last close ₹291.75 | no | clear uptrend, prior uptrend, vs market, second bottom, handle length, upper half, above 10wk, handle drop |
| Double bottom | 2026-08-27 | Right side of the W forming for 69 sessions; pivot ₹338.30 is 16.0% above the last close ₹291.75 | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, handle drop |
| Ascending base | 2026-09-22 | Ascending base forming for 52 sessions; pivot ₹340.90 is 16.8% above the last close ₹291.75 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, higher lows, market pullbacks |
| Flat base | 2025-11-10 | Breakout on 2025-12-31 over the pivot ₹447.00 on volume +148.6% vs normal; last close ₹291.75, -34.7% from the pivot — since fallen below the base's last low | no | flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
