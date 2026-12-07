# LATENTVIEW — Latent View Analytics Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 58.7% below the left peak, 62.2% deep so far.** Does not qualify — fails depth, vs market, base length.

![weekly chart](../charts/LATENTVIEW.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹199.96 | ₹517.50 | ₹183.00 | 61.4% | ₹210.49 | ₹261.88 | 703,994 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 6.3% under the year's high ₹517.50 (2025-12-08); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 42.1% from ₹341.20 (2025-04-07) to ₹484.70 (2026-02-03) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 8.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-08) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 62.2% from the left peak ₹484.70 (2026-02-03) to the low ₹183.00 (2026-11-02) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 62.2% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 62.2% against the Nifty 500's 13.7% over the same weeks: 4.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 21 of the cup's 45 weekly closes (46.7%) in its lower third (≤ ₹283.57) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 10.1 months, 2026-02-03 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-08 | 26.8% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-04-16 | 11.5% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-05-19 | 17.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
