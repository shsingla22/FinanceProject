# KEC — Kec International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 62.9% below the left peak, 63.2% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, rounded, base length.

![weekly chart](../charts/KEC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹283.75 | ₹764.80 | ₹281.15 | 62.9% | ₹321.02 | ₹416.17 | 2,741,721 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 39.5% under the year's high ₹1,264.25 (2024-12-20) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.9% from ₹627.45 (2025-04-07) to ₹764.80 (2025-12-22) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 14.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 63.2% from the left peak ₹764.80 (2025-12-22) to the low ₹281.15 (2026-12-04) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 63.2% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 63.2% against the Nifty 500's 14.8% over the same weeks: 4.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 18 of the cup's 51 weekly closes (35.3%) in its lower third (≤ ₹442.37) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 11.5 months, 2025-12-22 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-04-09 | 10.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-05-07 | 24.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
