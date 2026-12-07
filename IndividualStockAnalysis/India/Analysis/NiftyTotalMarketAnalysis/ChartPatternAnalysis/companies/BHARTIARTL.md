# BHARTIARTL — Bharti Airtel Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-10-27 over the pivot ₹1,929.60 on volume +71.7% vs normal; last close ₹2,055.00, +6.5% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, rounded, base length, shakeout, upper half, no wedge.

![weekly chart](../charts/BHARTIARTL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,055.00 | ₹2,172.90 | ₹1,726.30 | 5.4% | ₹2,010.10 | ₹1,922.16 | 8,675,727 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-05 | ₹2,031.00 | |
| Cup low | 2026-10-01 | ₹1,726.30 | 15.0% below the peak |
| Handle starts (the pivot) | 2026-10-19 | ₹1,929.60 | 5.0% below the left peak |
| Handle low | 2026-10-23 | ₹1,860.70 | 3.6% below the pivot |
| Breakout | 2026-10-27 | ₹1,978.80 | volume 13,246,714 |
| Last close | 2026-12-07 | ₹2,055.00 | +6.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 6.6% under the year's high ₹2,174.50 (2025-11-21); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.7% from ₹1,740.50 (2026-05-13) to ₹2,031.00 (2026-08-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.4%; the stock's usual weekly range 4.1%); ranges 8.1%, 3.6%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 82.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.0% from the left peak ₹2,031.00 (2026-08-05) to the low ₹1,726.30 (2026-10-01) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.0% against the Nifty 500's 7.9% over the same weeks: 1.9x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 11 weekly closes (27.3%) in its lower third (≤ ₹1,827.87) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.7 months, 2026-08-05 to 2026-10-27 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-10-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,860.70 on 2026-10-23, 0.2% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 120.5% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,860.70 against the base's midpoint ₹1,878.65 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,860.70 against the 10-week average ₹1,852.15 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 3.6% from the pivot ₹1,929.60 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,929.60 is 5.0% below the left peak ₹2,031.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +71.7% against the 50-day average on 2026-10-27 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹1,978.80, +2.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-21 | 12.6% | Base failed — the handle broke the cup's low | no | rounded, upper half, above 10wk |
| 2026-02-10 | 15.1% | Base failed — the handle broke the cup's low | no | upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
