# DBREALTY — VALOR ESTATE Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 49.0% below the left peak, 49.6% deep so far.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart](../charts/DBREALTY.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹75.62 | ₹148.30 | ₹74.77 | 49.0% | ₹82.10 | ₹100.60 | 958,410 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.3% under the year's high ₹219.09 (2025-07-09) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 77.6% from ₹83.50 (2026-03-30) to ₹148.30 (2026-05-08) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 23.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 49.6% from the left peak ₹148.30 (2026-05-08) to the low ₹74.77 (2026-12-07) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 49.6% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 49.6% against the Nifty 500's 10.0% over the same weeks: 5.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 13 of the cup's 32 weekly closes (40.6%) in its lower third (≤ ₹99.28) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 7.0 months, 2026-05-08 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-12 | 39.1% | Cup without a handle: the right side ran past the left peak ₹137.00 on 2026-05-06 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-07-15 | 11.3% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-08-10 | 19.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-11-12 | 10.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
