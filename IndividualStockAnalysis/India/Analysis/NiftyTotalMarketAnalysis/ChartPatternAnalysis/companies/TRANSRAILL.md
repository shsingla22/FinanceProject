# TRANSRAILL — Transrail Lighting Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 33.1% below the left peak, 35.8% deep so far.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart](../charts/TRANSRAILL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹417.85 | ₹644.90 | ₹400.65 | 35.2% | ₹437.82 | ₹463.91 | 820,780 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.0% under the year's high ₹855.80 (2025-08-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.7% from ₹450.05 (2026-01-27) to ₹624.40 (2026-04-29) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 6.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-25, 2026-10-01); 1 such down week(s) (2026-10-23) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 35.8% from the left peak ₹624.40 (2026-04-29) to the low ₹400.65 (2026-09-16) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 35.8% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 35.8% against the Nifty 500's 5.6% over the same weeks: 6.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 19 of the cup's 33 weekly closes (57.6%) in its lower third (≤ ₹475.23) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 7.3 months, 2026-04-29 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-18 | 24.6% | Cup without a handle: the right side ran past the left peak ₹597.90 on 2026-04-28 without a pullback of a week | no | clear uptrend, rounded, base length |
| 2026-06-29 | 10.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-09-30 | 15.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
