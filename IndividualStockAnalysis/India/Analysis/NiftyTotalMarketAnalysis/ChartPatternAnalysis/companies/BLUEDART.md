# BLUEDART — Blue Dart Express Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 20.4% below the left peak, 27.9% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, vs market.

![weekly chart](../charts/BLUEDART.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,572.70 | ₹6,039.50 | ₹4,141.00 | 24.3% | ₹4,460.76 | ₹4,752.29 | 13,778 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.3% under the year's high ₹7,036.00 (2025-10-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.1% from ₹4,628.50 (2026-06-08) to ₹5,745.00 (2026-08-03) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 28.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 27.9% from the left peak ₹5,745.00 (2026-08-03) to the low ₹4,141.00 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 27.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.9% against the Nifty 500's 10.0% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 11 of the cup's 19 weekly closes (57.9%) in its lower third (≤ ₹4,675.67) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2026-08-03 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-01 | 14.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, handle drop |
| 2026-02-10 | 21.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk, handle drop |
| 2026-05-08 | 19.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
