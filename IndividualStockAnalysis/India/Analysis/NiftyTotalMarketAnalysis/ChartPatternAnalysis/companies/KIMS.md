# KIMS — Krishna Institute of Medical Sciences Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-16 over the pivot ₹746.80 on volume +101.2% vs normal; last close ₹762.90, +2.2% from the pivot.** Does not qualify — fails rounded, shakeout, upper half, above 10wk.

![weekly chart](../charts/KIMS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹762.90 | ₹858.00 | ₹575.80 | 11.1% | ₹733.62 | ₹771.23 | 580,272 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-14 | ₹827.95 | |
| Cup low | 2026-10-22 | ₹655.05 | 20.9% below the peak |
| Handle starts (the pivot) | 2026-11-04 | ₹746.80 | 9.8% below the left peak |
| Handle low | 2026-11-12 | ₹717.05 | 4.0% below the pivot |
| Breakout | 2026-11-16 | ₹763.35 | volume 1,126,379 |
| Last close | 2026-12-07 | ₹762.90 | +2.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.5% under the year's high ₹858.00 (2026-07-06); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.8% from ₹575.80 (2026-01-27) to ₹827.95 (2026-08-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 6.0%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 42.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.9% from the left peak ₹827.95 (2026-08-14) to the low ₹655.05 (2026-10-22) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.9% against the Nifty 500's 8.5% over the same weeks: 2.5x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 13 weekly closes (30.8%) in its lower third (≤ ₹712.68) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.1 months, 2026-08-14 to 2026-11-16 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-11-04 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹717.05 on 2026-11-12, 0.0% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 39.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹717.05 against the base's midpoint ₹741.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹717.05 against the 10-week average ₹731.52 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 4.0% from the pivot ₹746.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹746.80 is 9.8% below the left peak ₹827.95 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +101.2% against the 50-day average on 2026-11-16 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹763.35, +2.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-04 | 15.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, upper half, above 10wk |
| 2026-02-26 | 19.4% | Breakout on 2026-05-06 over the pivot ₹691.90 on volume +137.1% vs normal; last close ₹762.90, +10.3% from the pivot | no | clear uptrend, base length, upper half, above 10wk, no wedge |
| 2026-07-06 | 12.8% | Base failed — the handle broke the cup's low | no | vs market, rounded, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
