# JAINREC — Jain Resource Recycling Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 53.4% below the left peak, 55.5% deep so far.** Does not qualify — fails depth, vs market, base length.

![weekly chart](../charts/JAINREC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹277.05 | ₹593.95 | ₹264.30 | 53.3% | ₹282.71 | ₹309.97 | 728,133 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 139.9% from ₹247.57 (2025-10-01) to ₹593.95 (2026-05-08) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 2.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 55.5% from the left peak ₹593.95 (2026-05-08) to the low ₹264.30 (2026-11-03) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 55.5% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 55.5% against the Nifty 500's 10.0% over the same weeks: 5.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 28 of the cup's 32 weekly closes (87.5%) in its lower third (≤ ₹374.18) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 7.0 months, 2026-05-08 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-18 | 22.1% | Cup without a handle: the right side ran past the left peak ₹461.00 on 2026-04-01 without a pullback of a week | no | vs market, rounded |
| 2026-01-05 | 12.2% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-02-10 | 14.4% | Cup without a handle: the right side ran past the left peak ₹427.00 on 2026-03-18 without a pullback of a week | no | vs market, rounded, base length |
| 2026-04-01 | 16.0% | Cup without a handle: the right side ran past the left peak ₹476.90 on 2026-05-07 without a pullback of a week | no | vs market, rounded, base length |
| 2026-09-23 | 10.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
