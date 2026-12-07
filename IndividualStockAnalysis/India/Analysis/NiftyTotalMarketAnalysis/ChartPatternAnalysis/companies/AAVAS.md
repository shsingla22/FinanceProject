# AAVAS — Aavas Financiers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 20.5% below the left peak, 21.4% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length.

![weekly chart](../charts/AAVAS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,067.30 | ₹1,574.90 | ₹1,055.30 | 32.2% | ₹1,119.10 | ₹1,285.69 | 223,863 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.2% under the year's high ₹1,771.90 (2025-11-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.6% from ₹1,060.40 (2026-03-23) to ₹1,342.60 (2026-09-22) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 16.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 3 such down week(s) (2026-11-13, 2026-11-20, 2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.4% from the left peak ₹1,342.60 (2026-09-22) to the low ₹1,055.30 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.4% against the Nifty 500's 6.6% over the same weeks: 3.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 8 of the cup's 12 weekly closes (66.7%) in its lower third (≤ ₹1,151.07) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-22 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-28 | 30.2% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, prior uptrend, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-05-06 | 11.7% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-07-22 | 12.9% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
