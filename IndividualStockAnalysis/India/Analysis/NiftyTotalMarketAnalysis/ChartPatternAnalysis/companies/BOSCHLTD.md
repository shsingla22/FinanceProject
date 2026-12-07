# BOSCHLTD — Bosch Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup without a handle: the right side ran past the left peak ₹50,000.00 on 2026-11-05 without a pullback of a week.** Does not qualify — fails rounded, base length.

![weekly chart](../charts/BOSCHLTD.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹56,300.00 | ₹56,740.00 | ₹28,610.00 | 0.8% | ₹48,940.50 | ₹44,975.33 | 36,274 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-31 | ₹50,000.00 | |
| Cup low | 2026-10-09 | ₹42,675.00 | 14.6% below the peak |
| Handle starts (the pivot) | 2026-11-04 | ₹51,250.00 | -2.5% below the left peak |
| Handle low | 2026-11-05 | ₹50,805.00 | 0.9% below the pivot |
| Last close | 2026-12-07 | ₹56,300.00 | +9.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 74.8% from ₹28,610.00 (2026-03-30) to ₹50,000.00 (2026-08-31) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.1%; the stock's usual weekly range 5.1%); ranges 8.6%, 10.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 39.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.6% from the left peak ₹50,000.00 (2026-08-31) to the low ₹42,675.00 (2026-10-09) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.6% against the Nifty 500's 7.8% over the same weeks: 1.9x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 9 weekly closes (22.2%) in its lower third (≤ ₹45,116.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.2 months, 2026-08-31 to 2026-11-05 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-10 | 16.6% | Base failed — the handle broke the cup's low | no | vs market, upper half, above 10wk, handle drop |
| 2026-01-02 | 12.6% | Base failed — the handle broke the cup's low | no | rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-04 | 10.1% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-05-08 | 10.4% | Cup without a handle: the right side ran past the left peak ₹38,855.00 on 2026-06-18 without a pullback of a week | no | clear uptrend, depth, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
