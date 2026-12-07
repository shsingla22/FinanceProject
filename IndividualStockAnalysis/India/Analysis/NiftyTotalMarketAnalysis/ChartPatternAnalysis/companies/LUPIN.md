# LUPIN — Lupin Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 17.0% below the left peak, 25.2% deep so far.** Does not qualify — fails vs market.

![weekly chart](../charts/LUPIN.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,100.10 | ₹2,529.50 | ₹1,892.90 | 17.0% | ₹2,005.24 | ₹2,181.40 | 819,130 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 37.7% from ₹1,836.80 (2025-08-06) to ₹2,529.50 (2026-07-16) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 67.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 1 such down week(s) (2026-11-08) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 25.2% from the left peak ₹2,529.50 (2026-07-16) to the low ₹1,892.90 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 25.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.2% against the Nifty 500's 10.0% over the same weeks: 2.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 14 of the cup's 22 weekly closes (63.6%) in its lower third (≤ ₹2,105.10) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.7 months, 2026-07-16 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-05-07 | 11.4% | Base failed — the handle broke the cup's low | no | depth, vs market, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
