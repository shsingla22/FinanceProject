# BATAINDIA — Bata India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 36.9% below the left peak, 38.1% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length.

![weekly chart](../charts/BATAINDIA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹605.00 | ₹1,004.05 | ₹593.40 | 39.7% | ₹626.05 | ₹664.74 | 178,337 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.7% under the year's high ₹1,424.60 (2025-02-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.3% from ₹838.95 (2026-01-27) to ₹958.55 (2026-02-10) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 38.1% from the left peak ₹958.55 (2026-02-10) to the low ₹593.40 (2026-12-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 38.1% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 38.1% against the Nifty 500's 13.7% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 32 of the cup's 44 weekly closes (72.7%) in its lower third (≤ ₹715.12) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 9.9 months, 2026-02-10 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-04-22 | 16.4% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| 2026-06-18 | 17.2% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, upper half, above 10wk, handle drop |
| 2026-10-27 | 10.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
