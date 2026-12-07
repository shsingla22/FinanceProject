# APOLLOHOSP — Apollo Hospitals Enterprise Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-16 over the pivot ₹8,696.00 on volume +11.9% vs normal; last close ₹9,348.00, +7.5% from the pivot.** Does not qualify — fails vs market, rounded, base length, shakeout, above 10wk, no wedge, breakout volume.

![weekly chart](../charts/APOLLOHOSP.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹9,348.00 | ₹9,412.50 | ₹6,696.50 | 0.7% | ₹8,600.85 | ₹8,653.48 | 634,224 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-23 | ₹9,070.50 | |
| Cup low | 2026-10-22 | ₹7,465.00 | 17.7% below the peak |
| Handle starts (the pivot) | 2026-11-05 | ₹8,696.00 | 4.1% below the left peak |
| Handle low | 2026-11-06 | ₹8,310.00 | 4.4% below the pivot |
| Breakout | 2026-11-16 | ₹8,771.00 | volume 633,825 |
| Last close | 2026-12-07 | ₹9,348.00 | +7.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 35.5% from ₹6,696.50 (2026-01-23) to ₹9,070.50 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.2%; the stock's usual weekly range 3.6%); ranges 9.6%, 5.3%, 2.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 55.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.7% from the left peak ₹9,070.50 (2026-09-23) to the low ₹7,465.00 (2026-10-22) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.7% against the Nifty 500's 5.8% over the same weeks: 3.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 6 weekly closes (33.3%) in its lower third (≤ ₹8,000.17) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.8 months, 2026-09-23 to 2026-11-16 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹8,310.00 on 2026-11-06, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 44.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹8,310.00 against the base's midpoint ₹8,267.75 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹8,310.00 against the 10-week average ₹8,399.45 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 4.4% from the pivot ₹8,696.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹8,696.00 is 4.1% below the left peak ₹9,070.50 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +11.9% against the 50-day average on 2026-11-16 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹8,771.00, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-23 | 17.3% | Breakout on 2026-02-18 over the pivot ₹7,640.00 on volume -9.5% vs normal; last close ₹9,348.00, +22.4% from the pivot | no | vs market, shakeout, no wedge, breakout volume |
| 2026-02-27 | 10.0% | Breakout on 2026-04-15 over the pivot ₹7,621.00 on volume +1.0% vs normal; last close ₹9,348.00, +22.7% from the pivot | no | depth, rounded, base length, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
