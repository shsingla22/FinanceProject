# DIVISLAB — Divi's Laboratories Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/DIVISLAB.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹12,875.00 | ₹12,926.00 | ₹5,647.50 | 0.4% | ₹10,821.00 | ₹8,862.67 | 744,069 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-11 | ₹6,793.00 | |
| Cup low | 2026-02-16 | ₹6,008.50 | 11.5% below the peak |
| Handle starts (the pivot) | 2026-02-26 | ₹6,564.50 | 3.4% below the left peak |
| Handle low | 2026-03-16 | ₹5,927.00 | 9.7% below the pivot |
| Last close | 2026-12-07 | ₹12,875.00 | +96.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.9% under the year's high ₹7,071.50 (2025-07-08); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 37.1% from ₹4,955.00 (2025-04-07) to ₹6,793.00 (2026-02-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 2.9%; the stock's usual weekly range 4.9%); ranges 5.3%, 3.0%, 7.0%, 4.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-20) traded 67.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.5% from the left peak ₹6,793.00 (2026-02-11) to the low ₹6,008.50 (2026-02-16) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.5% against the Nifty 500's 2.0% over the same weeks: 5.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹6,270.00) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-02-11 to 2026-03-16 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-02-26 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹5,927.00 on 2026-03-16, 5.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 60.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹5,927.00 against the base's midpoint ₹6,400.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹5,927.00 against the 10-week average ₹6,166.70 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.7% from the pivot ₹6,564.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹6,564.50 is 3.4% below the left peak ₹6,793.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-06 | 14.7% | Base failed — the handle broke the cup's low | no | rounded, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
