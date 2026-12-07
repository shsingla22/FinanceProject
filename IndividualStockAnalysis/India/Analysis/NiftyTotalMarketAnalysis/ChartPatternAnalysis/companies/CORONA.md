# CORONA — CORONA Remedies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Right side at the high — handle not yet formed.** Does not qualify — fails vs market, base length, handle length.

![weekly chart](../charts/CORONA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,575.40 | ₹2,719.30 | ₹1,336.60 | 5.3% | ₹2,257.94 | ₹2,087.12 | 119,304 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-09 | ₹2,719.30 | |
| Cup low | 2026-12-02 | ₹2,146.10 | 21.1% below the peak |
| Handle starts (the pivot) | 2026-12-07 | ₹2,588.10 | 4.8% below the left peak |
| Last close | 2026-12-07 | ₹2,575.40 | -0.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 103.4% from ₹1,336.60 (2025-12-23) to ₹2,719.30 (2026-11-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 8.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 24.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04, 2026-12-07); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.1% from the left peak ₹2,719.30 (2026-11-09) to the low ₹2,146.10 (2026-12-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.1% against the Nifty 500's 1.4% over the same weeks: 14.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 5 weekly closes (60.0%) in its lower third (≤ ₹2,337.17) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-09 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 1 sessions (0.2 weeks) from 2026-12-07 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,588.10 is 4.8% below the left peak ₹2,719.30 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-03-10 | 11.4% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-05-12 | 15.9% | Cup without a handle: the right side ran past the left peak ₹1,949.40 on 2026-07-15 without a pullback of a week | no | vs market, rounded, base length |
| 2026-06-17 | 13.9% | Cup without a handle: the right side ran past the left peak ₹2,100.70 on 2026-08-03 without a pullback of a week | no | vs market, rounded, base length |
| 2026-08-04 | 10.4% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-09-15 | 15.3% | Cup without a handle: the right side ran past the left peak ₹2,292.40 on 2026-11-04 without a pullback of a week | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
