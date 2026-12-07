# WAKEFIT — Wakefit Innovations Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 15.7% below the left peak, 21.0% deep so far.** Does not qualify — fails clear uptrend, vs market.

![weekly chart](../charts/WAKEFIT.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹134.88 | ₹224.00 | ₹111.40 | 39.8% | ₹135.56 | ₹133.40 | 268,129 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.6% under the year's high ₹224.00 (2026-02-12) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.6% from ₹111.40 (2026-06-08) to ₹159.95 (2026-09-03) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 7.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.0% from the left peak ₹159.95 (2026-09-03) to the low ₹126.36 (2026-10-08) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.0% against the Nifty 500's 7.0% over the same weeks: 3.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 6 of the cup's 15 weekly closes (40.0%) in its lower third (≤ ₹137.56) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.1 months, 2026-09-03 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-12 | 10.2% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half |
| 2026-05-18 | 34.0% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk, handle drop |
| 2026-07-23 | 24.4% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, vs market, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
