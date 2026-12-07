# JINDALSTEL — Jindal Steel Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹1,175.50 is 5.9% above the last close ₹1,110.00.** Does not qualify — fails prior uptrend, vs market, base length, upper half, above 10wk.

![weekly chart](../charts/JINDALSTEL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,110.00 | ₹1,306.20 | ₹977.10 | 15.0% | ₹1,093.04 | ₹1,110.49 | 1,184,534 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-23 | ₹1,187.40 | |
| Cup low | 2026-10-22 | ₹1,000.80 | 15.7% below the peak |
| Handle starts (the pivot) | 2026-11-11 | ₹1,175.50 | 1.0% below the left peak |
| Handle low | 2026-11-20 | ₹1,082.20 | 7.9% below the pivot |
| Last close | 2026-12-07 | ₹1,110.00 | -5.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.1% under the year's high ₹1,306.20 (2026-04-21); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.5% from ₹977.10 (2025-12-09) to ₹1,187.40 (2026-09-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.4%); ranges 9.6%, 3.7%, 7.0%, 3.9%, 6.1%, 2.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 61.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.7% from the left peak ₹1,187.40 (2026-09-23) to the low ₹1,000.80 (2026-10-22) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.7% against the Nifty 500's 5.8% over the same weeks: 2.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 7 weekly closes (57.1%) in its lower third (≤ ₹1,063.00) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-23 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,082.20 on 2026-11-20, 5.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 48.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,082.20 against the base's midpoint ₹1,094.10 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,082.20 against the 10-week average ₹1,096.85 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.9% from the pivot ₹1,175.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,175.50 is 1.0% below the left peak ₹1,187.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-13 | 11.0% | Cup without a handle: the right side ran past the left peak ₹1,098.00 on 2026-01-29 without a pullback of a week | no | depth, vs market, rounded, base length |
| 2026-02-26 | 11.0% | Base failed — the handle broke the cup's low | no | depth, rounded, base length, handle length, upper half, above 10wk |
| 2026-04-21 | 22.7% | Base failed — the handle broke the cup's low | no | vs market, upper half, above 10wk, handle drop |
| 2026-08-27 | 11.6% | Base failed — the handle broke the cup's low | no | prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
