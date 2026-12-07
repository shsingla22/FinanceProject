# INDIACEM — India Cements Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 37.3% below the left peak, 39.0% deep so far.** Does not qualify — fails vs market, rounded, base length.

![weekly chart](../charts/INDIACEM.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹294.40 | ₹485.80 | ₹286.50 | 39.4% | ₹316.00 | ₹354.77 | 2,603,617 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.3% under the year's high ₹485.80 (2026-01-08); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 68.8% from ₹278.30 (2025-04-28) to ₹469.90 (2026-04-27) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 7.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-23); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 39.0% from the left peak ₹469.90 (2026-04-27) to the low ₹286.50 (2026-10-19) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 39.0% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 39.0% against the Nifty 500's 9.2% over the same weeks: 4.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 13 of the cup's 33 weekly closes (39.4%) in its lower third (≤ ₹347.63) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 7.4 months, 2026-04-27 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-30 | 13.6% | Cup without a handle: the right side ran past the left peak ₹430.45 on 2025-12-17 without a pullback of a week | no | vs market, rounded, base length |
| 2026-01-08 | 12.1% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-10-22 | 16.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
