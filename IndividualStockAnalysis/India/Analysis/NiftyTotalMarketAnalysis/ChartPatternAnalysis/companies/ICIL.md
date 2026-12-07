# ICIL — Indo Count Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails depth, vs market, rounded, base length, upper half, above 10wk, handle drop.

![weekly chart](../charts/ICIL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹688.30 | ₹699.00 | ₹216.90 | 1.5% | ₹531.11 | ₹445.60 | 1,006,626 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-23 | ₹485.95 | |
| Cup low | 2026-09-29 | ₹433.00 | 10.9% below the peak |
| Handle starts (the pivot) | 2026-10-07 | ₹476.25 | 2.0% below the left peak |
| Handle low | 2026-10-19 | ₹418.50 | 12.1% below the pivot |
| Last close | 2026-12-07 | ₹688.30 | +44.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 124.0% from ₹216.90 (2026-03-23) to ₹485.95 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 6.1%; the stock's usual weekly range 10.2%); ranges 7.6%, 9.8%, 9.2%, 15.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 82.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.9% from the left peak ₹485.95 (2026-09-23) to the low ₹433.00 (2026-09-29) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.9% against the Nifty 500's 3.6% over the same weeks: 3.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 2 weekly closes (100.0%) in its lower third (≤ ₹450.65) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-09-23 to 2026-10-19 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-10-07 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹418.50 on 2026-10-19, 3.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 23.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹418.50 against the base's midpoint ₹459.48 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹418.50 against the 10-week average ₹440.94 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 12.1% from the pivot ₹476.25 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹476.25 is 2.0% below the left peak ₹485.95 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-28 | 21.7% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2025-12-30 | 29.2% | Cup without a handle: the right side ran past the left peak ₹312.30 on 2026-02-04 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-02-04 | 15.9% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, upper half, handle drop |
| 2026-07-03 | 17.2% | Base failed — the handle broke the cup's low | no | vs market, base length, handle length, upper half, above 10wk, handle drop |
| 2026-08-31 | 10.8% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
