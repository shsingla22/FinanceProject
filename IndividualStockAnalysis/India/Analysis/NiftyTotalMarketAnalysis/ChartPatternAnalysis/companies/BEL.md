# BEL — Bharat Electronics Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 115 sessions; pivot ₹429.90 is 2.1% above the last close ₹420.90.** Does not qualify — fails prior uptrend, vs market, second bottom.

![weekly chart with the general market](../charts/BEL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +0.9%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹420.90 | ₹473.45 | ₹354.55 | 11.1% | ₹393.04 | ₹401.97 | 11,423,625 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹435.00 | 2026-06-23 | ₹435.00 |
| 1st bottom | 2026-06-29 | ₹403.55 |
| middle of the W | 2026-07-06 | ₹429.90 |
| 2nd bottom -5.3% | 2026-07-29 | ₹382.20 |
| Pivot | 2026-07-06 | ₹429.90 |
| Last close | 2026-12-07 | ₹420.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.1% under the year's high ₹473.45 (2026-03-06); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.4% from ₹361.20 (2025-08-28) to ₹435.00 (2026-06-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 8.6%, 3.7%, 2.9%, 4.5%, 4.3%, 1.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 60.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 1 such down week(s) (2026-07-31) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 12.1% from the peak ₹435.00 (2026-06-23) to the low ₹382.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.1% against the Nifty 500's 2.2% over the same weeks: 5.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 5.5 months, 2026-06-23 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹382.20 (2026-07-29) is -5.3% against the first ₹403.55 (2026-06-29) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹429.90 (2026-07-06) is 1.2% below the peak ₹435.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹429.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-12 | Breakout on 2026-11-27 over the pivot ₹410.00 on volume +51.8% vs normal; last close ₹420.90, +2.7% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-08-18 | Breakout on 2026-11-12 over the pivot ₹404.50 on volume +7.1% vs normal; last close ₹420.90, +4.1% from the pivot | no | clear uptrend, prior uptrend, rounded, shakeout, no wedge, breakout volume |
| Double bottom | 2026-08-18 | Breakout on 2026-11-04 over the pivot ₹383.85 on volume +126.9% vs normal; last close ₹420.90, +9.7% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, upper half, above 10wk |
| Double bottom | 2026-04-20 | Breakout on 2026-06-18 over the pivot ₹426.10 on volume +80.8% vs normal; last close ₹420.90, -1.2% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk |
| Base on top of base | 2026-01-28 | Breakout on 2026-03-06 over the pivot ₹467.90 on volume +37.0% vs normal; last close ₹420.90, -10.0% from the pivot (the same base also meets the flat base rules) | no | breakout volume |
| Saucer with handle | 2025-07-01 | Breakout on 2026-01-28 over the pivot ₹431.00 on volume +448.2% vs normal; last close ₹420.90, -2.3% from the pivot | no | vs market, handle length, upper half, above 10wk |
| Base on top of base | 2026-01-05 | Breakout on 2026-01-28 over the pivot ₹424.55 on volume +448.2% vs normal; last close ₹420.90, -0.9% from the pivot | no | second length |
| Cup with handle | 2025-11-03 | Breakout on 2026-01-05 over the pivot ₹407.55 on volume +90.8% vs normal; last close ₹420.90, +3.3% from the pivot | no | depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2025-11-03 | Breakout on 2026-01-05 over the pivot ₹407.55 on volume +90.8% vs normal; last close ₹420.90, +3.3% from the pivot | no | depth, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
