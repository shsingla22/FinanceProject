# APLLTD — Alembic Pharmaceuticals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-04-16 over the pivot ₹748.00 on volume +5.9% vs normal; last close ₹1,050.00, +40.4% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, base length, shakeout, upper half, above 10wk, breakout volume.

![weekly chart](../charts/APLLTD.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,050.00 | ₹1,075.00 | ₹635.80 | 2.3% | ₹932.61 | ₹845.18 | 446,648 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-05 | ₹827.45 | |
| Cup low | 2026-03-23 | ₹635.80 | 23.2% below the peak |
| Handle starts (the pivot) | 2026-04-08 | ₹748.00 | 9.6% below the left peak |
| Handle low | 2026-04-13 | ₹704.50 | 5.8% below the pivot |
| Breakout | 2026-04-16 | ₹748.30 | volume 91,795 |
| Last close | 2026-12-07 | ₹1,050.00 | +40.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.3% under the year's high ₹1,107.90 (2025-06-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.1% from ₹725.20 (2025-03-03) to ₹827.45 (2026-02-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 14.3%, 11.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 51.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-03-27) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.2% from the left peak ₹827.45 (2026-02-05) to the low ₹635.80 (2026-03-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.2% against the Nifty 500's 13.1% over the same weeks: 1.8x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 10 weekly closes (40.0%) in its lower third (≤ ₹699.68) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.3 months, 2026-02-05 to 2026-04-16 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-04-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹704.50 on 2026-04-13, -0.6% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 50.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹704.50 against the base's midpoint ₹731.62 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹704.50 against the 10-week average ₹707.93 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.8% from the pivot ₹748.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹748.00 is 9.6% below the left peak ₹827.45 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +5.9% against the 50-day average on 2026-04-16 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹748.30, +0.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-05-11 | 12.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-09-30 | 14.6% | Cup without a handle: the right side ran past the left peak ₹876.40 on 2026-11-04 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
