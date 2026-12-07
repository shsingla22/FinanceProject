# HGINFRA — H.G. Infra Engineering Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 41.5% below the left peak, 45.0% deep so far.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart](../charts/HGINFRA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹397.60 | ₹888.90 | ₹373.75 | 55.3% | ₹397.08 | ₹484.63 | 730,009 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 46.7% under the year's high ₹1,275.00 (2025-05-20) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.3% from ₹429.50 (2026-03-30) to ₹680.00 (2026-05-12) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 9.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-07); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 45.0% from the left peak ₹680.00 (2026-05-12) to the low ₹373.75 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 45.0% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 45.0% against the Nifty 500's 10.0% over the same weeks: 4.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 13 of the cup's 31 weekly closes (41.9%) in its lower third (≤ ₹475.83) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 6.9 months, 2026-05-12 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-12 | 39.1% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| 2026-04-15 | 11.0% | Cup without a handle: the right side ran past the left peak ₹657.50 on 2026-05-12 without a pullback of a week | no | clear uptrend, depth, vs market, rounded, base length |
| 2026-08-12 | 12.3% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
