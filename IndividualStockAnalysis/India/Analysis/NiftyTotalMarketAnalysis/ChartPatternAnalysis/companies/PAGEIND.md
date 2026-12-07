# PAGEIND — Page Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 14.2% below the left peak, 19.8% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length.

![weekly chart](../charts/PAGEIND.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹31,895.00 | ₹43,855.00 | ₹29,805.00 | 27.3% | ₹33,342.00 | ₹36,741.50 | 37,483 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.2% under the year's high ₹43,855.00 (2026-07-01) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.8% from ₹29,805.00 (2026-03-16) to ₹37,185.00 (2026-11-12) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 12.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.8% from the left peak ₹37,185.00 (2026-11-12) to the low ₹29,830.00 (2026-11-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.8% against the Nifty 500's 1.4% over the same weeks: 14.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 5 weekly closes (100.0%) in its lower third (≤ ₹32,281.67) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-11-12 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-05 | 17.9% | Cup without a handle: the right side ran past the left peak ₹36,295.00 on 2026-04-17 without a pullback of a week | no | clear uptrend, prior uptrend, rounded, base length |
| 2026-07-01 | 10.5% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, base length, upper half, above 10wk |
| 2026-10-06 | 13.8% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
