# EQUITASBNK — Equitas Small Finance Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 15.6% below the left peak, 17.6% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length.

![weekly chart](../charts/EQUITASBNK.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹49.59 | ₹83.90 | ₹47.32 | 40.9% | ₹58.03 | ₹68.82 | 13,331,178 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.0% under the year's high ₹83.90 (2026-07-15) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.2% from ₹47.32 (2026-10-30) to ₹58.76 (2026-11-25) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 40.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.6% from the left peak ₹58.76 (2026-11-25) to the low ₹48.42 (2026-12-07) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.6% against the Nifty 500's 1.4% over the same weeks: 12.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 3 weekly closes (66.7%) in its lower third (≤ ₹51.87) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.4 months, 2026-11-25 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-24 | 14.3% | Cup without a handle: the right side ran past the left peak ₹66.62 on 2026-01-14 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-01-23 | 12.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-05-04 | 11.9% | Cup without a handle: the right side ran past the left peak ₹74.60 on 2026-06-09 without a pullback of a week | no | depth, vs market, rounded, base length |
| 2026-07-15 | 15.8% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-08-20 | 10.1% | Base failed — the handle broke the cup's low | no | depth, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
