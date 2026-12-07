# KOTAKBANK — Kotak Mahindra Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-08-21 over the pivot ₹400.00 on volume +3.8% vs normal; last close ₹522.40, +30.6% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume.

![weekly chart](../charts/KOTAKBANK.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹522.40 | ₹537.05 | ₹345.50 | 2.7% | ₹481.77 | ₹426.70 | 23,916,440 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-06-25 | ₹413.80 | |
| Cup low | 2026-07-09 | ₹368.40 | 11.0% below the peak |
| Handle starts (the pivot) | 2026-08-05 | ₹400.00 | 3.3% below the left peak |
| Handle low | 2026-08-10 | ₹386.50 | 3.4% below the pivot |
| Breakout | 2026-08-21 | ₹402.80 | volume 16,153,024 |
| Last close | 2026-12-07 | ₹522.40 | +30.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.7% under the year's high ₹453.20 (2025-10-20); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.8% from ₹345.50 (2026-04-02) to ₹413.80 (2026-06-25) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.3%; the stock's usual weekly range 3.9%); ranges 4.3%, 3.6%, 2.4%, 3.1%, 2.0%, 4.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 88.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-07-10) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.0% from the left peak ₹413.80 (2026-06-25) to the low ₹368.40 (2026-07-09) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.0% against the Nifty 500's 2.2% over the same weeks: 4.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹383.53) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.9 months, 2026-06-25 to 2026-08-21 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-08-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹386.50 on 2026-08-10, 0.3% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 39.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹386.50 against the base's midpoint ₹391.10 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹386.50 against the 10-week average ₹393.51 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 3.4% from the pivot ₹400.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹400.00 is 3.3% below the left peak ₹413.80 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +3.8% against the 50-day average on 2026-08-21 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹402.80, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-20 | 11.6% | Base failed — the handle broke the cup's low | no | depth, rounded, upper half, above 10wk |
| 2026-02-09 | 20.6% | Breakout on 2026-08-26 over the pivot ₹413.80 on volume +45.4% vs normal; last close ₹522.40, +26.2% from the pivot | no | prior uptrend, base length, handle length, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
