# GODFRYPHLP — Godfrey Phillips India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 9.8% below the left peak, 11.0% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, rounded, base length.

![weekly chart](../charts/GODFRYPHLP.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,772.00 | ₹2,938.00 | ₹1,641.20 | 39.7% | ₹1,776.42 | ₹2,018.39 | 388,035 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 33.6% under the year's high ₹2,960.20 (2025-11-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.7% from ₹1,641.20 (2026-10-26) to ₹1,964.70 (2026-11-30) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 5.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.0% from the left peak ₹1,964.70 (2026-11-30) to the low ₹1,748.40 (2026-12-04) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.0% against the Nifty 500's 1.4% over the same weeks: 7.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 2 weekly closes (100.0%) in its lower third (≤ ₹1,820.50) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.2 months, 2026-11-30 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-19 | 30.5% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| 2026-05-18 | 10.4% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
