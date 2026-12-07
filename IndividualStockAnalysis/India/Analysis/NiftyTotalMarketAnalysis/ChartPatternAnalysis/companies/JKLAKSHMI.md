# JKLAKSHMI — JK Lakshmi Cement Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 33.7% below the left peak, 44.2% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length.

![weekly chart](../charts/JKLAKSHMI.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹537.55 | ₹810.95 | ₹452.65 | 33.7% | ₹496.78 | ₹538.68 | 167,511 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.6% under the year's high ₹1,021.20 (2025-07-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 22.8% from ₹660.50 (2025-02-28) to ₹810.95 (2026-01-16) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 6.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 44.2% from the left peak ₹810.95 (2026-01-16) to the low ₹452.65 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 44.2% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 44.2% against the Nifty 500's 13.7% over the same weeks: 3.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 21 of the cup's 48 weekly closes (43.8%) in its lower third (≤ ₹572.08) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 10.7 months, 2026-01-16 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-03 | 17.9% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, upper half, above 10wk, handle drop |
| 2026-05-11 | 18.8% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
