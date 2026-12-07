# ACUTAAS — Acutaas Chemicals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup without a handle: the right side ran past the left peak ₹3,509.90 on 2026-10-27 without a pullback of a week.** Does not qualify — fails rounded, base length.

![weekly chart](../charts/ACUTAAS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,337.00 | ₹4,359.00 | ₹1,570.00 | 0.5% | ₹3,789.93 | ₹3,450.93 | 648,247 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-21 | ₹3,509.90 | |
| Cup low | 2026-10-09 | ₹3,031.10 | 13.6% below the peak |
| Handle starts (the pivot) | 2026-10-26 | ₹3,364.80 | 4.1% below the left peak |
| Handle low | 2026-10-27 | ₹3,360.50 | 0.1% below the pivot |
| Last close | 2026-12-07 | ₹4,337.00 | +28.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 6.2% under the year's high ₹3,740.00 (2026-07-06); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 169.6% from ₹1,302.00 (2025-10-01) to ₹3,509.90 (2026-09-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.1%; the stock's usual weekly range 8.5%); ranges 8.6%, 22.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 41.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.6% from the left peak ₹3,509.90 (2026-09-21) to the low ₹3,031.10 (2026-10-09) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.6% against the Nifty 500's 5.8% over the same weeks: 2.4x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹3,190.70) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.2 months, 2026-09-21 to 2026-10-27 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-24 | 15.2% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk, handle drop |
| 2026-04-01 | 21.3% | Cup without a handle: the right side ran past the left peak ₹2,634.80 on 2026-05-05 without a pullback of a week | no | vs market, rounded, base length |
| 2026-07-06 | 10.5% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
