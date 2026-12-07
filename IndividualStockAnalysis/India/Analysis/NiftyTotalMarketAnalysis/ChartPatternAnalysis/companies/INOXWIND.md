# INOXWIND — Inox Wind Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 52.7% below the left peak, 53.1% deep so far.** Does not qualify — fails clear uptrend, depth, vs market, rounded, base length.

![weekly chart](../charts/INOXWIND.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹51.21 | ₹135.79 | ₹50.80 | 62.3% | ₹59.02 | ₹73.49 | 14,380,245 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 46.1% under the year's high ₹201.00 (2025-06-02) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 44.3% from ₹75.05 (2026-03-30) to ₹108.27 (2026-05-08) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 16.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 53.1% from the left peak ₹108.27 (2026-05-08) to the low ₹50.80 (2026-12-07) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 53.1% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 53.1% against the Nifty 500's 10.0% over the same weeks: 5.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 11 of the cup's 32 weekly closes (34.4%) in its lower third (≤ ₹69.96) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 7.0 months, 2026-05-08 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-10 | 33.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, handle length, upper half, above 10wk, handle drop |
| 2026-09-22 | 20.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
