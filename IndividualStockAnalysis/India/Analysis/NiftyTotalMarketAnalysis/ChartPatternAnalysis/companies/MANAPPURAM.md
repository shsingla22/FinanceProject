# MANAPPURAM — Manappuram Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Cup forming — right side not yet recovered: 18.5% below the left peak, 21.5% deep so far.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart](../charts/MANAPPURAM.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹268.85 | ₹381.55 | ₹245.15 | 29.5% | ₹293.94 | ₹320.40 | 6,667,910 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.6% under the year's high ₹381.55 (2026-07-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 34.5% from ₹245.15 (2026-03-23) to ₹329.80 (2026-11-09) | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 37.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.5% from the left peak ₹329.80 (2026-11-09) to the low ₹259.00 (2026-12-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.5% against the Nifty 500's 1.4% over the same weeks: 15.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 5 weekly closes (80.0%) in its lower third (≤ ₹282.60) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-09 to 2026-12-07 | ❌ **fail** |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-07 | 13.4% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-05-25 | 15.4% | Cup without a handle: the right side ran past the left peak ₹334.00 on 2026-07-06 without a pullback of a week | no | vs market, rounded, base length |
| 2026-07-30 | 11.8% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
