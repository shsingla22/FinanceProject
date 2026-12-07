# NYKAA — FSN E-Commerce Ventures Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-06-18 over the pivot ₹285.60 on volume +540.5% vs normal; last close ₹363.00, +27.1% from the pivot.** Does not qualify — fails upper half, above 10wk, no wedge.

![weekly chart](../charts/NYKAA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹363.00 | ₹368.85 | ₹232.00 | 1.6% | ₹350.56 | ₹326.82 | 5,646,716 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-11 | ₹285.60 | |
| Cup low | 2026-03-30 | ₹232.05 | 18.8% below the peak |
| Handle starts (the pivot) | 2026-05-22 | ₹285.60 | 0.0% below the left peak |
| Handle low | 2026-06-08 | ₹257.80 | 9.7% below the pivot |
| Breakout | 2026-06-18 | ₹298.10 | volume 38,875,232 |
| Last close | 2026-12-07 | ₹363.00 | +27.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 84.4% from ₹154.90 (2025-03-04) to ₹285.60 (2026-02-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 6.8%, 7.1%, 8.4%, 4.1%, 6.5%, 11.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-27) traded 81.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-22, 2026-06-19); 1 such down week(s) (2026-05-29) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.8% from the left peak ₹285.60 (2026-02-11) to the low ₹232.05 (2026-03-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.8% against the Nifty 500's 13.7% over the same weeks: 1.4x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 9 weekly closes (44.4%) in its lower third (≤ ₹249.90) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.2 months, 2026-02-11 to 2026-06-18 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-05-22 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹257.80 on 2026-06-08, 2.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 77.7% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹257.80 against the base's midpoint ₹258.83 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹257.80 against the 10-week average ₹266.41 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.7% from the pivot ₹285.60 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹285.60 is 0.0% below the left peak ₹285.60 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +540.5% against the 50-day average on 2026-06-18 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹298.10, +4.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-18 | 11.8% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-01-05 | 15.0% | Cup without a handle: the right side ran past the left peak ₹272.95 on 2026-02-09 without a pullback of a week | no | vs market, rounded, base length |
| 2026-08-31 | 10.9% | Cup without a handle: the right side ran past the left peak ₹349.55 on 2026-11-05 without a pullback of a week | no | depth, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
