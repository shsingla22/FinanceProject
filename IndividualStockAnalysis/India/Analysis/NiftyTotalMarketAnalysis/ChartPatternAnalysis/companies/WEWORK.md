# WEWORK — WeWork India Management Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-07-31 over the pivot ₹733.00 on volume -32.9% vs normal; last close ₹714.00, -2.6% from the pivot.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, breakout volume.

![weekly chart](../charts/WEWORK.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹714.00 | ₹794.50 | ₹420.00 | 10.1% | ₹674.75 | ₹674.17 | 126,604 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-07 | ₹767.00 | |
| Cup low | 2026-07-20 | ₹657.00 | 14.3% below the peak |
| Handle starts (the pivot) | 2026-07-21 | ₹733.00 | 4.4% below the left peak |
| Handle low | 2026-07-24 | ₹686.60 | 6.3% below the pivot |
| Breakout | 2026-07-31 | ₹743.50 | volume 464,502 |
| Last close | 2026-12-07 | ₹714.00 | -2.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 82.6% from ₹420.00 (2026-03-30) to ₹767.00 (2026-07-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 10.7%, 7.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 71.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.3% from the left peak ₹767.00 (2026-07-07) to the low ₹657.00 (2026-07-20) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.3% against the Nifty 500's 2.0% over the same weeks: 7.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹693.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-07-07 to 2026-07-31 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-07-21 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹686.60 on 2026-07-24, -2.3% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 24.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹686.60 against the base's midpoint ₹712.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹686.60 against the 10-week average ₹656.50 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.3% from the pivot ₹733.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹733.00 is 4.4% below the left peak ₹767.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -32.9% against the 50-day average on 2026-07-31 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹743.50, +1.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-03 | 14.1% | Base failed — the handle broke the cup's low | no | vs market, upper half, above 10wk |
| 2026-01-09 | 11.1% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-04-27 | 16.8% | Cup without a handle: the right side ran past the left peak ₹571.50 on 2026-05-22 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-08-06 | 23.6% | Right side at the high — handle not yet formed | no | handle length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
