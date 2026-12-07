# BIOCON — Biocon Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 15.0% below the left peak, 28.8% deep so far.** Does not qualify — fails vs market, rounded.

![weekly chart](../charts/BIOCON.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹380.10 | ₹447.15 | ₹318.40 | 15.0% | ₹358.87 | ₹394.94 | 3,275,743 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 35.1% from ₹331.00 (2025-08-11) to ₹447.15 (2026-07-16) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 54.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 28.8% from the left peak ₹447.15 (2026-07-16) to the low ₹318.40 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 28.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.8% against the Nifty 500's 10.0% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 22 weekly closes (18.2%) in its lower third (≤ ₹361.32) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.7 months, 2026-07-16 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-18 | 11.6% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-03-11 | 16.2% | Cup without a handle: the right side ran past the left peak ₹402.80 on 2026-05-13 without a pullback of a week | no | base length |
| 2026-05-26 | 10.3% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
