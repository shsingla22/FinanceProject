# ALOKINDS — Alok Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 53.4% below the left peak, 59.3% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, rounded, base length.

![weekly chart](../charts/ALOKINDS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹7.92 | ₹17.69 | ₹6.92 | 55.2% | ₹8.20 | ₹10.03 | 16,217,882 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.7% under the year's high ₹23.50 (2025-07-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.4% from ₹14.00 (2026-01-21) to ₹17.00 (2026-02-03) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 5.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-09); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 59.3% from the left peak ₹17.00 (2026-02-03) to the low ₹6.92 (2026-10-01) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 59.3% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 59.3% against the Nifty 500's 13.7% over the same weeks: 4.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 16 of the cup's 45 weekly closes (35.6%) in its lower third (≤ ₹10.28) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 10.1 months, 2026-02-03 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-16 | 16.5% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, upper half, above 10wk, handle drop |
| 2025-12-23 | 20.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-04-16 | 14.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-10-08 | 11.0% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
