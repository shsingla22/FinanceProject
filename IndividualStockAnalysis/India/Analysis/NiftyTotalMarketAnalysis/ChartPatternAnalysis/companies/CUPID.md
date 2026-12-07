# CUPID — Cupid Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-11 over the pivot ₹352.85 on volume -52.0% vs normal; last close ₹453.75, +28.6% from the pivot.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume.

![weekly chart](../charts/CUPID.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹453.75 | ₹454.00 | ₹64.80 | 0.1% | ₹372.01 | ₹274.32 | 19,711,661 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-12 | ₹368.95 | |
| Cup low | 2026-10-23 | ₹302.30 | 18.1% below the peak |
| Handle starts (the pivot) | 2026-11-03 | ₹352.85 | 4.4% below the left peak |
| Handle low | 2026-11-04 | ₹329.60 | 6.6% below the pivot |
| Breakout | 2026-11-11 | ₹354.00 | volume 9,946,582 |
| Last close | 2026-12-07 | ₹453.75 | +28.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 782.3% from ₹41.82 (2025-10-08) to ₹368.95 (2026-10-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 6.9%; the stock's usual weekly range 11.5%); ranges 9.4%, 15.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 81.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.1% from the left peak ₹368.95 (2026-10-12) to the low ₹302.30 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.1% against the Nifty 500's 3.8% over the same weeks: 4.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹324.52) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.0 months, 2026-10-12 to 2026-11-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹329.60 on 2026-11-04, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 26.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹329.60 against the base's midpoint ₹335.62 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹329.60 against the 10-week average ₹309.80 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.6% from the pivot ₹352.85 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹352.85 is 4.4% below the left peak ₹368.95 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -52.0% against the 50-day average on 2026-11-11 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹354.00, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-02 | 36.0% | Breakout on 2026-04-17 over the pivot ₹96.60 on volume +68.8% vs normal; last close ₹453.75, +369.7% from the pivot | no | vs market, rounded, handle length, upper half, above 10wk, no wedge, handle drop |
| 2026-03-10 | 22.2% | Cup without a handle: the right side ran past the left peak ₹95.85 on 2026-04-17 without a pullback of a week | no | vs market, rounded, base length |
| 2026-05-08 | 13.0% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half |
| 2026-08-14 | 21.4% | Cup without a handle: the right side ran past the left peak ₹299.00 on 2026-09-30 without a pullback of a week | no | vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
