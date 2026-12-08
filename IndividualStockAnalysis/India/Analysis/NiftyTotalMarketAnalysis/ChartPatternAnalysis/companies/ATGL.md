# ATGL — Adani Total Gas Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 103 sessions; pivot ₹674.80 is 23.6% above the last close ₹546.10.** Does not qualify — fails clear uptrend, vs market.

![weekly chart with the general market](../charts/ATGL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -10.0%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹546.10 | ₹859.85 | ₹462.80 | 36.5% | ₹556.67 | ₹634.80 | 516,374 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹750.00 | 2026-07-10 | ₹750.00 |
| 1st bottom | 2026-09-15 | ₹576.40 |
| middle of the W | 2026-09-18 | ₹674.80 |
| 2nd bottom -2.8% | 2026-10-08 | ₹560.00 |
| Pivot | 2026-09-18 | ₹674.80 |
| Last close | 2026-12-07 | ₹546.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.8% under the year's high ₹859.85 (2026-05-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.1% from ₹462.80 (2026-03-09) to ₹750.00 (2026-07-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 9.2%, 3.9%, 4.1%, 5.6%, 3.0%, 1.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 3.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.3% from the peak ₹750.00 (2026-07-10) to the low ₹560.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.3% against the Nifty 500's 9.2% over the same weeks: 2.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.9 months, 2026-07-10 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹560.00 (2026-10-08) is -2.8% against the first ₹576.40 (2026-09-15) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹674.80 (2026-09-18) is 10.0% below the peak ₹750.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹674.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹594.50 is 8.9% above the last close ₹546.10 | no | clear uptrend, prior uptrend, flat length |
| Base on top of base | 2026-04-28 | Breakout on 2026-05-26 over the pivot ₹684.90 on volume +283.7% vs normal; last close ₹546.10, -20.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-03-12 | Breakout on 2026-04-28 over the pivot ₹649.50 on volume +166.7% vs normal; last close ₹546.10, -15.9% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, no wedge |
| Base on top of base | 2026-03-12 | Breakout on 2026-04-28 over the pivot ₹651.00 on volume +166.7% vs normal; last close ₹546.10, -16.1% from the pivot | no | clear uptrend, prior uptrend, short advance |
| Double bottom | 2026-01-01 | Breakout on 2026-03-11 over the pivot ₹538.20 on volume +2570.8% vs normal; last close ₹546.10, +1.5% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, handle drop |
| Flat base | 2026-02-09 | Breakout on 2026-03-11 over the pivot ₹564.80 on volume +2570.8% vs normal; last close ₹546.10, -3.3% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
