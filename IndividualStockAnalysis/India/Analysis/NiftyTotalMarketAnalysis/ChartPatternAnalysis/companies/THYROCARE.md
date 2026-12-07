# THYROCARE — Thyrocare Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-06-23 over the pivot ₹553.70 on volume +51.9% vs normal; last close ₹525.35, -5.1% from the pivot — since fallen below the handle's low.** Does not qualify — fails depth, vs market, rounded, base length, shakeout, upper half.

![weekly chart](../charts/THYROCARE.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹525.35 | ₹662.00 | ₹342.55 | 20.6% | ₹500.11 | ₹532.41 | 782,825 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-06-09 | ₹578.25 | |
| Cup low | 2026-06-11 | ₹517.25 | 10.5% below the peak |
| Handle starts (the pivot) | 2026-06-15 | ₹553.70 | 4.2% below the left peak |
| Handle low | 2026-06-18 | ₹528.00 | 4.6% below the pivot |
| Breakout | 2026-06-23 | ₹558.40 | volume 947,389 |
| Last close | 2026-12-07 | ₹525.35 | -5.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 98.5% from ₹291.37 (2025-06-06) to ₹578.25 (2026-06-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 5.2%; the stock's usual weekly range 8.6%); ranges 4.8%, 12.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-19) traded 54.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.5% from the left peak ₹578.25 (2026-06-09) to the low ₹517.25 (2026-06-11) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.5% against the Nifty 500's 1.1% over the same weeks: 9.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 2 weekly closes (50.0%) in its lower third (≤ ₹537.58) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.5 months, 2026-06-09 to 2026-06-23 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-06-15 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹528.00 on 2026-06-18, 0.3% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 37.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹528.00 against the base's midpoint ₹547.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹528.00 against the 10-week average ₹468.65 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 4.6% from the pivot ₹553.70 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹553.70 is 4.2% below the left peak ₹578.25 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +51.9% against the 50-day average on 2026-06-23 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹558.40, +0.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-18 | 24.0% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-01-06 | 14.7% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-08-12 | 10.3% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
