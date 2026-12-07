# MAHABANK — Bank of Maharashtra

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-06-09 over the pivot ₹82.20 on volume +74.2% vs normal; last close ₹98.90, +20.3% from the pivot.** Does not qualify — fails depth, vs market, rounded, base length, upper half.

![weekly chart](../charts/MAHABANK.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹98.90 | ₹101.42 | ₹55.51 | 2.5% | ₹89.16 | ₹85.03 | 19,138,869 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-05-07 | ₹85.90 | |
| Cup low | 2026-05-18 | ₹76.20 | 11.3% below the peak |
| Handle starts (the pivot) | 2026-05-25 | ₹82.20 | 4.3% below the left peak |
| Handle low | 2026-06-01 | ₹76.90 | 6.4% below the pivot |
| Breakout | 2026-06-09 | ₹83.97 | volume 39,676,158 |
| Last close | 2026-12-07 | ₹98.90 | +20.3% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 80.8% from ₹47.51 (2025-05-09) to ₹85.90 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 4.8%, 4.9%, 11.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-29) traded 57.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.3% from the left peak ₹85.90 (2026-05-07) to the low ₹76.20 (2026-05-18) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.3% against the Nifty 500's 3.9% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹79.43) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-05-07 to 2026-06-09 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-05-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹76.90 on 2026-06-01, 3.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 44.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹76.90 against the base's midpoint ₹81.05 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹76.90 against the 10-week average ₹76.23 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.4% from the pivot ₹82.20 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹82.20 is 4.3% below the left peak ₹85.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +74.2% against the 50-day average on 2026-06-09 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹83.97, +2.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-14 | 13.4% | Breakout on 2026-02-18 over the pivot ₹67.70 on volume +62.3% vs normal; last close ₹98.90, +46.1% from the pivot | no | vs market, rounded, base length |
| 2026-02-27 | 20.7% | Cup without a handle: the right side ran past the left peak ₹77.00 on 2026-04-21 without a pullback of a week | no | base length |
| 2026-06-29 | 15.4% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-09-07 | 16.8% | Cup without a handle: the right side ran past the left peak ₹87.50 on 2026-11-11 without a pullback of a week | no | rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
