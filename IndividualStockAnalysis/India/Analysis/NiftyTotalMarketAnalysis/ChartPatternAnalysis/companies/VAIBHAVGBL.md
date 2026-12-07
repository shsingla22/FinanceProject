# VAIBHAVGBL — Vaibhav Global Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 47.6% below the left peak, 48.0% deep so far.** Does not qualify — fails clear uptrend, vs market.

![weekly chart](../charts/VAIBHAVGBL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹147.94 | ₹282.30 | ₹146.70 | 47.6% | ₹170.39 | ₹211.04 | 449,906 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.7% under the year's high ₹293.25 (2025-10-30); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.1% from ₹174.13 (2026-03-30) to ₹282.30 (2026-07-28) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 29.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 48.0% from the left peak ₹282.30 (2026-07-28) to the low ₹146.70 (2026-12-07) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 48.0% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 48.0% against the Nifty 500's 10.0% over the same weeks: 4.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 8 of the cup's 20 weekly closes (40.0%) in its lower third (≤ ₹191.90) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.3 months, 2026-07-28 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-23 | 17.6% | Cup without a handle: the right side ran past the left peak ₹244.99 on 2026-02-09 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |
| 2026-02-03 | 17.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
