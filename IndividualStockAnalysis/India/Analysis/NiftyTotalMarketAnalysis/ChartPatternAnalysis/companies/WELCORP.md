# WELCORP — Welspun Corp Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, handle drop.

![weekly chart](../charts/WELCORP.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,391.40 | ₹2,900.00 | ₹710.00 | 17.5% | ₹2,363.17 | ₹2,053.36 | 1,309,065 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-29 | ₹2,900.00 | |
| Cup low | 2026-10-05 | ₹2,450.00 | 15.5% below the peak |
| Handle starts (the pivot) | 2026-10-12 | ₹2,818.00 | 2.8% below the left peak |
| Handle low | 2026-10-22 | ₹2,426.60 | 13.9% below the pivot |
| Last close | 2026-12-07 | ₹2,391.40 | -15.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 308.5% from ₹710.00 (2026-02-02) to ₹2,900.00 (2026-09-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 10.2%, 14.3%, 13.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 90.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.5% from the left peak ₹2,900.00 (2026-09-29) to the low ₹2,450.00 (2026-10-05) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.5% against the Nifty 500's 1.1% over the same weeks: 14.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 0 of the cup's 2 weekly closes (0.0%) in its lower third (≤ ₹2,600.00) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-09-29 to 2026-10-22 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-10-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,426.60 on 2026-10-22, 7.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 47.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,426.60 against the base's midpoint ₹2,675.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,426.60 against the 10-week average ₹2,570.73 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 13.9% from the pivot ₹2,818.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,818.00 is 2.8% below the left peak ₹2,900.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-03 | 28.5% | Cup without a handle: the right side ran past the left peak ₹992.80 on 2026-04-15 without a pullback of a week | no | vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
