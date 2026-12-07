# ADANIENSOL — Adani Energy Solutions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-04-08 over the pivot ₹1,051.80 on volume +128.6% vs normal; last close ₹1,335.00, +26.9% from the pivot.** Does not qualify — fails vs market, rounded, upper half, above 10wk, handle drop.

![weekly chart](../charts/ADANIENSOL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,335.00 | ₹1,789.00 | ₹803.10 | 25.4% | ₹1,360.27 | ₹1,470.46 | 2,029,705 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-01-02 | ₹1,067.70 | |
| Cup low | 2026-01-23 | ₹803.10 | 24.8% below the peak |
| Handle starts (the pivot) | 2026-02-25 | ₹1,051.80 | 1.5% below the left peak |
| Handle low | 2026-04-02 | ₹903.15 | 14.1% below the pivot |
| Breakout | 2026-04-08 | ₹1,073.30 | volume 4,848,395 |
| Last close | 2026-12-07 | ₹1,335.00 | +26.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 67.0% from ₹639.45 (2025-03-03) to ₹1,067.70 (2026-01-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 5.9%, 7.4%, 7.3%, 6.9%, 8.4%, 19.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-01) traded 126.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-01, 2026-02-06, 2026-04-10); 2 such down week(s) (2026-01-23, 2026-03-27) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.8% from the left peak ₹1,067.70 (2026-01-02) to the low ₹803.10 (2026-01-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.8% against the Nifty 500's 5.8% over the same weeks: 4.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 6 weekly closes (33.3%) in its lower third (≤ ₹891.30) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.2 months, 2026-01-02 to 2026-04-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 26 sessions (5.2 weeks) from 2026-02-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹903.15 on 2026-04-02, 10.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 60.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹903.15 against the base's midpoint ₹935.40 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹903.15 against the 10-week average ₹975.34 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 14.1% from the pivot ₹1,051.80 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,051.80 is 1.5% below the left peak ₹1,067.70 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +128.6% against the 50-day average on 2026-04-08 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹1,073.30, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-25 | 11.1% | Base failed — the handle broke the cup's low | no | depth, rounded, base length, handle length, upper half, above 10wk |
| 2026-04-28 | 10.6% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half |
| 2026-11-23 | 16.2% | Cup forming — right side not yet recovered: 12.4% below the left peak, 16.2% deep so far | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
