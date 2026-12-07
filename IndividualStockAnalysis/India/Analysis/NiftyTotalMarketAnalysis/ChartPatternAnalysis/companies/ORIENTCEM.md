# ORIENTCEM — Orient Cement Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-19 over the pivot ₹128.34 on volume -2.0% vs normal; last close ₹118.32, -7.8% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, breakout volume.

![weekly chart](../charts/ORIENTCEM.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹118.32 | ₹179.00 | ₹109.29 | 33.9% | ₹119.77 | ₹128.38 | 324,033 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-06 | ₹143.99 | |
| Cup low | 2026-10-09 | ₹109.29 | 24.1% below the peak |
| Handle starts (the pivot) | 2026-11-11 | ₹128.34 | 10.9% below the left peak |
| Handle low | 2026-11-16 | ₹122.51 | 4.5% below the pivot |
| Breakout | 2026-11-19 | ₹129.23 | volume 437,668 |
| Last close | 2026-12-07 | ₹118.32 | -7.8% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 46.2% under the year's high ₹267.80 (2025-07-28) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.7% from ₹122.32 (2026-03-30) to ₹143.99 (2026-07-06) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.9%; the stock's usual weekly range 6.4%); ranges 12.2%, 4.2%, 7.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 58.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.1% from the left peak ₹143.99 (2026-07-06) to the low ₹109.29 (2026-10-09) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.1% against the Nifty 500's 9.2% over the same weeks: 2.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 18 weekly closes (27.8%) in its lower third (≤ ₹120.86) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.5 months, 2026-07-06 to 2026-11-19 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹122.51 on 2026-11-16, 0.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 19.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹122.51 against the base's midpoint ₹126.64 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹122.51 against the 10-week average ₹119.27 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 4.5% from the pivot ₹128.34 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹128.34 is 10.9% below the left peak ₹143.99 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -2.0% against the 50-day average on 2026-11-19 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹129.23, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-23 | 10.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-04-29 | 13.3% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-11-23 | 11.1% | Cup forming — right side not yet recovered: 10.4% below the left peak, 11.1% deep so far | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
