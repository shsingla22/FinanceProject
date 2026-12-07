# JAMNAAUTO — Jamna Auto Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 15 sessions; pivot ₹156.00 is 26.7% above the last close ₹123.17.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, handle drop.

![weekly chart](../charts/JAMNAAUTO.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹123.17 | ₹156.00 | ₹109.22 | 21.0% | ₹133.02 | ₹130.38 | 2,791,632 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-07 | ₹154.00 | |
| Cup low | 2026-10-26 | ₹119.71 | 22.3% below the peak |
| Handle starts (the pivot) | 2026-11-16 | ₹156.00 | -1.3% below the left peak |
| Handle low | 2026-12-04 | ₹121.50 | 22.1% below the pivot |
| Last close | 2026-12-07 | ₹123.17 | -21.0% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 71.6% from ₹89.74 (2025-11-07) to ₹154.00 (2026-10-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.5%; the stock's usual weekly range 9.1%); ranges 13.4%, 14.3%, 15.6%, 8.9%, 7.2%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 40.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.3% from the left peak ₹154.00 (2026-10-07) to the low ₹119.71 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.3% against the Nifty 500's 3.8% over the same weeks: 5.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹131.14) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.0 months, 2026-10-07 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹121.50 on 2026-12-04, 10.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 64.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹121.50 against the base's midpoint ₹136.85 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹121.50 against the 10-week average ₹133.87 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 22.1% from the pivot ₹156.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹156.00 is -1.3% ABOVE the left peak ₹154.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-07 | 11.5% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-02-16 | 10.3% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half |
| 2026-05-08 | 18.8% | Breakout on 2026-07-02 over the pivot ₹135.99 on volume +139.4% vs normal; last close ₹123.17, -9.4% from the pivot — since fallen below the handle's low | no | clear uptrend, vs market, rounded, base length |
| 2026-08-07 | 21.2% | Cup without a handle: the right side ran past the left peak ₹148.90 on 2026-10-07 without a pullback of a week | no | vs market, base length |
| 2026-11-16 | 22.1% | Cup forming — right side not yet recovered: 21.0% below the left peak, 22.1% deep so far | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
