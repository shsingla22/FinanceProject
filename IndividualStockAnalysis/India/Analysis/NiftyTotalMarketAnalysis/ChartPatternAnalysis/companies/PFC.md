# PFC — Power Finance Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-01-28 over the pivot ₹381.50 on volume +117.5% vs normal; last close ₹324.90, -14.8% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk.

![weekly chart](../charts/PFC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹324.90 | ₹486.50 | ₹310.30 | 33.2% | ₹326.31 | ₹371.02 | 8,761,970 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-10-01 | ₹426.40 | |
| Cup low | 2025-12-18 | ₹329.90 | 22.6% below the peak |
| Handle starts (the pivot) | 2026-01-06 | ₹381.50 | 10.5% below the left peak |
| Handle low | 2026-01-21 | ₹351.40 | 7.9% below the pivot |
| Breakout | 2026-01-28 | ₹383.05 | volume 13,632,130 |
| Last close | 2026-12-07 | ₹324.90 | -14.8% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.6% under the year's high ₹523.90 (2024-12-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.4% from ₹357.25 (2025-02-17) to ₹426.40 (2025-10-01) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 8.0%, 6.7%, 6.4%, 6.8%, 11.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-26) traded 83.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-01); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.6% from the left peak ₹426.40 (2025-10-01) to the low ₹329.90 (2025-12-18) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.6% against the Nifty 500's 2.4% over the same weeks: 9.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 14 weekly closes (28.6%) in its lower third (≤ ₹362.07) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.9 months, 2025-10-01 to 2026-01-28 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 14 sessions (2.8 weeks) from 2026-01-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹351.40 on 2026-01-21, 3.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 82.6% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹351.40 against the base's midpoint ₹378.15 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹351.40 against the 10-week average ₹359.04 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.9% from the pivot ₹381.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹381.50 is 10.5% below the left peak ₹426.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +117.5% against the 50-day average on 2026-01-28 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹383.05, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-09 | 10.7% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, rounded, base length, upper half, above 10wk, handle drop |
| 2026-04-28 | 36.2% | Cup forming — right side not yet recovered: 33.2% below the left peak, 36.2% deep so far | no | vs market, base length |
| 2026-06-22 | 10.3% | Base failed — the handle broke the cup's low | no | depth, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
