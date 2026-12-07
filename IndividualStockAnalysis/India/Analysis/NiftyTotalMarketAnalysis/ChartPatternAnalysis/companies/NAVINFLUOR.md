# NAVINFLUOR — Navin Fluorine International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-02-03 over the pivot ₹6,273.50 on volume +191.1% vs normal; last close ₹11,049.00, +76.1% from the pivot.** Does not qualify — fails depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge.

![weekly chart](../charts/NAVINFLUOR.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹11,049.00 | ₹11,049.00 | ₹5,440.00 | 0.0% | ₹9,421.65 | ₹8,382.72 | 195,112 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-11-17 | ₹6,168.50 | |
| Cup low | 2025-12-09 | ₹5,440.00 | 11.8% below the peak |
| Handle starts (the pivot) | 2026-01-19 | ₹6,273.50 | -1.7% below the left peak |
| Handle low | 2026-01-21 | ₹5,606.50 | 10.6% below the pivot |
| Breakout | 2026-02-03 | ₹6,280.50 | volume 453,425 |
| Last close | 2026-12-07 | ₹11,049.00 | +76.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 94.0% from ₹3,180.00 (2024-12-31) to ₹6,168.50 (2025-11-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.4%); ranges 8.4%, 5.8%, 7.7%, 11.3%, 8.0%, 10.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-23) traded 116.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-06); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.8% from the left peak ₹6,168.50 (2025-11-17) to the low ₹5,440.00 (2025-12-09) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.8% against the Nifty 500's 1.9% over the same weeks: 6.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 0 of the cup's 4 weekly closes (0.0%) in its lower third (≤ ₹5,682.83) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.6 months, 2025-11-17 to 2026-02-03 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-01-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹5,606.50 on 2026-01-21, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 63.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹5,606.50 against the base's midpoint ₹5,804.25 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹5,606.50 against the 10-week average ₹5,878.20 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 10.6% from the pivot ₹6,273.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹6,273.50 is -1.7% ABOVE the left peak ₹6,168.50 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +191.1% against the 50-day average on 2026-02-03 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹6,280.50, +0.1% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-10 | 10.8% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half |
| 2026-09-09 | 10.2% | Base failed — the handle broke the cup's low | no | depth, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
