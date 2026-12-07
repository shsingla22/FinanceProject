# HEROMOTOCO — Hero MotoCorp Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-05 over the pivot ₹5,412.00 on volume +54.9% vs normal; last close ₹5,415.00, +0.1% from the pivot.** Does not qualify — fails clear uptrend, rounded, shakeout, upper half, above 10wk, no wedge.

![weekly chart](../charts/HEROMOTOCO.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,415.00 | ₹6,388.50 | ₹4,671.50 | 15.2% | ₹5,326.25 | ₹5,236.46 | 646,116 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-11 | ₹5,937.00 | |
| Cup low | 2026-10-09 | ₹4,825.00 | 18.7% below the peak |
| Handle starts (the pivot) | 2026-10-29 | ₹5,412.00 | 8.8% below the left peak |
| Handle low | 2026-10-30 | ₹5,051.50 | 6.7% below the pivot |
| Breakout | 2026-11-05 | ₹5,514.00 | volume 912,858 |
| Last close | 2026-12-07 | ₹5,415.00 | +0.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.1% under the year's high ₹6,388.50 (2025-12-05); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 40.0% from ₹4,240.00 (2025-08-01) to ₹5,937.00 (2026-08-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 8.4%, 8.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 64.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.7% from the left peak ₹5,937.00 (2026-08-11) to the low ₹4,825.00 (2026-10-09) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.7% against the Nifty 500's 8.7% over the same weeks: 2.1x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 12 weekly closes (33.3%) in its lower third (≤ ₹5,195.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.8 months, 2026-08-11 to 2026-11-05 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-10-29 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹5,051.50 on 2026-10-30, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 109.1% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹5,051.50 against the base's midpoint ₹5,381.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹5,051.50 against the 10-week average ₹5,226.95 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.7% from the pivot ₹5,412.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹5,412.00 is 8.8% below the left peak ₹5,937.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +54.9% against the 50-day average on 2026-11-05 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹5,514.00, +1.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-05 | 13.7% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-01-07 | 12.4% | Base failed — the handle broke the cup's low | no | rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-05 | 16.7% | Base failed — the handle broke the cup's low | no | rounded, upper half, above 10wk |
| 2026-05-07 | 14.4% | Cup without a handle: the right side ran past the left peak ₹5,458.50 on 2026-08-05 without a pullback of a week | no | clear uptrend, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
