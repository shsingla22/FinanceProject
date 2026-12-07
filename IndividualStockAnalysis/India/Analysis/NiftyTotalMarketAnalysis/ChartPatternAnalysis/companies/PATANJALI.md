# PATANJALI — Patanjali Foods Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹435.20 is 8.6% above the last close ₹400.80.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, upper half.

![weekly chart](../charts/PATANJALI.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹400.80 | ₹582.35 | ₹328.20 | 31.2% | ₹387.87 | ₹385.17 | 4,133,867 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-05-19 | ₹477.65 | |
| Cup low | 2026-07-15 | ₹328.20 | 31.3% below the peak |
| Handle starts (the pivot) | 2026-11-12 | ₹435.20 | 8.9% below the left peak |
| Handle low | 2026-12-07 | ₹388.25 | 10.8% below the pivot |
| Last close | 2026-12-07 | ₹400.80 | -7.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.0% under the year's high ₹653.93 (2025-07-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 9.1% from ₹438.00 (2026-05-12) to ₹477.65 (2026-05-19) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 5.2%, 7.0%, 3.5%, 5.6%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 32.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31, 2026-09-25, 2026-10-30, 2026-11-08); 1 such down week(s) (2026-07-17) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 31.3% from the left peak ₹477.65 (2026-05-19) to the low ₹328.20 (2026-07-15) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 31.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.3% against the Nifty 500's 3.7% over the same weeks: 8.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 15 of the cup's 26 weekly closes (57.7%) in its lower third (≤ ₹378.02) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 6.6 months, 2026-05-19 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹388.25 on 2026-12-07, 2.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹388.25 against the base's midpoint ₹402.92 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹388.25 against the 10-week average ₹387.87 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 10.8% from the pivot ₹435.20 (a big cup: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹435.20 is 8.9% below the left peak ₹477.65 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-04 | 15.3% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk |
| 2026-01-07 | 17.6% | Breakout on 2026-02-18 over the pivot ₹536.65 on volume -29.3% vs normal; last close ₹400.80, -25.3% from the pivot — since fallen below the handle's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| 2026-09-23 | 18.5% | Cup without a handle: the right side ran past the left peak ₹412.90 on 2026-11-09 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, base length |
| 2026-11-12 | 10.8% | Cup forming — right side not yet recovered: 7.9% below the left peak, 10.8% deep so far | no | clear uptrend, depth, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
