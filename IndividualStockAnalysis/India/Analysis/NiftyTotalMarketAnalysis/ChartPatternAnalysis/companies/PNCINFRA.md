# PNCINFRA — PNC Infratech Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 56.5% below the left peak, 56.6% deep so far.** Does not qualify — fails clear uptrend, depth, vs market.

![weekly chart](../charts/PNCINFRA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹113.63 | ₹262.22 | ₹113.26 | 56.7% | ₹128.12 | ₹179.83 | 2,661,463 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.7% under the year's high ₹325.00 (2025-09-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 65.0% from ₹158.17 (2026-03-30) to ₹261.00 (2026-08-05) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 17.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 56.6% from the left peak ₹261.00 (2026-08-05) to the low ₹113.26 (2026-12-07) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 56.6% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 56.6% against the Nifty 500's 9.8% over the same weeks: 5.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 13 of the cup's 19 weekly closes (68.4%) in its lower third (≤ ₹162.51) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2026-08-05 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-13 | 45.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-04-22 | 10.8% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
