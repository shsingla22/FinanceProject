# KPITTECH — KPIT Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 55.9% below the left peak, 62.2% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, base length.

![weekly chart](../charts/KPITTECH.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹547.90 | ₹1,284.90 | ₹470.10 | 57.4% | ₹529.11 | ₹593.83 | 2,132,321 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.8% under the year's high ₹1,493.95 (2025-01-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.8% from ₹1,020.60 (2025-04-07) to ₹1,242.70 (2026-01-08) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 33.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 62.2% from the left peak ₹1,242.70 (2026-01-08) to the low ₹470.10 (2026-10-08) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 62.2% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 62.2% against the Nifty 500's 13.7% over the same weeks: 4.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 32 of the cup's 49 weekly closes (65.3%) in its lower third (≤ ₹727.63) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 10.9 months, 2026-01-08 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-04 | 10.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-06-02 | 13.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-07-29 | 13.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-10-28 | 10.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
