# RBA — Restaurant Brands Asia Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 26 sessions; pivot ₹101.00 is 5.1% above the last close ₹96.12.** Does not qualify — fails vs market, shakeout, upper half, above 10wk, handle drop.

![weekly chart](../charts/RBA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹96.12 | ₹111.15 | ₹57.15 | 13.5% | ₹90.41 | ₹85.09 | 3,814,084 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-24 | ₹111.15 | |
| Cup low | 2026-10-23 | ₹84.06 | 24.4% below the peak |
| Handle starts (the pivot) | 2026-10-30 | ₹101.00 | 9.1% below the left peak |
| Handle low | 2026-11-03 | ₹85.50 | 15.3% below the pivot |
| Last close | 2026-12-07 | ₹96.12 | -4.8% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 94.5% from ₹57.15 (2026-03-30) to ₹111.15 (2026-08-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 11.9%, 4.7%, 6.3%, 4.5%, 5.6%, 9.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 60.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.4% from the left peak ₹111.15 (2026-08-24) to the low ₹84.06 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.4% against the Nifty 500's 9.2% over the same weeks: 2.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 6 of the cup's 10 weekly closes (60.0%) in its lower third (≤ ₹93.09) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-24 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 26 sessions (5.2 weeks) from 2026-10-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹85.50 on 2026-11-03, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 42.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹85.50 against the base's midpoint ₹97.61 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹85.50 against the 10-week average ₹92.32 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 15.3% from the pivot ₹101.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹101.00 is 9.1% below the left peak ₹111.15 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-18 | 34.8% | Breakout on 2026-08-04 over the pivot ₹81.90 on volume +1561.6% vs normal; last close ₹96.12, +17.4% from the pivot | no | clear uptrend, base length, upper half, above 10wk, handle drop |
| 2025-12-12 | 11.2% | Breakout on 2026-01-14 over the pivot ₹68.25 on volume +14.7% vs normal; last close ₹96.12, +40.8% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge, breakout volume |
| 2026-01-16 | 11.3% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk |
| 2026-06-25 | 22.4% | Cup without a handle: the right side ran past the left peak ₹81.90 on 2026-08-05 without a pullback of a week | no | vs market, base length |
| 2026-10-30 | 15.3% | Right side at the high — handle not yet formed | no | vs market, rounded, base length, handle length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
