# CRISIL — CRISIL Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 18.6% below the left peak, 19.8% deep so far.** Does not qualify — fails vs market, base length.

![weekly chart](../charts/CRISIL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,940.40 | ₹4,872.70 | ₹3,686.00 | 19.1% | ₹4,294.46 | ₹4,313.22 | 56,486 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.5% under the year's high ₹5,064.90 (2025-10-28); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 31.3% from ₹3,686.00 (2026-04-02) to ₹4,838.90 (2026-10-27) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.8% from the left peak ₹4,838.90 (2026-10-27) to the low ₹3,883.00 (2026-12-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.8% against the Nifty 500's 1.4% over the same weeks: 14.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 7 weekly closes (57.1%) in its lower third (≤ ₹4,201.63) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.3 months, 2026-10-27 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-28 | 17.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, handle drop |
| 2026-02-03 | 10.6% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-04-21 | 10.6% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-09-04 | 10.8% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
