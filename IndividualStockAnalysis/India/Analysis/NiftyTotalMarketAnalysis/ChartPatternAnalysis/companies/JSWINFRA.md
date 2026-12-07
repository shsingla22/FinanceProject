# JSWINFRA — JSW Infrastructure Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-23 over the pivot ₹352.15 on volume +41.2% vs normal; last close ₹345.05, -2.0% from the pivot.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/JSWINFRA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹345.05 | ₹375.50 | ₹233.42 | 8.1% | ₹338.61 | ₹329.13 | 2,625,441 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-22 | ₹375.50 | |
| Cup low | 2026-10-28 | ₹302.50 | 19.4% below the peak |
| Handle starts (the pivot) | 2026-11-05 | ₹352.15 | 6.2% below the left peak |
| Handle low | 2026-11-17 | ₹330.20 | 6.2% below the pivot |
| Breakout | 2026-11-23 | ₹353.55 | volume 5,104,682 |
| Last close | 2026-12-07 | ₹345.05 | -2.0% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 60.9% from ₹233.42 (2026-04-07) to ₹375.50 (2026-09-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 10.9%, 4.3%, 4.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 60.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.4% from the left peak ₹375.50 (2026-09-22) to the low ₹302.50 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.4% against the Nifty 500's 6.6% over the same weeks: 3.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 7 weekly closes (28.6%) in its lower third (≤ ₹326.83) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.0 months, 2026-09-22 to 2026-11-23 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹330.20 on 2026-11-17, 1.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 14.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹330.20 against the base's midpoint ₹339.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹330.20 against the 10-week average ₹339.80 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.2% from the pivot ₹352.15 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹352.15 is 6.2% below the left peak ₹375.50 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +41.2% against the 50-day average on 2026-11-23 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹353.55, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-24 | 33.1% | Breakout on 2026-07-13 over the pivot ₹343.45 on volume +292.8% vs normal; last close ₹345.05, +0.5% from the pivot | no | base length |
| 2025-12-24 | 11.4% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-03-06 | 10.6% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, rounded, base length, handle length, upper half, above 10wk |
| 2026-05-11 | 13.5% | Cup without a handle: the right side ran past the left peak ₹295.80 on 2026-06-18 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |
| 2026-07-13 | 12.8% | Cup without a handle: the right side ran past the left peak ₹355.80 on 2026-09-22 without a pullback of a week | no | vs market, rounded, base length |
| 2026-08-12 | 10.5% | Cup without a handle: the right side ran past the left peak ₹355.00 on 2026-09-22 without a pullback of a week | no | depth, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
