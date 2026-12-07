# TTML — Tata Teleservices (Maharashtra) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop.

![weekly chart](../charts/TTML.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹32.68 | ₹54.78 | ₹31.22 | 40.3% | ₹35.28 | ₹38.46 | 26,441,858 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-26 | ₹43.14 | |
| Cup low | 2026-11-02 | ₹33.88 | 21.5% below the peak |
| Handle starts (the pivot) | 2026-11-08 | ₹42.30 | 1.9% below the left peak |
| Handle low | 2026-11-25 | ₹33.12 | 21.7% below the pivot |
| Last close | 2026-12-07 | ₹32.68 | -22.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.9% under the year's high ₹58.25 (2025-11-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.2% from ₹31.22 (2026-03-30) to ₹43.14 (2026-10-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 20.3%, 10.2%, 11.5%, 12.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 94.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.5% from the left peak ₹43.14 (2026-10-26) to the low ₹33.88 (2026-11-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.5% against the Nifty 500's 0.2% over the same weeks: 103.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 2 weekly closes (50.0%) in its lower third (≤ ₹36.97) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.0 months, 2026-10-26 to 2026-11-25 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-11-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹33.12 on 2026-11-25, 13.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 33.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹33.12 against the base's midpoint ₹38.51 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹33.12 against the 10-week average ₹35.66 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 21.7% from the pivot ₹42.30 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹42.30 is 1.9% below the left peak ₹43.14 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-09 | 11.6% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-02-10 | 34.8% | Cup without a handle: the right side ran past the left peak ₹47.85 on 2026-04-23 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |
| 2026-04-23 | 17.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, upper half, above 10wk, handle drop |
| 2026-06-05 | 13.7% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-08-28 | 14.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
