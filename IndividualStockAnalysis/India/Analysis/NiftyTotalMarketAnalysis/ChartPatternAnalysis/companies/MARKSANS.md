# MARKSANS — Marksans Pharma Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 50 sessions; pivot ₹328.70 is 17.4% above the last close ₹279.95.** Does not qualify — fails vs market, base length, second bottom.

![weekly chart with the general market](../charts/MARKSANS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +43.7%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹279.95 | ₹350.95 | ₹155.00 | 20.2% | ₹296.48 | ₹287.65 | 1,562,932 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹350.95 | 2026-09-24 | ₹350.95 |
| 1st bottom | 2026-10-23 | ₹282.70 |
| middle of the W | 2026-11-13 | ₹328.70 |
| 2nd bottom -4.4% | 2026-11-30 | ₹270.30 |
| Pivot | 2026-11-13 | ₹328.70 |
| Last close | 2026-12-07 | ₹279.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 126.4% from ₹155.00 (2026-03-30) to ₹350.95 (2026-09-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 6.3%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 12.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 23.0% from the peak ₹350.95 (2026-09-24) to the low ₹270.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.0% against the Nifty 500's 5.2% over the same weeks: 4.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.4 months, 2026-09-24 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹270.30 (2026-11-30) is -4.4% against the first ₹282.70 (2026-10-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹328.70 (2026-11-13) is 6.3% below the peak ₹350.95 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹328.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-14 | Second base forming for 78 sessions; pivot ₹350.95 is 25.4% above the last close ₹279.95 | no | short advance |
| Flat base | 2026-05-27 | Breakout on 2026-08-12 over the pivot ₹281.60 on volume +2183.4% vs normal; last close ₹279.95, -0.6% from the pivot | no | flat depth |
| Cup with handle | 2026-07-09 | Breakout on 2026-08-04 over the pivot ₹265.50 on volume -60.0% vs normal; last close ₹279.95, +5.4% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume |
| Flat base | 2026-02-10 | Breakout on 2026-04-23 over the pivot ₹191.74 on volume +533.9% vs normal; last close ₹279.95, +46.0% from the pivot | no | clear uptrend, prior uptrend, flat depth |
| Double bottom | 2026-02-10 | Breakout on 2026-04-10 over the pivot ₹178.00 on volume -33.2% vs normal; last close ₹279.95, +57.3% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
