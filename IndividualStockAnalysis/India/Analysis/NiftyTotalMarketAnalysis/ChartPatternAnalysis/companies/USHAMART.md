# USHAMART — Usha Martin Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 9.3% below the left peak, 11.2% deep so far.** Does not qualify — fails depth, vs market, rounded, base length.

![weekly chart](../charts/USHAMART.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹449.35 | ₹542.60 | ₹380.00 | 17.2% | ₹468.95 | ₹487.46 | 472,742 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.7% under the year's high ₹542.60 (2026-09-21); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 30.4% from ₹380.00 (2026-03-23) to ₹495.60 (2026-11-12) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 28.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.2% from the left peak ₹495.60 (2026-11-12) to the low ₹440.30 (2026-12-04) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.2% against the Nifty 500's 1.4% over the same weeks: 7.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹458.73) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-11-12 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-10 | 17.4% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk, handle drop |
| 2026-01-06 | 16.2% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk, handle drop |
| 2026-02-10 | 10.4% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-06-04 | 10.2% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-09-21 | 11.4% | Base failed — the handle broke the cup's low | no | depth, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
