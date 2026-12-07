# PINELABS — Pine Labs Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Right side at the high — handle not yet formed.** Does not qualify — fails clear uptrend, depth, vs market, rounded, base length, handle length.

![weekly chart](../charts/PINELABS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹173.52 | ₹254.75 | ₹134.73 | 31.9% | ₹164.75 | ₹160.92 | 15,640,966 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-13 | ₹178.58 | |
| Cup low | 2026-11-19 | ₹158.82 | 11.1% below the peak |
| Handle starts (the pivot) | 2026-12-07 | ₹178.28 | 0.2% below the left peak |
| Last close | 2026-12-07 | ₹173.52 | -2.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 37.1% under the year's high ₹284.00 (2025-11-14) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.5% from ₹134.73 (2026-05-27) to ₹178.58 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 2 (range ≤ 6.2%; the stock's usual weekly range 10.3%); ranges 5.5%, 3.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 51.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.1% from the left peak ₹178.58 (2026-11-13) to the low ₹158.82 (2026-11-19) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.1% against the Nifty 500's 0.8% over the same weeks: 13.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹165.41) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-11-13 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 1 sessions (0.2 weeks) from 2026-12-07 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹178.28 is 0.2% below the left peak ₹178.58 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-22 | 44.9% | Cup forming — right side not yet recovered: 29.1% below the left peak, 44.9% deep so far | no | vs market, base length |
| 2026-04-22 | 10.5% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half |
| 2026-06-25 | 14.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-09-11 | 15.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
