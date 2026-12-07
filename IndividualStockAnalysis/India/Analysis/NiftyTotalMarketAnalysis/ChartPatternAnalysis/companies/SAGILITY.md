# SAGILITY — Sagility Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Right side at the high — handle not yet formed.** Does not qualify — fails clear uptrend, depth, vs market, rounded, base length, handle length.

![weekly chart](../charts/SAGILITY.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹47.10 | ₹54.30 | ₹35.83 | 13.3% | ₹44.74 | ₹43.34 | 41,416,303 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-23 | ₹47.00 | |
| Cup low | 2026-10-30 | ₹41.75 | 11.2% below the peak |
| Handle starts (the pivot) | 2026-12-07 | ₹47.31 | -0.7% below the left peak |
| Last close | 2026-12-07 | ₹47.10 | -0.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.8% under the year's high ₹57.89 (2025-10-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 31.2% from ₹35.83 (2026-03-23) to ₹47.00 (2026-10-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 4.3%, 6.6%, 3.9%, 7.7%, 5.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 76.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.2% from the left peak ₹47.00 (2026-10-23) to the low ₹41.75 (2026-10-30) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.2% against the Nifty 500's 0.2% over the same weeks: 53.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹43.50) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.5 months, 2026-10-23 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 1 sessions (0.2 weeks) from 2026-12-07 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹47.31 is -0.7% ABOVE the left peak ₹47.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-19 | 13.2% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| 2026-05-11 | 11.8% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-08-31 | 11.3% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
