# MAHSEAMLES — Maharashtra Seamless Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-08-28 over the pivot ₹658.90 on volume +213.7% vs normal; last close ₹486.80, -26.1% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, vs market, base length, shakeout, no wedge.

![weekly chart](../charts/MAHSEAMLES.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹486.80 | ₹768.00 | ₹447.10 | 36.6% | ₹531.98 | ₹601.65 | 476,129 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-06-23 | ₹661.50 | |
| Cup low | 2026-07-24 | ₹557.20 | 15.8% below the peak |
| Handle starts (the pivot) | 2026-08-21 | ₹658.90 | 0.4% below the left peak |
| Handle low | 2026-08-25 | ₹632.00 | 4.1% below the pivot |
| Breakout | 2026-08-28 | ₹661.70 | volume 581,965 |
| Last close | 2026-12-07 | ₹486.80 | -26.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.5% under the year's high ₹773.80 (2025-06-27) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.1% from ₹500.70 (2026-01-27) to ₹661.50 (2026-06-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 6.3%, 8.3%, 5.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 36.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-21, 2026-08-28); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.8% from the left peak ₹661.50 (2026-06-23) to the low ₹557.20 (2026-07-24) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.8% against the Nifty 500's 2.2% over the same weeks: 7.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 8 weekly closes (50.0%) in its lower third (≤ ₹591.97) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.2 months, 2026-06-23 to 2026-08-28 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-08-21 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹632.00 on 2026-08-25, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 135.9% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹632.00 against the base's midpoint ₹609.35 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹632.00 against the 10-week average ₹602.71 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 4.1% from the pivot ₹658.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹658.90 is 0.4% below the left peak ₹661.50 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +213.7% against the 50-day average on 2026-08-28 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹661.70, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-01 | 16.4% | Breakout on 2026-02-26 over the pivot ₹552.50 on volume +483.3% vs normal; last close ₹486.80, -11.9% from the pivot — since fallen below the handle's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk |
| 2026-04-23 | 10.7% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-09-30 | 41.8% | Cup forming — right side not yet recovered: 36.6% below the left peak, 41.8% deep so far | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
