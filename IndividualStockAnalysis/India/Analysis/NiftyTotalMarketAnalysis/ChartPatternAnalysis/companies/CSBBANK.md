# CSBBANK — CSB Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 49.2% below the left peak, 50.2% deep so far.** Does not qualify — fails depth, vs market, base length.

![weekly chart](../charts/CSBBANK.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹291.75 | ₹574.40 | ₹286.00 | 49.2% | ₹302.83 | ₹327.26 | 480,142 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 110.6% from ₹272.75 (2025-03-04) to ₹574.40 (2026-01-05) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 16.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 50.2% from the left peak ₹574.40 (2026-01-05) to the low ₹286.00 (2026-12-04) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 50.2% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 50.2% against the Nifty 500's 14.7% over the same weeks: 3.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 38 of the cup's 49 weekly closes (77.6%) in its lower third (≤ ₹382.13) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 11.0 months, 2026-01-05 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-10 | 15.6% | Cup without a handle: the right side ran past the left peak ₹447.00 on 2025-12-31 without a pullback of a week | no | vs market, base length |
| 2026-04-16 | 10.0% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-06-15 | 16.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-07-15 | 16.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, handle drop |
| 2026-08-27 | 17.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
