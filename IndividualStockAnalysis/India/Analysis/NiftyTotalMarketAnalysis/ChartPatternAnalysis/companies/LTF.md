# LTF — L&T Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 10.1% below the left peak, 12.0% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, rounded, base length.

![weekly chart](../charts/LTF.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹262.85 | ₹338.60 | ₹229.20 | 22.4% | ₹262.13 | ₹287.00 | 6,202,058 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.6% under the year's high ₹338.60 (2026-07-07) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.6% from ₹229.20 (2026-10-26) to ₹292.40 (2026-11-25) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 20.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.0% from the left peak ₹292.40 (2026-11-25) to the low ₹257.45 (2026-12-04) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 12.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.0% against the Nifty 500's 1.4% over the same weeks: 8.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 3 weekly closes (66.7%) in its lower third (≤ ₹269.10) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.4 months, 2026-11-25 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-06 | 14.3% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-02-25 | 24.3% | Cup without a handle: the right side ran past the left peak ₹310.50 on 2026-07-03 without a pullback of a week | no | — |
| 2026-05-07 | 13.9% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-07-07 | 12.2% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk |
| 2026-08-26 | 10.3% | Base failed — the handle broke the cup's low | no | depth, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
