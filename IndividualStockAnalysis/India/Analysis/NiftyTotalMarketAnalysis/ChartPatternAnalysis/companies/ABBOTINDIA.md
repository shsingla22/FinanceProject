# ABBOTINDIA — Abbott India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 95 sessions; pivot ₹28,635.00 is 3.8% above the last close ₹27,575.00.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, second bottom.

![weekly chart with the general market](../charts/ABBOTINDIA.png)

**The market around it.** Its size segment is the Nifty 500. Over the last year: the stock -7.5%, Nifty 500 +1.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹27,575.00 | ₹30,200.00 | ₹24,650.00 | 8.7% | ₹26,496.50 | ₹26,688.83 | 8,963 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹28,940.00 | 2026-07-22 | ₹28,940.00 |
| 1st bottom | 2026-07-31 | ₹27,430.00 |
| middle of the W | 2026-08-13 | ₹28,635.00 |
| 2nd bottom -5.6% | 2026-08-21 | ₹25,905.00 |
| Pivot | 2026-08-13 | ₹28,635.00 |
| Last close | 2026-12-07 | ₹27,575.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.0% under the year's high ₹35,310.00 (2025-07-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.1% from ₹25,150.00 (2026-04-24) to ₹28,940.00 (2026-07-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.5%; the stock's usual weekly range 4.1%); ranges 6.8%, 3.8%, 4.8%, 6.6%, 5.8%, 1.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 44.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-08-21) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.5% from the peak ₹28,940.00 (2026-07-22) to the low ₹25,905.00 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.5% against the Nifty 500's 1.8% over the same weeks: 6.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.5 months, 2026-07-22 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹25,905.00 (2026-08-21) is -5.6% against the first ₹27,430.00 (2026-07-31) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹28,635.00 (2026-08-13) is 1.1% below the peak ₹28,940.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹28,635.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-22 | Second base forming for 95 sessions; pivot ₹28,940.00 is 5.0% above the last close ₹27,575.00 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Base on top of base | 2026-11-04 | Breakout on 2026-12-03 over the pivot ₹27,930.00 on volume +82.7% vs normal; last close ₹27,575.00, -1.3% from the pivot | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2026-09-29 | Breakout on 2026-11-04 over the pivot ₹26,550.00 on volume +194.9% vs normal; last close ₹27,575.00, +3.9% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length |
| Double bottom | 2025-12-31 | Breakout on 2026-07-21 over the pivot ₹28,490.00 on volume +37.5% vs normal; last close ₹27,575.00, -3.2% from the pivot | no | clear uptrend, prior uptrend, base length, breakout volume |
| Base on top of base | 2026-05-11 | Breakout on 2026-07-21 over the pivot ₹28,345.00 on volume +37.5% vs normal; last close ₹27,575.00, -2.7% from the pivot | no | clear uptrend, prior uptrend, market new lows, breakout volume |
| Double bottom | 2026-05-18 | Breakout on 2026-07-06 over the pivot ₹26,770.00 on volume +96.5% vs normal; last close ₹27,575.00, +3.0% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length |
| Double bottom | 2026-03-05 | Breakout on 2026-05-06 over the pivot ₹26,150.00 on volume +72.1% vs normal; last close ₹27,575.00, +5.4% from the pivot | no | clear uptrend, prior uptrend, depth, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
