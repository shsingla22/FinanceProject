# NIACL — The New India Assurance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 40.0% below the left peak, 40.6% deep so far.** Does not qualify — fails vs market.

![weekly chart](../charts/NIACL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹145.66 | ₹242.60 | ₹116.97 | 40.0% | ₹157.07 | ₹171.83 | 3,791,496 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 107.4% from ₹116.97 (2026-03-30) to ₹242.60 (2026-09-07) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 1.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 40.6% from the left peak ₹242.60 (2026-09-07) to the low ₹144.20 (2026-12-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 40.6% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 40.6% against the Nifty 500's 7.5% over the same weeks: 5.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 11 of the cup's 14 weekly closes (78.6%) in its lower third (≤ ₹177.00) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.0 months, 2026-09-07 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-10 | 28.0% | Cup without a handle: the right side ran past the left peak ₹162.39 on 2026-04-13 without a pullback of a week | no | clear uptrend, prior uptrend, rounded, base length |
| 2026-04-15 | 10.2% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half |
| 2026-06-22 | 25.8% | Cup without a handle: the right side ran past the left peak ₹218.00 on 2026-09-04 without a pullback of a week | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
