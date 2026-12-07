# INDUSTOWER — Indus Towers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-02-09 over the pivot ₹452.00 on volume -9.0% vs normal; last close ₹382.85, -15.3% from the pivot — since fallen below the handle's low.** Does not qualify — fails depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume.

![weekly chart](../charts/INDUSTOWER.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹382.85 | ₹481.50 | ₹355.55 | 20.5% | ₹382.40 | ₹391.67 | 4,426,329 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-01-09 | ₹454.95 | |
| Cup low | 2026-01-21 | ₹401.45 | 11.8% below the peak |
| Handle starts (the pivot) | 2026-01-30 | ₹452.00 | 0.6% below the left peak |
| Handle low | 2026-02-01 | ₹418.00 | 7.5% below the pivot |
| Breakout | 2026-02-09 | ₹456.15 | volume 7,004,501 |
| Last close | 2026-12-07 | ₹382.85 | -15.3% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.6% from ₹312.55 (2025-09-03) to ₹454.95 (2026-01-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 9.6%, 6.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-23) traded 76.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.8% from the left peak ₹454.95 (2026-01-09) to the low ₹401.45 (2026-01-21) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.8% against the Nifty 500's 2.9% over the same weeks: 4.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹419.28) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.0 months, 2026-01-09 to 2026-02-09 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-01-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹418.00 on 2026-02-01, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 70.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹418.00 against the base's midpoint ₹428.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹418.00 against the 10-week average ₹421.23 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.5% from the pivot ₹452.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹452.00 is 0.6% below the left peak ₹454.95 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -9.0% against the 50-day average on 2026-02-09 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹456.15, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-19 | 10.5% | Base failed — the handle broke the cup's low | no | depth, rounded, base length, upper half, above 10wk |
| 2026-05-29 | 16.5% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-07-16 | 10.5% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
