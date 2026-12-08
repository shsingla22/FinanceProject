# SHREECEM — Shree Cement Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 227 sessions; pivot ₹27,550.00 is 14.8% above the last close ₹24,000.00.** Does not qualify — fails clear uptrend, prior uptrend, base length.

![weekly chart with the general market](../charts/SHREECEM.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -9.1%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹24,000.00 | ₹28,090.00 | ₹21,355.00 | 14.6% | ₹23,866.00 | ₹24,433.67 | 36,250 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹28,090.00 | 2026-01-06 | ₹28,090.00 |
| 1st bottom | 2026-03-23 | ₹22,550.00 |
| middle of the W | 2026-08-05 | ₹27,550.00 |
| 2nd bottom -3.9% | 2026-09-16 | ₹21,665.00 |
| Pivot | 2026-08-05 | ₹27,550.00 |
| Last close | 2026-12-07 | ₹24,000.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.5% under the year's high ₹32,490.00 (2025-07-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.2% from ₹24,817.80 (2025-01-13) to ₹28,090.00 (2026-01-06) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.5%; the stock's usual weekly range 4.1%); ranges 8.9%, 4.1%, 3.9%, 2.9%, 9.3%, 1.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 48.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-01) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 22.9% from the peak ₹28,090.00 (2026-01-06) to the low ₹21,665.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.9% against the Nifty 500's 14.5% over the same weeks: 1.6x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.0 months, 2026-01-06 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹21,665.00 (2026-09-16) is -3.9% against the first ₹22,550.00 (2026-03-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹27,550.00 (2026-08-05) is 1.9% below the peak ₹28,090.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹27,550.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-05 | Breakout on 2026-11-20 over the pivot ₹25,450.00 on volume +152.3% vs normal; last close ₹24,000.00, -5.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, shakeout, no wedge |
| Cup with handle | 2026-05-07 | Breakout on 2026-07-03 over the pivot ₹26,335.00 on volume -24.2% vs normal; last close ₹24,000.00, -8.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, rounded, base length, shakeout, no wedge, breakout volume |
| Cup with handle | 2026-01-06 | Breakout on 2026-06-24 over the pivot ₹25,990.00 on volume +113.2% vs normal; last close ₹24,000.00, -7.7% from the pivot | no | clear uptrend, prior uptrend, rounded, handle length, upper half, above 10wk |
| Double bottom | 2026-05-07 | Breakout on 2026-06-24 over the pivot ₹25,600.00 on volume +113.2% vs normal; last close ₹24,000.00, -6.2% from the pivot | no | clear uptrend, prior uptrend, depth, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
