# KITEX — Kitex Garments Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 12.7% below the left peak, 13.3% deep so far.** Does not qualify — fails clear uptrend, vs market, rounded, base length.

![weekly chart](../charts/KITEX.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹167.76 | ₹230.90 | ₹110.00 | 27.4% | ₹133.91 | ₹139.67 | 4,929,850 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.7% under the year's high ₹230.90 (2026-02-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 74.8% from ₹110.00 (2026-10-27) to ₹192.24 (2026-12-03) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 7.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.3% from the left peak ₹192.24 (2026-12-03) to the low ₹166.60 (2026-12-07) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.3% while the Nifty 500 did not fall at all over the same weeks | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 2 weekly closes (50.0%) in its lower third (≤ ₹175.15) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.1 months, 2026-12-03 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-04 | 14.2% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, handle drop |
| 2026-04-21 | 15.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-06-24 | 36.7% | Cup without a handle: the right side ran past the left peak ₹173.91 on 2026-12-03 without a pullback of a week | no | clear uptrend, prior uptrend, vs market |
| 2026-11-05 | 13.6% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
