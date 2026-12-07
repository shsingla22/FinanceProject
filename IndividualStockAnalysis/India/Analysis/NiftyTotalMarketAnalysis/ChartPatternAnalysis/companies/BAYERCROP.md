# BAYERCROP — Bayer Cropscience Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 25.8% below the left peak, 29.2% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, vs market.

![weekly chart](../charts/BAYERCROP.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,380.50 | ₹5,063.00 | ₹3,226.10 | 33.2% | ₹3,408.95 | ₹3,878.17 | 48,973 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.0% under the year's high ₹6,509.50 (2025-07-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.0% from ₹4,030.00 (2026-06-29) to ₹4,555.00 (2026-07-21) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 34.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 1 such down week(s) (2026-11-20) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 29.2% from the left peak ₹4,555.00 (2026-07-21) to the low ₹3,226.10 (2026-11-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 29.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.2% against the Nifty 500's 10.0% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 11 of the cup's 21 weekly closes (52.4%) in its lower third (≤ ₹3,669.07) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.6 months, 2026-07-21 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-12 | 13.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk, handle drop |
| 2026-04-16 | 15.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
