# ZAGGLE — Zaggle Prepaid Ocean Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 41.3% below the left peak, 50.5% deep so far.** Does not qualify — fails clear uptrend, depth, vs market, base length.

![weekly chart](../charts/ZAGGLE.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹173.74 | ₹394.90 | ₹146.65 | 56.0% | ₹163.31 | ₹187.19 | 1,529,100 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 37.0% under the year's high ₹469.80 (2025-06-10) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 59.1% from ₹186.05 (2026-03-30) to ₹296.00 (2026-05-12) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 29.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27, 2026-12-07); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 50.5% from the left peak ₹296.00 (2026-05-12) to the low ₹146.65 (2026-10-26) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 50.5% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 50.5% against the Nifty 500's 10.0% over the same weeks: 5.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 16 of the cup's 31 weekly closes (51.6%) in its lower third (≤ ₹196.43) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 6.9 months, 2026-05-12 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-12 | 39.6% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, prior uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop |
| 2026-07-13 | 10.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
