# HINDZINC — Hindustan Zinc Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Right side at the high — handle not yet formed.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, handle length, upper half, above 10wk.

![weekly chart](../charts/HINDZINC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹552.80 | ₹733.00 | ₹482.00 | 24.6% | ₹536.57 | ₹560.05 | 3,990,383 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-11 | ₹582.60 | |
| Cup low | 2026-11-20 | ₹503.00 | 13.7% below the peak |
| Handle starts (the pivot) | 2026-12-03 | ₹554.55 | 4.8% below the left peak |
| Handle low | 2026-12-04 | ₹535.35 | 3.5% below the pivot |
| Last close | 2026-12-07 | ₹552.80 | -0.3% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.5% under the year's high ₹733.00 (2026-01-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 28.5% from ₹453.50 (2025-11-24) to ₹582.60 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 3 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 6.6%, 3.6%, 1.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 118.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.7% from the left peak ₹582.60 (2026-11-11) to the low ₹503.00 (2026-11-20) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.7% against the Nifty 500's 1.0% over the same weeks: 13.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹529.53) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-11 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 3 sessions (0.6 weeks) from 2026-12-03 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹535.35 on 2026-12-04, made in its first days — no later undercut | — n/a |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 69.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹535.35 against the base's midpoint ₹542.80 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹535.35 against the 10-week average ₹536.79 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 3.5% from the pivot ₹554.55 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹554.55 is 4.8% below the left peak ₹582.60 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-06-10 | 24.4% | Cup without a handle: the right side ran past the left peak ₹546.80 on 2025-12-12 without a pullback of a week | no | clear uptrend, vs market |
| 2026-01-27 | 34.0% | Handle stalled — no breakout in twelve weeks | no | vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-05-14 | 24.1% | Base failed — the handle broke the cup's low | no | vs market, handle length, upper half, above 10wk, handle drop |
| 2026-08-26 | 11.3% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
