# KALYANKJIL — Kalyan Jewellers India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Right side at the high — handle not yet formed.** Does not qualify — fails vs market, rounded, base length, handle length, upper half.

![weekly chart](../charts/KALYANKJIL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹689.00 | ₹729.35 | ₹327.05 | 5.5% | ₹607.57 | ₹539.90 | 11,793,841 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-16 | ₹729.35 | |
| Cup low | 2026-11-20 | ₹617.00 | 15.4% below the peak |
| Handle starts (the pivot) | 2026-12-03 | ₹722.40 | 1.0% below the left peak |
| Handle low | 2026-12-04 | ₹668.85 | 7.4% below the pivot |
| Last close | 2026-12-07 | ₹689.00 | -4.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 123.0% from ₹327.05 (2026-06-11) to ₹729.35 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 9.7%, 5.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 73.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.4% from the left peak ₹729.35 (2026-11-16) to the low ₹617.00 (2026-11-20) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.4% against the Nifty 500's 0.8% over the same weeks: 19.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹654.45) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.7 months, 2026-11-16 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 3 sessions (0.6 weeks) from 2026-12-03 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹668.85 on 2026-12-04, made in its first days — no later undercut | — n/a |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 59.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹668.85 against the base's midpoint ₹673.17 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹668.85 against the 10-week average ₹591.52 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.4% from the pivot ₹722.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹722.40 is 1.0% below the left peak ₹729.35 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-07-24 | 47.1% | Cup without a handle: the right side ran past the left peak ₹617.70 on 2026-07-30 without a pullback of a week | no | clear uptrend, vs market, base length |
| 2025-09-17 | 17.3% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, upper half, above 10wk, handle drop |
| 2025-11-04 | 13.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-01-07 | 38.9% | Cup without a handle: the right side ran past the left peak ₹535.00 on 2026-07-16 without a pullback of a week | no | clear uptrend, vs market |
| 2026-04-15 | 11.1% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-07-30 | 13.5% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-08-27 | 12.5% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
