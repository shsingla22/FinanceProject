# SAATVIKGL — Saatvik Green Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Right side at the high — handle not yet formed.** Does not qualify — fails clear uptrend, vs market, base length, handle length.

![weekly chart](../charts/SAATVIKGL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹429.65 | ₹502.80 | ₹328.00 | 14.5% | ₹379.42 | ₹418.24 | 79,838 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-23 | ₹457.45 | |
| Cup low | 2026-11-20 | ₹335.00 | 26.8% below the peak |
| Handle starts (the pivot) | 2026-12-07 | ₹446.00 | 2.5% below the left peak |
| Last close | 2026-12-07 | ₹429.65 | -3.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.3% under the year's high ₹567.00 (2025-10-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 39.5% from ₹328.00 (2026-03-09) to ₹457.45 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 5.8%; the stock's usual weekly range 9.6%); ranges 11.8%, 5.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 26.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-07); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.8% from the left peak ₹457.45 (2026-09-23) to the low ₹335.00 (2026-11-20) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.8% against the Nifty 500's 6.6% over the same weeks: 4.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 11 weekly closes (45.5%) in its lower third (≤ ₹375.82) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-23 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 1 sessions (0.2 weeks) from 2026-12-07 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹446.00 is 2.5% below the left peak ₹457.45 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-08 | 20.3% | Cup without a handle: the right side ran past the left peak ₹433.00 on 2026-02-06 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |
| 2026-02-06 | 10.3% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half |
| 2026-04-29 | 18.7% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop |
| 2026-06-25 | 15.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
