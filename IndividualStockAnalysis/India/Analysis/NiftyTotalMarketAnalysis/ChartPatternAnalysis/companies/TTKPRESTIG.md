# TTKPRESTIG — TTK PRESTIGE LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 91 sessions; pivot ₹630.00 is 25.5% above the last close ₹502.05.** Does not qualify — fails clear uptrend, vs market, middle.

![weekly chart with the general market](../charts/TTKPRESTIG.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 695). Its size segment is the Nifty Microcap 250. Over the last year: the stock -21.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹502.05 | ₹742.90 | ₹423.00 | 32.4% | ₹530.75 | ₹561.34 | 458,724 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹742.90 | 2026-07-28 | ₹742.90 |
| 1st bottom | 2026-10-01 | ₹497.00 |
| middle of the W | 2026-11-06 | ₹630.00 |
| 2nd bottom -1.5% | 2026-12-07 | ₹489.70 |
| Pivot | 2026-11-06 | ₹630.00 |
| Last close | 2026-12-07 | ₹502.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.7% under the year's high ₹771.20 (2025-10-28); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 75.6% from ₹423.00 (2026-03-30) to ₹742.90 (2026-07-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 4.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 5.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-07); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 34.1% from the peak ₹742.90 (2026-07-28) to the low ₹489.70 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 34.1% against the Nifty 500's 10.0% over the same weeks: 3.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.3 months, 2026-07-28 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹489.70 (2026-12-07) is -1.5% against the first ₹497.00 (2026-10-01) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹630.00 (2026-11-06) is 15.2% below the peak ₹742.90 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹630.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-10-28 | Breakout on 2026-07-28 over the pivot ₹686.00 on volume +8593.5% vs normal; last close ₹502.05, -26.8% from the pivot — since fallen below the base's last low | no | clear uptrend, saucer shallow, rounded, vs market |
| Double bottom | 2025-10-28 | Breakout on 2026-06-30 over the pivot ₹613.50 on volume +51.7% vs normal; last close ₹502.05, -18.2% from the pivot | no | clear uptrend, vs market, base length, second bottom, middle |
| Flat base | 2026-05-12 | Breakout on 2026-06-30 over the pivot ₹602.70 on volume +51.7% vs normal; last close ₹502.05, -16.7% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth |
| Cup with handle | 2026-05-12 | Breakout on 2026-06-29 over the pivot ₹579.50 on volume -3.6% vs normal; last close ₹502.05, -13.4% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume |
| Double bottom | 2026-05-12 | Breakout on 2026-06-22 over the pivot ₹554.70 on volume -63.0% vs normal; last close ₹502.05, -9.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, shakeout, upper half, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
