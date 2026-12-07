# GODREJAGRO — Godrej Agrovet Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 16.2% below the left peak, 21.2% deep so far.** Does not qualify — fails vs market, base length.

![weekly chart](../charts/GODREJAGRO.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹585.35 | ₹698.40 | ₹506.10 | 16.2% | ₹596.44 | ₹593.34 | 167,754 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 5.6% under the year's high ₹740.00 (2025-09-23); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.0% from ₹506.10 (2026-01-27) to ₹698.40 (2026-09-24) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 13.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.2% from the left peak ₹698.40 (2026-09-24) to the low ₹550.35 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.2% against the Nifty 500's 5.2% over the same weeks: 4.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 6 of the cup's 12 weekly closes (50.0%) in its lower third (≤ ₹599.70) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.4 months, 2026-09-24 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-13 | 12.4% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, rounded, base length, handle length, upper half, above 10wk |
| 2026-04-17 | 11.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
