# APLAPOLLO — APL Apollo Tubes Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 32.5% below the left peak, 42.0% deep so far.** Does not qualify — fails vs market, base length.

![weekly chart](../charts/APLAPOLLO.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,560.00 | ₹2,312.30 | ₹1,342.20 | 32.5% | ₹1,968.20 | ₹1,974.08 | 4,298,370 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 36.8% from ₹1,690.00 (2025-11-25) to ₹2,312.30 (2026-11-16) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 5.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 1 such down week(s) (2026-11-27) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 42.0% from the left peak ₹2,312.30 (2026-11-16) to the low ₹1,342.20 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 42.0% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 42.0% against the Nifty 500's 1.4% over the same weeks: 29.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 4 weekly closes (75.0%) in its lower third (≤ ₹1,665.57) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 0.7 months, 2026-11-16 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-12 | 20.3% | Base failed — the handle broke the cup's low | no | base length, upper half, above 10wk, handle drop |
| 2026-04-21 | 15.8% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-09-04 | 10.5% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
