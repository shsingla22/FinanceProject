# REDTAPE — Redtape Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 82 sessions; pivot ₹132.75 is 24.8% above the last close ₹106.39.** Does not qualify — fails vs market.

![weekly chart with the general market](../charts/REDTAPE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -18.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹106.39 | ₹158.99 | ₹101.00 | 33.1% | ₹106.92 | ₹121.73 | 710,671 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹148.49 | 2026-08-10 | ₹148.49 |
| 1st bottom | 2026-09-11 | ₹113.10 |
| middle of the W | 2026-09-15 | ₹132.75 |
| 2nd bottom -2.4% | 2026-10-08 | ₹110.42 |
| Pivot | 2026-09-15 | ₹132.75 |
| Last close | 2026-12-07 | ₹106.39 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.2% under the year's high ₹163.50 (2025-09-19); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.1% from ₹107.53 (2026-01-27) to ₹148.49 (2026-08-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 8.5%, 4.8%, 4.8%, 4.0%, 18.6%, 2.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 3.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.6% from the peak ₹148.49 (2026-08-10) to the low ₹110.42 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.6% against the Nifty 500's 9.0% over the same weeks: 2.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.9 months, 2026-08-10 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹110.42 (2026-10-08) is -2.4% against the first ₹113.10 (2026-09-11) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹132.75 (2026-09-15) is 10.6% below the peak ₹148.49 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹132.75 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-15 | Right side of the W forming for 57 sessions; pivot ₹123.75 is 16.3% above the last close ₹106.39 | no | clear uptrend, prior uptrend, vs market, base length, second bottom |
| Double bottom | 2026-07-06 | Breakout on 2026-08-07 over the pivot ₹139.44 on volume +43.1% vs normal; last close ₹106.39, -23.7% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Cup with handle | 2026-01-13 | Breakout on 2026-05-26 over the pivot ₹141.10 on volume +3400.6% vs normal; last close ₹106.39, -24.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, shakeout, upper half, above 10wk, no wedge, handle drop |
| Double bottom | 2025-09-19 | Breakout on 2026-05-26 over the pivot ₹141.10 on volume +3400.6% vs normal; last close ₹106.39, -24.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, middle, shakeout, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
