# IFBIND — IFB Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 22.9% below the left peak, 31.5% deep so far.** Does not qualify — fails clear uptrend, vs market.

![weekly chart](../charts/IFBIND.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,137.50 | ₹1,729.50 | ₹883.20 | 34.2% | ₹1,120.40 | ₹1,232.05 | 30,899 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.9% under the year's high ₹2,019.80 (2025-10-31) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 67.1% from ₹883.20 (2026-03-30) to ₹1,476.10 (2026-08-07) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 16.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 31.5% from the left peak ₹1,476.10 (2026-08-07) to the low ₹1,011.70 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 31.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.5% against the Nifty 500's 9.8% over the same weeks: 3.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 10 of the cup's 19 weekly closes (52.6%) in its lower third (≤ ₹1,166.50) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.0 months, 2026-08-07 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-05-06 | 17.6% | Cup without a handle: the right side ran past the left peak ₹1,250.00 on 2026-05-29 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-07-14 | 13.6% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
