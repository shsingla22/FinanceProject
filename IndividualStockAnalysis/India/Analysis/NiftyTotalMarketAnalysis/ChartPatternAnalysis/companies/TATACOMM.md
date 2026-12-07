# TATACOMM — Tata Communications Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 14 sessions; pivot ₹1,860.00 is 5.7% above the last close ₹1,760.50.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/TATACOMM.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,760.50 | ₹2,110.00 | ₹1,322.50 | 16.6% | ₹1,719.85 | ₹1,787.66 | 397,592 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-15 | ₹1,866.00 | |
| Cup low | 2026-10-23 | ₹1,605.10 | 14.0% below the peak |
| Handle starts (the pivot) | 2026-11-17 | ₹1,860.00 | 0.3% below the left peak |
| Handle low | 2026-11-26 | ₹1,690.00 | 9.1% below the pivot |
| Last close | 2026-12-07 | ₹1,760.50 | -5.3% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.6% under the year's high ₹2,110.00 (2026-06-22) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.1% from ₹1,322.50 (2026-04-02) to ₹1,866.00 (2026-10-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 5.8%, 5.3%, 7.1%, 4.7%, 4.3%, 1.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 36.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.0% from the left peak ₹1,866.00 (2026-10-15) to the low ₹1,605.10 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.0% against the Nifty 500's 3.8% over the same weeks: 3.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 3 weekly closes (66.7%) in its lower third (≤ ₹1,692.07) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.7 months, 2026-10-15 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 14 sessions (2.8 weeks) from 2026-11-17 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,690.00 on 2026-11-26, 2.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 38.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,690.00 against the base's midpoint ₹1,735.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,690.00 against the 10-week average ₹1,701.65 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.1% from the pivot ₹1,860.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,860.00 is 0.3% below the left peak ₹1,866.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-16 | 34.0% | Breakout on 2026-06-22 over the pivot ₹2,049.90 on volume +258.5% vs normal; last close ₹1,760.50, -14.1% from the pivot — since fallen below the handle's low | no | rounded, base length |
| 2026-02-12 | 22.7% | Breakout on 2026-05-14 over the pivot ₹1,623.00 on volume +270.2% vs normal; last close ₹1,760.50, +8.5% from the pivot | no | clear uptrend |
| 2026-06-22 | 23.3% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
