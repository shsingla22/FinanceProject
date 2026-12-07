# NTPCGREEN — NTPC Green Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 32.2% below the left peak, 34.1% deep so far.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart](../charts/NTPCGREEN.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹81.35 | ₹119.95 | ₹79.00 | 32.2% | ₹84.09 | ₹90.76 | 2,680,756 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 42.8% from ₹84.00 (2026-03-02) to ₹119.95 (2026-04-27) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 5.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 34.1% from the left peak ₹119.95 (2026-04-27) to the low ₹79.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 34.1% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 34.1% against the Nifty 500's 10.0% over the same weeks: 3.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 20 of the cup's 33 weekly closes (60.6%) in its lower third (≤ ₹92.65) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 7.4 months, 2026-04-27 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-30 | 21.1% | Cup without a handle: the right side ran past the left peak ₹106.49 on 2026-04-16 without a pullback of a week | no | clear uptrend, prior uptrend, vs market |
| 2026-01-05 | 13.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk |
| 2026-03-13 | 10.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, handle length, upper half |
| 2026-07-23 | 14.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
