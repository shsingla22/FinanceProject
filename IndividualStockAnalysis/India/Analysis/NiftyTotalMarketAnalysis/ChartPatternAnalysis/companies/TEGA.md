# TEGA — Tega Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 28.7% below the left peak, 31.5% deep so far.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart](../charts/TEGA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,567.30 | ₹2,198.00 | ₹1,473.00 | 28.7% | ₹1,689.83 | ₹1,717.13 | 298,278 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 49.2% from ₹1,473.00 (2026-07-30) to ₹2,198.00 (2026-09-30) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 6.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 31.5% from the left peak ₹2,198.00 (2026-09-30) to the low ₹1,505.10 (2026-11-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 31.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.5% against the Nifty 500's 3.8% over the same weeks: 8.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 8 of the cup's 11 weekly closes (72.7%) in its lower third (≤ ₹1,736.07) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.2 months, 2026-09-30 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-22 | 18.1% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-02-10 | 15.0% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-06-04 | 11.3% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-08-20 | 16.5% | Cup without a handle: the right side ran past the left peak ₹1,837.00 on 2026-09-17 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
