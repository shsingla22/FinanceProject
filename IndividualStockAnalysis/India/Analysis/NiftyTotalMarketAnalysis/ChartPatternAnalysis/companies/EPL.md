# EPL — EPL Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-08-20 over the pivot ₹259.83 on volume +594.4% vs normal; last close ₹226.89, -12.7% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, vs market, shakeout, no wedge.

![weekly chart](../charts/EPL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹226.89 | ₹274.03 | ₹176.40 | 17.2% | ₹229.54 | ₹232.63 | 1,015,934 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-05-08 | ₹245.45 | |
| Cup low | 2026-06-03 | ₹203.91 | 16.9% below the peak |
| Handle starts (the pivot) | 2026-08-12 | ₹259.83 | -5.9% below the left peak |
| Handle low | 2026-08-13 | ₹241.67 | 7.0% below the pivot |
| Breakout | 2026-08-20 | ₹270.10 | volume 7,426,175 |
| Last close | 2026-12-07 | ₹226.89 | -12.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.4% under the year's high ₹254.00 (2025-06-03); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 39.1% from ₹176.40 (2026-03-16) to ₹245.45 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 3.7%, 8.7%, 8.5%, 3.3%, 14.4%, 12.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-29) traded 32.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-08-21); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.9% from the left peak ₹245.45 (2026-05-08) to the low ₹203.91 (2026-06-03) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.9% against the Nifty 500's 3.5% over the same weeks: 4.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 6 weekly closes (66.7%) in its lower third (≤ ₹217.76) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-05-08 to 2026-08-20 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-08-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹241.67 on 2026-08-13, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 378.6% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹241.67 against the base's midpoint ₹224.68 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹241.67 against the 10-week average ₹232.53 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.0% from the pivot ₹259.83 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹259.83 is -5.9% ABOVE the left peak ₹245.45 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +594.4% against the 50-day average on 2026-08-20 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹270.10, +4.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-16 | 15.3% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk, handle drop |
| 2026-02-17 | 22.6% | Breakout on 2026-04-08 over the pivot ₹219.92 on volume +98.4% vs normal; last close ₹226.89, +3.2% from the pivot | no | clear uptrend, rounded, base length, shakeout |
| 2026-07-07 | 10.1% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-08-21 | 14.6% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
