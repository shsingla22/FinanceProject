# PTCIL — PTC Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-27 over the pivot ₹25,415.00 on volume +273.6% vs normal; last close ₹26,610.00, +4.7% from the pivot.** Does not qualify — fails depth, vs market, rounded, base length, upper half, above 10wk, no wedge.

![weekly chart](../charts/PTCIL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹26,610.00 | ₹27,890.00 | ₹14,499.00 | 4.6% | ₹24,921.00 | ₹21,263.67 | 32,573 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-13 | ₹26,085.00 | |
| Cup low | 2026-10-26 | ₹23,095.00 | 11.5% below the peak |
| Handle starts (the pivot) | 2026-11-11 | ₹25,415.00 | 2.6% below the left peak |
| Handle low | 2026-11-16 | ₹23,220.00 | 8.6% below the pivot |
| Breakout | 2026-11-27 | ₹25,460.00 | volume 103,719 |
| Last close | 2026-12-07 | ₹26,610.00 | +4.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 79.9% from ₹14,499.00 (2026-04-02) to ₹26,085.00 (2026-10-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 7.5%, 5.9%, 6.2%, 5.7%, 7.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 73.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.5% from the left peak ₹26,085.00 (2026-10-13) to the low ₹23,095.00 (2026-10-26) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.5% against the Nifty 500's 3.8% over the same weeks: 3.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 3 weekly closes (66.7%) in its lower third (≤ ₹24,091.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.5 months, 2026-10-13 to 2026-11-27 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹23,220.00 on 2026-11-16, 2.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 40.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹23,220.00 against the base's midpoint ₹24,590.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹23,220.00 against the 10-week average ₹23,588.50 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 8.6% from the pivot ₹25,415.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹25,415.00 is 2.6% below the left peak ₹26,085.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +273.6% against the 50-day average on 2026-11-27 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹25,460.00, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-08 | 15.8% | Base failed — the handle broke the cup's low | no | vs market, rounded, handle length, upper half, above 10wk, handle drop |
| 2026-02-12 | 23.1% | Breakout on 2026-06-01 over the pivot ₹17,400.00 on volume +1623.8% vs normal; last close ₹26,610.00, +52.9% from the pivot | no | rounded, upper half, above 10wk |
| 2026-06-03 | 12.5% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half |
| 2026-09-04 | 10.8% | Cup without a handle: the right side ran past the left peak ₹24,125.00 on 2026-10-09 without a pullback of a week | no | depth, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
