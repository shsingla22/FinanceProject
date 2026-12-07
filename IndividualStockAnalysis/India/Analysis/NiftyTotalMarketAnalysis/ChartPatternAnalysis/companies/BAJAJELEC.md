# BAJAJELEC — Bajaj Electricals Ltd

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 31.3% below the left peak, 35.4% deep so far.** Does not qualify — fails clear uptrend, vs market.

![weekly chart](../charts/BAJAJELEC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹279.85 | ₹491.00 | ₹263.25 | 43.0% | ₹282.33 | ₹314.13 | 519,619 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 37.7% under the year's high ₹653.80 (2025-09-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 35.4% from ₹301.00 (2026-06-11) to ₹407.50 (2026-08-06) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 3.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 35.4% from the left peak ₹407.50 (2026-08-06) to the low ₹263.25 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 35.4% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 35.4% against the Nifty 500's 9.8% over the same weeks: 3.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 11 of the cup's 19 weekly closes (57.9%) in its lower third (≤ ₹311.33) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.0 months, 2026-08-06 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-23 | 21.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, handle drop |
| 2026-03-12 | 19.8% | Cup without a handle: the right side ran past the left peak ₹411.50 on 2026-05-05 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, base length |
| 2026-05-05 | 12.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-10-15 | 21.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
