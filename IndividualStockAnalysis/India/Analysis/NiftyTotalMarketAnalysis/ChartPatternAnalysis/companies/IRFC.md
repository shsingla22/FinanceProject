# IRFC — Indian Railway Finance Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹89.93 is 12.4% above the last close ₹80.00.** Does not qualify — fails clear uptrend, prior uptrend, vs market, upper half, above 10wk, handle drop.

![weekly chart](../charts/IRFC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹80.00 | ₹137.17 | ₹73.05 | 41.7% | ₹79.19 | ₹85.55 | 13,262,213 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-06-22 | ₹101.20 | |
| Cup low | 2026-10-30 | ₹73.05 | 27.8% below the peak |
| Handle starts (the pivot) | 2026-11-11 | ₹89.93 | 11.1% below the left peak |
| Handle low | 2026-12-04 | ₹78.75 | 12.4% below the pivot |
| Last close | 2026-12-07 | ₹80.00 | -11.0% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.3% under the year's high ₹143.15 (2025-07-01) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.3% from ₹87.00 (2026-03-30) to ₹101.20 (2026-06-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 2.8%; the stock's usual weekly range 4.6%); ranges 12.5%, 5.2%, 5.6%, 5.8%, 1.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 50.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 27.8% from the left peak ₹101.20 (2026-06-22) to the low ₹73.05 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 27.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.8% against the Nifty 500's 10.0% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 9 of the cup's 21 weekly closes (42.9%) in its lower third (≤ ₹82.43) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 5.5 months, 2026-06-22 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹78.75 on 2026-12-04, 5.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 77.2% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹78.75 against the base's midpoint ₹87.12 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹78.75 against the 10-week average ₹78.90 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 12.4% from the pivot ₹89.93 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹89.93 is 11.1% below the left peak ₹101.20 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-18 | 16.2% | Cup without a handle: the right side ran past the left peak ₹130.85 on 2025-12-29 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded |
| 2026-04-23 | 14.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-11-11 | 12.4% | Cup forming — right side not yet recovered: 11.0% below the left peak, 12.4% deep so far | no | clear uptrend, prior uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
