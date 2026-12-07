# HEMIPROP — Hemisphere Properties India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹116.15 is 6.2% above the last close ₹109.34.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, base length, shakeout, upper half, above 10wk.

![weekly chart](../charts/HEMIPROP.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹109.34 | ₹163.85 | ₹100.31 | 33.3% | ₹108.89 | ₹125.02 | 312,038 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-12 | ₹117.90 | |
| Cup low | 2026-11-25 | ₹105.31 | 10.7% below the peak |
| Handle starts (the pivot) | 2026-12-01 | ₹116.15 | 1.5% below the left peak |
| Handle low | 2026-12-04 | ₹108.22 | 6.8% below the pivot |
| Last close | 2026-12-07 | ₹109.34 | -5.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.0% under the year's high ₹163.85 (2026-05-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.5% from ₹100.31 (2026-10-26) to ₹117.90 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 8.4%, 1.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 65.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.7% from the left peak ₹117.90 (2026-11-12) to the low ₹105.31 (2026-11-25) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.7% against the Nifty 500's 1.4% over the same weeks: 7.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 4 weekly closes (75.0%) in its lower third (≤ ₹109.51) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-11-12 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹108.22 on 2026-12-04, -0.9% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 59.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹108.22 against the base's midpoint ₹111.61 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹108.22 against the 10-week average ₹109.11 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.8% from the pivot ₹116.15 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹116.15 is 1.5% below the left peak ₹117.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-14 | 16.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop |
| 2026-01-05 | 14.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, upper half, above 10wk, handle drop |
| 2026-02-19 | 13.2% | Base failed — the handle broke the cup's low | no | clear uptrend, rounded, base length, handle length, upper half, above 10wk |
| 2026-05-13 | 13.2% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half |
| 2026-08-03 | 29.3% | Cup forming — right side not yet recovered: 23.0% below the left peak, 29.3% deep so far | no | clear uptrend, prior uptrend, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
