# METROPOLIS — Metropolis Healthcare Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-09-09 over the pivot ₹602.00 on volume +54.9% vs normal; last close ₹631.20, +4.9% from the pivot.** Does not qualify — fails depth, vs market, rounded, base length, shakeout, upper half.

![weekly chart](../charts/METROPOLIS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹631.20 | ₹638.00 | ₹412.25 | 1.1% | ₹566.77 | ₹562.34 | 334,538 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-30 | ₹609.05 | |
| Cup low | 2026-08-20 | ₹536.60 | 11.9% below the peak |
| Handle starts (the pivot) | 2026-08-28 | ₹602.00 | 1.2% below the left peak |
| Handle low | 2026-08-31 | ₹568.00 | 5.6% below the pivot |
| Breakout | 2026-09-09 | ₹602.10 | volume 496,129 |
| Last close | 2026-12-07 | ₹631.20 | +4.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 47.7% from ₹412.25 (2026-04-02) to ₹609.05 (2026-07-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 8.3%, 4.3%, 5.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-07) traded 65.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.9% from the left peak ₹609.05 (2026-07-30) to the low ₹536.60 (2026-08-20) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.9% against the Nifty 500's 1.8% over the same weeks: 6.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹560.75) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.3 months, 2026-07-30 to 2026-09-09 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-08-28 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹568.00 on 2026-08-31, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 109.8% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹568.00 against the base's midpoint ₹572.83 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹568.00 against the 10-week average ₹565.84 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.6% from the pivot ₹602.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹602.00 is 1.2% below the left peak ₹609.05 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +54.9% against the 50-day average on 2026-09-09 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹602.10, +0.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-06 | 13.3% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk, handle drop |
| 2026-01-05 | 10.2% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-02-05 | 15.2% | Base failed — the handle broke the cup's low | no | base length, upper half, above 10wk |
| 2026-05-14 | 17.4% | Breakout on 2026-07-06 over the pivot ₹565.00 on volume +94.3% vs normal; last close ₹631.20, +11.7% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, no wedge |
| 2026-09-21 | 15.8% | Cup without a handle: the right side ran past the left peak ₹607.85 on 2026-12-03 without a pullback of a week | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
