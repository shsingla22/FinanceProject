# GABRIEL — Gabriel India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 17 sessions; pivot ₹1,599.50 is 10.8% above the last close ₹1,443.50.** Does not qualify — fails vs market, base length, second bottom.

![weekly chart with the general market](../charts/GABRIEL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +38.8%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,443.50 | ₹1,690.00 | ₹795.70 | 14.6% | ₹1,455.10 | ₹1,344.45 | 503,305 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,690.00 | 2026-11-12 | ₹1,690.00 |
| 1st bottom | 2026-11-18 | ₹1,470.10 |
| middle of the W | 2026-11-19 | ₹1,599.50 |
| 2nd bottom -4.9% | 2026-12-04 | ₹1,398.20 |
| Pivot | 2026-11-19 | ₹1,599.50 |
| Last close | 2026-12-07 | ₹1,443.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 112.4% from ₹795.70 (2026-03-30) to ₹1,690.00 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 5.3%; the stock's usual weekly range 8.8%); ranges 12.2%, 1.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 3.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 17.3% from the peak ₹1,690.00 (2026-11-12) to the low ₹1,398.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.3% against the Nifty 500's 1.4% over the same weeks: 12.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.8 months, 2026-11-12 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,398.20 (2026-12-04) is -4.9% against the first ₹1,470.10 (2026-11-18) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,599.50 (2026-11-19) is 5.4% below the peak ₹1,690.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,599.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-12 | Second base forming for 17 sessions; pivot ₹1,690.00 is 17.1% above the last close ₹1,443.50 (the same base also meets the flat base rules) | no | second length, market new lows |
| Cup with handle | 2026-10-19 | Breakout on 2026-11-12 over the pivot ₹1,468.00 on volume +1679.1% vs normal; last close ₹1,443.50, -1.7% from the pivot | no | vs market, rounded, base length, upper half, above 10wk |
| Base on top of base | 2026-09-22 | Breakout on 2026-11-12 over the pivot ₹1,557.80 on volume +1679.1% vs normal; last close ₹1,443.50, -7.3% from the pivot (the same base also meets the flat base rules) | no | on top |
| Double bottom | 2026-08-05 | Breakout on 2026-09-22 over the pivot ₹1,467.90 on volume +1323.5% vs normal; last close ₹1,443.50, -1.7% from the pivot | no | vs market, base length |
| Base on top of base | 2026-06-29 | Breakout on 2026-07-15 over the pivot ₹1,292.30 on volume +413.5% vs normal; last close ₹1,443.50, +11.7% from the pivot | no | clear uptrend, second length, market new lows |
| Base on top of base | 2026-05-08 | Breakout on 2026-06-19 over the pivot ₹1,174.40 on volume +273.0% vs normal; last close ₹1,443.50, +22.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2025-12-18 | Breakout on 2026-05-05 over the pivot ₹1,064.20 on volume +599.2% vs normal; last close ₹1,443.50, +35.6% from the pivot | no | clear uptrend, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
