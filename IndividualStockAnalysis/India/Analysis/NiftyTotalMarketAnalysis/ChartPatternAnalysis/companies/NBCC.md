# NBCC — NBCC (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2025-12-22 over the pivot ₹116.24 on volume +14.8% vs normal; last close ₹73.80, -36.5% from the pivot — since fallen below the handle's low.** Does not qualify — fails depth, vs market, rounded, base length, upper half, above 10wk, breakout volume.

![weekly chart](../charts/NBCC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹73.80 | ₹125.85 | ₹67.02 | 41.4% | ₹74.77 | ₹87.81 | 7,498,510 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-10-31 | ₹119.81 | |
| Cup low | 2025-12-09 | ₹105.65 | 11.8% below the peak |
| Handle starts (the pivot) | 2025-12-15 | ₹116.24 | 3.0% below the left peak |
| Handle low | 2025-12-18 | ₹107.00 | 7.9% below the pivot |
| Breakout | 2025-12-22 | ₹116.36 | volume 13,939,197 |
| Last close | 2026-12-07 | ₹73.80 | -36.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.3% under the year's high ₹130.70 (2025-06-09); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 69.2% from ₹70.80 (2025-03-03) to ₹119.81 (2025-10-31) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.5%; the stock's usual weekly range 7.6%); ranges 8.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-12) traded 68.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2025-12-19); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.8% from the left peak ₹119.81 (2025-10-31) to the low ₹105.65 (2025-12-09) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.8% against the Nifty 500's 1.9% over the same weeks: 6.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 8 weekly closes (12.5%) in its lower third (≤ ₹110.37) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.7 months, 2025-10-31 to 2025-12-22 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2025-12-15 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹107.00 on 2025-12-18, 1.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 90.8% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹107.00 against the base's midpoint ₹112.73 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹107.00 against the 10-week average ₹112.72 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.9% from the pivot ₹116.24 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹116.24 is 3.0% below the left peak ₹119.81 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +14.8% against the 50-day average on 2025-12-22 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹116.36, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-29 | 38.7% | Handle stalled — no breakout in twelve weeks | no | vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-11-11 | 11.9% | Cup forming — right side not yet recovered: 10.9% below the left peak, 11.9% deep so far | no | clear uptrend, prior uptrend, depth, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
