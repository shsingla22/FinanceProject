# SAGILITY — Sagility Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 67 sessions; pivot ₹46.70 is -0.8% above the last close ₹47.10.** Does not qualify — fails clear uptrend, depth.

![weekly chart with the general market](../charts/SAGILITY.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -5.3%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹47.10 | ₹54.30 | ₹35.83 | 13.3% | ₹44.74 | ₹43.34 | 41,416,303 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹47.49 | 2026-08-31 | ₹47.49 |
| 1st bottom | 2026-09-11 | ₹43.47 |
| middle of the W | 2026-09-21 | ₹46.70 |
| 2nd bottom -3.1% | 2026-09-29 | ₹42.11 |
| Pivot | 2026-09-21 | ₹46.70 |
| Last close | 2026-12-07 | ₹47.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.0% under the year's high ₹57.89 (2025-10-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.5% from ₹35.83 (2026-03-23) to ₹47.49 (2026-08-31) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 5.4%, 4.3%, 6.6%, 3.9%, 7.7%, 5.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 29.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 2 such down week(s) (2026-10-23, 2026-10-30) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 11.3% from the peak ₹47.49 (2026-08-31) to the low ₹42.11 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.3% against the Nifty 500's 5.8% over the same weeks: 2.0x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.2 months, 2026-08-31 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹42.11 (2026-09-29) is -3.1% against the first ₹43.47 (2026-09-11) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹46.70 (2026-09-21) is 1.7% below the peak ₹47.49 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹46.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-31 | Second base forming for 67 sessions; pivot ₹47.49 is 0.8% above the last close ₹47.10 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Base on top of base | 2026-11-23 | Second base forming for 10 sessions; pivot ₹47.31 is 0.4% above the last close ₹47.10 | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-10-23 | Breakout on 2026-11-20 over the pivot ₹45.16 on volume +13.5% vs normal; last close ₹47.10, +4.3% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, breakout volume |
| Base on top of base | 2026-07-30 | Breakout on 2026-08-28 over the pivot ₹46.24 on volume +133.8% vs normal; last close ₹47.10, +1.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Base on top of base | 2026-05-08 | Breakout on 2026-07-30 over the pivot ₹45.40 on volume +143.6% vs normal; last close ₹47.10, +3.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows |
| Base on top of base | 2026-07-10 | Breakout on 2026-07-27 over the pivot ₹42.99 on volume +500.1% vs normal; last close ₹47.10, +9.6% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-05-11 | Breakout on 2026-07-10 over the pivot ₹42.30 on volume +142.2% vs normal; last close ₹47.10, +11.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, above 10wk |
| Flat base | 2026-04-08 | Breakout on 2026-05-08 over the pivot ₹43.78 on volume +59.6% vs normal; last close ₹47.10, +7.6% from the pivot | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
