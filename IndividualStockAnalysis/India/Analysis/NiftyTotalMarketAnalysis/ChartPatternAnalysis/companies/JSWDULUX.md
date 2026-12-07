# JSWDULUX — JSW Dulux Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-03-27 over the pivot ₹294.10 on volume +18.8% vs normal; last close ₹263.10, -10.5% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk, no wedge, breakout volume.

![weekly chart](../charts/JSWDULUX.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹263.10 | ₹374.50 | ₹257.15 | 29.8% | ₹280.42 | ₹300.45 | 511,524 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-25 | ₹312.50 | |
| Cup low | 2026-03-09 | ₹266.70 | 14.7% below the peak |
| Handle starts (the pivot) | 2026-03-18 | ₹294.10 | 5.9% below the left peak |
| Handle low | 2026-03-23 | ₹274.32 | 6.7% below the pivot |
| Breakout | 2026-03-27 | ₹294.75 | volume 521,580 |
| Last close | 2026-12-07 | ₹263.10 | -10.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.2% under the year's high ₹391.55 (2025-07-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.5% from ₹265.87 (2026-02-01) to ₹312.50 (2026-02-25) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 9.5%, 5.8%, 7.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-06) traded 43.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.7% from the left peak ₹312.50 (2026-02-25) to the low ₹266.70 (2026-03-09) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.7% against the Nifty 500's 5.9% over the same weeks: 2.5x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹281.97) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.0 months, 2026-02-25 to 2026-03-27 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-03-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹274.32 on 2026-03-23, 1.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 25.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹274.32 against the base's midpoint ₹289.60 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹274.32 against the 10-week average ₹288.96 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.7% from the pivot ₹294.10 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹294.10 is 5.9% below the left peak ₹312.50 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +18.8% against the 50-day average on 2026-03-27 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹294.75, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-02 | 10.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-07-01 | 15.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, handle drop |
| 2026-09-23 | 10.4% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
