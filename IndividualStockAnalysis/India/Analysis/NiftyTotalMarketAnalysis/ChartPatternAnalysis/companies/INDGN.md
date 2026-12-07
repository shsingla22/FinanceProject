# INDGN — Indegene Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-12 over the pivot ₹638.00 on volume +564.5% vs normal; last close ₹707.65, +10.9% from the pivot.** Does not qualify — fails depth, vs market, rounded, base length.

![weekly chart](../charts/INDGN.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹707.65 | ₹710.00 | ₹414.00 | 0.3% | ₹634.33 | ₹574.43 | 740,109 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-29 | ₹627.00 | |
| Cup low | 2026-10-26 | ₹561.55 | 10.4% below the peak |
| Handle starts (the pivot) | 2026-11-02 | ₹638.00 | -1.8% below the left peak |
| Handle low | 2026-11-06 | ₹600.00 | 6.0% below the pivot |
| Breakout | 2026-11-12 | ₹666.05 | volume 4,265,097 |
| Last close | 2026-12-07 | ₹707.65 | +10.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 51.4% from ₹414.00 (2026-03-23) to ₹627.00 (2026-09-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 7.8%, 6.1%, 9.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 35.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.4% from the left peak ₹627.00 (2026-09-29) to the low ₹561.55 (2026-10-26) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.4% against the Nifty 500's 3.8% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹583.37) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.4 months, 2026-09-29 to 2026-11-12 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-11-02 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹600.00 on 2026-11-06, 1.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 49.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹600.00 against the base's midpoint ₹594.27 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹600.00 against the 10-week average ₹592.92 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.0% from the pivot ₹638.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹638.00 is -1.8% ABOVE the left peak ₹627.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +564.5% against the 50-day average on 2026-11-12 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹666.05, +4.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-17 | 30.6% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, prior uptrend, rounded, base length, handle length, upper half, above 10wk |
| 2025-12-22 | 16.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-27 | 19.1% | Cup without a handle: the right side ran past the left peak ₹511.75 on 2026-05-04 without a pullback of a week | no | clear uptrend, prior uptrend, rounded, base length |
| 2026-05-05 | 11.9% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
