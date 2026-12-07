# PREMIERENE — Premier Energies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 23.5% below the left peak, 26.1% deep so far.** Does not qualify — fails vs market.

![weekly chart](../charts/PREMIERENE.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹820.10 | ₹1,134.00 | ₹660.00 | 27.7% | ₹858.77 | ₹965.09 | 1,175,461 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 5.4% under the year's high ₹1,134.00 (2026-07-10); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.5% from ₹660.00 (2026-02-01) to ₹1,072.40 (2026-08-21) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 26.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.1% from the left peak ₹1,072.40 (2026-08-21) to the low ₹792.95 (2026-11-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.1% against the Nifty 500's 9.2% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 8 of the cup's 17 weekly closes (47.1%) in its lower third (≤ ₹886.10) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.5 months, 2026-08-21 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-11 | 20.0% | Cup without a handle: the right side ran past the left peak ₹833.85 on 2026-03-18 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |
| 2026-07-10 | 10.0% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-10-19 | 11.7% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
