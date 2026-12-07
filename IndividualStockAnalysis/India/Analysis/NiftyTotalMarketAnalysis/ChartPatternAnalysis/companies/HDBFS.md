# HDBFS — HDB Financial Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 13.6% below the left peak, 13.7% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length.

![weekly chart](../charts/HDBFS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹502.00 | ₹796.70 | ₹494.15 | 37.0% | ₹534.38 | ₹635.50 | 1,040,256 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.1% under the year's high ₹796.70 (2025-12-19) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.6% from ₹494.15 (2026-10-23) to ₹581.15 (2026-11-23) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 44.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.7% from the left peak ₹581.15 (2026-11-23) to the low ₹501.30 (2026-12-07) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.7% against the Nifty 500's 1.4% over the same weeks: 9.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 3 weekly closes (66.7%) in its lower third (≤ ₹527.92) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.5 months, 2026-11-23 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-07-03 | 37.7% | Handle stalled — no breakout in twelve weeks | no | vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2025-08-21 | 13.1% | Base failed — the handle broke the cup's low | no | vs market, upper half, above 10wk, handle drop |
| 2026-04-16 | 10.1% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
