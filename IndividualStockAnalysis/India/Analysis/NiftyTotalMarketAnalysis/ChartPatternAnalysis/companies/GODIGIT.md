# GODIGIT — Go Digit General Insurance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 18.9% below the left peak, 20.9% deep so far.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length.

![weekly chart](../charts/GODIGIT.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹238.15 | ₹358.65 | ₹231.65 | 33.6% | ₹256.33 | ₹271.44 | 921,145 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.5% under the year's high ₹374.00 (2025-10-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.7% from ₹231.65 (2026-09-21) to ₹293.60 (2026-10-19) | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 5.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.9% from the left peak ₹293.60 (2026-10-19) to the low ₹232.20 (2026-12-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.9% against the Nifty 500's 2.8% over the same weeks: 7.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 8 weekly closes (50.0%) in its lower third (≤ ₹252.67) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.6 months, 2026-10-19 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-29 | 17.9% | Base failed — the handle broke the cup's low | no | vs market, rounded, handle length, upper half, above 10wk |
| 2026-02-17 | 10.8% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, rounded, base length, upper half, above 10wk |
| 2026-03-12 | 14.8% | Base failed — the handle broke the cup's low | no | clear uptrend, rounded, handle length, upper half, above 10wk, handle drop |
| 2026-06-05 | 12.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
