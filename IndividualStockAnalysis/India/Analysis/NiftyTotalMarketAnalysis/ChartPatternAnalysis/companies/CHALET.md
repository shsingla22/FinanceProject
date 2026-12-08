# CHALET — Chalet Hotels Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 66 sessions; pivot ₹904.40 is 3.3% above the last close ₹875.90.** Does not qualify — fails clear uptrend.

![weekly chart with the general market](../charts/CHALET.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -2.4%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹875.90 | ₹939.95 | ₹691.35 | 6.8% | ₹835.54 | ₹834.22 | 176,708 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹939.95 | 2026-09-01 | ₹939.95 |
| 1st bottom | 2026-09-16 | ₹828.15 |
| middle of the W | 2026-09-23 | ₹904.40 |
| 2nd bottom -3.0% | 2026-10-13 | ₹803.05 |
| Pivot | 2026-09-23 | ₹904.40 |
| Last close | 2026-12-07 | ₹875.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.2% under the year's high ₹1,070.10 (2025-09-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 36.0% from ₹691.35 (2026-03-30) to ₹939.95 (2026-09-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 4.7%, 4.2%, 3.8%, 8.0%, 5.5%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 41.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27, 2026-12-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.6% from the peak ₹939.95 (2026-09-01) to the low ₹803.05 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.6% against the Nifty 500's 7.4% over the same weeks: 2.0x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.2 months, 2026-09-01 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹803.05 (2026-10-13) is -3.0% against the first ₹828.15 (2026-09-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹904.40 (2026-09-23) is 3.8% below the peak ₹939.95 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹904.40 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-26 | Second base forming for 70 sessions; pivot ₹939.95 is 7.3% above the last close ₹875.90 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Base on top of base | 2026-07-16 | Breakout on 2026-08-25 over the pivot ₹879.95 on volume +532.1% vs normal; last close ₹875.90, -0.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-07-16 | Breakout on 2026-08-24 over the pivot ₹869.00 on volume +49.3% vs normal; last close ₹875.90, +0.8% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Cup with handle | 2026-02-03 | Breakout on 2026-06-22 over the pivot ₹820.05 on volume -4.2% vs normal; last close ₹875.90, +6.8% from the pivot | no | clear uptrend, handle length, upper half, above 10wk, handle drop, breakout volume |
| Double bottom | 2026-04-22 | Breakout on 2026-06-22 over the pivot ₹810.00 on volume -4.2% vs normal; last close ₹875.90, +8.1% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, upper half, above 10wk, breakout volume |
| Ascending base | 2025-02-28 | Breakout on 2026-06-22 over the pivot ₹820.05 on volume -4.2% vs normal; last close ₹875.90, +6.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
