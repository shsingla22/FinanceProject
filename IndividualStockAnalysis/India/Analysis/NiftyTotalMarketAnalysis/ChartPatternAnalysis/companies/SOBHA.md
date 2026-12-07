# SOBHA — Sobha Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Right side at the high — handle not yet formed.** Does not qualify — fails clear uptrend, vs market, handle length, shakeout, upper half.

![weekly chart](../charts/SOBHA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,303.20 | ₹1,601.80 | ₹1,112.10 | 18.6% | ₹1,236.39 | ₹1,305.98 | 210,105 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-21 | ₹1,559.50 | |
| Cup low | 2026-10-21 | ₹1,112.10 | 28.7% below the peak |
| Handle starts (the pivot) | 2026-12-02 | ₹1,380.20 | 11.5% below the left peak |
| Handle low | 2026-12-07 | ₹1,286.20 | 6.8% below the pivot |
| Last close | 2026-12-07 | ₹1,303.20 | -5.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.0% under the year's high ₹1,732.50 (2025-07-22); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.0% from ₹1,130.00 (2026-04-02) to ₹1,559.50 (2026-07-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 7.1%, 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 41.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 1 such down week(s) (2026-10-23) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 28.7% from the left peak ₹1,559.50 (2026-07-21) to the low ₹1,112.10 (2026-10-21) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 28.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.7% against the Nifty 500's 9.2% over the same weeks: 3.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 8 of the cup's 20 weekly closes (40.0%) in its lower third (≤ ₹1,261.23) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.6 months, 2026-07-21 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 4 sessions (0.8 weeks) from 2026-12-02 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹1,286.20 on 2026-12-07, 0.2% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 37.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,286.20 against the base's midpoint ₹1,335.80 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,286.20 against the 10-week average ₹1,236.39 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.8% from the pivot ₹1,380.20 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,380.20 is 11.5% below the left peak ₹1,559.50 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-10 | 19.5% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk, handle drop |
| 2026-01-06 | 17.5% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-09 | 27.7% | Handle stalled — no breakout in twelve weeks | no | rounded, handle length, upper half, above 10wk, no wedge, handle drop |
| 2026-05-05 | 19.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
