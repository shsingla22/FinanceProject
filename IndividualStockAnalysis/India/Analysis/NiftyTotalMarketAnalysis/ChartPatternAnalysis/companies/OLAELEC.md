# OLAELEC — Ola Electric Mobility Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 27.6% below the left peak, 35.7% deep so far.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart](../charts/OLAELEC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹32.27 | ₹49.05 | ₹22.25 | 34.2% | ₹33.34 | ₹37.72 | 95,385,067 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.7% under the year's high ₹59.94 (2025-09-17) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 100.2% from ₹22.25 (2026-03-16) to ₹44.55 (2026-09-24) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 25.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 35.7% from the left peak ₹44.55 (2026-09-24) to the low ₹28.63 (2026-12-03) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 35.7% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 35.7% against the Nifty 500's 5.2% over the same weeks: 6.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 12 weekly closes (41.7%) in its lower third (≤ ₹33.94) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.4 months, 2026-09-24 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-06 | 51.5% | Cup without a handle: the right side ran past the left peak ₹45.87 on 2026-06-09 without a pullback of a week | no | clear uptrend, depth, vs market |
| 2026-04-17 | 20.1% | Cup without a handle: the right side ran past the left peak ₹42.00 on 2026-06-03 without a pullback of a week | no | clear uptrend, vs market, base length |
| 2026-06-09 | 11.5% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half |
| 2026-08-05 | 15.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-08-31 | 12.3% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-10-28 | 12.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
