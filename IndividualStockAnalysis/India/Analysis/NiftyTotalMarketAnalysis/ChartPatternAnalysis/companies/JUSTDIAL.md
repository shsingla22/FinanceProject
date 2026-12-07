# JUSTDIAL — Justdial Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails vs market, rounded, base length, handle length, upper half, above 10wk, handle drop.

![weekly chart](../charts/JUSTDIAL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹711.35 | ₹838.30 | ₹480.50 | 15.1% | ₹683.17 | ₹647.95 | 735,668 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-19 | ₹802.00 | |
| Cup low | 2026-10-21 | ₹688.60 | 14.1% below the peak |
| Handle starts (the pivot) | 2026-10-22 | ₹781.00 | 2.6% below the left peak |
| Handle low | 2026-10-27 | ₹680.35 | 12.9% below the pivot |
| Last close | 2026-12-07 | ₹711.35 | -8.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.7% under the year's high ₹878.60 (2025-10-13); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 66.9% from ₹480.50 (2026-03-30) to ₹802.00 (2026-10-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 16.1%, 11.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 100.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-23) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.1% from the left peak ₹802.00 (2026-10-19) to the low ₹688.60 (2026-10-21) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.1% against the Nifty 500's 0.9% over the same weeks: 15.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 1 weekly closes (100.0%) in its lower third (≤ ₹726.40) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.3 months, 2026-10-19 to 2026-10-27 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 4 sessions (0.8 weeks) from 2026-10-22 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹680.35 on 2026-10-27, 1.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 75.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹680.35 against the base's midpoint ₹745.30 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹680.35 against the 10-week average ₹681.16 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 12.9% from the pivot ₹781.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹781.00 is 2.6% below the left peak ₹802.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-13 | 45.3% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, prior uptrend, vs market, base length, handle length, upper half, above 10wk, handle drop |
| 2026-01-07 | 16.8% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, handle drop |
| 2026-04-10 | 13.1% | Cup without a handle: the right side ran past the left peak ₹588.80 on 2026-07-13 without a pullback of a week | no | clear uptrend, prior uptrend, vs market |
| 2026-07-15 | 10.3% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half |
| 2026-08-31 | 11.9% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
