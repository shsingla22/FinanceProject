# CUMMINSIND — Cummins India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 29.2% below the left peak, 36.0% deep so far.** Does not qualify — fails vs market, rounded, base length.

![weekly chart](../charts/CUMMINSIND.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,320.00 | ₹6,100.00 | ₹3,883.10 | 29.2% | ₹4,366.53 | ₹5,053.83 | 834,600 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 109.2% from ₹2,915.60 (2025-05-26) to ₹6,100.00 (2026-05-29) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 12.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 2 such down week(s) (2026-11-08, 2026-11-20) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 36.0% from the left peak ₹6,100.00 (2026-05-29) to the low ₹3,902.10 (2026-11-06) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 36.0% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 36.0% against the Nifty 500's 10.0% over the same weeks: 3.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 9 of the cup's 29 weekly closes (31.0%) in its lower third (≤ ₹4,634.73) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 6.3 months, 2026-05-29 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-12 | 15.9% | Cup without a handle: the right side ran past the left peak ₹4,615.00 on 2026-02-18 without a pullback of a week | no | vs market, base length |
| 2026-02-27 | 10.2% | Base failed — the handle broke the cup's low | no | depth, rounded, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
