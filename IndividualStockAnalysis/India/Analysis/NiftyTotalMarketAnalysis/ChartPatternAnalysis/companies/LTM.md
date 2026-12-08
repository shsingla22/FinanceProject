# LTM — LTM Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 81 sessions; pivot ₹4,419.50 is -1.1% above the last close ₹4,470.50.** Does not qualify — fails clear uptrend, vs market.

![weekly chart with the general market](../charts/LTM.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -27.3%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,470.50 | ₹6,429.50 | ₹3,528.00 | 30.5% | ₹4,262.58 | ₹4,207.22 | 446,060 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹4,850.00 | 2026-08-11 | ₹4,850.00 |
| 1st bottom | 2026-10-07 | ₹3,905.60 |
| middle of the W | 2026-10-16 | ₹4,419.50 |
| 2nd bottom +0.5% | 2026-10-28 | ₹3,926.00 |
| Pivot | 2026-10-16 | ₹4,419.50 |
| Last close | 2026-12-07 | ₹4,470.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.6% under the year's high ₹6,429.50 (2026-01-19) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 37.5% from ₹3,528.00 (2026-06-30) to ₹4,850.00 (2026-08-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 8.3%, 4.0%, 7.8%, 5.5%, 5.5%, 6.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 71.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-23) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 19.5% from the peak ₹4,850.00 (2026-08-11) to the low ₹3,905.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.5% against the Nifty 500's 7.7% over the same weeks: 2.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.9 months, 2026-08-11 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹3,926.00 (2026-10-28) is +0.5% against the first ₹3,905.60 (2026-10-07) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹4,419.50 (2026-10-16) is 8.9% below the peak ₹4,850.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹4,419.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-06 | Breakout on 2026-12-07 over the pivot ₹4,421.20 on volume +333.6% vs normal; last close ₹4,470.50, +1.1% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-11-06 | Breakout on 2026-12-07 over the pivot ₹4,421.20 on volume +333.6% vs normal; last close ₹4,470.50, +1.1% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom |
| Flat base | 2026-08-11 | Flat base forming for 81 sessions; pivot ₹4,850.00 is 8.5% above the last close ₹4,470.50 | no | clear uptrend, flat depth |
| Base on top of base | 2025-12-05 | Breakout on 2026-01-19 over the pivot ₹6,380.00 on volume +89.9% vs normal; last close ₹4,470.50, -29.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
