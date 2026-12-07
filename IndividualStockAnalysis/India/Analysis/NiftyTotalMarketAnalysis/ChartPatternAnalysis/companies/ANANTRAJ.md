# ANANTRAJ — Anant Raj Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Right side at the high — handle not yet formed.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, base length, handle length.

![weekly chart](../charts/ANANTRAJ.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹454.60 | ₹649.00 | ₹403.00 | 29.9% | ₹472.64 | ₹544.60 | 1,636,146 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-12 | ₹488.00 | |
| Cup low | 2026-11-23 | ₹439.05 | 10.0% below the peak |
| Handle starts (the pivot) | 2026-12-07 | ₹465.00 | 4.7% below the left peak |
| Last close | 2026-12-07 | ₹454.60 | -2.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.8% under the year's high ₹649.00 (2026-08-20) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.1% from ₹403.00 (2026-03-30) to ₹488.00 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 33.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.0% from the left peak ₹488.00 (2026-11-12) to the low ₹439.05 (2026-11-23) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.0% against the Nifty 500's 1.4% over the same weeks: 7.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 5 weekly closes (80.0%) in its lower third (≤ ₹455.37) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-11-12 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 1 sessions (0.2 weeks) from 2026-12-07 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹465.00 is 4.7% below the left peak ₹488.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-08 | 12.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-02-03 | 10.6% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-05-07 | 17.9% | Cup without a handle: the right side ran past the left peak ₹564.85 on 2026-06-04 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-06-05 | 14.8% | Cup without a handle: the right side ran past the left peak ₹598.80 on 2026-07-22 without a pullback of a week | no | clear uptrend, vs market, base length |
| 2026-08-20 | 12.0% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
