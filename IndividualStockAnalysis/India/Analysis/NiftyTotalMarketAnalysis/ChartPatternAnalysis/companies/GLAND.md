# GLAND — Gland Pharma Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup without a handle: the right side ran past the left peak ₹3,171.00 on 2026-11-09 without a pullback of a week.** Does not qualify — fails vs market, rounded, base length.

![weekly chart](../charts/GLAND.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,452.30 | ₹3,533.90 | ₹1,573.60 | 2.3% | ₹3,207.94 | ₹2,795.75 | 449,902 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-07 | ₹3,171.00 | |
| Cup low | 2026-10-23 | ₹2,769.80 | 12.7% below the peak |
| Handle starts (the pivot) | 2026-11-05 | ₹3,208.60 | -1.2% below the left peak |
| Handle low | 2026-11-08 | ₹3,082.20 | 3.9% below the pivot |
| Last close | 2026-12-07 | ₹3,452.30 | +7.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 101.5% from ₹1,573.60 (2026-03-16) to ₹3,171.00 (2026-10-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 10.5%, 5.5%, 7.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 95.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.7% from the left peak ₹3,171.00 (2026-10-07) to the low ₹2,769.80 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.7% against the Nifty 500's 3.8% over the same weeks: 3.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹2,903.53) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-10-07 to 2026-11-09 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-29 | 21.4% | Base failed — the handle broke the cup's low | no | vs market, upper half, above 10wk, handle drop |
| 2026-02-03 | 11.9% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
