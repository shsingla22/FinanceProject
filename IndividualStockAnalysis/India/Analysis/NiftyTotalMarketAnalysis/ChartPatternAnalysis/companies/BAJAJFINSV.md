# BAJAJFINSV — Bajaj Finserv Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹1,990.00 is 10.6% above the last close ₹1,799.20.** Does not qualify — fails clear uptrend, upper half, above 10wk, handle drop.

![weekly chart](../charts/BAJAJFINSV.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,799.20 | ₹2,118.50 | ₹1,597.00 | 15.1% | ₹1,782.32 | ₹1,838.73 | 1,253,167 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-05 | ₹2,118.50 | |
| Cup low | 2026-10-28 | ₹1,624.80 | 23.3% below the peak |
| Handle starts (the pivot) | 2026-11-25 | ₹1,990.00 | 6.1% below the left peak |
| Handle low | 2026-12-07 | ₹1,746.00 | 12.3% below the pivot |
| Last close | 2026-12-07 | ₹1,799.20 | -9.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.5% under the year's high ₹2,195.00 (2025-10-23); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.7% from ₹1,597.00 (2026-04-02) to ₹2,118.50 (2026-08-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 11.1%, 4.5%, 4.0%, 8.0%, 7.0%, 3.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 90.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.3% from the left peak ₹2,118.50 (2026-08-05) to the low ₹1,624.80 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.3% against the Nifty 500's 9.8% over the same weeks: 2.4x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 6 of the cup's 14 weekly closes (42.9%) in its lower third (≤ ₹1,789.37) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2026-08-05 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,746.00 on 2026-12-07, 5.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 66.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,746.00 against the base's midpoint ₹1,871.65 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,746.00 against the 10-week average ₹1,782.32 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 12.3% from the pivot ₹1,990.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,990.00 is 6.1% below the left peak ₹2,118.50 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-06 | 23.3% | Breakout on 2026-07-28 over the pivot ₹1,920.50 on volume +25.9% vs normal; last close ₹1,799.20, -6.3% from the pivot — since fallen below the handle's low | no | rounded, base length, upper half, no wedge, breakout volume |
| 2026-04-22 | 11.8% | Cup without a handle: the right side ran past the left peak ₹1,860.00 on 2026-07-03 without a pullback of a week | no | clear uptrend, prior uptrend, depth, rounded, base length |
| 2026-11-25 | 12.3% | Cup forming — right side not yet recovered: 9.6% below the left peak, 12.3% deep so far | no | clear uptrend, prior uptrend, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
