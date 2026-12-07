# ENRIN — Siemens Energy India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Right side at the high — handle not yet formed.** Does not qualify — fails clear uptrend, vs market, base length, handle length.

![weekly chart](../charts/ENRIN.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,285.00 | ₹3,968.00 | ₹2,115.00 | 17.2% | ₹3,011.78 | ₹3,299.10 | 703,625 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-05 | ₹3,408.90 | |
| Cup low | 2026-10-23 | ₹2,627.00 | 22.9% below the peak |
| Handle starts (the pivot) | 2026-12-03 | ₹3,479.00 | -2.1% below the left peak |
| Handle low | 2026-12-07 | ₹3,268.00 | 6.1% below the pivot |
| Last close | 2026-12-07 | ₹3,285.00 | -5.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.1% under the year's high ₹3,968.00 (2026-05-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 61.2% from ₹2,115.00 (2026-01-23) to ₹3,408.90 (2026-10-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.2%; the stock's usual weekly range 6.9%); ranges 13.3%, 9.2%, 11.1%, 8.9%, 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 47.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-11-27, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.9% from the left peak ₹3,408.90 (2026-10-05) to the low ₹2,627.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.9% against the Nifty 500's 3.8% over the same weeks: 6.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 6 weekly closes (50.0%) in its lower third (≤ ₹2,887.63) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.1 months, 2026-10-05 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 3 sessions (0.6 weeks) from 2026-12-03 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹3,268.00 on 2026-12-07, made in its first days — no later undercut | — n/a |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 60.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹3,268.00 against the base's midpoint ₹3,017.95 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹3,268.00 against the 10-week average ₹3,011.78 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.1% from the pivot ₹3,479.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,479.00 is -2.1% ABOVE the left peak ₹3,408.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-26 | 10.2% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, rounded, base length, handle length, upper half, above 10wk |
| 2026-05-29 | 15.0% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-06-23 | 21.4% | Base failed — the handle broke the cup's low | no | vs market, upper half, above 10wk, handle drop |
| 2026-08-07 | 20.5% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
