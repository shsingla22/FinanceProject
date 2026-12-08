# SIEMENS — Siemens Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 71 sessions; pivot ₹3,954.30 is 7.7% above the last close ₹3,672.00.** Does not qualify — fails second bottom.

![weekly chart with the general market](../charts/SIEMENS.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +10.9%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,672.00 | ₹4,149.40 | ₹2,826.00 | 11.5% | ₹3,561.08 | ₹3,716.13 | 247,443 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹4,149.40 | 2026-08-25 | ₹4,149.40 |
| 1st bottom | 2026-09-16 | ₹3,682.40 |
| middle of the W | 2026-09-22 | ₹3,954.30 |
| 2nd bottom -4.9% | 2026-10-09 | ₹3,502.00 |
| Pivot | 2026-09-22 | ₹3,954.30 |
| Last close | 2026-12-07 | ₹3,672.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 46.8% from ₹2,826.00 (2026-01-21) to ₹4,149.40 (2026-08-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.4%); ranges 10.7%, 4.9%, 6.2%, 4.5%, 4.8%, 1.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 7.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.6% from the peak ₹4,149.40 (2026-08-25) to the low ₹3,502.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.6% against the Nifty 500's 8.5% over the same weeks: 1.8x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.4 months, 2026-08-25 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹3,502.00 (2026-10-09) is -4.9% against the first ₹3,682.40 (2026-09-16) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹3,954.30 (2026-09-22) is 4.7% below the peak ₹4,149.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹3,954.30 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 16 sessions; pivot ₹3,792.20 is 3.3% above the last close ₹3,672.00 | no | flat length |
| Base on top of base | 2026-08-04 | Breakout on 2026-08-24 over the pivot ₹4,097.90 on volume +263.7% vs normal; last close ₹3,672.00, -10.4% from the pivot — since fallen below the base's last low | no | second length, market new lows |
| Base on top of base | 2026-04-22 | Breakout on 2026-08-04 over the pivot ₹3,937.30 on volume +155.5% vs normal; last close ₹3,672.00, -6.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-06-23 | Breakout on 2026-08-03 over the pivot ₹3,855.00 on volume +38.3% vs normal; last close ₹3,672.00, -4.7% from the pivot | no | depth, vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume |
| Double bottom | 2026-05-29 | Breakout on 2026-08-03 over the pivot ₹3,855.00 on volume +38.3% vs normal; last close ₹3,672.00, -4.7% from the pivot | no | vs market, base length, shakeout, upper half, above 10wk, breakout volume |
| Flat base | 2026-02-27 | Breakout on 2026-04-15 over the pivot ₹3,440.00 on volume +420.7% vs normal; last close ₹3,672.00, +6.7% from the pivot | no | clear uptrend, flat depth |
| Base on top of base | 2025-09-15 | Breakout on 2026-02-27 over the pivot ₹3,396.00 on volume +135.2% vs normal; last close ₹3,672.00, +8.1% from the pivot (the same base also meets the base on top of base rules) | no | clear uptrend, on top |
| Base on top of base | 2026-02-04 | Breakout on 2026-02-24 over the pivot ₹3,324.60 on volume +39.7% vs normal; last close ₹3,672.00, +10.4% from the pivot | no | second length, market new lows, breakout volume |
| Flat base | 2026-01-08 | Breakout on 2026-02-03 over the pivot ₹3,152.50 on volume +57.1% vs normal; last close ₹3,672.00, +16.5% from the pivot | no | flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
