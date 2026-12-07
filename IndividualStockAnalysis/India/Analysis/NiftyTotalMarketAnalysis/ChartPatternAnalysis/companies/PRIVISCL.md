# PRIVISCL — Privi Speciality Chemicals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-06-12 over the pivot ₹3,374.90 on volume +163.0% vs normal; last close ₹3,894.50, +15.4% from the pivot.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/PRIVISCL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,894.50 | ₹3,902.00 | ₹2,570.80 | 0.2% | ₹3,493.38 | ₹3,502.42 | 141,281 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-05-11 | ₹3,590.90 | |
| Cup low | 2026-05-18 | ₹3,003.00 | 16.4% below the peak |
| Handle starts (the pivot) | 2026-05-25 | ₹3,374.90 | 6.0% below the left peak |
| Handle low | 2026-06-10 | ₹3,110.00 | 7.8% below the pivot |
| Breakout | 2026-06-12 | ₹3,444.30 | volume 304,462 |
| Last close | 2026-12-07 | ₹3,894.50 | +15.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 93.5% from ₹1,855.50 (2025-05-07) to ₹3,590.90 (2026-05-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 10.3%, 5.7%, 4.2%, 10.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 60.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.4% from the left peak ₹3,590.90 (2026-05-11) to the low ₹3,003.00 (2026-05-18) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.4% against the Nifty 500's 2.2% over the same weeks: 7.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 2 weekly closes (50.0%) in its lower third (≤ ₹3,198.97) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-05-11 to 2026-06-12 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-05-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹3,110.00 on 2026-06-10, 4.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 36.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹3,110.00 against the base's midpoint ₹3,296.95 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹3,110.00 against the 10-week average ₹3,214.14 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.8% from the pivot ₹3,374.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,374.90 is 6.0% below the left peak ₹3,590.90 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +163.0% against the 50-day average on 2026-06-12 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹3,444.30, +2.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-24 | 24.0% | Breakout on 2026-04-17 over the pivot ₹3,050.90 on volume +251.0% vs normal; last close ₹3,894.50, +27.7% from the pivot | no | vs market, upper half, above 10wk |
| 2026-07-22 | 12.7% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-09-29 | 14.9% | Cup without a handle: the right side ran past the left peak ₹3,705.00 on 2026-12-07 without a pullback of a week | no | vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
