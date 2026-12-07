# GODREJCP — Godrej Consumer Products Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 17.3% below the left peak, 30.5% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, vs market.

![weekly chart](../charts/GODREJCP.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹925.00 | ₹1,273.90 | ₹777.20 | 27.4% | ₹881.26 | ₹949.28 | 1,677,148 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.6% under the year's high ₹1,309.00 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.6% from ₹967.05 (2026-04-02) to ₹1,118.00 (2026-07-06) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 47.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 30.5% from the left peak ₹1,118.00 (2026-07-06) to the low ₹777.20 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 30.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.5% against the Nifty 500's 10.0% over the same weeks: 3.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 11 of the cup's 23 weekly closes (47.8%) in its lower third (≤ ₹890.80) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 5.1 months, 2026-07-06 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-04 | 16.2% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| 2026-01-07 | 12.3% | Base failed — the handle broke the cup's low | no | clear uptrend, rounded, base length, upper half, above 10wk |
| 2026-02-26 | 22.0% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, prior uptrend, handle length, upper half, above 10wk, no wedge, handle drop |
| 2026-04-24 | 15.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
