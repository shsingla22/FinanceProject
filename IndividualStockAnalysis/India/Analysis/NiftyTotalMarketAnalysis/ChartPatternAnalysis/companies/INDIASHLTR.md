# INDIASHLTR — India Shelter Finance Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 30 sessions; pivot ₹690.00 is 13.0% above the last close ₹610.85.** Does not qualify — fails clear uptrend, prior uptrend, base length, upper half, above 10wk, handle drop.

![weekly chart](../charts/INDIASHLTR.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹610.85 | ₹883.30 | ₹592.40 | 30.8% | ₹624.26 | ₹691.63 | 96,085 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-21 | ₹688.00 | |
| Cup low | 2026-10-23 | ₹592.40 | 13.9% below the peak |
| Handle starts (the pivot) | 2026-10-26 | ₹690.00 | -0.3% below the left peak |
| Handle low | 2026-11-16 | ₹602.55 | 12.7% below the pivot |
| Last close | 2026-12-07 | ₹610.85 | -11.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.5% under the year's high ₹924.00 (2025-11-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 10.9% from ₹620.15 (2026-09-02) to ₹688.00 (2026-09-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 8.2%, 4.9%, 11.0%, 4.5%, 8.3%, 1.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 57.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.9% from the left peak ₹688.00 (2026-09-21) to the low ₹592.40 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.9% against the Nifty 500's 6.6% over the same weeks: 2.1x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 6 weekly closes (50.0%) in its lower third (≤ ₹624.27) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-21 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 30 sessions (6.0 weeks) from 2026-10-26 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹602.55 on 2026-11-16, 1.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 29.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹602.55 against the base's midpoint ₹640.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹602.55 against the 10-week average ₹634.01 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 12.7% from the pivot ₹690.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹690.00 is -0.3% ABOVE the left peak ₹688.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-18 | 29.3% | Handle stalled — no breakout in twelve weeks | no | vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-02-03 | 11.8% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-05-06 | 15.7% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, handle drop |
| 2026-10-26 | 11.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-11-18 | 10.2% | Cup forming — right side not yet recovered: 9.2% below the left peak, 10.2% deep so far | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
