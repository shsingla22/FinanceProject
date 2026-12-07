# WAAREEENER — Waaree Energies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 16 sessions; pivot ₹2,629.90 is 12.2% above the last close ₹2,344.00.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop.

![weekly chart](../charts/WAAREEENER.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,344.00 | ₹3,557.00 | ₹2,161.50 | 34.1% | ₹2,404.03 | ₹2,659.19 | 741,769 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-19 | ₹2,576.30 | |
| Cup low | 2026-10-28 | ₹2,161.50 | 16.1% below the peak |
| Handle starts (the pivot) | 2026-11-13 | ₹2,629.90 | -2.1% below the left peak |
| Handle low | 2026-12-07 | ₹2,310.60 | 12.1% below the pivot |
| Last close | 2026-12-07 | ₹2,344.00 | -10.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.7% under the year's high ₹3,718.80 (2025-10-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 12.9% from ₹2,281.80 (2026-10-09) to ₹2,576.30 (2026-10-19) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 7.3%, 10.1%, 8.3%, 5.6%, 5.4%, 1.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 147.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.1% from the left peak ₹2,576.30 (2026-10-19) to the low ₹2,161.50 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.1% against the Nifty 500's 2.8% over the same weeks: 5.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 0 of the cup's 3 weekly closes (0.0%) in its lower third (≤ ₹2,299.77) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.6 months, 2026-10-19 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-13 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,310.60 on 2026-12-07, 4.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 55.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,310.60 against the base's midpoint ₹2,368.90 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,310.60 against the 10-week average ₹2,404.03 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 12.1% from the pivot ₹2,629.90 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,629.90 is -2.1% ABOVE the left peak ₹2,576.30 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-17 | 35.4% | Handle stalled — no breakout in twelve weeks | no | vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-02-11 | 11.1% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-11-13 | 12.1% | Cup forming — right side not yet recovered: 10.9% below the left peak, 12.1% deep so far | no | clear uptrend, prior uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
