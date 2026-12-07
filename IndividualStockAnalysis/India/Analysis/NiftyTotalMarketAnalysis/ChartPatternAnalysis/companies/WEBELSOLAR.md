# WEBELSOLAR — Websol Energy System Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Right side at the high — handle not yet formed.** Does not qualify — fails clear uptrend, vs market, rounded, base length, handle length.

![weekly chart](../charts/WEBELSOLAR.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹72.68 | ₹128.31 | ₹50.40 | 43.4% | ₹67.10 | ₹84.12 | 1,927,247 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-06 | ₹75.60 | |
| Cup low | 2026-11-25 | ₹61.82 | 18.2% below the peak |
| Handle starts (the pivot) | 2026-12-07 | ₹76.57 | -1.3% below the left peak |
| Last close | 2026-12-07 | ₹72.68 | -5.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 45.2% under the year's high ₹137.90 (2025-11-13) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 50.0% from ₹50.40 (2026-03-09) to ₹75.60 (2026-11-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 6.7%; the stock's usual weekly range 11.2%); ranges 9.6%, 13.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 71.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.2% from the left peak ₹75.60 (2026-11-06) to the low ₹61.82 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.2% against the Nifty 500's 1.4% over the same weeks: 12.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹66.41) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.0 months, 2026-11-06 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 1 sessions (0.2 weeks) from 2026-12-07 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹76.57 is -1.3% ABOVE the left peak ₹75.60 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-13 | 63.5% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, depth, vs market, base length, handle length, above 10wk, handle drop |
| 2026-04-29 | 14.0% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half |
| 2026-07-03 | 12.5% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
