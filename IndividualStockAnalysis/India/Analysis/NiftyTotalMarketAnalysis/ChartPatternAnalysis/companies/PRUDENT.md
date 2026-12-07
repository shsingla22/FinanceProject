# PRUDENT — Prudent Corporate Advisory Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 33.5% below the left peak, 33.8% deep so far.** Does not qualify — fails vs market.

![weekly chart](../charts/PRUDENT.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,729.70 | ₹4,105.50 | ₹2,121.00 | 33.5% | ₹2,920.99 | ₹3,036.24 | 39,558 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 93.6% from ₹2,121.00 (2026-03-09) to ₹4,105.50 (2026-08-31) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 13.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 33.8% from the left peak ₹4,105.50 (2026-08-31) to the low ₹2,715.80 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 33.8% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 33.8% against the Nifty 500's 8.6% over the same weeks: 3.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 11 of the cup's 15 weekly closes (73.3%) in its lower third (≤ ₹3,179.03) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.2 months, 2026-08-31 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-19 | 20.7% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-03 | 12.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-05-07 | 12.7% | Cup without a handle: the right side ran past the left peak ₹2,950.00 on 2026-06-15 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-06-23 | 12.6% | Cup without a handle: the right side ran past the left peak ₹3,160.10 on 2026-07-31 without a pullback of a week | no | vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
