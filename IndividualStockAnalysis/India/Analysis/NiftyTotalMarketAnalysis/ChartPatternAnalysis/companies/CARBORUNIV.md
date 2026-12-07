# CARBORUNIV — Carborundum Universal Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 10.8% below the left peak, 11.5% deep so far.** Does not qualify — fails clear uptrend, depth, vs market, rounded, base length.

![weekly chart](../charts/CARBORUNIV.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,016.80 | ₹1,368.90 | ₹735.20 | 25.7% | ₹1,051.57 | ₹1,096.06 | 430,562 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.7% under the year's high ₹1,368.90 (2026-09-24) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 55.1% from ₹735.20 (2026-03-23) to ₹1,140.00 (2026-12-01) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 26.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.5% from the left peak ₹1,140.00 (2026-12-01) to the low ₹1,009.10 (2026-12-07) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.5% against the Nifty 500's 0.8% over the same weeks: 14.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 2 weekly closes (100.0%) in its lower third (≤ ₹1,052.73) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.2 months, 2026-12-01 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-26 | 11.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-02-20 | 15.0% | Cup without a handle: the right side ran past the left peak ₹864.75 on 2026-04-10 without a pullback of a week | no | clear uptrend, prior uptrend, base length |
| 2026-05-18 | 14.8% | Cup without a handle: the right side ran past the left peak ₹1,166.40 on 2026-06-18 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-06-19 | 20.8% | Base failed — the handle broke the cup's low | no | vs market, upper half, above 10wk, handle drop |
| 2026-08-21 | 11.5% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-09-24 | 12.8% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
