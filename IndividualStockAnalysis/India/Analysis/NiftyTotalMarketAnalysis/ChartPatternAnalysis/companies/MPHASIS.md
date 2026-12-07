# MPHASIS — MphasiS Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 21 sessions; pivot ₹2,711.00 is 9.3% above the last close ₹2,480.00.** Does not qualify — fails base length, upper half, above 10wk.

![weekly chart](../charts/MPHASIS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,480.00 | ₹2,975.00 | ₹2,013.00 | 16.6% | ₹2,455.38 | ₹2,374.29 | 752,102 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-03 | ₹2,975.00 | |
| Cup low | 2026-03-30 | ₹2,013.00 | 32.3% below the peak |
| Handle starts (the pivot) | 2026-11-06 | ₹2,711.00 | 8.9% below the left peak |
| Handle low | 2026-12-04 | ₹2,306.60 | 14.9% below the pivot |
| Last close | 2026-12-07 | ₹2,480.00 | -8.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 2.0% under the year's high ₹3,037.20 (2025-09-18); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.5% from ₹2,044.55 (2025-04-07) to ₹2,975.00 (2026-02-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 10.2%, 6.5%, 5.7%, 6.1%, 6.8%, 5.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 47.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31, 2026-10-16); 2 such down week(s) (2026-10-23, 2026-11-08) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 32.3% from the left peak ₹2,975.00 (2026-02-03) to the low ₹2,013.00 (2026-03-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 32.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 32.3% against the Nifty 500's 13.7% over the same weeks: 2.4x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 24 of the cup's 39 weekly closes (61.5%) in its lower third (≤ ₹2,333.67) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 10.1 months, 2026-02-03 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,306.60 on 2026-12-04, 4.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 9.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,306.60 against the base's midpoint ₹2,494.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,306.60 against the 10-week average ₹2,432.40 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 14.9% from the pivot ₹2,711.00 (a big cup: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,711.00 is 8.9% below the left peak ₹2,975.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-31 | 11.3% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, handle length, upper half, above 10wk, handle drop |
| 2026-04-16 | 14.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-06-02 | 11.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-08-14 | 11.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-11-06 | 13.9% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
