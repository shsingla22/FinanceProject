# GREAVESCOT — Greaves Cotton Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup without a handle: the right side ran past the left peak ₹240.40 on 2026-11-17 without a pullback of a week.** Does not qualify — fails clear uptrend, vs market, rounded, base length.

![weekly chart](../charts/GREAVESCOT.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹351.55 | ₹366.20 | ₹119.99 | 4.0% | ₹251.47 | ₹223.52 | 6,294,565 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-30 | ₹240.40 | |
| Cup low | 2026-10-29 | ₹171.52 | 28.7% below the peak |
| Handle starts (the pivot) | 2026-11-13 | ₹230.96 | 3.9% below the left peak |
| Handle low | 2026-11-16 | ₹220.47 | 4.5% below the pivot |
| Last close | 2026-12-07 | ₹351.55 | +52.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.6% under the year's high ₹271.90 (2026-07-14) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 100.4% from ₹119.99 (2026-03-30) to ₹240.40 (2026-09-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 12.3%, 22.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 34.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 28.7% from the left peak ₹240.40 (2026-09-30) to the low ₹171.52 (2026-10-29) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 28.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.7% against the Nifty 500's 3.8% over the same weeks: 7.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 7 weekly closes (14.3%) in its lower third (≤ ₹194.48) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.6 months, 2026-09-30 to 2026-11-17 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-01 | 20.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-07-14 | 14.8% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
