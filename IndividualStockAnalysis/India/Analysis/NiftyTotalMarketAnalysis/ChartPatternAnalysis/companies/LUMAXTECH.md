# LUMAXTECH — Lumax Auto Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 9.4% below the left peak, 10.7% deep so far.** Does not qualify — fails depth, vs market, rounded, base length.

![weekly chart](../charts/LUMAXTECH.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,299.00 | ₹2,537.80 | ₹1,221.20 | 9.4% | ₹2,153.27 | ₹1,887.39 | 195,131 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 107.8% from ₹1,221.20 (2026-02-02) to ₹2,537.80 (2026-11-30) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 29.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.7% from the left peak ₹2,537.80 (2026-11-30) to the low ₹2,265.00 (2026-12-07) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.7% against the Nifty 500's 1.4% over the same weeks: 7.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 2 weekly closes (100.0%) in its lower third (≤ ₹2,355.93) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.2 months, 2026-11-30 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-05 | 28.3% | Cup without a handle: the right side ran past the left peak ₹1,703.10 on 2026-02-11 without a pullback of a week | no | vs market, rounded, base length |
| 2026-02-12 | 12.1% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-04-15 | 19.0% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-06-01 | 12.5% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-09-23 | 19.5% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
