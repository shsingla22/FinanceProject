# SAMMAANCAP — Sammaan Capital Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 15.7% below the left peak, 18.5% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length.

![weekly chart](../charts/SAMMAANCAP.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹119.65 | ₹192.34 | ₹111.42 | 37.8% | ₹125.26 | ₹148.58 | 6,213,717 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.2% under the year's high ₹192.34 (2026-06-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.4% from ₹111.42 (2026-10-26) to ₹142.00 (2026-11-16) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 17.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.5% from the left peak ₹142.00 (2026-11-16) to the low ₹115.78 (2026-12-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.5% against the Nifty 500's 1.4% over the same weeks: 13.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 4 weekly closes (75.0%) in its lower third (≤ ₹124.52) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 0.7 months, 2026-11-16 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-03 | 33.1% | Handle stalled — no breakout in twelve weeks | no | base length, handle length, upper half, above 10wk, handle drop |
| 2026-02-25 | 20.4% | Cup without a handle: the right side ran past the left peak ₹162.00 on 2026-05-25 without a pullback of a week | no | clear uptrend, rounded |
| 2026-04-16 | 12.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-06-05 | 13.0% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half |
| 2026-08-06 | 14.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
