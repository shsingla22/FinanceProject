# NLCINDIA — NLC India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 22 sessions; pivot ₹254.90 is 12.0% above the last close ₹227.57.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop.

![weekly chart](../charts/NLCINDIA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹227.57 | ₹387.80 | ₹222.30 | 41.3% | ₹236.00 | ₹276.79 | 1,766,740 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-09 | ₹282.30 | |
| Cup low | 2026-10-23 | ₹222.30 | 21.3% below the peak |
| Handle starts (the pivot) | 2026-11-05 | ₹254.90 | 9.7% below the left peak |
| Handle low | 2026-11-25 | ₹223.72 | 12.2% below the pivot |
| Last close | 2026-12-07 | ₹227.57 | -10.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.2% under the year's high ₹387.80 (2026-05-14) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 25.1% from ₹225.72 (2025-09-05) to ₹282.30 (2026-09-09) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 11.1%, 5.5%, 5.6%, 9.2%, 4.6%, 1.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 71.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.3% from the left peak ₹282.30 (2026-09-09) to the low ₹222.30 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.3% against the Nifty 500's 6.7% over the same weeks: 3.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 9 weekly closes (33.3%) in its lower third (≤ ₹242.30) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.9 months, 2026-09-09 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹223.72 on 2026-11-25, 4.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 34.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹223.72 against the base's midpoint ₹252.30 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹223.72 against the 10-week average ₹240.85 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 12.2% from the pivot ₹254.90 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹254.90 is 9.7% below the left peak ₹282.30 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-07 | 21.3% | Breakout on 2026-04-01 over the pivot ₹276.90 on volume +126.3% vs normal; last close ₹227.57, -17.8% from the pivot — since fallen below the handle's low | no | vs market, handle length, upper half, above 10wk, no wedge, handle drop |
| 2026-01-07 | 12.0% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-05-14 | 13.0% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half |
| 2026-08-07 | 27.8% | Cup forming — right side not yet recovered: 26.0% below the left peak, 27.8% deep so far | no | clear uptrend, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
