# HUDCO — Housing & Urban Development Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 13.8% below the left peak, 14.7% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length.

![weekly chart](../charts/HUDCO.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹151.04 | ₹240.90 | ₹141.81 | 37.3% | ₹156.19 | ₹181.32 | 3,459,889 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.0% under the year's high ₹246.85 (2025-11-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.6% from ₹141.81 (2026-10-28) to ₹175.21 (2026-11-11) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 6.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.7% from the left peak ₹175.21 (2026-11-11) to the low ₹149.37 (2026-12-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.7% against the Nifty 500's 1.4% over the same weeks: 10.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 5 weekly closes (60.0%) in its lower third (≤ ₹157.98) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-11 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-18 | 17.3% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-01-05 | 31.6% | Handle stalled — no breakout in twelve weeks | no | rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-05-08 | 16.3% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, upper half, above 10wk |
| 2026-06-18 | 12.0% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
