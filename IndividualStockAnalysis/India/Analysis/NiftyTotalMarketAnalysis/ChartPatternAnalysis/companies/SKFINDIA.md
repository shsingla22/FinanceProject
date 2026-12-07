# SKFINDIA — SKF India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 13.2% below the left peak, 16.1% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, base length.

![weekly chart](../charts/SKFINDIA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,423.90 | ₹2,007.10 | ₹1,375.00 | 29.1% | ₹1,429.21 | ₹1,522.28 | 36,741 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.6% under the year's high ₹2,329.98 (2025-10-14) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.8% from ₹1,404.00 (2026-03-30) to ₹1,639.80 (2026-09-18) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 10.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.1% from the left peak ₹1,639.80 (2026-09-18) to the low ₹1,375.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.1% against the Nifty 500's 6.6% over the same weeks: 2.5x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 10 of the cup's 13 weekly closes (76.9%) in its lower third (≤ ₹1,463.27) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.6 months, 2026-09-18 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-17 | 23.4% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk, handle drop |
| 2025-12-30 | 10.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk |
| 2026-02-24 | 26.6% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, prior uptrend, rounded, handle length, upper half, above 10wk, handle drop |
| 2026-05-08 | 13.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-07-01 | 16.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| 2026-08-13 | 13.3% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
