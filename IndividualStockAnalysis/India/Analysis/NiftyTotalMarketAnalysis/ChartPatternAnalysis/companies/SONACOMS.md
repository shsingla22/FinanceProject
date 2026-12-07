# SONACOMS — Sona BLW Precision Forgings Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-04-08 over the pivot ₹528.65 on volume +104.7% vs normal; last close ₹979.00, +85.2% from the pivot.** Does not qualify — fails rounded, base length, upper half, above 10wk.

![weekly chart](../charts/SONACOMS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹979.00 | ₹994.00 | ₹437.70 | 1.5% | ₹876.31 | ₹772.36 | 2,890,868 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-26 | ₹546.90 | |
| Cup low | 2026-03-16 | ₹474.40 | 13.3% below the peak |
| Handle starts (the pivot) | 2026-03-18 | ₹528.65 | 3.3% below the left peak |
| Handle low | 2026-03-30 | ₹474.50 | 10.2% below the pivot |
| Breakout | 2026-04-08 | ₹533.70 | volume 4,793,316 |
| Last close | 2026-12-07 | ₹979.00 | +85.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 2.3% under the year's high ₹559.50 (2025-05-26); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.9% from ₹380.00 (2025-04-07) to ₹546.90 (2026-02-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 10.7%, 8.1%, 6.7%, 12.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-20) traded 119.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-03-27) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.3% from the left peak ₹546.90 (2026-02-26) to the low ₹474.40 (2026-03-16) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.3% against the Nifty 500's 8.8% over the same weeks: 1.5x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹498.57) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.3 months, 2026-02-26 to 2026-04-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-03-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹474.50 on 2026-03-30, 3.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 49.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹474.50 against the base's midpoint ₹510.65 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹474.50 against the 10-week average ₹507.53 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 10.2% from the pivot ₹528.65 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹528.65 is 3.3% below the left peak ₹546.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +104.7% against the 50-day average on 2026-04-08 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹533.70, +1.0% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-27 | 15.9% | Cup without a handle: the right side ran past the left peak ₹520.60 on 2026-02-03 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-02-03 | 10.3% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, rounded, base length, handle length, upper half, above 10wk |
| 2026-08-20 | 10.1% | Base failed — the handle broke the cup's low | no | depth, rounded, base length, upper half, above 10wk |
| 2026-09-24 | 11.4% | Cup without a handle: the right side ran past the left peak ₹837.00 on 2026-10-28 without a pullback of a week | no | depth, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
