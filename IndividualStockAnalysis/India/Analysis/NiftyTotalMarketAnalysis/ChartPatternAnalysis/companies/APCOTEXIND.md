# APCOTEXIND — APCOTEX INDUSTRIES LIMITE

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-07-27 over the pivot ₹574.00 on volume +132.5% vs normal; last close ₹522.25, -9.0% from the pivot.** Does not qualify — fails vs market, base length, second bottom.

![weekly chart with the general market](../charts/APCOTEXIND.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,007). It ranks 1,007 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +28.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹522.25 | ₹712.00 | ₹310.45 | 26.7% | ₹513.58 | ₹549.11 | 198,533 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹579.00 | 2026-06-15 | ₹579.00 |
| 1st bottom | 2026-06-16 | ₹515.45 |
| middle of the W | 2026-06-22 | ₹574.00 |
| 2nd bottom -4.7% | 2026-07-08 | ₹491.10 |
| Pivot | 2026-06-22 | ₹574.00 |
| Breakout | 2026-07-27 | ₹588.50 |
| Last close | 2026-12-07 | ₹522.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 86.5% from ₹310.45 (2026-03-30) to ₹579.00 (2026-06-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 8.0%, 9.7%, 9.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-03) traded 57.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.2% from the peak ₹579.00 (2026-06-15) to the low ₹491.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.2% against the Nifty 500's 2.2% over the same weeks: 6.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.4 months, 2026-06-15 to 2026-07-27 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹491.10 (2026-07-08) is -4.7% against the first ₹515.45 (2026-06-16) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹574.00 (2026-06-22) is 0.9% below the peak ₹579.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹574.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +132.5% against the 50-day average on 2026-07-27 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹588.50, +2.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-04 | Breakout on 2026-07-27 over the pivot ₹579.75 on volume +132.5% vs normal; last close ₹522.25, -9.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-04 over the pivot ₹533.90 on volume +552.2% vs normal; last close ₹522.25, -2.2% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, no wedge |
| Double bottom | 2026-05-08 | Breakout on 2026-06-04 over the pivot ₹533.90 on volume +552.2% vs normal; last close ₹522.25, -2.2% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Double bottom | 2025-09-19 | Breakout on 2026-05-05 over the pivot ₹410.00 on volume +67.0% vs normal; last close ₹522.25, +27.4% from the pivot | no | vs market, base length, shakeout, no wedge |
| Double bottom | 2025-12-01 | Breakout on 2026-04-15 over the pivot ₹381.95 on volume -74.0% vs normal; last close ₹522.25, +36.7% from the pivot | no | breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
