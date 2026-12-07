# BIKAJI — Bikaji Foods International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2025-12-29 over the pivot ₹755.20 on volume +34.0% vs normal; last close ₹500.90, -33.7% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, vs market, shakeout, upper half, no wedge, breakout volume.

![weekly chart](../charts/BIKAJI.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹500.90 | ₹768.50 | ₹446.10 | 34.8% | ₹487.78 | ₹575.97 | 297,242 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-09-04 | ₹818.70 | |
| Cup low | 2025-12-03 | ₹691.10 | 15.6% below the peak |
| Handle starts (the pivot) | 2025-12-16 | ₹755.20 | 7.8% below the left peak |
| Handle low | 2025-12-18 | ₹732.05 | 3.1% below the pivot |
| Breakout | 2025-12-29 | ₹758.60 | volume 313,421 |
| Last close | 2026-12-07 | ₹500.90 | -33.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.8% under the year's high ₹1,007.95 (2024-09-27) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 46.5% from ₹558.80 (2025-02-18) to ₹818.70 (2025-09-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 2 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 4.0%, 2.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-11-07) traded 37.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2025-12-05) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.6% from the left peak ₹818.70 (2025-09-04) to the low ₹691.10 (2025-12-03) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.6% against the Nifty 500's 3.4% over the same weeks: 4.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 11 of the cup's 16 weekly closes (68.8%) in its lower third (≤ ₹733.63) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.8 months, 2025-09-04 to 2025-12-29 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2025-12-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹732.05 on 2025-12-18, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 39.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹732.05 against the base's midpoint ₹754.90 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹732.05 against the 10-week average ₹724.52 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 3.1% from the pivot ₹755.20 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹755.20 is 7.8% below the left peak ₹818.70 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +34.0% against the 50-day average on 2025-12-29 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹758.60, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-29 | 21.9% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-04-23 | 10.8% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-06-15 | 21.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
