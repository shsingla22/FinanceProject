# APARINDS — Apar Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-08-27 over the pivot ₹17,525.00 on volume +23.7% vs normal; last close ₹15,424.00, -12.0% from the pivot — since fallen below the handle's low.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume.

![weekly chart](../charts/APARINDS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹15,424.00 | ₹19,265.00 | ₹6,801.00 | 19.9% | ₹15,280.40 | ₹15,586.47 | 174,575 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-12 | ₹18,465.00 | |
| Cup low | 2026-08-18 | ₹16,199.00 | 12.3% below the peak |
| Handle starts (the pivot) | 2026-08-19 | ₹17,525.00 | 5.1% below the left peak |
| Handle low | 2026-08-20 | ₹16,605.00 | 5.2% below the pivot |
| Breakout | 2026-08-27 | ₹17,900.00 | volume 220,610 |
| Last close | 2026-12-07 | ₹15,424.00 | -12.0% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 171.5% from ₹6,801.00 (2026-01-21) to ₹18,465.00 (2026-08-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 7.9%, 7.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 88.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.3% from the left peak ₹18,465.00 (2026-08-12) to the low ₹16,199.00 (2026-08-18) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.3% against the Nifty 500's 0.8% over the same weeks: 14.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 2 weekly closes (100.0%) in its lower third (≤ ₹16,954.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.5 months, 2026-08-12 to 2026-08-27 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-08-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹16,605.00 on 2026-08-20, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 52.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹16,605.00 against the base's midpoint ₹17,332.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹16,605.00 against the 10-week average ₹15,271.30 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.2% from the pivot ₹17,525.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹17,525.00 is 5.1% below the left peak ₹18,465.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +23.7% against the 50-day average on 2026-08-27 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹17,900.00, +2.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-28 | 10.2% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-02-27 | 24.0% | Cup without a handle: the right side ran past the left peak ₹11,648.00 on 2026-04-20 without a pullback of a week | no | vs market, rounded, base length |
| 2026-06-24 | 22.6% | Cup without a handle: the right side ran past the left peak ₹17,157.00 on 2026-08-12 without a pullback of a week | no | vs market, base length |
| 2026-09-22 | 12.0% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
