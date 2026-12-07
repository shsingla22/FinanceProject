# KSCL — Kaveri Seed Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 13 sessions; pivot ₹755.65 is 2.8% above the last close ₹735.00.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, no wedge.

![weekly chart](../charts/KSCL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹735.00 | ₹1,025.00 | ₹642.95 | 28.3% | ₹708.41 | ₹779.97 | 752,406 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-25 | ₹845.60 | |
| Cup low | 2026-10-28 | ₹642.95 | 24.0% below the peak |
| Handle starts (the pivot) | 2026-11-18 | ₹755.65 | 10.6% below the left peak |
| Handle low | 2026-11-26 | ₹685.00 | 9.3% below the pivot |
| Last close | 2026-12-07 | ₹735.00 | -2.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 31.0% under the year's high ₹1,225.00 (2025-09-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.4% from ₹685.00 (2026-09-18) to ₹845.60 (2026-09-25) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 7.2%, 3.9%, 6.2%, 3.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 9.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.0% from the left peak ₹845.60 (2026-09-25) to the low ₹642.95 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.0% against the Nifty 500's 5.2% over the same weeks: 4.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 9 weekly closes (44.4%) in its lower third (≤ ₹710.50) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.4 months, 2026-09-25 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-11-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹685.00 on 2026-11-26, 2.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 6.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹685.00 against the base's midpoint ₹744.28 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹685.00 against the 10-week average ₹713.90 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.3% from the pivot ₹755.65 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹755.65 is 10.6% below the left peak ₹845.60 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-18 | 27.3% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, upper half, above 10wk, handle drop |
| 2026-02-01 | 11.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-05-07 | 17.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, upper half, above 10wk, handle drop |
| 2026-06-22 | 35.4% | Cup forming — right side not yet recovered: 26.2% below the left peak, 35.4% deep so far | no | clear uptrend, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
