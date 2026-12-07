# HDFCLIFE — HDFC Life Insurance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 21.4% below the left peak, 31.9% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length.

![weekly chart](../charts/HDFCLIFE.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹586.15 | ₹782.20 | ₹508.05 | 25.1% | ₹565.17 | ₹561.50 | 3,572,125 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.1% under the year's high ₹820.75 (2025-06-30); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.2% from ₹600.35 (2025-02-28) to ₹745.75 (2026-02-23) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 27.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 31.9% from the left peak ₹745.75 (2026-02-23) to the low ₹508.05 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 31.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.9% against the Nifty 500's 12.6% over the same weeks: 2.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 26 of the cup's 42 weekly closes (61.9%) in its lower third (≤ ₹587.28) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 9.4 months, 2026-02-23 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-26 | 12.6% | Base failed — the handle broke the cup's low | no | rounded, upper half, above 10wk |
| 2026-04-16 | 11.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-06-23 | 15.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk |
| 2026-09-22 | 10.5% | Cup without a handle: the right side ran past the left peak ₹567.40 on 2026-11-12 without a pullback of a week | no | clear uptrend, prior uptrend, depth, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
