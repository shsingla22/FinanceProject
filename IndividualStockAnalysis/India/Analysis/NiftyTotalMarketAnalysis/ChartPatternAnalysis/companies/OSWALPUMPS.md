# OSWALPUMPS — Oswal Pumps Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 48.3% below the left peak, 55.1% deep so far.** Does not qualify — fails clear uptrend, depth, vs market.

![weekly chart](../charts/OSWALPUMPS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹231.59 | ₹572.80 | ₹201.00 | 59.6% | ₹227.50 | ₹305.62 | 558,874 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 49.6% under the year's high ₹888.40 (2025-08-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.2% from ₹283.10 (2026-03-16) to ₹448.00 (2026-06-25) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 42.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-07); 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 55.1% from the left peak ₹448.00 (2026-06-25) to the low ₹201.00 (2026-10-30) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 55.1% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 55.1% against the Nifty 500's 10.0% over the same weeks: 5.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 15 of the cup's 25 weekly closes (60.0%) in its lower third (≤ ₹283.33) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 5.4 months, 2026-06-25 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-04-17 | 12.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
