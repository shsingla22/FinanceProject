# JLHL — Jupiter Life Line Hospitals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 12.0% below the left peak, 13.1% deep so far.** Does not qualify — fails vs market, rounded, base length.

![weekly chart](../charts/JLHL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹314.70 | ₹357.60 | ₹233.40 | 12.0% | ₹288.38 | ₹288.49 | 1,183,191 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 53.2% from ₹233.40 (2026-10-23) to ₹357.60 (2026-11-27) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 2.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.1% from the left peak ₹357.60 (2026-11-27) to the low ₹310.85 (2026-12-07) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.1% against the Nifty 500's 1.4% over the same weeks: 9.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 3 weekly closes (66.7%) in its lower third (≤ ₹326.43) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.3 months, 2026-11-27 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-30 | 27.5% | Cup without a handle: the right side ran past the left peak ₹325.00 on 2026-07-28 without a pullback of a week | no | clear uptrend, prior uptrend, base length |
| 2026-03-05 | 11.8% | Cup without a handle: the right side ran past the left peak ₹267.00 on 2026-06-25 without a pullback of a week | no | clear uptrend, prior uptrend, depth, rounded |
| 2026-07-30 | 11.3% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
