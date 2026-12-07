# PNGJL — P N Gadgil Jewellers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹639.10 is 10.1% above the last close ₹580.60.** Does not qualify — fails clear uptrend, rounded, upper half, above 10wk, handle drop.

![weekly chart](../charts/PNGJL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹580.60 | ₹736.40 | ₹503.00 | 21.2% | ₹585.43 | ₹588.89 | 513,282 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-29 | ₹717.00 | |
| Cup low | 2026-10-30 | ₹542.15 | 24.4% below the peak |
| Handle starts (the pivot) | 2026-11-11 | ₹639.10 | 10.9% below the left peak |
| Handle low | 2026-11-20 | ₹548.05 | 14.2% below the pivot |
| Last close | 2026-12-07 | ₹580.60 | -9.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 2.6% under the year's high ₹736.40 (2026-05-08); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 42.5% from ₹503.00 (2026-03-04) to ₹717.00 (2026-07-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 6.7%, 12.9%, 4.5%, 3.5%, 2.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 64.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.4% from the left peak ₹717.00 (2026-07-29) to the low ₹542.15 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.4% against the Nifty 500's 10.0% over the same weeks: 2.4x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 16 weekly closes (31.2%) in its lower third (≤ ₹600.43) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.3 months, 2026-07-29 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹548.05 on 2026-11-20, 10.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 39.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹548.05 against the base's midpoint ₹629.58 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹548.05 against the 10-week average ₹592.61 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 14.2% from the pivot ₹639.10 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹639.10 is 10.9% below the left peak ₹717.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-21 | 17.2% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, upper half, above 10wk, handle drop |
| 2026-01-08 | 19.9% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk, handle drop |
| 2026-02-10 | 19.4% | Cup without a handle: the right side ran past the left peak ₹624.00 on 2026-04-13 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-05-08 | 30.9% | Handle stalled — no breakout in twelve weeks | no | vs market, handle length, upper half, above 10wk, handle drop |
| 2026-11-11 | 14.2% | Cup forming — right side not yet recovered: 9.2% below the left peak, 14.2% deep so far | no | clear uptrend, prior uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
