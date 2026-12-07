# RALLIS — Rallis India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-02-17 over the pivot ₹288.00 on volume +18.1% vs normal; last close ₹181.46, -37.0% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, vs market, rounded, base length, above 10wk, breakout volume.

![weekly chart](../charts/RALLIS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹181.46 | ₹298.40 | ₹180.60 | 39.2% | ₹190.06 | ₹209.97 | 488,674 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-12-30 | ₹282.10 | |
| Cup low | 2026-01-21 | ₹221.50 | 21.5% below the peak |
| Handle starts (the pivot) | 2026-02-04 | ₹288.00 | -2.1% below the left peak |
| Handle low | 2026-02-16 | ₹260.75 | 9.5% below the pivot |
| Breakout | 2026-02-17 | ₹294.70 | volume 1,768,093 |
| Last close | 2026-12-07 | ₹181.46 | -37.0% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.9% under the year's high ₹385.90 (2025-07-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.9% from ₹196.00 (2025-03-03) to ₹282.10 (2025-12-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 5.1%; the stock's usual weekly range 8.4%); ranges 21.9%, 7.6%, 11.1%, 7.7%, 13.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-23) traded 458.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-01-23); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.5% from the left peak ₹282.10 (2025-12-30) to the low ₹221.50 (2026-01-21) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.5% against the Nifty 500's 5.2% over the same weeks: 4.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 0 of the cup's 4 weekly closes (0.0%) in its lower third (≤ ₹241.70) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.6 months, 2025-12-30 to 2026-02-17 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-02-04 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹260.75 on 2026-02-16, 2.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 27.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹260.75 against the base's midpoint ₹251.80 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹260.75 against the 10-week average ₹266.24 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.5% from the pivot ₹288.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹288.00 is -2.1% ABOVE the left peak ₹282.10 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +18.1% against the 50-day average on 2026-02-17 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹294.70, +2.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-18 | 27.8% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, handle length, upper half, above 10wk, handle drop |
| 2026-04-28 | 36.2% | Cup forming — right side not yet recovered: 35.9% below the left peak, 36.2% deep so far | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
