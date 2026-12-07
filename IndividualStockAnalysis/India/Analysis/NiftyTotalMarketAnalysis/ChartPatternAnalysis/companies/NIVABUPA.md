# NIVABUPA — Niva Bupa Health Insurance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 22 sessions; pivot ₹80.19 is 11.7% above the last close ₹71.82.** Does not qualify — fails prior uptrend, vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/NIVABUPA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹71.82 | ₹91.40 | ₹67.50 | 21.4% | ₹74.87 | ₹80.41 | 1,838,450 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-08 | ₹83.50 | |
| Cup low | 2026-10-26 | ₹70.26 | 15.9% below the peak |
| Handle starts (the pivot) | 2026-11-05 | ₹80.19 | 4.0% below the left peak |
| Handle low | 2026-12-07 | ₹71.51 | 10.8% below the pivot |
| Last close | 2026-12-07 | ₹71.82 | -10.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.6% under the year's high ₹91.40 (2026-07-31); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.7% from ₹67.50 (2026-03-24) to ₹83.50 (2026-10-08) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.1%); ranges 9.8%, 4.7%, 8.3%, 3.3%, 5.4%, 3.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 57.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.9% from the left peak ₹83.50 (2026-10-08) to the low ₹70.26 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.9% against the Nifty 500's 3.8% over the same weeks: 4.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹74.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.0 months, 2026-10-08 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹71.51 on 2026-12-07, 5.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 29.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹71.51 against the base's midpoint ₹76.88 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹71.51 against the 10-week average ₹74.87 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 10.8% from the pivot ₹80.19 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹80.19 is 4.0% below the left peak ₹83.50 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-04 | 26.0% | Breakout on 2026-05-11 over the pivot ₹81.90 on volume +3055.3% vs normal; last close ₹71.82, -12.3% from the pivot — since fallen below the handle's low | no | clear uptrend, base length, shakeout, upper half, no wedge |
| 2026-02-03 | 15.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk, handle drop |
| 2026-05-11 | 13.0% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop |
| 2026-07-31 | 21.2% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-11-05 | 10.8% | Cup forming — right side not yet recovered: 10.4% below the left peak, 10.8% deep so far | no | clear uptrend, prior uptrend, depth, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
