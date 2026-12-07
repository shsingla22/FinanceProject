# MAPMYINDIA — C.E. Info Systems Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 54.9% below the left peak, 55.2% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, base length.

![weekly chart](../charts/MAPMYINDIA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹790.80 | ₹1,810.00 | ₹785.50 | 56.3% | ₹835.87 | ₹914.57 | 133,048 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.1% under the year's high ₹2,166.70 (2025-05-16) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.8% from ₹1,540.00 (2025-03-17) to ₹1,752.50 (2025-12-30) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 55.2% from the left peak ₹1,752.50 (2025-12-30) to the low ₹785.50 (2026-12-07) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 55.2% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 55.2% against the Nifty 500's 14.8% over the same weeks: 3.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 39 of the cup's 50 weekly closes (78.0%) in its lower third (≤ ₹1,107.83) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 11.2 months, 2025-12-30 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-02 | 11.3% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk |
| 2026-05-11 | 28.6% | Cup without a handle: the right side ran past the left peak ₹1,126.90 on 2026-07-13 without a pullback of a week | no | clear uptrend, vs market, base length |
| 2026-07-14 | 16.7% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, handle drop |
| 2026-08-31 | 16.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-11-04 | 14.3% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
