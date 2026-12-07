# TI — Tilaknagar Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-04-17 over the pivot ₹452.40 on volume +208.4% vs normal; last close ₹570.85, +26.2% from the pivot.** Does not qualify — fails clear uptrend, depth, rounded, base length, shakeout, upper half, above 10wk, no wedge.

![weekly chart](../charts/TI.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹570.85 | ₹607.80 | ₹381.55 | 6.1% | ₹526.42 | ₹502.74 | 807,960 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-03-11 | ₹464.70 | |
| Cup low | 2026-03-23 | ₹412.50 | 11.2% below the peak |
| Handle starts (the pivot) | 2026-03-25 | ₹452.40 | 2.6% below the left peak |
| Handle low | 2026-04-02 | ₹413.75 | 8.5% below the pivot |
| Breakout | 2026-04-17 | ₹470.00 | volume 1,840,290 |
| Last close | 2026-12-07 | ₹570.85 | +26.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.5% under the year's high ₹549.70 (2025-10-31) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 132.9% from ₹199.53 (2025-04-07) to ₹464.70 (2026-03-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 5.1%; the stock's usual weekly range 8.5%); ranges 9.3%, 4.5%, 4.9%, 12.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-27) traded 96.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.2% from the left peak ₹464.70 (2026-03-11) to the low ₹412.50 (2026-03-23) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.2% against the Nifty 500's 6.3% over the same weeks: 1.8x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹429.90) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.2 months, 2026-03-11 to 2026-04-17 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-03-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹413.75 on 2026-04-02, 0.2% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 75.6% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹413.75 against the base's midpoint ₹438.60 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹413.75 against the 10-week average ₹440.06 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 8.5% from the pivot ₹452.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹452.40 is 2.6% below the left peak ₹464.70 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +208.4% against the 50-day average on 2026-04-17 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹470.00, +3.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-05 | 10.6% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, rounded, base length, upper half, above 10wk |
| 2026-04-20 | 15.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-08-25 | 15.8% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-09-23 | 12.0% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
