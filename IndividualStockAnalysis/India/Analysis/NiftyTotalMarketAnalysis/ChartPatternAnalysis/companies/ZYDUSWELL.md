# ZYDUSWELL — Zydus Wellness Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 14.6% below the left peak, 16.8% deep so far.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart](../charts/ZYDUSWELL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹449.95 | ₹611.85 | ₹367.55 | 26.5% | ₹467.99 | ₹510.58 | 210,665 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.9% under the year's high ₹611.85 (2026-07-20) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.3% from ₹367.55 (2026-03-02) to ₹526.85 (2026-11-03) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 6.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.8% from the left peak ₹526.85 (2026-11-03) to the low ₹438.50 (2026-11-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.8% against the Nifty 500's 1.4% over the same weeks: 11.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 6 weekly closes (66.7%) in its lower third (≤ ₹467.95) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-11-03 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-23 | 19.6% | Base failed — the handle broke the cup's low | no | vs market, upper half, above 10wk, handle drop |
| 2026-01-07 | 15.7% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-04-13 | 11.1% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half |
| 2026-05-12 | 10.9% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-07-20 | 11.1% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-09-07 | 21.8% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
