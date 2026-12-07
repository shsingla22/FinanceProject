# ELECTCAST — Electrosteel Castings Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 14.6% below the left peak, 15.6% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length.

![weekly chart](../charts/ELECTCAST.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹62.49 | ₹95.90 | ₹60.15 | 34.8% | ₹67.40 | ₹72.91 | 2,644,524 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 23.7% under the year's high ₹95.90 (2026-05-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.7% from ₹60.15 (2026-03-09) to ₹73.20 (2026-11-12) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 19.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.6% from the left peak ₹73.20 (2026-11-12) to the low ₹61.81 (2026-12-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.6% against the Nifty 500's 1.4% over the same weeks: 11.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 5 weekly closes (80.0%) in its lower third (≤ ₹65.61) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-11-12 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-17 | 39.2% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, prior uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2025-12-29 | 15.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-11 | 24.5% | Cup without a handle: the right side ran past the left peak ₹79.66 on 2026-03-12 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |
| 2026-03-12 | 18.5% | Cup without a handle: the right side ran past the left peak ₹82.82 on 2026-04-09 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-05-06 | 28.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop |
| 2026-06-22 | 11.3% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-09-03 | 20.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, upper half, above 10wk, handle drop |
| 2026-10-06 | 22.0% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
