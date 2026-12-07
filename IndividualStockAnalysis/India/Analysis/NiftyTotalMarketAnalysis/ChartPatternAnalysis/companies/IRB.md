# IRB — IRB Infrastructure Developers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹19.17 is 14.8% above the last close ₹16.70.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop.

![weekly chart](../charts/IRB.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹16.70 | ₹23.95 | ₹15.68 | 30.3% | ₹17.20 | ₹19.01 | 12,404,773 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-10 | ₹20.60 | |
| Cup low | 2026-10-30 | ₹15.68 | 23.9% below the peak |
| Handle starts (the pivot) | 2026-11-12 | ₹19.17 | 6.9% below the left peak |
| Handle low | 2026-12-04 | ₹16.56 | 13.6% below the pivot |
| Last close | 2026-12-07 | ₹16.70 | -12.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.0% under the year's high ₹23.95 (2026-05-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 9.8% from ₹18.76 (2026-08-25) to ₹20.60 (2026-09-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 10.5%, 8.6%, 6.0%, 5.4%, 0.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 47.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.9% from the left peak ₹20.60 (2026-09-10) to the low ₹15.68 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.9% against the Nifty 500's 6.6% over the same weeks: 3.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 10 weekly closes (30.0%) in its lower third (≤ ₹17.32) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.9 months, 2026-09-10 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹16.56 on 2026-12-04, 8.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹16.56 against the base's midpoint ₹18.14 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹16.56 against the 10-week average ₹17.23 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 13.6% from the pivot ₹19.17 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹19.17 is 6.9% below the left peak ₹20.60 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-06-10 | 29.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk, handle drop |
| 2025-11-17 | 11.8% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, base length, handle length, upper half, above 10wk |
| 2026-01-08 | 11.0% | Cup without a handle: the right side ran past the left peak ₹21.68 on 2026-02-10 without a pullback of a week | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length |
| 2026-02-10 | 14.8% | Breakout on 2026-03-30 over the pivot ₹21.48 on volume +531.2% vs normal; last close ₹16.70, -22.3% from the pivot — since fallen below the handle's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-03-30 | 10.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-06-23 | 12.3% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk |
| 2026-07-30 | 10.8% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, base length, handle length, upper half, above 10wk |
| 2026-11-12 | 13.6% | Cup forming — right side not yet recovered: 12.9% below the left peak, 13.6% deep so far | no | clear uptrend, prior uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
