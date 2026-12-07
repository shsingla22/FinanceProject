# HCC — Hindustan Construction Co. Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 39.8% below the left peak, 40.8% deep so far.** Does not qualify — fails clear uptrend, vs market.

![weekly chart](../charts/HCC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹15.67 | ₹28.50 | ₹13.65 | 45.0% | ₹17.35 | ₹20.91 | 17,873,360 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.2% under the year's high ₹30.00 (2025-09-23) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 90.7% from ₹13.65 (2026-03-30) to ₹26.03 (2026-08-27) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 12.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 40.8% from the left peak ₹26.03 (2026-08-27) to the low ₹15.40 (2026-11-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 40.8% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 40.8% against the Nifty 500's 8.9% over the same weeks: 4.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 8 of the cup's 16 weekly closes (50.0%) in its lower third (≤ ₹18.94) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-27 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-02 | 50.4% | Cup without a handle: the right side ran past the left peak ₹27.50 on 2026-06-18 without a pullback of a week | no | clear uptrend, prior uptrend, depth, vs market, base length |
| 2026-01-16 | 16.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-05-07 | 17.4% | Cup without a handle: the right side ran past the left peak ₹24.65 on 2026-06-16 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-06-23 | 31.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
