# ADANIPOWER — Adani Power Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 8.5% below the left peak, 10.3% deep so far.** Does not qualify — fails clear uptrend, depth, vs market, rounded, base length.

![weekly chart](../charts/ADANIPOWER.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹197.76 | ₹254.20 | ₹128.10 | 22.2% | ₹197.79 | ₹209.74 | 20,574,263 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.0% under the year's high ₹254.20 (2026-05-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 68.7% from ₹128.10 (2026-01-23) to ₹216.16 (2026-11-23) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 14.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.3% from the left peak ₹216.16 (2026-11-23) to the low ₹194.00 (2026-12-03) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.3% against the Nifty 500's 1.4% over the same weeks: 7.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 3 weekly closes (66.7%) in its lower third (≤ ₹201.39) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.5 months, 2026-11-23 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-21 | 26.5% | Cup without a handle: the right side ran past the left peak ₹174.39 on 2026-04-13 without a pullback of a week | no | vs market, rounded |
| 2026-01-01 | 16.4% | Cup without a handle: the right side ran past the left peak ₹153.16 on 2026-04-01 without a pullback of a week | no | clear uptrend, vs market, rounded |
| 2026-02-05 | 16.7% | Cup without a handle: the right side ran past the left peak ₹156.90 on 2026-04-06 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-05-29 | 15.5% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-08-27 | 11.5% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, rounded, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
