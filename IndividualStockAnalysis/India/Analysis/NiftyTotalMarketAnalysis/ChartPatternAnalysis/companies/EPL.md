# EPL — EPL Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 73 sessions; pivot ₹255.75 is 12.7% above the last close ₹226.89.** Does not qualify — fails vs market, second bottom.

![weekly chart with the general market](../charts/EPL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +10.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹226.89 | ₹274.03 | ₹176.40 | 17.2% | ₹229.54 | ₹232.63 | 1,015,934 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹274.03 | 2026-08-21 | ₹274.03 |
| 1st bottom | 2026-09-01 | ₹237.50 |
| middle of the W | 2026-09-07 | ₹255.75 |
| 2nd bottom -4.0% | 2026-09-16 | ₹228.00 |
| Pivot | 2026-09-07 | ₹255.75 |
| Last close | 2026-12-07 | ₹226.89 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 55.3% from ₹176.40 (2026-03-16) to ₹274.03 (2026-08-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 12.2%, 8.8%, 4.1%, 5.4%, 4.5%, 3.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 3.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 16.8% from the peak ₹274.03 (2026-08-21) to the low ₹228.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.8% against the Nifty 500's 4.8% over the same weeks: 3.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.5 months, 2026-08-21 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹228.00 (2026-09-16) is -4.0% against the first ₹237.50 (2026-09-01) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹255.75 (2026-09-07) is 6.7% below the peak ₹274.03 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹255.75 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹242.54 is 6.9% above the last close ₹226.89 | no | clear uptrend, flat length |
| Cup with handle | 2026-05-08 | Breakout on 2026-08-20 over the pivot ₹259.83 on volume +594.4% vs normal; last close ₹226.89, -12.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, shakeout, no wedge |
| Base on top of base | 2026-04-13 | Breakout on 2026-08-20 over the pivot ₹259.83 on volume +594.4% vs normal; last close ₹226.89, -12.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-02-17 | Breakout on 2026-04-08 over the pivot ₹219.92 on volume +98.4% vs normal; last close ₹226.89, +3.2% from the pivot | no | clear uptrend, rounded, base length, shakeout |
| Double bottom | 2025-08-22 | Breakout on 2026-02-10 over the pivot ₹222.15 on volume -27.3% vs normal; last close ₹226.89, +2.1% from the pivot | no | clear uptrend, vs market, breakout volume |
| Flat base | 2025-11-13 | Breakout on 2025-12-12 over the pivot ₹213.05 on volume +98.6% vs normal; last close ₹226.89, +6.5% from the pivot | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
