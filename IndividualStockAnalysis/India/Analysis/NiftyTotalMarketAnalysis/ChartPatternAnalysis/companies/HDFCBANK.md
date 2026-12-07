# HDFCBANK — HDFC Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹875.00 is 0.7% above the last close ₹869.00.** Does not qualify — fails clear uptrend, prior uptrend, base length, shakeout, no wedge.

![weekly chart](../charts/HDFCBANK.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹869.00 | ₹1,017.50 | ₹669.20 | 14.6% | ₹784.41 | ₹763.37 | 37,300,723 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-03 | ₹994.00 | |
| Cup low | 2026-10-28 | ₹669.20 | 32.7% below the peak |
| Handle starts (the pivot) | 2026-12-01 | ₹875.00 | 12.0% below the left peak |
| Handle low | 2026-12-04 | ₹846.00 | 3.3% below the pivot |
| Last close | 2026-12-07 | ₹869.00 | -0.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 2.6% under the year's high ₹1,020.50 (2025-10-23); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.7% from ₹823.50 (2025-01-28) to ₹994.00 (2026-02-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 1.9%; the stock's usual weekly range 3.1%); ranges 3.4%, 1.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 61.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 32.7% from the left peak ₹994.00 (2026-02-03) to the low ₹669.20 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 32.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 32.7% against the Nifty 500's 13.7% over the same weeks: 2.4x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 23 of the cup's 44 weekly closes (52.3%) in its lower third (≤ ₹777.47) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 10.1 months, 2026-02-03 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹846.00 on 2026-12-04, 0.5% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 60.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹846.00 against the base's midpoint ₹831.60 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹846.00 against the 10-week average ₹769.63 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 3.3% from the pivot ₹875.00 (a big cup: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹875.00 is 12.0% below the left peak ₹994.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-23 | 11.3% | Base failed — the handle broke the cup's low | no | prior uptrend, depth, rounded, upper half, above 10wk |
| 2026-04-16 | 10.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, rounded, upper half, above 10wk, handle drop |
| 2026-07-07 | 20.6% | Cup without a handle: the right side ran past the left peak ₹843.00 on 2026-11-26 without a pullback of a week | no | clear uptrend, prior uptrend |
| 2026-09-22 | 10.7% | Cup without a handle: the right side ran past the left peak ₹749.30 on 2026-11-06 without a pullback of a week | no | clear uptrend, prior uptrend, depth, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
