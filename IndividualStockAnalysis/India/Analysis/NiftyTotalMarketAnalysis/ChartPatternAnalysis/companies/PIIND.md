# PIIND — PI Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 49.2% below the left peak, 50.9% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, rounded, base length.

![weekly chart](../charts/PIIND.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,623.00 | ₹3,432.10 | ₹1,568.40 | 52.7% | ₹1,836.79 | ₹2,341.34 | 982,678 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.2% under the year's high ₹4,330.00 (2025-07-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.3% from ₹2,700.00 (2026-03-30) to ₹3,194.10 (2026-05-19) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 34.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 50.9% from the left peak ₹3,194.10 (2026-05-19) to the low ₹1,568.40 (2026-11-25) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 50.9% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 50.9% against the Nifty 500's 10.0% over the same weeks: 5.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 8 of the cup's 30 weekly closes (26.7%) in its lower third (≤ ₹2,110.30) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 6.6 months, 2026-05-19 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-03 | 20.6% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, rounded, shakeout, upper half, above 10wk, handle drop |
| 2026-06-15 | 13.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
