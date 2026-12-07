# GMRAIRPORT — GMR Airports Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 13 sessions; pivot ₹107.25 is 8.7% above the last close ₹98.64.** Does not qualify — fails vs market, rounded, upper half.

![weekly chart](../charts/GMRAIRPORT.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹98.64 | ₹115.64 | ₹84.11 | 14.7% | ₹95.45 | ₹100.48 | 17,171,355 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-07 | ₹115.64 | |
| Cup low | 2026-10-23 | ₹84.22 | 27.2% below the peak |
| Handle starts (the pivot) | 2026-11-18 | ₹107.25 | 7.3% below the left peak |
| Handle low | 2026-12-07 | ₹97.21 | 9.4% below the pivot |
| Last close | 2026-12-07 | ₹98.64 | -8.0% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.8% from ₹83.29 (2025-06-27) to ₹115.64 (2026-07-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.3%; the stock's usual weekly range 5.4%); ranges 8.1%, 8.4%, 4.7%, 3.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 49.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 27.2% from the left peak ₹115.64 (2026-07-07) to the low ₹84.22 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 27.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.2% against the Nifty 500's 10.0% over the same weeks: 2.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 20 weekly closes (25.0%) in its lower third (≤ ₹94.69) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 5.0 months, 2026-07-07 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-11-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹97.21 on 2026-12-07, 4.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 56.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹97.21 against the base's midpoint ₹99.93 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹97.21 against the 10-week average ₹95.45 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.4% from the pivot ₹107.25 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹107.25 is 7.3% below the left peak ₹115.64 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-02 | 12.2% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-01-05 | 18.5% | Breakout on 2026-02-16 over the pivot ₹98.83 on volume +172.7% vs normal; last close ₹98.64, -0.2% from the pivot | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-02-25 | 10.2% | Base failed — the handle broke the cup's low | no | depth, rounded, base length, handle length, upper half, above 10wk |
| 2026-09-21 | 16.8% | Cup without a handle: the right side ran past the left peak ₹101.28 on 2026-11-17 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
