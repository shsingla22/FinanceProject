# UJJIVANSFB — Ujjivan Small Finance Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 46 sessions; pivot ₹62.85 is 15.8% above the last close ₹54.28.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/UJJIVANSFB.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -2.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹54.28 | ₹73.94 | ₹49.24 | 26.6% | ₹58.27 | ₹61.71 | 19,519,683 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹68.30 | 2026-09-30 | ₹68.30 |
| 1st bottom | 2026-10-30 | ₹53.00 |
| middle of the W | 2026-11-25 | ₹62.85 |
| 2nd bottom +0.5% | 2026-12-04 | ₹53.25 |
| Pivot | 2026-11-25 | ₹62.85 |
| Last close | 2026-12-07 | ₹54.28 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.6% under the year's high ₹73.94 (2026-08-20); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 55.8% from ₹43.85 (2025-09-26) to ₹68.30 (2026-09-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 9.6%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 97.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 22.4% from the peak ₹68.30 (2026-09-30) to the low ₹53.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.4% against the Nifty 500's 3.8% over the same weeks: 5.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.2 months, 2026-09-30 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹53.25 (2026-12-04) is +0.5% against the first ₹53.00 (2026-10-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹62.85 (2026-11-25) is 8.0% below the peak ₹68.30 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹62.85 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-01-23 | Breakout on 2026-07-23 over the pivot ₹68.00 on volume +992.4% vs normal; last close ₹54.28, -20.2% from the pivot | no | short advance, on top |
| Base on top of base | 2025-11-26 | Breakout on 2026-01-05 over the pivot ₹56.30 on volume +301.9% vs normal; last close ₹54.28, -3.6% from the pivot (the same base also meets the ascending base and flat base rules) | no | market new lows |
| Cup with handle | 2025-12-01 | Breakout on 2026-01-02 over the pivot ₹55.10 on volume +59.0% vs normal; last close ₹54.28, -1.5% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2025-12-01 | Breakout on 2026-01-02 over the pivot ₹55.10 on volume +59.0% vs normal; last close ₹54.28, -1.5% from the pivot | no | depth, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
