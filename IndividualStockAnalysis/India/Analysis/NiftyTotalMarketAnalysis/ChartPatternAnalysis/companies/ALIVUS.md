# ALIVUS — Alivus Life Sciences Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 10.8% below the left peak, 11.7% deep so far.** Does not qualify — fails depth, vs market, base length.

![weekly chart](../charts/ALIVUS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,403.70 | ₹1,574.00 | ₹819.00 | 10.8% | ₹1,397.50 | ₹1,279.33 | 306,505 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 92.2% from ₹819.00 (2026-01-22) to ₹1,574.00 (2026-11-08) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 8.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.7% from the left peak ₹1,574.00 (2026-11-08) to the low ₹1,389.80 (2026-12-04) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.7% against the Nifty 500's 1.4% over the same weeks: 8.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 6 weekly closes (66.7%) in its lower third (≤ ₹1,451.20) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.0 months, 2026-11-08 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-17 | 10.8% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-02-03 | 10.4% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-05-11 | 11.0% | Base failed — the handle broke the cup's low | no | depth, vs market, base length, upper half, above 10wk |
| 2026-08-31 | 11.8% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
