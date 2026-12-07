# MEESHO — Meesho Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-05 over the pivot ₹232.50 on volume -35.1% vs normal; last close ₹268.65, +15.5% from the pivot.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume.

![weekly chart](../charts/MEESHO.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹268.65 | ₹275.75 | ₹125.56 | 2.6% | ₹244.43 | ₹210.96 | 24,067,394 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-12 | ₹245.50 | |
| Cup low | 2026-10-23 | ₹208.20 | 15.2% below the peak |
| Handle starts (the pivot) | 2026-10-29 | ₹232.50 | 5.3% below the left peak |
| Handle low | 2026-11-02 | ₹216.03 | 7.1% below the pivot |
| Breakout | 2026-11-05 | ₹233.53 | volume 15,105,303 |
| Last close | 2026-12-07 | ₹268.65 | +15.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.5% under the year's high ₹254.40 (2025-12-18); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 95.5% from ₹125.56 (2026-03-16) to ₹245.50 (2026-10-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.3%; the stock's usual weekly range 8.9%); ranges 10.3%, 9.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 54.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.2% from the left peak ₹245.50 (2026-10-12) to the low ₹208.20 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.2% against the Nifty 500's 3.8% over the same weeks: 4.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹220.63) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-10-12 to 2026-11-05 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-10-29 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹216.03 on 2026-11-02, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 30.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹216.03 against the base's midpoint ₹226.85 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹216.03 against the 10-week average ₹219.63 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.1% from the pivot ₹232.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹232.50 is 5.3% below the left peak ₹245.50 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -35.1% against the 50-day average on 2026-11-05 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹233.53, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-18 | 50.6% | Handle stalled — no breakout in twelve weeks | no | depth, vs market, base length, handle length, upper half, above 10wk, handle drop |
| 2026-02-27 | 22.4% | Cup without a handle: the right side ran past the left peak ₹161.74 on 2026-04-09 without a pullback of a week | no | vs market, rounded, base length |
| 2026-05-05 | 16.3% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, handle drop |
| 2026-07-09 | 11.4% | Cup without a handle: the right side ran past the left peak ₹195.92 on 2026-08-20 without a pullback of a week | no | clear uptrend, depth, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
