# LTFOODS — LT Foods Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 11.4% below the left peak, 13.3% deep so far.** Does not qualify — fails vs market, rounded, base length.

![weekly chart](../charts/LTFOODS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹408.70 | ₹490.70 | ₹333.15 | 16.7% | ₹410.07 | ₹406.75 | 1,030,602 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 6.0% under the year's high ₹490.70 (2026-08-24); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.5% from ₹333.15 (2026-01-20) to ₹461.35 (2026-11-19) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 2.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.3% from the left peak ₹461.35 (2026-11-19) to the low ₹400.05 (2026-12-03) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.3% against the Nifty 500's 1.4% over the same weeks: 9.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹420.48) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.6 months, 2026-11-19 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-23 | 16.5% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-03-06 | 23.9% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| 2026-05-04 | 17.2% | Cup without a handle: the right side ran past the left peak ₹439.90 on 2026-08-24 without a pullback of a week | no | clear uptrend, vs market |
| 2026-08-24 | 12.5% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
