# RUBICON — Rubicon Research Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-26 over the pivot ₹1,777.90 on volume +105.6% vs normal; last close ₹1,970.00, +10.8% from the pivot.** Does not qualify — fails vs market, rounded, upper half.

![weekly chart](../charts/RUBICON.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,970.00 | ₹2,031.30 | ₹609.25 | 3.0% | ₹1,703.82 | ₹1,560.75 | 254,430 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-28 | ₹1,899.00 | |
| Cup low | 2026-10-23 | ₹1,390.50 | 26.8% below the peak |
| Handle starts (the pivot) | 2026-11-09 | ₹1,777.90 | 6.4% below the left peak |
| Handle low | 2026-11-18 | ₹1,640.00 | 7.8% below the pivot |
| Breakout | 2026-11-26 | ₹1,851.70 | volume 528,092 |
| Last close | 2026-12-07 | ₹1,970.00 | +10.8% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 232.7% from ₹570.75 (2025-10-24) to ₹1,899.00 (2026-08-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.8%; the stock's usual weekly range 7.9%); ranges 9.7%, 7.4%, 6.7%, 12.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 28.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.8% from the left peak ₹1,899.00 (2026-08-28) to the low ₹1,390.50 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.8% against the Nifty 500's 8.9% over the same weeks: 3.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 11 weekly closes (27.3%) in its lower third (≤ ₹1,560.00) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.0 months, 2026-08-28 to 2026-11-26 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-11-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,640.00 on 2026-11-18, 0.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,640.00 against the base's midpoint ₹1,644.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,640.00 against the 10-week average ₹1,621.66 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.8% from the pivot ₹1,777.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,777.90 is 6.4% below the left peak ₹1,899.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +105.6% against the 50-day average on 2026-11-26 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹1,851.70, +4.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-17 | 19.3% | Breakout on 2026-02-03 over the pivot ₹704.65 on volume +96.6% vs normal; last close ₹1,970.00, +179.6% from the pivot | no | vs market, base length, upper half, above 10wk |
| 2025-12-26 | 11.3% | Cup without a handle: the right side ran past the left peak ₹704.65 on 2026-02-03 without a pullback of a week | no | depth, vs market, rounded, base length |
| 2026-02-05 | 10.9% | Breakout on 2026-04-09 over the pivot ₹820.40 on volume +248.1% vs normal; last close ₹1,970.00, +140.1% from the pivot | no | depth, rounded, base length, shakeout, upper half, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
