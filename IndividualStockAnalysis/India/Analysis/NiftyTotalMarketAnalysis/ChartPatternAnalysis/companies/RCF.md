# RCF — Rashtriya Chemicals & Fertilizers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 27.8% below the left peak, 33.5% deep so far.** Does not qualify — fails clear uptrend, vs market.

![weekly chart](../charts/RCF.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹101.13 | ₹150.95 | ₹93.11 | 33.0% | ₹101.74 | ₹116.11 | 1,003,494 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.9% under the year's high ₹164.49 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.1% from ₹106.00 (2026-03-30) to ₹140.00 (2026-06-22) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 6.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 33.5% from the left peak ₹140.00 (2026-06-22) to the low ₹93.11 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 33.5% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 33.5% against the Nifty 500's 10.0% over the same weeks: 3.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 11 of the cup's 25 weekly closes (44.0%) in its lower third (≤ ₹108.74) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 5.5 months, 2026-06-22 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-18 | 15.5% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-01-05 | 16.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-04-17 | 10.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-05-22 | 10.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
