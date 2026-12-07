# INOXINDIA — INOX India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-08-27 over the pivot ₹2,010.00 on volume +1431.5% vs normal; last close ₹2,319.10, +15.4% from the pivot.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/INOXINDIA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,319.10 | ₹2,371.40 | ₹1,068.20 | 2.2% | ₹2,054.72 | ₹1,976.01 | 298,620 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-22 | ₹2,119.80 | |
| Cup low | 2026-08-04 | ₹1,824.00 | 14.0% below the peak |
| Handle starts (the pivot) | 2026-08-11 | ₹2,010.00 | 5.2% below the left peak |
| Handle low | 2026-08-19 | ₹1,879.80 | 6.5% below the pivot |
| Breakout | 2026-08-27 | ₹2,177.90 | volume 4,760,376 |
| Last close | 2026-12-07 | ₹2,319.10 | +15.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 99.0% from ₹1,065.00 (2025-08-18) to ₹2,119.80 (2026-07-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.2%; the stock's usual weekly range 6.9%); ranges 8.6%, 5.8%, 5.7%, 18.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 67.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-28); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.0% from the left peak ₹2,119.80 (2026-07-22) to the low ₹1,824.00 (2026-08-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.0% against the Nifty 500's 1.0% over the same weeks: 13.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹1,922.60) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.2 months, 2026-07-22 to 2026-08-27 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-08-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,879.80 on 2026-08-19, 0.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 18.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,879.80 against the base's midpoint ₹1,971.90 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,879.80 against the 10-week average ₹1,935.99 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.5% from the pivot ₹2,010.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,010.00 is 5.2% below the left peak ₹2,119.80 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +1431.5% against the 50-day average on 2026-08-27 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹2,177.90, +8.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-04-23 | 10.6% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half |
| 2026-06-23 | 12.4% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half |
| 2026-09-10 | 17.5% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
