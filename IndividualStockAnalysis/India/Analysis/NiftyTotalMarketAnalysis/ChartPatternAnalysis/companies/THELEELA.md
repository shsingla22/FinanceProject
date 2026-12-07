# THELEELA — Leela Palaces Hotels & Resorts Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-01-02 over the pivot ₹442.30 on volume +50.1% vs normal; last close ₹703.85, +59.1% from the pivot.** Does not qualify — fails prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk.

![weekly chart](../charts/THELEELA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹703.85 | ₹744.20 | ₹384.50 | 5.4% | ₹654.95 | ₹551.15 | 715,519 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-11-18 | ₹448.00 | |
| Cup low | 2025-12-09 | ₹384.50 | 14.2% below the peak |
| Handle starts (the pivot) | 2025-12-26 | ₹442.30 | 1.3% below the left peak |
| Handle low | 2025-12-30 | ₹415.80 | 6.0% below the pivot |
| Breakout | 2026-01-02 | ₹445.15 | volume 487,791 |
| Last close | 2026-12-07 | ₹703.85 | +59.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 5.6% under the year's high ₹474.40 (2025-07-23) | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.1% from ₹382.50 (2025-06-19) to ₹448.00 (2025-11-18) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 6.6%, 8.2%, 7.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-05) traded 37.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.2% from the left peak ₹448.00 (2025-11-18) to the low ₹384.50 (2025-12-09) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.2% against the Nifty 500's 1.9% over the same weeks: 7.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹405.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.5 months, 2025-11-18 to 2026-01-02 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2025-12-26 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹415.80 on 2025-12-30, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 31.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹415.80 against the base's midpoint ₹416.25 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹415.80 against the 10-week average ₹420.29 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.0% from the pivot ₹442.30 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹442.30 is 1.3% below the left peak ₹448.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +50.1% against the 50-day average on 2026-01-02 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹445.15, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-16 | 15.9% | Base failed — the handle broke the cup's low | no | prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-27 | 11.1% | Base failed — the handle broke the cup's low | no | prior uptrend, depth, rounded, base length, handle length, shakeout, upper half, above 10wk |
| 2026-08-31 | 12.0% | Cup without a handle: the right side ran past the left peak ₹582.85 on 2026-10-07 without a pullback of a week | no | depth, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
