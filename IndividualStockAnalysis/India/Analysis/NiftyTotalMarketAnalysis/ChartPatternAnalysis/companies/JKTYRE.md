# JKTYRE — JK Tyre & Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 38.0% below the left peak, 51.5% deep so far.** Does not qualify — fails depth, vs market, base length.

![weekly chart](../charts/JKTYRE.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹379.35 | ₹611.90 | ₹296.75 | 38.0% | ₹349.80 | ₹371.31 | 611,313 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 151.8% from ₹243.00 (2025-03-03) to ₹611.90 (2026-02-11) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 5.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 51.5% from the left peak ₹611.90 (2026-02-11) to the low ₹296.75 (2026-10-26) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 51.5% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 51.5% against the Nifty 500's 13.7% over the same weeks: 3.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 30 of the cup's 44 weekly closes (68.2%) in its lower third (≤ ₹401.80) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 9.8 months, 2026-02-11 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-04-17 | 10.4% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-05-27 | 17.0% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop |
| 2026-07-07 | 10.7% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
