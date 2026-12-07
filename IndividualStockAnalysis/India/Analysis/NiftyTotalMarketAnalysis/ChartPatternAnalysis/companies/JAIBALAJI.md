# JAIBALAJI — JAI BALAJI INDUSTRIES Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop.

![weekly chart](../charts/JAIBALAJI.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹60.04 | ₹88.50 | ₹53.65 | 32.2% | ₹64.67 | ₹65.92 | 817,240 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-15 | ₹76.30 | |
| Cup low | 2026-10-30 | ₹61.21 | 19.8% below the peak |
| Handle starts (the pivot) | 2026-11-05 | ₹72.00 | 5.6% below the left peak |
| Handle low | 2026-11-25 | ₹60.40 | 16.1% below the pivot |
| Last close | 2026-12-07 | ₹60.04 | -16.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 23.0% under the year's high ₹99.04 (2025-10-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 42.2% from ₹53.65 (2026-03-30) to ₹76.30 (2026-10-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 6.5%; the stock's usual weekly range 10.8%); ranges 14.7%, 4.5%, 9.8%, 7.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 44.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.8% from the left peak ₹76.30 (2026-10-15) to the low ₹61.21 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.8% against the Nifty 500's 3.8% over the same weeks: 5.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹66.24) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.3 months, 2026-10-15 to 2026-11-25 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 14 sessions (2.8 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹60.40 on 2026-11-25, 5.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 25.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹60.40 against the base's midpoint ₹68.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹60.40 against the 10-week average ₹65.07 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 16.1% from the pivot ₹72.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹72.00 is 5.6% below the left peak ₹76.30 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-05 | 18.5% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-10 | 21.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-05-11 | 20.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-06-23 | 11.2% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-09-01 | 10.6% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
