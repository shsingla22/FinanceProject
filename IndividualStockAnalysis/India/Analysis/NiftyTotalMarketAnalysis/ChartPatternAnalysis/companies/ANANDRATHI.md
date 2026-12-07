# ANANDRATHI — Anand Rathi Wealth Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-04-06 over the pivot ₹1,620.50 on volume +67.9% vs normal; last close ₹2,440.00, +50.6% from the pivot.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/ANANDRATHI.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,440.00 | ₹2,478.40 | ₹1,353.85 | 1.6% | ₹2,310.26 | ₹2,130.32 | 426,432 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-01-13 | ₹1,602.75 | |
| Cup low | 2026-01-27 | ₹1,353.85 | 15.5% below the peak |
| Handle starts (the pivot) | 2026-03-05 | ₹1,620.50 | -1.1% below the left peak |
| Handle low | 2026-03-23 | ₹1,451.50 | 10.4% below the pivot |
| Breakout | 2026-04-06 | ₹1,641.45 | volume 666,094 |
| Last close | 2026-12-07 | ₹2,440.00 | +50.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.5% under the year's high ₹1,660.70 (2025-10-14); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 101.1% from ₹797.00 (2025-03-13) to ₹1,602.75 (2026-01-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 2.8%, 7.5%, 7.0%, 6.9%, 5.8%, 8.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-06) traded 72.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.5% from the left peak ₹1,602.75 (2026-01-13) to the low ₹1,353.85 (2026-01-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.5% against the Nifty 500's 3.3% over the same weeks: 4.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 0 of the cup's 4 weekly closes (0.0%) in its lower third (≤ ₹1,436.82) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.7 months, 2026-01-13 to 2026-04-06 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 19 sessions (3.8 weeks) from 2026-03-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,451.50 on 2026-03-23, 6.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 56.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,451.50 against the base's midpoint ₹1,478.30 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,451.50 against the 10-week average ₹1,502.22 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 10.4% from the pivot ₹1,620.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,620.50 is -1.1% ABOVE the left peak ₹1,602.75 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +67.9% against the 50-day average on 2026-04-06 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹1,641.45, +1.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-14 | 16.6% | Base failed — the handle broke the cup's low | no | vs market, rounded, upper half, above 10wk, handle drop |
| 2026-03-05 | 10.4% | Cup without a handle: the right side ran past the left peak ₹1,620.50 on 2026-04-08 without a pullback of a week | no | depth, rounded, base length |
| 2026-09-18 | 11.5% | Cup without a handle: the right side ran past the left peak ₹2,268.40 on 2026-11-05 without a pullback of a week | no | depth, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
