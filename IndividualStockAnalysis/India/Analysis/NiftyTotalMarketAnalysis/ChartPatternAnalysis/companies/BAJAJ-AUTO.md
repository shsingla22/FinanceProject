# BAJAJ-AUTO — Bajaj Auto Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹11,173.00 is 10.1% above the last close ₹10,150.00.** Does not qualify — fails vs market, upper half, above 10wk.

![weekly chart](../charts/BAJAJ-AUTO.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹10,150.00 | ₹12,470.00 | ₹8,624.00 | 18.6% | ₹10,379.20 | ₹10,715.32 | 390,028 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-01 | ₹12,470.00 | |
| Cup low | 2026-10-08 | ₹9,637.00 | 22.7% below the peak |
| Handle starts (the pivot) | 2026-11-12 | ₹11,173.00 | 10.4% below the left peak |
| Handle low | 2026-12-04 | ₹9,967.00 | 10.8% below the pivot |
| Last close | 2026-12-07 | ₹10,150.00 | -9.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 46.9% from ₹8,491.50 (2025-10-03) to ₹12,470.00 (2026-09-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 2.6%; the stock's usual weekly range 4.3%); ranges 3.6%, 4.6%, 4.1%, 6.8%, 2.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 50.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08); 1 such down week(s) (2026-12-04) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.7% from the left peak ₹12,470.00 (2026-09-01) to the low ₹9,637.00 (2026-10-08) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.7% against the Nifty 500's 7.4% over the same weeks: 3.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 11 weekly closes (45.5%) in its lower third (≤ ₹10,581.33) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.2 months, 2026-09-01 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹9,967.00 on 2026-12-04, 6.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 67.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹9,967.00 against the base's midpoint ₹11,053.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹9,967.00 against the 10-week average ₹10,368.70 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 10.8% from the pivot ₹11,173.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹11,173.00 is 10.4% below the left peak ₹12,470.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-26 | 15.3% | Breakout on 2026-04-30 over the pivot ₹9,976.00 on volume +259.0% vs normal; last close ₹10,150.00, +1.7% from the pivot | no | base length |
| 2026-05-27 | 12.3% | Cup without a handle: the right side ran past the left peak ₹10,834.00 on 2026-07-23 without a pullback of a week | no | vs market, rounded, base length |
| 2026-11-12 | 10.8% | Cup forming — right side not yet recovered: 9.2% below the left peak, 10.8% deep so far | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
