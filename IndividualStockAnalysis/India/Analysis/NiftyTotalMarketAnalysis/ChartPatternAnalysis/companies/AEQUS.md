# AEQUS — Aequs Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Right side at the high — handle not yet formed.** Does not qualify — fails clear uptrend, vs market, rounded, base length, handle length, above 10wk.

![weekly chart](../charts/AEQUS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹236.33 | ₹294.70 | ₹113.30 | 19.8% | ₹237.92 | ₹233.33 | 5,602,888 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-13 | ₹248.80 | |
| Cup low | 2026-11-25 | ₹214.74 | 13.7% below the peak |
| Handle starts (the pivot) | 2026-12-04 | ₹246.00 | 1.1% below the left peak |
| Handle low | 2026-12-07 | ₹234.15 | 4.8% below the pivot |
| Last close | 2026-12-07 | ₹236.33 | -3.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.6% under the year's high ₹294.70 (2026-10-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 119.6% from ₹113.30 (2026-03-16) to ₹248.80 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 6.0%; the stock's usual weekly range 10.1%); ranges 12.2%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 70.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.7% from the left peak ₹248.80 (2026-11-13) to the low ₹214.74 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.7% against the Nifty 500's 1.4% over the same weeks: 9.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹226.09) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-11-13 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 2 sessions (0.4 weeks) from 2026-12-04 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹234.15 on 2026-12-07, made in its first days — no later undercut | — n/a |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 21.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹234.15 against the base's midpoint ₹231.77 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹234.15 against the 10-week average ₹237.92 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 4.8% from the pivot ₹246.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹246.00 is 1.1% below the left peak ₹248.80 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-18 | 20.7% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk, handle drop |
| 2026-02-18 | 24.9% | Cup without a handle: the right side ran past the left peak ₹150.80 on 2026-04-13 without a pullback of a week | no | vs market, base length |
| 2026-04-27 | 18.0% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, handle drop |
| 2026-05-22 | 22.4% | Cup without a handle: the right side ran past the left peak ₹223.85 on 2026-06-22 without a pullback of a week | no | vs market, rounded, base length |
| 2026-07-09 | 21.6% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk, handle drop |
| 2026-08-20 | 11.3% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-10-06 | 33.3% | Cup forming — right side not yet recovered: 19.8% below the left peak, 33.3% deep so far | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
