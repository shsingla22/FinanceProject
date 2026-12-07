# HINDALCO — Hindalco Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 20 sessions; pivot ₹971.65 is 4.9% above the last close ₹925.90.** Does not qualify — fails rounded, upper half, above 10wk.

![weekly chart](../charts/HINDALCO.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹925.90 | ₹1,176.00 | ₹800.95 | 21.3% | ₹914.54 | ₹976.64 | 6,125,360 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-12 | ₹1,087.95 | |
| Cup low | 2026-10-26 | ₹851.10 | 21.8% below the peak |
| Handle starts (the pivot) | 2026-11-08 | ₹971.65 | 10.7% below the left peak |
| Handle low | 2026-11-25 | ₹879.30 | 9.5% below the pivot |
| Last close | 2026-12-07 | ₹925.90 | -4.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.5% under the year's high ₹1,176.00 (2026-05-29); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 65.5% from ₹657.50 (2025-08-12) to ₹1,087.95 (2026-08-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 9.1%, 5.5%, 7.5%, 6.0%, 3.2%, 2.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 85.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 3 such down week(s) (2026-11-13, 2026-11-20, 2026-11-27) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.8% from the left peak ₹1,087.95 (2026-08-12) to the low ₹851.10 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.8% against the Nifty 500's 9.5% over the same weeks: 2.3x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 13 weekly closes (30.8%) in its lower third (≤ ₹930.05) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.8 months, 2026-08-12 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹879.30 on 2026-11-25, 4.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 158.6% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹879.30 against the base's midpoint ₹969.53 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹879.30 against the 10-week average ₹919.77 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.5% from the pivot ₹971.65 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹971.65 is 10.7% below the left peak ₹1,087.95 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-30 | 10.9% | Cup without a handle: the right side ran past the left peak ₹864.00 on 2025-12-31 without a pullback of a week | no | depth, vs market, rounded, base length |
| 2026-01-29 | 15.9% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-03-05 | 15.0% | Cup without a handle: the right side ran past the left peak ₹983.50 on 2026-04-15 without a pullback of a week | no | rounded, base length |
| 2026-05-29 | 20.5% | Base failed — the handle broke the cup's low | no | vs market, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
