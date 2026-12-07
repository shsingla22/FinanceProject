# THANGAMAYL — Thangamayil Jewellery Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 50.8% below the left peak, 50.9% deep so far.** Does not qualify — fails depth, vs market.

![weekly chart](../charts/THANGAMAYL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,654.10 | ₹7,430.00 | ₹3,057.00 | 50.8% | ₹4,269.82 | ₹5,033.23 | 79,797 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 324.5% from ₹1,750.10 (2025-07-28) to ₹7,430.00 (2026-07-28) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 16.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 50.9% from the left peak ₹7,430.00 (2026-07-28) to the low ₹3,645.00 (2026-12-07) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 50.9% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 50.9% against the Nifty 500's 10.0% over the same weeks: 5.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 10 of the cup's 20 weekly closes (50.0%) in its lower third (≤ ₹4,906.67) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.3 months, 2026-07-28 to 2026-12-07 | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-13 | 14.0% | Cup without a handle: the right side ran past the left peak ₹3,470.00 on 2026-01-07 without a pullback of a week | no | vs market, rounded, base length |
| 2026-01-08 | 15.2% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, handle drop |
| 2026-03-02 | 15.7% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-04-17 | 14.0% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-08-24 | 16.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
