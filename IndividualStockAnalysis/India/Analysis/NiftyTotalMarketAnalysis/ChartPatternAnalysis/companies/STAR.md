# STAR — Strides Pharma Science Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 21.5% below the left peak, 25.6% deep so far.** Does not qualify — fails vs market, base length.

![weekly chart](../charts/STAR.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹990.05 | ₹1,260.90 | ₹768.65 | 21.5% | ₹1,018.03 | ₹1,059.27 | 328,754 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 64.0% from ₹768.65 (2026-01-29) to ₹1,260.90 (2026-09-21) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 18.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 25.6% from the left peak ₹1,260.90 (2026-09-21) to the low ₹938.00 (2026-11-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 25.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.6% against the Nifty 500's 6.6% over the same weeks: 3.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 8 of the cup's 12 weekly closes (66.7%) in its lower third (≤ ₹1,045.63) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-21 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-06 | 23.9% | Cup without a handle: the right side ran past the left peak ₹1,010.30 on 2026-04-23 without a pullback of a week | no | vs market, rounded |
| 2026-02-10 | 10.4% | Cup without a handle: the right side ran past the left peak ₹912.00 on 2026-03-27 without a pullback of a week | no | clear uptrend, depth, rounded, base length |
| 2026-05-12 | 15.9% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-06-23 | 13.0% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-10-27 | 12.9% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
