# SHRIPISTON — SPR Auto Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails vs market, rounded, base length, handle length, upper half, above 10wk.

![weekly chart](../charts/SHRIPISTON.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,193.80 | ₹4,843.00 | ₹2,570.70 | 13.4% | ₹4,299.82 | ₹4,207.93 | 71,162 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-28 | ₹4,843.00 | |
| Cup low | 2026-10-09 | ₹4,227.30 | 12.7% below the peak |
| Handle starts (the pivot) | 2026-10-19 | ₹4,735.00 | 2.2% below the left peak |
| Handle low | 2026-10-23 | ₹4,182.60 | 11.7% below the pivot |
| Last close | 2026-12-07 | ₹4,193.80 | -11.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 91.7% from ₹2,525.80 (2025-11-06) to ₹4,843.00 (2026-09-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 10.0%, 12.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 60.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.7% from the left peak ₹4,843.00 (2026-09-28) to the low ₹4,227.30 (2026-10-09) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.7% against the Nifty 500's 2.8% over the same weeks: 4.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹4,432.53) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-09-28 to 2026-10-23 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 4 sessions (0.8 weeks) from 2026-10-19 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹4,182.60 on 2026-10-23, 3.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 56.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹4,182.60 against the base's midpoint ₹4,535.15 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹4,182.60 against the 10-week average ₹4,514.36 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 11.7% from the pivot ₹4,735.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹4,735.00 is 2.2% below the left peak ₹4,843.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-07 | 24.6% | Cup without a handle: the right side ran past the left peak ₹3,407.20 on 2026-04-10 without a pullback of a week | no | vs market, rounded |
| 2026-02-11 | 10.4% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-04-20 | 10.2% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half |
| 2026-08-24 | 13.3% | Base failed — the handle broke the cup's low | no | vs market, rounded, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
