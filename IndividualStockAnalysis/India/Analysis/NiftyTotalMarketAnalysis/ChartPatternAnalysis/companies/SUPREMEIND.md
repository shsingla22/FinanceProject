# SUPREMEIND — Supreme Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹3,418.80 is 8.2% above the last close ₹3,160.20.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/SUPREMEIND.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,160.20 | ₹4,074.80 | ₹3,078.50 | 22.4% | ₹3,285.03 | ₹3,417.52 | 203,508 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-21 | ₹3,653.90 | |
| Cup low | 2026-11-06 | ₹3,078.50 | 15.7% below the peak |
| Handle starts (the pivot) | 2026-11-12 | ₹3,418.80 | 6.4% below the left peak |
| Handle low | 2026-12-04 | ₹3,126.00 | 8.6% below the pivot |
| Last close | 2026-12-07 | ₹3,160.20 | -7.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.7% under the year's high ₹4,282.40 (2025-10-14) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.4% from ₹3,140.00 (2026-07-08) to ₹3,653.90 (2026-10-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 3.6%; the stock's usual weekly range 5.9%); ranges 7.4%, 5.2%, 2.9%, 7.4%, 1.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 76.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.7% from the left peak ₹3,653.90 (2026-10-21) to the low ₹3,078.50 (2026-11-06) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.7% against the Nifty 500's 1.9% over the same weeks: 8.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹3,270.30) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.5 months, 2026-10-21 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹3,126.00 on 2026-12-04, 2.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 44.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹3,126.00 against the base's midpoint ₹3,366.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹3,126.00 against the 10-week average ₹3,307.01 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 8.6% from the pivot ₹3,418.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,418.80 is 6.4% below the left peak ₹3,653.90 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-07 | 10.6% | Cup without a handle: the right side ran past the left peak ₹3,655.10 on 2026-02-10 without a pullback of a week | no | clear uptrend, prior uptrend, depth, rounded, base length |
| 2026-02-26 | 16.2% | Base failed — the handle broke the cup's low | no | clear uptrend, rounded, base length, upper half, above 10wk, handle drop |
| 2026-06-04 | 14.8% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop |
| 2026-08-28 | 11.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
