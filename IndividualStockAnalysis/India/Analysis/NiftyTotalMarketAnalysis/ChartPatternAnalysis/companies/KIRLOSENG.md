# KIRLOSENG — Kirloskar Oil Eng Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 29.9% below the left peak, 40.1% deep so far.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart](../charts/KIRLOSENG.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,713.90 | ₹2,720.00 | ₹1,058.50 | 37.0% | ₹1,811.29 | ₹2,024.61 | 654,310 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.1% under the year's high ₹2,720.00 (2026-06-23) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 182.4% from ₹865.55 (2025-10-14) to ₹2,444.00 (2026-09-29) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 8.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-08) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 40.1% from the left peak ₹2,444.00 (2026-09-29) to the low ₹1,464.50 (2026-11-06) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 40.1% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 40.1% against the Nifty 500's 3.8% over the same weeks: 10.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 7 of the cup's 11 weekly closes (63.6%) in its lower third (≤ ₹1,791.00) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.3 months, 2026-09-29 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-22 | 20.4% | Cup without a handle: the right side ran past the left peak ₹1,329.00 on 2026-02-12 without a pullback of a week | no | vs market, rounded, base length |
| 2026-03-06 | 18.0% | Cup without a handle: the right side ran past the left peak ₹1,530.00 on 2026-04-15 without a pullback of a week | no | rounded, base length |
| 2026-06-23 | 18.4% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
