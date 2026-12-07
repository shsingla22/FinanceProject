# PURVA — Puravankara Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Right side at the high — handle not yet formed.** Does not qualify — fails clear uptrend, depth, vs market, rounded, base length, handle length, shakeout, upper half, above 10wk.

![weekly chart](../charts/PURVA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹199.03 | ₹287.30 | ₹160.69 | 30.7% | ₹198.86 | ₹210.62 | 147,050 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-03 | ₹215.92 | |
| Cup low | 2026-11-25 | ₹193.82 | 10.2% below the peak |
| Handle starts (the pivot) | 2026-12-02 | ₹210.00 | 2.7% below the left peak |
| Handle low | 2026-12-07 | ₹196.31 | 6.5% below the pivot |
| Last close | 2026-12-07 | ₹199.03 | -5.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.8% under the year's high ₹287.30 (2025-12-23) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 34.4% from ₹160.69 (2026-03-30) to ₹215.92 (2026-11-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 5.6%, 6.9%, 1.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 42.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.2% from the left peak ₹215.92 (2026-11-03) to the low ₹193.82 (2026-11-25) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.2% against the Nifty 500's 1.4% over the same weeks: 7.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹201.19) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-11-03 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 4 sessions (0.8 weeks) from 2026-12-02 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹196.31 on 2026-12-07, 0.0% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 32.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹196.31 against the base's midpoint ₹204.87 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹196.31 against the 10-week average ₹198.86 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.5% from the pivot ₹210.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹210.00 is 2.7% below the left peak ₹215.92 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-23 | 21.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, upper half, above 10wk, handle drop |
| 2025-12-23 | 21.6% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-13 | 43.2% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk, handle drop |
| 2026-04-15 | 12.0% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half |
| 2026-05-19 | 13.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half |
| 2026-07-13 | 21.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, upper half, above 10wk, handle drop |
| 2026-08-17 | 15.3% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
