# POWERGRID — Power Grid Corporation of India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹283.00 is 6.7% above the last close ₹265.30.** Does not qualify — fails prior uptrend, rounded, upper half.

![weekly chart](../charts/POWERGRID.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹265.30 | ₹324.95 | ₹242.30 | 18.4% | ₹259.49 | ₹271.96 | 11,436,991 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-06-24 | ₹295.25 | |
| Cup low | 2026-10-23 | ₹242.30 | 17.9% below the peak |
| Handle starts (the pivot) | 2026-12-01 | ₹283.00 | 4.1% below the left peak |
| Handle low | 2026-12-07 | ₹261.10 | 7.7% below the pivot |
| Last close | 2026-12-07 | ₹265.30 | -6.3% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.1% under the year's high ₹324.95 (2026-04-27); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.1% from ₹250.00 (2026-02-02) to ₹295.25 (2026-06-24) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.3%; the stock's usual weekly range 3.8%); ranges 6.5%, 4.1%, 5.2%, 5.2%, 8.2%, 1.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 71.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 2 such down week(s) (2026-11-08, 2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.9% from the left peak ₹295.25 (2026-06-24) to the low ₹242.30 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.9% against the Nifty 500's 10.0% over the same weeks: 1.8x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 20 weekly closes (20.0%) in its lower third (≤ ₹259.95) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 5.5 months, 2026-06-24 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹261.10 on 2026-12-07, 1.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 92.2% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹261.10 against the base's midpoint ₹268.77 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹261.10 against the 10-week average ₹259.49 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.7% from the pivot ₹283.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹283.00 is 4.1% below the left peak ₹295.25 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-29 | 15.7% | Cup without a handle: the right side ran past the left peak ₹296.65 on 2026-02-24 without a pullback of a week | no | clear uptrend, prior uptrend, vs market |
| 2026-04-27 | 25.4% | Cup forming — right side not yet recovered: 18.4% below the left peak, 25.4% deep so far | no | prior uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
