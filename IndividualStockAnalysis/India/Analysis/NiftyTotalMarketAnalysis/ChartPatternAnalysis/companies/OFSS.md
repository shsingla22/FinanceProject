# OFSS — Oracle Financial Services Software Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-08-05 over the pivot ₹11,695.00 on volume -38.1% vs normal; last close ₹9,744.00, -16.7% from the pivot — since fallen below the handle's low.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume.

![weekly chart](../charts/OFSS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹9,744.00 | ₹12,540.00 | ₹6,234.50 | 22.3% | ₹9,882.95 | ₹10,638.58 | 204,761 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-20 | ₹11,979.00 | |
| Cup low | 2026-07-23 | ₹9,937.00 | 17.0% below the peak |
| Handle starts (the pivot) | 2026-07-29 | ₹11,695.00 | 2.4% below the left peak |
| Handle low | 2026-07-31 | ₹10,882.00 | 7.0% below the pivot |
| Breakout | 2026-08-05 | ₹11,759.00 | volume 251,609 |
| Last close | 2026-12-07 | ₹9,744.00 | -16.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 92.1% from ₹6,234.50 (2026-03-17) to ₹11,979.00 (2026-07-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 9.2%, 6.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 145.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-07-24) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.0% from the left peak ₹11,979.00 (2026-07-20) to the low ₹9,937.00 (2026-07-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.0% against the Nifty 500's 1.6% over the same weeks: 10.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 0 of the cup's 2 weekly closes (0.0%) in its lower third (≤ ₹10,617.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.5 months, 2026-07-20 to 2026-08-05 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-07-29 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹10,882.00 on 2026-07-31, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 58.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹10,882.00 against the base's midpoint ₹10,958.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹10,882.00 against the 10-week average ₹10,634.90 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.0% from the pivot ₹11,695.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹11,695.00 is 2.4% below the left peak ₹11,979.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -38.1% against the 50-day average on 2026-08-05 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹11,759.00, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-09 | 33.5% | Cup without a handle: the right side ran past the left peak ₹9,382.00 on 2026-04-29 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-01-27 | 22.9% | Cup without a handle: the right side ran past the left peak ₹8,089.50 on 2026-04-23 without a pullback of a week | no | clear uptrend, prior uptrend |
| 2026-05-29 | 14.5% | Cup without a handle: the right side ran past the left peak ₹10,584.50 on 2026-06-25 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-08-31 | 26.6% | Cup forming — right side not yet recovered: 22.3% below the left peak, 26.6% deep so far | no | vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
