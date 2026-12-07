# SAILIFE — Sai Life Sciences Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2025-12-19 over the pivot ₹915.40 on volume +84.7% vs normal; last close ₹1,982.30, +116.6% from the pivot.** Does not qualify — fails depth, vs market, base length, upper half, above 10wk.

![weekly chart](../charts/SAILIFE.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,982.30 | ₹1,995.00 | ₹783.85 | 0.6% | ₹1,695.68 | ₹1,469.19 | 1,222,463 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-10-30 | ₹939.95 | |
| Cup low | 2025-12-09 | ₹845.60 | 10.0% below the peak |
| Handle starts (the pivot) | 2025-12-11 | ₹915.40 | 2.6% below the left peak |
| Handle low | 2025-12-18 | ₹865.00 | 5.5% below the pivot |
| Breakout | 2025-12-19 | ₹917.60 | volume 637,940 |
| Last close | 2026-12-07 | ₹1,982.30 | +116.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 0.3% under the year's high ₹943.00 (2025-08-25); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 47.8% from ₹636.10 (2025-04-09) to ₹939.95 (2025-10-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 7.8%, 6.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-11-21) traded 57.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.0% from the left peak ₹939.95 (2025-10-30) to the low ₹845.60 (2025-12-09) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.0% against the Nifty 500's 1.9% over the same weeks: 5.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 7 weekly closes (57.1%) in its lower third (≤ ₹877.05) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.6 months, 2025-10-30 to 2025-12-19 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2025-12-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹865.00 on 2025-12-18, 1.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 41.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹865.00 against the base's midpoint ₹892.78 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹865.00 against the 10-week average ₹883.01 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.5% from the pivot ₹915.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹915.40 is 2.6% below the left peak ₹939.95 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +84.7% against the 50-day average on 2025-12-19 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹917.60, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-07 | 20.3% | Cup without a handle: the right side ran past the left peak ₹983.35 on 2026-03-04 without a pullback of a week | no | vs market, base length |
| 2026-03-05 | 13.5% | Base failed — the handle broke the cup's low | no | rounded, base length, upper half, above 10wk |
| 2026-09-09 | 11.9% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
