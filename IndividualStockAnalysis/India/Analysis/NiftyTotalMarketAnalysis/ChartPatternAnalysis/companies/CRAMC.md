# CRAMC — Canara Robeco Asset Management Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 26.9% below the left peak, 32.2% deep so far.** Does not qualify — fails clear uptrend, vs market.

![weekly chart](../charts/CRAMC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹214.82 | ₹324.70 | ₹199.26 | 33.8% | ₹220.68 | ₹239.92 | 314,136 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.8% under the year's high ₹353.40 (2025-10-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 37.3% from ₹214.20 (2026-03-09) to ₹294.00 (2026-07-22) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 8.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 32.2% from the left peak ₹294.00 (2026-07-22) to the low ₹199.26 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 32.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 32.2% against the Nifty 500's 10.0% over the same weeks: 3.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 12 of the cup's 21 weekly closes (57.1%) in its lower third (≤ ₹230.84) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.5 months, 2026-07-22 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-29 | 13.9% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-04-23 | 21.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
