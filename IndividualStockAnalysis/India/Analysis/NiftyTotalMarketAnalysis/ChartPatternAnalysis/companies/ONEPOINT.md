# ONEPOINT — ONE POINT ONE SOL LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-12-03 over the pivot ₹78.21 on volume -42.9% vs normal; last close ₹82.50, +5.5% from the pivot.** Does not qualify — fails vs market, base length, breakout volume.

![weekly chart with the general market](../charts/ONEPOINT.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,211). It ranks 1,211 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +44.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹82.50 | ₹87.60 | ₹40.58 | 5.8% | ₹76.28 | ₹64.80 | 3,550,312 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹87.60 | 2026-10-14 | ₹87.60 |
| 1st bottom | 2026-10-26 | ₹67.23 |
| middle of the W | 2026-11-09 | ₹78.21 |
| 2nd bottom -0.2% | 2026-11-25 | ₹67.10 |
| Pivot | 2026-11-09 | ₹78.21 |
| Breakout | 2026-12-03 | ₹79.15 |
| Last close | 2026-12-07 | ₹82.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 115.9% from ₹40.58 (2026-03-30) to ₹87.60 (2026-10-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.5%; the stock's usual weekly range 9.1%); ranges 11.1%, 12.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 32.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 23.4% from the peak ₹87.60 (2026-10-14) to the low ₹67.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.4% against the Nifty 500's 3.8% over the same weeks: 6.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.6 months, 2026-10-14 to 2026-12-03 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹67.10 (2026-11-25) is -0.2% against the first ₹67.23 (2026-10-26) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹78.21 (2026-11-09) is 10.7% below the peak ₹87.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹78.21 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | -42.9% against the 50-day average on 2026-12-03 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹79.15, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-09 | Breakout on 2026-12-03 over the pivot ₹78.21 on volume -42.9% vs normal; last close ₹82.50, +5.5% from the pivot | no | clear uptrend, flat length, breakout volume |
| Cup with handle | 2026-08-13 | Breakout on 2026-09-22 over the pivot ₹61.38 on volume +496.5% vs normal; last close ₹82.50, +34.4% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2026-05-29 | Breakout on 2026-09-22 over the pivot ₹62.43 on volume +496.5% vs normal; last close ₹82.50, +32.1% from the pivot | no | vs market, second bottom, upper half, above 10wk, no wedge, handle drop |
| Ascending base | 2026-06-17 | Breakout on 2026-09-22 over the pivot ₹62.43 on volume +496.5% vs normal; last close ₹82.50, +32.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, three pullbacks, market pullbacks |
| Base on top of base | 2026-05-04 | Breakout on 2026-05-27 over the pivot ₹63.90 on volume +80.9% vs normal; last close ₹82.50, +29.1% from the pivot | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-01-19 | Breakout on 2026-05-04 over the pivot ₹56.65 on volume +135.0% vs normal; last close ₹82.50, +45.6% from the pivot | no | clear uptrend, rounded |
| Double bottom | 2025-05-20 | Breakout on 2026-05-04 over the pivot ₹56.65 on volume +135.0% vs normal; last close ₹82.50, +45.6% from the pivot | no | clear uptrend, vs market, base length, upper half |
| Base on top of base | 2025-12-01 | Breakout on 2025-12-26 over the pivot ₹57.86 on volume +100.3% vs normal; last close ₹82.50, +42.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
