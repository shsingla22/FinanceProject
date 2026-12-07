# KSB — KSB Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 28.5% below the left peak, 30.4% deep so far.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart](../charts/KSB.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹643.35 | ₹1,028.30 | ₹626.00 | 37.4% | ₹679.79 | ₹787.76 | 288,854 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.5% under the year's high ₹1,028.30 (2026-04-28) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 35.0% from ₹666.65 (2026-01-27) to ₹900.00 (2026-09-30) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 3.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 30.4% from the left peak ₹900.00 (2026-09-30) to the low ₹626.00 (2026-11-06) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 30.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.4% against the Nifty 500's 3.8% over the same weeks: 8.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 8 of the cup's 11 weekly closes (72.7%) in its lower third (≤ ₹717.33) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.2 months, 2026-09-30 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-22 | 10.6% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, shakeout, upper half, above 10wk |
| 2026-04-28 | 27.1% | Handle stalled — no breakout in twelve weeks | no | vs market, handle length, upper half, above 10wk, handle drop |
| 2026-07-01 | 21.9% | Base failed — the handle broke the cup's low | no | vs market, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
