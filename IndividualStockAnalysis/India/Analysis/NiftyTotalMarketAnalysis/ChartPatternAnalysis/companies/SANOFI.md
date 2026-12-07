# SANOFI — Sanofi India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 23 sessions; pivot ₹3,465.00 is 4.3% above the last close ₹3,322.70.** Does not qualify — fails clear uptrend, prior uptrend, rounded.

![weekly chart](../charts/SANOFI.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,322.70 | ₹4,434.30 | ₹2,758.20 | 25.1% | ₹3,153.59 | ₹3,212.57 | 28,028 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-07 | ₹3,488.90 | |
| Cup low | 2026-10-23 | ₹2,758.20 | 20.9% below the peak |
| Handle starts (the pivot) | 2026-11-04 | ₹3,465.00 | 0.7% below the left peak |
| Handle low | 2026-11-20 | ₹3,170.00 | 8.5% below the pivot |
| Last close | 2026-12-07 | ₹3,322.70 | -4.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 45.6% under the year's high ₹6,410.00 (2025-06-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.2% from ₹3,054.00 (2026-05-29) to ₹3,488.90 (2026-07-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.3%; the stock's usual weekly range 3.8%); ranges 7.4%, 3.0%, 4.7%, 3.4%, 4.3%, 1.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 38.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.9% from the left peak ₹3,488.90 (2026-07-07) to the low ₹2,758.20 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.9% against the Nifty 500's 10.0% over the same weeks: 2.1x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 17 weekly closes (17.6%) in its lower third (≤ ₹3,001.77) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 5.0 months, 2026-07-07 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-04 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹3,170.00 on 2026-11-20, 3.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 45.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹3,170.00 against the base's midpoint ₹3,123.55 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹3,170.00 against the 10-week average ₹3,093.88 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 8.5% from the pivot ₹3,465.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,465.00 is 0.7% below the left peak ₹3,488.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-08 | 35.0% | Cup forming — right side not yet recovered: 21.7% below the left peak, 35.0% deep so far | no | clear uptrend, prior uptrend, vs market, rounded, base length |
| 2026-04-17 | 15.4% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| 2026-09-24 | 14.4% | Cup without a handle: the right side ran past the left peak ₹3,220.90 on 2026-10-30 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
