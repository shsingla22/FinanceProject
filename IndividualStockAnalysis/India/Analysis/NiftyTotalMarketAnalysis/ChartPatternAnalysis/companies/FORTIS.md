# FORTIS — Fortis Healthcare Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-02-26 over the pivot ₹943.00 on volume +68.9% vs normal; last close ₹871.00, -7.6% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, base length, shakeout, no wedge.

![weekly chart](../charts/FORTIS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹871.00 | ₹1,010.10 | ₹704.95 | 13.8% | ₹793.00 | ₹883.47 | 1,970,027 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-01-06 | ₹950.45 | |
| Cup low | 2026-02-02 | ₹812.60 | 14.5% below the peak |
| Handle starts (the pivot) | 2026-02-12 | ₹943.00 | 0.8% below the left peak |
| Handle low | 2026-02-16 | ₹896.80 | 4.9% below the pivot |
| Breakout | 2026-02-26 | ₹963.65 | volume 3,052,824 |
| Last close | 2026-12-07 | ₹871.00 | -7.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.9% under the year's high ₹1,104.30 (2025-10-17) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 64.7% from ₹577.00 (2025-01-28) to ₹950.45 (2026-01-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 9.8%, 3.6%, 7.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-06) traded 74.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.5% from the left peak ₹950.45 (2026-01-06) to the low ₹812.60 (2026-02-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.5% against the Nifty 500's 5.9% over the same weeks: 2.5x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 6 weekly closes (50.0%) in its lower third (≤ ₹858.55) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.7 months, 2026-01-06 to 2026-02-26 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-02-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹896.80 on 2026-02-16, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 49.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹896.80 against the base's midpoint ₹881.53 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹896.80 against the 10-week average ₹887.25 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 4.9% from the pivot ₹943.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹943.00 is 0.8% below the left peak ₹950.45 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +68.9% against the 50-day average on 2026-02-26 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹963.65, +2.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-17 | 26.4% | Base failed — the handle broke the cup's low | no | vs market, upper half, above 10wk, handle drop |
| 2026-02-27 | 21.5% | Cup without a handle: the right side ran past the left peak ₹977.40 on 2026-06-10 without a pullback of a week | no | clear uptrend, rounded |
| 2026-06-10 | 10.6% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
