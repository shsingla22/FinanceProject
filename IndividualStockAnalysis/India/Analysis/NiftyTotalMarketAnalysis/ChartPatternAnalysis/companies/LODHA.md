# LODHA — Lodha Developers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 9.7% below the left peak, 10.8% deep so far.** Does not qualify — fails depth, vs market, rounded, base length.

![weekly chart](../charts/LODHA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,200.20 | ₹1,344.95 | ₹650.80 | 10.8% | ₹1,143.21 | ₹1,116.79 | 1,726,150 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.2% under the year's high ₹1,344.95 (2026-07-29); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 104.1% from ₹650.80 (2026-04-02) to ₹1,328.50 (2026-12-01) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 22.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.8% from the left peak ₹1,328.50 (2026-12-01) to the low ₹1,185.00 (2026-12-07) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.8% against the Nifty 500's 0.8% over the same weeks: 13.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 2 weekly closes (50.0%) in its lower third (≤ ₹1,232.83) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.2 months, 2026-12-01 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-04 | 30.6% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop |
| 2026-02-18 | 41.5% | Cup without a handle: the right side ran past the left peak ₹1,113.20 on 2026-07-08 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded |
| 2026-05-08 | 14.8% | Cup without a handle: the right side ran past the left peak ₹974.90 on 2026-07-02 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-07-29 | 11.9% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-08-26 | 10.8% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
