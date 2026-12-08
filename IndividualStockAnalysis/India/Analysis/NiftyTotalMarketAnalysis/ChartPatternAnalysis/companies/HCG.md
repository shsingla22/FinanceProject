# HCG — Healthcare Global Enterprises Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 67 sessions; pivot ₹686.00 is 8.6% above the last close ₹631.85.** Does not qualify — fails vs market, second bottom.

![weekly chart with the general market](../charts/HCG.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -14.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹631.85 | ₹775.00 | ₹513.30 | 18.5% | ₹601.72 | ₹646.12 | 150,059 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹775.00 | 2026-08-31 | ₹775.00 |
| 1st bottom | 2026-10-23 | ₹538.65 |
| middle of the W | 2026-11-03 | ₹686.00 |
| 2nd bottom +2.3% | 2026-11-16 | ₹550.80 |
| Pivot | 2026-11-03 | ₹686.00 |
| Last close | 2026-12-07 | ₹631.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.7% under the year's high ₹804.65 (2025-10-24); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 51.0% from ₹513.30 (2026-03-30) to ₹775.00 (2026-08-31) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 12.4%, 4.3%, 5.4%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 56.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 30.5% from the peak ₹775.00 (2026-08-31) to the low ₹538.65 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.5% against the Nifty 500's 8.6% over the same weeks: 3.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.2 months, 2026-08-31 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹550.80 (2026-11-16) is +2.3% against the first ₹538.65 (2026-10-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹686.00 (2026-11-03) is 11.5% below the peak ₹775.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹686.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-03 | Flat base forming for 24 sessions; pivot ₹686.00 is 8.6% above the last close ₹631.85 | no | clear uptrend, flat length, flat depth |
| Base on top of base | 2026-07-14 | Breakout on 2026-08-10 over the pivot ₹688.20 on volume +258.0% vs normal; last close ₹631.85, -8.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Flat base | 2026-05-27 | Breakout on 2026-07-13 over the pivot ₹670.75 on volume -30.5% vs normal; last close ₹631.85, -5.8% from the pivot | no | clear uptrend, prior uptrend, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
