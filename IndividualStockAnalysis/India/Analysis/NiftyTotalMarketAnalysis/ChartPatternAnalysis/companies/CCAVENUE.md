# CCAVENUE — AvenuesAI Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 25.3% below the left peak, 36.5% deep so far.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart](../charts/CCAVENUE.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹125.92 | ₹198.80 | ₹107.00 | 36.7% | ₹126.68 | ₹146.59 | 1,559,889 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.8% under the year's high ₹205.00 (2025-11-19) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 30.5% from ₹129.20 (2026-03-30) to ₹168.60 (2026-09-17) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 79.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 36.5% from the left peak ₹168.60 (2026-09-17) to the low ₹107.00 (2026-11-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 36.5% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 36.5% against the Nifty 500's 6.6% over the same weeks: 5.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 7 of the cup's 13 weekly closes (53.8%) in its lower third (≤ ₹127.53) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.7 months, 2026-09-17 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-19 | 27.5% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, upper half, above 10wk, handle drop |
| 2026-02-12 | 33.5% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk, handle drop |
| 2026-04-08 | 15.6% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk |
| 2026-07-02 | 14.2% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
