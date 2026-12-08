# NESCO — NESCO Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 306 sessions; pivot ₹1,323.90 is 19.1% above the last close ₹1,111.70.** Does not qualify — fails vs market, base length, middle.

![weekly chart with the general market](../charts/NESCO.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -11.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,111.70 | ₹1,323.90 | ₹933.40 | 16.0% | ₹1,050.92 | ₹1,077.34 | 42,887 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,638.90 | 2025-09-11 | ₹1,638.90 |
| 1st bottom | 2026-03-30 | ₹996.00 |
| middle of the W | 2026-05-08 | ₹1,323.90 |
| 2nd bottom +0.6% | 2026-07-27 | ₹1,001.60 |
| Pivot | 2026-05-08 | ₹1,323.90 |
| Last close | 2026-12-07 | ₹1,111.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 94.5% from ₹842.60 (2025-03-03) to ₹1,638.90 (2025-09-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 7.1%, 3.5%, 3.2%, 3.7%, 9.9%, 1.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-16) traded 40.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03, 2026-07-31, 2026-09-11, 2026-12-04); 2 such down week(s) (2026-06-12, 2026-07-10) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 39.2% from the peak ₹1,638.90 (2025-09-11) to the low ₹996.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 39.2% against the Nifty 500's 14.8% over the same weeks: 2.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 14.8 months, 2025-09-11 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,001.60 (2026-07-27) is +0.6% against the first ₹996.00 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,323.90 (2026-05-08) is 19.2% below the peak ₹1,638.90 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,323.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-08 | Second base forming for 61 sessions; pivot ₹1,149.80 is 3.4% above the last close ₹1,111.70 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Cup with handle | 2026-09-08 | Breakout on 2026-12-01 over the pivot ₹1,078.00 on volume +91.8% vs normal; last close ₹1,111.70, +3.1% from the pivot | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk |
| Double bottom | 2026-09-08 | Breakout on 2026-12-01 over the pivot ₹1,078.00 on volume +91.8% vs normal; last close ₹1,111.70, +3.1% from the pivot | no | clear uptrend, prior uptrend, depth, upper half, above 10wk |
| Cup with handle | 2026-07-06 | Breakout on 2026-09-08 over the pivot ₹1,095.00 on volume +287.2% vs normal; last close ₹1,111.70, +1.5% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-07-06 | Breakout on 2026-09-07 over the pivot ₹1,075.30 on volume +114.8% vs normal; last close ₹1,111.70, +3.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
