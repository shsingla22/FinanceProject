# CARTRADE — Cartrade Tech Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 21.8% below the left peak, 33.5% deep so far.** Does not qualify — fails vs market, rounded, base length.

![weekly chart](../charts/CARTRADE.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,543.70 | ₹3,254.00 | ₹1,600.00 | 21.8% | ₹2,676.52 | ₹2,666.77 | 543,096 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.1% under the year's high ₹3,290.50 (2025-11-17); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 103.3% from ₹1,600.00 (2026-04-30) to ₹3,253.20 (2026-10-12) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 247.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 33.5% from the left peak ₹3,253.20 (2026-10-12) to the low ₹2,165.00 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 33.5% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 33.5% against the Nifty 500's 3.8% over the same weeks: 8.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 9 weekly closes (11.1%) in its lower third (≤ ₹2,527.73) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.8 months, 2026-10-12 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-17 | 20.8% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk, handle drop |
| 2026-01-02 | 11.2% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-04-09 | 15.6% | Cup without a handle: the right side ran past the left peak ₹1,895.10 on 2026-05-07 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-05-07 | 13.5% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half |
| 2026-07-14 | 14.5% | Cup without a handle: the right side ran past the left peak ₹3,081.50 on 2026-08-25 without a pullback of a week | no | clear uptrend, vs market, base length |
| 2026-08-27 | 11.2% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
