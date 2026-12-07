# CYIENT — Cyient Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup without a handle: the right side ran past the left peak ₹1,277.00 on 2026-12-03 without a pullback of a week.** Does not qualify — fails vs market, base length.

![weekly chart](../charts/CYIENT.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,384.80 | ₹1,389.00 | ₹750.30 | 0.3% | ₹1,198.74 | ₹1,024.31 | 1,228,271 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-26 | ₹1,277.00 | |
| Cup low | 2026-11-18 | ₹1,065.80 | 16.5% below the peak |
| Handle starts (the pivot) | 2026-12-02 | ₹1,254.90 | 1.7% below the left peak |
| Handle low | 2026-12-03 | ₹1,256.00 | -0.1% below the pivot |
| Last close | 2026-12-07 | ₹1,384.80 | +10.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 70.2% from ₹750.30 (2026-03-30) to ₹1,277.00 (2026-10-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 9.6%, 4.5%, 14.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 49.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.5% from the left peak ₹1,277.00 (2026-10-26) to the low ₹1,065.80 (2026-11-18) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.5% against the Nifty 500's 1.0% over the same weeks: 16.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 4 weekly closes (75.0%) in its lower third (≤ ₹1,136.20) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.2 months, 2026-10-26 to 2026-12-03 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-08 | 11.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-04-17 | 15.0% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-05-26 | 12.6% | Cup without a handle: the right side ran past the left peak ₹932.00 on 2026-08-25 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded |
| 2026-09-01 | 15.5% | Cup without a handle: the right side ran past the left peak ₹1,219.00 on 2026-10-23 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
