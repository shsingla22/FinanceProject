# BANDHANBNK — Bandhan Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 11.0% below the left peak, 13.3% deep so far.** Does not qualify — fails clear uptrend, vs market, rounded, base length.

![weekly chart](../charts/BANDHANBNK.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹158.90 | ₹220.76 | ₹134.25 | 28.0% | ₹162.48 | ₹179.53 | 11,281,837 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.1% under the year's high ₹220.76 (2026-07-15) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 33.0% from ₹134.25 (2025-12-09) to ₹178.50 (2026-11-12) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 21.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.3% from the left peak ₹178.50 (2026-11-12) to the low ₹154.77 (2026-12-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.3% against the Nifty 500's 1.4% over the same weeks: 9.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹162.68) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-11-12 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-28 | 23.7% | Cup without a handle: the right side ran past the left peak ₹175.95 on 2026-02-24 without a pullback of a week | no | vs market, rounded |
| 2026-02-26 | 26.0% | Cup without a handle: the right side ran past the left peak ₹190.23 on 2026-04-29 without a pullback of a week | no | clear uptrend, rounded, base length |
| 2026-05-04 | 12.3% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-06-16 | 10.7% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-08-24 | 11.9% | Cup without a handle: the right side ran past the left peak ₹180.74 on 2026-09-23 without a pullback of a week | no | clear uptrend, depth, vs market, rounded, base length |
| 2026-09-23 | 20.3% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
