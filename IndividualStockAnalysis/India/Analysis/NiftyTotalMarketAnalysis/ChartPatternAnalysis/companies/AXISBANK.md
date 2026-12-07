# AXISBANK — Axis Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-06 over the pivot ₹1,293.80 on volume +60.0% vs normal; last close ₹1,454.00, +12.4% from the pivot.** Does not qualify — fails vs market, upper half, above 10wk.

![weekly chart](../charts/AXISBANK.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,454.00 | ₹1,462.70 | ₹1,150.30 | 0.6% | ₹1,335.24 | ₹1,297.36 | 7,917,879 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-06-25 | ₹1,400.10 | |
| Cup low | 2026-09-24 | ₹1,175.00 | 16.1% below the peak |
| Handle starts (the pivot) | 2026-10-15 | ₹1,293.80 | 7.6% below the left peak |
| Handle low | 2026-10-23 | ₹1,196.90 | 7.5% below the pivot |
| Breakout | 2026-11-06 | ₹1,322.90 | volume 10,184,764 |
| Last close | 2026-12-07 | ₹1,454.00 | +12.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.3% under the year's high ₹1,418.30 (2026-02-03); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 34.3% from ₹1,042.50 (2025-08-29) to ₹1,400.10 (2026-06-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 2.5%; the stock's usual weekly range 4.1%); ranges 4.0%, 5.6%, 2.4%, 9.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 67.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-09, 2026-10-16); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.1% from the left peak ₹1,400.10 (2026-06-25) to the low ₹1,175.00 (2026-09-24) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.1% against the Nifty 500's 5.6% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 8 of the cup's 17 weekly closes (47.1%) in its lower third (≤ ₹1,250.03) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.4 months, 2026-06-25 to 2026-11-06 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-10-15 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,196.90 on 2026-10-23, 2.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 80.9% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,196.90 against the base's midpoint ₹1,287.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,196.90 against the 10-week average ₹1,249.29 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.5% from the pivot ₹1,293.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,293.80 is 7.6% below the left peak ₹1,400.10 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +60.0% against the 50-day average on 2026-11-06 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹1,322.90, +2.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-03 | 18.9% | Handle stalled — no breakout in twelve weeks | no | base length, handle length, upper half, above 10wk |
| 2026-04-22 | 12.1% | Breakout on 2026-06-24 over the pivot ₹1,378.00 on volume +14.9% vs normal; last close ₹1,454.00, +5.5% from the pivot | no | vs market, base length, shakeout, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
