# TSFINV — TSF Investments Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-27 over the pivot ₹440.00 on volume +63.8% vs normal; last close ₹451.60, +2.6% from the pivot.** Does not qualify — fails clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge.

![weekly chart](../charts/TSFINV.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹451.60 | ₹524.95 | ₹331.70 | 14.0% | ₹418.94 | ₹424.28 | 78,364 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-22 | ₹467.35 | |
| Cup low | 2026-10-23 | ₹373.05 | 20.2% below the peak |
| Handle starts (the pivot) | 2026-11-12 | ₹440.00 | 5.9% below the left peak |
| Handle low | 2026-11-16 | ₹405.25 | 7.9% below the pivot |
| Breakout | 2026-11-27 | ₹449.30 | volume 127,188 |
| Last close | 2026-12-07 | ₹451.60 | +2.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 33.4% under the year's high ₹701.50 (2025-10-14) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 40.9% from ₹331.70 (2026-03-30) to ₹467.35 (2026-09-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 8.5%, 6.1%, 7.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 57.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.2% from the left peak ₹467.35 (2026-09-22) to the low ₹373.05 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.2% against the Nifty 500's 6.6% over the same weeks: 3.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 8 weekly closes (37.5%) in its lower third (≤ ₹404.48) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.2 months, 2026-09-22 to 2026-11-27 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹405.25 on 2026-11-16, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 45.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹405.25 against the base's midpoint ₹420.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹405.25 against the 10-week average ₹414.13 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.9% from the pivot ₹440.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹440.00 is 5.9% below the left peak ₹467.35 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +63.8% against the 50-day average on 2026-11-27 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹449.30, +2.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-04 | 30.3% | Breakout on 2026-06-29 over the pivot ₹433.65 on volume +1597.3% vs normal; last close ₹451.60, +4.1% from the pivot | no | clear uptrend, rounded, handle length, upper half, above 10wk, handle drop |
| 2026-05-07 | 12.8% | Breakout on 2026-06-29 over the pivot ₹429.90 on volume +1597.3% vs normal; last close ₹451.60, +5.0% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-07-14 | 13.9% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
