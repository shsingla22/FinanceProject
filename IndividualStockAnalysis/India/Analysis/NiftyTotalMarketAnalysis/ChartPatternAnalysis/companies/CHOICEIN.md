# CHOICEIN — Choice International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Right side at the high — handle not yet formed.** Does not qualify — fails vs market, rounded, base length, handle length, shakeout.

![weekly chart](../charts/CHOICEIN.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹770.65 | ₹860.50 | ₹568.70 | 10.4% | ₹738.21 | ₹752.59 | 583,974 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-28 | ₹799.00 | |
| Cup low | 2026-10-26 | ₹671.70 | 15.9% below the peak |
| Handle starts (the pivot) | 2026-12-02 | ₹785.00 | 1.8% below the left peak |
| Handle low | 2026-12-03 | ₹764.30 | 2.6% below the pivot |
| Last close | 2026-12-07 | ₹770.65 | -1.8% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.1% under the year's high ₹860.50 (2026-01-05); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 40.5% from ₹568.70 (2026-03-23) to ₹799.00 (2026-09-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 5.7%, 4.7%, 4.8%, 6.7%, 2.7%, 1.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 81.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.9% from the left peak ₹799.00 (2026-09-28) to the low ₹671.70 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.9% against the Nifty 500's 3.8% over the same weeks: 4.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹714.13) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.3 months, 2026-09-28 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 4 sessions (0.8 weeks) from 2026-12-02 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹764.30 on 2026-12-03, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 181.6% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹764.30 against the base's midpoint ₹735.35 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹764.30 against the 10-week average ₹733.07 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 2.6% from the pivot ₹785.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹785.00 is 1.8% below the left peak ₹799.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-03 | 17.1% | Base failed — the handle broke the cup's low | no | vs market, rounded, handle length, upper half, above 10wk, handle drop |
| 2025-11-28 | 15.4% | Cup without a handle: the right side ran past the left peak ₹824.00 on 2026-01-02 without a pullback of a week | no | vs market, rounded, base length |
| 2026-01-05 | 13.9% | Base failed — the handle broke the cup's low | no | rounded, base length, handle length, upper half, above 10wk |
| 2026-02-19 | 30.2% | Cup without a handle: the right side ran past the left peak ₹814.40 on 2026-07-10 without a pullback of a week | no | vs market |
| 2026-04-21 | 11.7% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-08-11 | 15.5% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
