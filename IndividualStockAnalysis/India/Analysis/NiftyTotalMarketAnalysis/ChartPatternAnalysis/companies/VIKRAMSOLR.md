# VIKRAMSOLR — Vikram Solar Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 22.0% below the left peak, 33.3% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, vs market.

![weekly chart](../charts/VIKRAMSOLR.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹145.61 | ₹264.50 | ₹124.50 | 45.0% | ₹139.48 | ₹167.77 | 3,129,924 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 54.2% under the year's high ₹407.95 (2025-09-10) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.2% from ₹155.38 (2026-08-07) to ₹186.75 (2026-08-18) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 48.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-12-04); 1 such down week(s) (2026-11-20) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 33.3% from the left peak ₹186.75 (2026-08-18) to the low ₹124.50 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 33.3% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 33.3% against the Nifty 500's 9.2% over the same weeks: 3.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 8 of the cup's 17 weekly closes (47.1%) in its lower third (≤ ₹145.25) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.6 months, 2026-08-18 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-11 | 33.2% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| 2026-04-23 | 17.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-06-10 | 21.0% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
