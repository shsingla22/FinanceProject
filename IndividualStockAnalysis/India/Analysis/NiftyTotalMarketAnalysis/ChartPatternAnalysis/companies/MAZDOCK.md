# MAZDOCK — Mazagoan Dock Shipbuilders Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 27.0% below the left peak, 36.5% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, vs market.

![weekly chart](../charts/MAZDOCK.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,940.00 | ₹2,810.00 | ₹1,687.50 | 31.0% | ₹1,902.28 | ₹2,243.81 | 923,157 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.2% under the year's high ₹3,061.40 (2025-09-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 29.1% from ₹2,057.40 (2026-03-30) to ₹2,656.80 (2026-08-26) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 10.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 36.5% from the left peak ₹2,656.80 (2026-08-26) to the low ₹1,687.50 (2026-10-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 36.5% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 36.5% against the Nifty 500's 9.0% over the same weeks: 4.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 9 of the cup's 16 weekly closes (56.2%) in its lower third (≤ ₹2,010.60) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-26 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-20 | 18.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-01 | 12.2% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-03-06 | 11.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, rounded, base length, handle length, upper half, above 10wk |
| 2026-04-29 | 17.6% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, upper half, above 10wk |
| 2026-07-03 | 12.6% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
