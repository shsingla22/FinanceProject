# RTNINDIA — RattanIndia Enterprises Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 43.8% below the left peak, 45.5% deep so far.** Does not qualify — fails clear uptrend, vs market.

![weekly chart](../charts/RTNINDIA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹23.22 | ₹44.10 | ₹22.52 | 47.3% | ₹24.46 | ₹29.25 | 1,149,148 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 40.7% under the year's high ₹69.70 (2025-07-09) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 69.4% from ₹24.40 (2026-03-09) to ₹41.34 (2026-06-04) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 45.5% from the left peak ₹41.34 (2026-06-04) to the low ₹22.52 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 45.5% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 45.5% against the Nifty 500's 10.0% over the same weeks: 4.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 15 of the cup's 28 weekly closes (53.6%) in its lower third (≤ ₹28.79) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 6.1 months, 2026-06-04 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-11 | 38.7% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, prior uptrend, vs market, base length, handle length, upper half, above 10wk, handle drop |
| 2026-05-07 | 18.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, upper half, above 10wk, handle drop |
| 2026-08-05 | 15.6% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-11-11 | 10.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
