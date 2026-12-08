# JINDALSAW — Jindal Saw Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-10-14 over the pivot ₹296.55 on volume +35.1% vs normal; last close ₹235.89, -20.5% from the pivot.** Does not qualify — fails vs market, base length, second bottom, breakout volume.

![weekly chart with the general market](../charts/JINDALSAW.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +41.5%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹235.89 | ₹320.00 | ₹153.00 | 26.3% | ₹250.41 | ₹263.39 | 1,445,390 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹320.00 | 2026-09-10 | ₹320.00 |
| 1st bottom | 2026-09-16 | ₹275.70 |
| middle of the W | 2026-09-22 | ₹296.55 |
| 2nd bottom -5.5% | 2026-10-01 | ₹260.60 |
| Pivot | 2026-09-22 | ₹296.55 |
| Breakout | 2026-10-14 | ₹297.10 |
| Last close | 2026-12-07 | ₹235.89 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 109.2% from ₹153.00 (2025-12-09) to ₹320.00 (2026-09-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 8.5%, 7.0%, 13.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 67.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.6% from the peak ₹320.00 (2026-09-10) to the low ₹260.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.6% against the Nifty 500's 4.8% over the same weeks: 3.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-09-10 to 2026-10-14 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹260.60 (2026-10-01) is -5.5% against the first ₹275.70 (2026-09-16) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹296.55 (2026-09-22) is 7.3% below the peak ₹320.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹296.55 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +35.1% against the 50-day average on 2026-10-14 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹297.10, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-10 | Breakout on 2026-08-10 over the pivot ₹278.95 on volume +20.3% vs normal; last close ₹235.89, -15.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Base on top of base | 2026-06-04 | Breakout on 2026-07-09 over the pivot ₹269.91 on volume +71.1% vs normal; last close ₹235.89, -12.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows |
| Base on top of base | 2026-04-20 | Breakout on 2026-06-04 over the pivot ₹252.70 on volume +244.9% vs normal; last close ₹235.89, -6.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2026-04-23 | Breakout on 2026-06-03 over the pivot ₹249.45 on volume +31.1% vs normal; last close ₹235.89, -5.4% from the pivot | no | clear uptrend, vs market, base length, breakout volume |
| Flat base | 2026-03-12 | Breakout on 2026-04-15 over the pivot ₹211.00 on volume -8.7% vs normal; last close ₹235.89, +11.8% from the pivot | no | clear uptrend, flat length, flat depth, breakout volume |
| Flat base | 2026-01-21 | Breakout on 2026-02-11 over the pivot ₹196.00 on volume -39.9% vs normal; last close ₹235.89, +20.4% from the pivot | no | clear uptrend, prior uptrend, flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
