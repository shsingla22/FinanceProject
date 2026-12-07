# EMAMILTD — Emami Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup without a handle: the right side ran past the left peak ₹407.65 on 2026-11-19 without a pullback of a week.** Does not qualify — fails clear uptrend, prior uptrend, base length.

![weekly chart](../charts/EMAMILTD.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹420.00 | ₹550.90 | ₹357.00 | 23.8% | ₹395.18 | ₹395.16 | 949,886 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-23 | ₹407.65 | |
| Cup low | 2026-10-30 | ₹357.00 | 12.4% below the peak |
| Handle starts (the pivot) | 2026-11-17 | ₹417.50 | -2.4% below the left peak |
| Handle low | 2026-11-18 | ₹406.15 | 2.7% below the pivot |
| Last close | 2026-12-07 | ₹420.00 | +0.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 33.6% under the year's high ₹614.00 (2025-09-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 12.9% from ₹361.15 (2026-09-01) to ₹407.65 (2026-09-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 8.2%, 7.5%, 5.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 56.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.4% from the left peak ₹407.65 (2026-09-23) to the low ₹357.00 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.4% against the Nifty 500's 6.6% over the same weeks: 1.9x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 7 weekly closes (57.1%) in its lower third (≤ ₹373.88) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.9 months, 2026-09-23 to 2026-11-19 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-16 | 14.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-04 | 27.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, upper half, above 10wk, handle drop |
| 2026-04-23 | 21.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| 2026-07-03 | 10.4% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
