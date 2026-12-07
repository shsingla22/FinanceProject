# BBTC — Bombay Burmah Trading Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 30.6% below the left peak, 41.8% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length.

![weekly chart](../charts/BBTC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,320.70 | ₹1,940.00 | ₹1,107.50 | 31.9% | ₹1,256.27 | ₹1,414.39 | 182,721 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.4% under the year's high ₹2,173.50 (2025-02-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.4% from ₹1,607.05 (2025-02-28) to ₹1,903.00 (2026-02-11) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 2.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 41.8% from the left peak ₹1,903.00 (2026-02-11) to the low ₹1,107.50 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 41.8% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 41.8% against the Nifty 500's 13.7% over the same weeks: 3.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 11 of the cup's 44 weekly closes (25.0%) in its lower third (≤ ₹1,372.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 9.8 months, 2026-02-11 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-06-23 | 11.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk |
| 2026-08-27 | 15.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
