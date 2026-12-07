# SANSERA — Sansera Engineering Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-04-08 over the pivot ₹2,228.40 on volume +37.3% vs normal; last close ₹5,132.60, +130.3% from the pivot.** Does not qualify — fails rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume.

![weekly chart](../charts/SANSERA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,132.60 | ₹5,147.90 | ₹1,597.60 | 0.3% | ₹4,523.10 | ₹3,861.29 | 255,955 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-24 | ₹2,396.00 | |
| Cup low | 2026-03-13 | ₹1,946.10 | 18.8% below the peak |
| Handle starts (the pivot) | 2026-03-20 | ₹2,228.40 | 7.0% below the left peak |
| Handle low | 2026-03-23 | ₹2,025.00 | 9.1% below the pivot |
| Breakout | 2026-04-08 | ₹2,248.10 | volume 370,398 |
| Last close | 2026-12-07 | ₹5,132.60 | +130.3% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 146.5% from ₹972.20 (2025-04-07) to ₹2,396.00 (2026-02-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 12.9%, 9.2%, 7.9%, 12.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-13) traded 91.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.8% from the left peak ₹2,396.00 (2026-02-24) to the low ₹1,946.10 (2026-03-13) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.8% against the Nifty 500's 8.8% over the same weeks: 2.1x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹2,096.07) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.4 months, 2026-02-24 to 2026-04-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-03-20 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,025.00 on 2026-03-23, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 71.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,025.00 against the base's midpoint ₹2,171.05 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,025.00 against the 10-week average ₹2,045.92 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.1% from the pivot ₹2,228.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,228.40 is 7.0% below the left peak ₹2,396.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +37.3% against the 50-day average on 2026-04-08 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹2,248.10, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-07 | 10.1% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half |
| 2026-04-28 | 13.3% | Cup without a handle: the right side ran past the left peak ₹2,672.50 on 2026-05-21 without a pullback of a week | no | vs market, rounded, base length |
| 2026-09-23 | 12.4% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
