# JSFB — Jana Small Finance Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails vs market, rounded, base length, handle length, upper half, above 10wk, handle drop.

![weekly chart](../charts/JSFB.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹396.20 | ₹606.95 | ₹330.00 | 34.7% | ₹420.73 | ₹480.49 | 623,349 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-23 | ₹551.00 | |
| Cup low | 2026-10-01 | ₹465.70 | 15.5% below the peak |
| Handle starts (the pivot) | 2026-10-14 | ₹510.95 | 7.3% below the left peak |
| Handle low | 2026-10-19 | ₹422.75 | 17.3% below the pivot |
| Last close | 2026-12-07 | ₹396.20 | -22.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.2% under the year's high ₹606.95 (2026-08-21); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 67.0% from ₹330.00 (2026-03-23) to ₹551.00 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 5.9%, 6.7%, 30.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 51.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-23) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.5% from the left peak ₹551.00 (2026-09-23) to the low ₹465.70 (2026-10-01) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.5% against the Nifty 500's 4.7% over the same weeks: 3.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 3 weekly closes (66.7%) in its lower third (≤ ₹494.13) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-09-23 to 2026-10-19 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 4 sessions (0.8 weeks) from 2026-10-14 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹422.75 on 2026-10-19, 11.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 47.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹422.75 against the base's midpoint ₹508.35 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹422.75 against the 10-week average ₹512.82 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 17.3% from the pivot ₹510.95 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹510.95 is 7.3% below the left peak ₹551.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-10 | 19.9% | Cup without a handle: the right side ran past the left peak ₹411.80 on 2026-04-21 without a pullback of a week | no | clear uptrend, prior uptrend, base length |
| 2026-05-27 | 12.2% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-08-21 | 21.3% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
