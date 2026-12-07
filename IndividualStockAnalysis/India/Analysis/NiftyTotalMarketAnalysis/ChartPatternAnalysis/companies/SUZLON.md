# SUZLON — Suzlon Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 42.3% below the left peak, 45.2% deep so far.** Does not qualify — fails clear uptrend, vs market.

![weekly chart](../charts/SUZLON.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹34.85 | ₹60.45 | ₹33.15 | 42.4% | ₹37.15 | ₹45.77 | 74,871,703 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.5% under the year's high ₹68.30 (2025-07-16) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.3% from ₹38.19 (2026-03-09) to ₹60.45 (2026-06-19) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 11.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 45.2% from the left peak ₹60.45 (2026-06-19) to the low ₹33.15 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 45.2% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 45.2% against the Nifty 500's 10.0% over the same weeks: 4.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 12 of the cup's 26 weekly closes (46.2%) in its lower third (≤ ₹42.25) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 5.6 months, 2026-06-19 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-06 | 37.9% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk, handle drop |
| 2025-12-24 | 18.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk |
| 2026-02-05 | 23.7% | Cup without a handle: the right side ran past the left peak ₹50.02 on 2026-04-17 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, base length |
| 2026-04-29 | 11.6% | Cup without a handle: the right side ran past the left peak ₹58.06 on 2026-06-19 without a pullback of a week | no | clear uptrend, depth, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
