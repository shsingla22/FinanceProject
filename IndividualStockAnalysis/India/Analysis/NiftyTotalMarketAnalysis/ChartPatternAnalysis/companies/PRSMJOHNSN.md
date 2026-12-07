# PRSMJOHNSN — Prism Johnson Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹118.33 is 15.2% above the last close ₹102.70.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, handle drop.

![weekly chart](../charts/PRSMJOHNSN.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹102.70 | ₹155.74 | ₹93.76 | 34.1% | ₹102.74 | ₹109.71 | 267,001 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-18 | ₹118.48 | |
| Cup low | 2026-10-28 | ₹93.76 | 20.9% below the peak |
| Handle starts (the pivot) | 2026-11-12 | ₹118.33 | 0.1% below the left peak |
| Handle low | 2026-12-07 | ₹102.03 | 13.8% below the pivot |
| Last close | 2026-12-07 | ₹102.70 | -13.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.7% under the year's high ₹176.00 (2025-09-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 22.0% from ₹97.10 (2026-08-10) to ₹118.48 (2026-09-18) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 13.4%, 14.6%, 6.5%, 4.3%, 5.8%, 1.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 30.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.9% from the left peak ₹118.48 (2026-09-18) to the low ₹93.76 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.9% against the Nifty 500's 6.6% over the same weeks: 3.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 8 weekly closes (50.0%) in its lower third (≤ ₹102.00) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.6 months, 2026-09-18 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹102.03 on 2026-12-07, 7.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 36.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹102.03 against the base's midpoint ₹106.12 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹102.03 against the 10-week average ₹102.74 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 13.8% from the pivot ₹118.33 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹118.33 is 0.1% below the left peak ₹118.48 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-23 | 25.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, upper half, above 10wk, handle drop |
| 2025-12-23 | 24.7% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| 2026-04-20 | 28.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop |
| 2026-08-07 | 25.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-11-12 | 13.8% | Cup forming — right side not yet recovered: 13.2% below the left peak, 13.8% deep so far | no | clear uptrend, prior uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
