# AUROPHARMA — Aurobindo Pharma Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup without a handle: the right side ran past the left peak ₹1,740.00 on 2026-11-05 without a pullback of a week.** Does not qualify — fails depth, vs market, rounded, base length.

![weekly chart](../charts/AUROPHARMA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,915.00 | ₹1,915.00 | ₹1,106.00 | 0.0% | ₹1,764.76 | ₹1,645.29 | 1,219,059 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-24 | ₹1,740.00 | |
| Cup low | 2026-10-22 | ₹1,547.70 | 11.1% below the peak |
| Handle starts (the pivot) | 2026-11-04 | ₹1,724.60 | 0.9% below the left peak |
| Handle low | 2026-11-05 | ₹1,696.00 | 1.7% below the pivot |
| Last close | 2026-12-07 | ₹1,915.00 | +11.0% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 63.1% from ₹1,066.80 (2025-10-08) to ₹1,740.00 (2026-09-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.2%; the stock's usual weekly range 5.3%); ranges 8.0%, 8.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 78.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.1% from the left peak ₹1,740.00 (2026-09-24) to the low ₹1,547.70 (2026-10-22) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.1% against the Nifty 500's 4.4% over the same weeks: 2.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 6 weekly closes (16.7%) in its lower third (≤ ₹1,611.80) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.4 months, 2026-09-24 to 2026-11-05 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-07 | 12.2% | Base failed — the handle broke the cup's low | no | prior uptrend, rounded, base length, upper half, above 10wk |
| 2026-02-03 | 11.3% | Cup without a handle: the right side ran past the left peak ₹1,247.30 on 2026-03-10 without a pullback of a week | no | prior uptrend, depth, vs market, rounded, base length |
| 2026-05-21 | 10.3% | Cup without a handle: the right side ran past the left peak ₹1,550.00 on 2026-07-03 without a pullback of a week | no | depth, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
