# URBANCO — Urban Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-30 over the pivot ₹183.97 on volume +440.0% vs normal; last close ₹189.25, +2.9% from the pivot.** Does not qualify — fails vs market, base length, handle length, upper half, above 10wk, handle drop.

![weekly chart](../charts/URBANCO.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹189.25 | ₹201.09 | ₹100.70 | 5.9% | ₹166.40 | ₹150.92 | 10,847,164 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-09-22 | ₹201.18 | |
| Cup low | 2026-03-04 | ₹100.70 | 49.9% below the peak |
| Handle starts (the pivot) | 2026-09-04 | ₹183.97 | 8.6% below the left peak |
| Handle low | 2026-10-23 | ₹126.51 | 31.2% below the pivot |
| Breakout | 2026-11-30 | ₹187.86 | volume 47,149,981 |
| Last close | 2026-12-07 | ₹189.25 | +2.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 3 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 3 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-20) traded 22.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 6 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-08-21, 2026-08-28, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 49.9% from the left peak ₹201.18 (2025-09-22) to the low ₹100.70 (2026-03-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 49.9% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 49.9% against the Nifty 500's 7.0% over the same weeks: 7.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 30 of the cup's 50 weekly closes (60.0%) in its lower third (≤ ₹134.19) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 14.3 months, 2025-09-22 to 2026-11-30 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 57 sessions (11.4 weeks) from 2026-09-04 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹126.51 on 2026-10-23, 25.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 23.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹126.51 against the base's midpoint ₹150.94 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹126.51 against the 10-week average ₹162.01 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 31.2% from the pivot ₹183.97 (a big cup: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹183.97 is 8.6% below the left peak ₹201.18 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +440.0% against the 50-day average on 2026-11-30 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹187.86, +2.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-05 | 27.8% | Breakout on 2026-04-10 over the pivot ₹131.44 on volume +67.8% vs normal; last close ₹189.25, +44.0% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, no wedge, handle drop |
| 2026-05-05 | 24.6% | Breakout on 2026-08-03 over the pivot ₹140.23 on volume +2737.5% vs normal; last close ₹189.25, +35.0% from the pivot | no | clear uptrend, vs market, upper half, above 10wk |
| 2026-09-04 | 16.7% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
