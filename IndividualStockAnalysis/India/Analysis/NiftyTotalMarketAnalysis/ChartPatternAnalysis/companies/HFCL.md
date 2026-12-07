# HFCL — HFCL Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 38.3% below the left peak, 43.8% deep so far.** Does not qualify — fails vs market, base length.

![weekly chart](../charts/HFCL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹174.17 | ₹282.25 | ₹59.82 | 38.3% | ₹212.05 | ₹210.30 | 8,683,553 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 371.8% from ₹59.82 (2026-01-27) to ₹282.25 (2026-10-21) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 31.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 43.8% from the left peak ₹282.25 (2026-10-21) to the low ₹158.57 (2026-11-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 43.8% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 43.8% against the Nifty 500's 1.9% over the same weeks: 23.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 8 weekly closes (50.0%) in its lower third (≤ ₹199.80) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.5 months, 2026-10-21 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-12 | 24.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2025-12-31 | 13.8% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-03-13 | 10.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-07-07 | 10.2% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half |
| 2026-08-31 | 15.2% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
