# MUTHOOTFIN — Muthoot Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹2,953.80 is 15.9% above the last close ₹2,548.40.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop.

![weekly chart](../charts/MUTHOOTFIN.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,548.40 | ₹4,149.50 | ₹2,305.00 | 38.6% | ₹2,589.32 | ₹2,869.47 | 944,168 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-27 | ₹3,246.50 | |
| Cup low | 2026-11-02 | ₹2,305.00 | 29.0% below the peak |
| Handle starts (the pivot) | 2026-11-12 | ₹2,953.80 | 9.0% below the left peak |
| Handle low | 2026-12-04 | ₹2,472.30 | 16.3% below the pivot |
| Last close | 2026-12-07 | ₹2,548.40 | -13.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.8% under the year's high ₹4,149.50 (2026-01-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.7% from ₹2,604.20 (2025-08-29) to ₹3,246.50 (2026-08-27) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 20.3%, 4.2%, 14.1%, 6.1%, 7.3%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 62.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 1 such down week(s) (2026-11-20) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 29.0% from the left peak ₹3,246.50 (2026-08-27) to the low ₹2,305.00 (2026-11-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 29.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.0% against the Nifty 500's 8.9% over the same weeks: 3.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 11 weekly closes (27.3%) in its lower third (≤ ₹2,618.83) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-27 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,472.30 on 2026-12-04, 9.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 87.4% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,472.30 against the base's midpoint ₹2,775.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,472.30 against the 10-week average ₹2,604.19 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 16.3% from the pivot ₹2,953.80 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,953.80 is 9.0% below the left peak ₹3,246.50 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-29 | 17.8% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-04-15 | 27.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, upper half, above 10wk, handle drop |
| 2026-11-12 | 16.3% | Cup forming — right side not yet recovered: 13.7% below the left peak, 16.3% deep so far | no | clear uptrend, prior uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
