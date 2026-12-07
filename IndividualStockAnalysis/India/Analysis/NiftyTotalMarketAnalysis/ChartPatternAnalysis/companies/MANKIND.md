# MANKIND — Mankind Pharma Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup without a handle: the right side ran past the left peak ₹2,559.00 on 2026-11-09 without a pullback of a week.** Does not qualify — fails vs market, rounded, base length.

![weekly chart](../charts/MANKIND.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,750.00 | ₹2,776.70 | ₹1,909.70 | 1.0% | ₹2,542.67 | ₹2,465.22 | 668,375 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-29 | ₹2,559.00 | |
| Cup low | 2026-10-23 | ₹2,196.10 | 14.2% below the peak |
| Handle starts (the pivot) | 2026-11-08 | ₹2,593.60 | -1.4% below the left peak |
| Handle low | 2026-11-09 | ₹2,585.20 | 0.3% below the pivot |
| Last close | 2026-12-07 | ₹2,750.00 | +6.0% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.3% under the year's high ₹2,674.00 (2025-09-22); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 34.0% from ₹1,909.70 (2026-03-23) to ₹2,559.00 (2026-09-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.6%; the stock's usual weekly range 4.3%); ranges 13.4%, 5.3%, 4.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 77.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.2% from the left peak ₹2,559.00 (2026-09-29) to the low ₹2,196.10 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.2% against the Nifty 500's 3.8% over the same weeks: 3.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹2,317.07) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.3 months, 2026-09-29 to 2026-11-09 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-22 | 28.6% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, prior uptrend, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-01-07 | 11.8% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, base length, handle length, upper half, above 10wk |
| 2026-02-26 | 16.4% | Cup without a handle: the right side ran past the left peak ₹2,284.90 on 2026-05-06 without a pullback of a week | no | clear uptrend, prior uptrend, rounded, base length |
| 2026-05-21 | 13.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| 2026-07-29 | 15.9% | Base failed — the handle broke the cup's low | no | vs market, rounded, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
