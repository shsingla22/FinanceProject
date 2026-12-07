# IFCI — IFCI Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 49.6% below the left peak, 49.7% deep so far.** Does not qualify — fails vs market.

![weekly chart](../charts/IFCI.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹54.23 | ₹107.50 | ₹46.23 | 49.5% | ₹60.02 | ₹71.65 | 27,230,869 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 132.5% from ₹46.23 (2025-12-18) to ₹107.50 (2026-09-04) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 3.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 49.7% from the left peak ₹107.50 (2026-09-04) to the low ₹54.02 (2026-12-07) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 49.7% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 49.7% against the Nifty 500's 7.9% over the same weeks: 6.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 11 of the cup's 15 weekly closes (73.3%) in its lower third (≤ ₹71.85) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.1 months, 2026-09-04 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-09 | 12.2% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half |
| 2026-06-17 | 28.9% | Cup without a handle: the right side ran past the left peak ₹95.80 on 2026-09-02 without a pullback of a week | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
