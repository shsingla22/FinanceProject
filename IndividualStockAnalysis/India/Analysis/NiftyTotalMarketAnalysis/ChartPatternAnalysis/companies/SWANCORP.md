# SWANCORP — Swan Corp Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 48.1% below the left peak, 55.1% deep so far.** Does not qualify — fails clear uptrend, depth, vs market, base length.

![weekly chart](../charts/SWANCORP.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹256.11 | ₹493.60 | ₹221.85 | 48.1% | ₹242.31 | ₹284.96 | 1,159,878 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 36.0% under the year's high ₹771.40 (2025-01-03) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 36.3% from ₹362.20 (2025-04-07) to ₹493.60 (2025-12-29) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 31.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04, 2026-12-07); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 55.1% from the left peak ₹493.60 (2025-12-29) to the low ₹221.85 (2026-10-30) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 55.1% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 55.1% against the Nifty 500's 14.8% over the same weeks: 3.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 25 of the cup's 50 weekly closes (50.0%) in its lower third (≤ ₹312.43) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 11.3 months, 2025-12-29 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-22 | 16.2% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, upper half, above 10wk, handle drop |
| 2025-10-29 | 12.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-04-16 | 14.4% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-06-22 | 10.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
