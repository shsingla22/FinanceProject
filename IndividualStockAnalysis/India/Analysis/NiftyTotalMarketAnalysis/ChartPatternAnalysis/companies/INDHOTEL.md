# INDHOTEL — Indian Hotels Co. Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup without a handle: the right side ran past the left peak ₹713.90 on 2026-06-22 without a pullback of a week.** Does not qualify — fails clear uptrend, prior uptrend, rounded.

![weekly chart](../charts/INDHOTEL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹906.90 | ₹925.75 | ₹565.00 | 2.0% | ₹847.00 | ₹757.84 | 5,362,614 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-12 | ₹713.90 | |
| Cup low | 2026-04-02 | ₹565.00 | 20.9% below the peak |
| Handle starts (the pivot) | 2026-06-19 | ₹728.90 | -2.1% below the left peak |
| Handle low | 2026-06-22 | ₹726.00 | 0.4% below the pivot |
| Last close | 2026-12-07 | ₹906.90 | +24.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.8% under the year's high ₹858.00 (2025-03-25) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.8% from ₹627.20 (2026-02-01) to ₹713.90 (2026-02-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.8%; the stock's usual weekly range 4.7%); ranges 5.1%, 3.5%, 5.1%, 5.3%, 6.1%, 3.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-20) traded 86.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-05-15) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.9% from the left peak ₹713.90 (2026-02-12) to the low ₹565.00 (2026-04-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.9% against the Nifty 500's 13.2% over the same weeks: 1.6x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 9 weekly closes (33.3%) in its lower third (≤ ₹614.63) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.3 months, 2026-02-12 to 2026-06-22 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-02 | 16.8% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
