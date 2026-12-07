# CLEAN — Clean Science and Technology Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-06-22 over the pivot ₹817.60 on volume +1047.2% vs normal; last close ₹668.05, -18.3% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/CLEAN.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹668.05 | ₹920.30 | ₹645.05 | 27.4% | ₹712.77 | ₹765.55 | 232,557 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-05-08 | ₹899.50 | |
| Cup low | 2026-05-18 | ₹731.30 | 18.7% below the peak |
| Handle starts (the pivot) | 2026-05-29 | ₹817.60 | 9.1% below the left peak |
| Handle low | 2026-06-11 | ₹736.00 | 10.0% below the pivot |
| Breakout | 2026-06-22 | ₹821.10 | volume 5,656,301 |
| Last close | 2026-12-07 | ₹668.05 | -18.3% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 43.8% under the year's high ₹1,600.00 (2025-05-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.0% from ₹652.00 (2026-03-30) to ₹899.50 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 9.5%, 5.0%, 7.0%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 44.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.7% from the left peak ₹899.50 (2026-05-08) to the low ₹731.30 (2026-05-18) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.7% against the Nifty 500's 3.5% over the same weeks: 5.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹787.37) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.5 months, 2026-05-08 to 2026-06-22 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-05-29 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹736.00 on 2026-06-11, 2.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 29.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹736.00 against the base's midpoint ₹815.40 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹736.00 against the 10-week average ₹786.45 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 10.0% from the pivot ₹817.60 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹817.60 is 9.1% below the left peak ₹899.50 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +1047.2% against the 50-day average on 2026-06-22 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹821.10, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-03-06 | 17.2% | Cup without a handle: the right side ran past the left peak ₹787.40 on 2026-04-23 without a pullback of a week | no | clear uptrend, prior uptrend, rounded, base length |
| 2026-06-22 | 11.5% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, base length, upper half, above 10wk |
| 2026-09-03 | 12.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
