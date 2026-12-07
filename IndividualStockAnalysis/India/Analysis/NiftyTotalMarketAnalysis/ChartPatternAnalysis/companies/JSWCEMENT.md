# JSWCEMENT — JSW Cement Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 10.5% below the left peak, 11.5% deep so far.** Does not qualify — fails clear uptrend, depth, vs market, rounded, base length.

![weekly chart](../charts/JSWCEMENT.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹126.29 | ₹143.40 | ₹106.65 | 11.9% | ₹121.14 | ₹125.97 | 4,149,239 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.6% under the year's high ₹143.40 (2026-07-21); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.3% from ₹106.65 (2025-12-04) to ₹141.08 (2026-12-02) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 4.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.5% from the left peak ₹141.08 (2026-12-02) to the low ₹124.84 (2026-12-07) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.5% against the Nifty 500's 0.0% over the same weeks: 548.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 2 weekly closes (100.0%) in its lower third (≤ ₹130.25) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.2 months, 2026-12-02 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-04 | 34.2% | Handle stalled — no breakout in twelve weeks | no | vs market, base length, handle length, upper half, above 10wk, handle drop |
| 2026-01-07 | 10.6% | Cup without a handle: the right side ran past the left peak ₹124.32 on 2026-02-25 without a pullback of a week | no | clear uptrend, prior uptrend, depth, rounded, base length |
| 2026-02-27 | 15.0% | Cup without a handle: the right side ran past the left peak ₹128.89 on 2026-04-21 without a pullback of a week | no | clear uptrend, prior uptrend, base length |
| 2026-04-21 | 13.4% | Cup without a handle: the right side ran past the left peak ₹137.83 on 2026-05-22 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, base length |
| 2026-05-22 | 13.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| 2026-07-21 | 23.6% | Right side at the high — handle not yet formed | no | clear uptrend, vs market, handle length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
