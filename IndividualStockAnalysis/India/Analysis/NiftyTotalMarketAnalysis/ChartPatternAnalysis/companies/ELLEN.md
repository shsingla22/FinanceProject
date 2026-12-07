# ELLEN — Ellenbarrie Industrial Gases Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 20.4% below the left peak, 25.6% deep so far.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart](../charts/ELLEN.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹280.60 | ₹400.50 | ₹175.00 | 29.9% | ₹301.05 | ₹303.55 | 689,134 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.6% under the year's high ₹473.55 (2025-10-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 101.4% from ₹175.00 (2026-03-17) to ₹352.40 (2026-11-04) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 10.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 25.6% from the left peak ₹352.40 (2026-11-04) to the low ₹262.35 (2026-11-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 25.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.6% against the Nifty 500's 1.4% over the same weeks: 18.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 6 weekly closes (83.3%) in its lower third (≤ ₹292.37) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-11-04 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-10 | 18.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-05-11 | 15.0% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, handle drop |
| 2026-06-18 | 14.6% | Cup without a handle: the right side ran past the left peak ₹294.95 on 2026-07-13 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-07-15 | 16.7% | Cup without a handle: the right side ran past the left peak ₹305.00 on 2026-08-10 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-08-14 | 10.4% | Cup without a handle: the right side ran past the left peak ₹343.95 on 2026-09-09 without a pullback of a week | no | clear uptrend, depth, vs market, rounded, base length |
| 2026-09-29 | 16.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
