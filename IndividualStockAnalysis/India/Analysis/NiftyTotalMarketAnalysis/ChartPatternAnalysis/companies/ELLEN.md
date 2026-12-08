# ELLEN — Ellenbarrie Industrial Gases Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 47 sessions; pivot ₹352.40 is 25.6% above the last close ₹280.60.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/ELLEN.png)

**The market around it.** It ranks 818 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -27.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹280.60 | ₹400.50 | ₹175.00 | 29.9% | ₹301.05 | ₹303.55 | 689,134 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹394.95 | 2026-09-29 | ₹394.95 |
| 1st bottom | 2026-10-23 | ₹297.00 |
| middle of the W | 2026-11-04 | ₹352.40 |
| 2nd bottom -3.7% | 2026-11-06 | ₹286.00 |
| Pivot | 2026-11-04 | ₹352.40 |
| Last close | 2026-12-07 | ₹280.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.3% under the year's high ₹536.20 (2025-09-22) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 125.7% from ₹175.00 (2026-03-17) to ₹394.95 (2026-09-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.8%; the stock's usual weekly range 9.6%); ranges 22.1%, 5.3%, 11.1%, 10.9%, 8.1%, 3.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 6.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 27.6% from the peak ₹394.95 (2026-09-29) to the low ₹286.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.6% against the Nifty 500's 3.8% over the same weeks: 7.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.3 months, 2026-09-29 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹286.00 (2026-11-06) is -3.7% against the first ₹297.00 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹352.40 (2026-11-04) is 10.8% below the peak ₹394.95 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹352.40 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-14 | Breakout on 2026-09-09 over the pivot ₹338.20 on volume +416.1% vs normal; last close ₹280.60, -17.0% from the pivot | no | clear uptrend, depth, vs market, base length |
| Base on top of base | 2026-08-13 | Breakout on 2026-09-09 over the pivot ₹343.95 on volume +416.1% vs normal; last close ₹280.60, -18.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Base on top of base | 2026-07-13 | Breakout on 2026-08-12 over the pivot ₹315.25 on volume +612.3% vs normal; last close ₹280.60, -11.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows |
| Flat base | 2026-06-18 | Breakout on 2026-07-13 over the pivot ₹294.95 on volume +162.5% vs normal; last close ₹280.60, -4.9% from the pivot | no | clear uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
