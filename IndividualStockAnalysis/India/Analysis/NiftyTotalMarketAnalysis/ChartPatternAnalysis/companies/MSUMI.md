# MSUMI — Motherson Sumi Wiring India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-19 over the pivot ₹40.25 on volume +143.6% vs normal; last close ₹40.51, +0.6% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, vs market.

![weekly chart](../charts/MSUMI.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹40.51 | ₹53.59 | ₹32.70 | 24.4% | ₹38.28 | ₹38.42 | 14,694,900 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-03 | ₹42.22 | |
| Cup low | 2026-10-05 | ₹32.70 | 22.5% below the peak |
| Handle starts (the pivot) | 2026-11-05 | ₹40.25 | 4.7% below the left peak |
| Handle low | 2026-11-13 | ₹38.37 | 4.7% below the pivot |
| Breakout | 2026-11-19 | ₹41.25 | volume 36,151,351 |
| Last close | 2026-12-07 | ₹40.51 | +0.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.2% under the year's high ₹53.59 (2026-01-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.3% from ₹35.70 (2026-03-23) to ₹42.22 (2026-08-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 3.9%; the stock's usual weekly range 6.4%); ranges 6.7%, 3.3%, 10.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 42.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.5% from the left peak ₹42.22 (2026-08-03) to the low ₹32.70 (2026-10-05) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.5% against the Nifty 500's 8.2% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 7 of the cup's 14 weekly closes (50.0%) in its lower third (≤ ₹35.87) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.5 months, 2026-08-03 to 2026-11-19 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹38.37 on 2026-11-13, 1.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 23.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹38.37 against the base's midpoint ₹37.46 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹38.37 against the 10-week average ₹35.70 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 4.7% from the pivot ₹40.25 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹40.25 is 4.7% below the left peak ₹42.22 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +143.6% against the 50-day average on 2026-11-19 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹41.25, +2.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-20 | 11.3% | Breakout on 2025-12-19 over the pivot ₹46.74 on volume +1003.8% vs normal; last close ₹40.51, -13.3% from the pivot — since fallen below the handle's low | no | depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-01-06 | 39.0% | Cup forming — right side not yet recovered: 24.4% below the left peak, 39.0% deep so far | no | vs market, base length |
| 2026-05-07 | 16.4% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
