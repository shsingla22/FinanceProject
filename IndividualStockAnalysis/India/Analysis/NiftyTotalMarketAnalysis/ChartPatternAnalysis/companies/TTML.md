# TTML — Tata Teleservices (Maharashtra) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-10-22 over the pivot ₹37.90 on volume +4367.9% vs normal; last close ₹32.68, -13.8% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/TTML.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -37.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹32.68 | ₹54.78 | ₹31.22 | 40.3% | ₹35.28 | ₹38.46 | 26,441,858 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹40.50 | 2026-08-28 | ₹40.50 |
| 1st bottom | 2026-09-10 | ₹35.90 |
| middle of the W | 2026-09-17 | ₹38.25 |
| 2nd bottom -5.7% | 2026-09-25 | ₹33.84 |
| Pivot | 2026-09-28 | ₹37.90 |
| Breakout | 2026-10-22 | ₹38.01 |
| Last close | 2026-12-07 | ₹32.68 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 33.2% under the year's high ₹60.62 (2025-09-16) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 29.7% from ₹31.22 (2026-03-30) to ₹40.50 (2026-08-28) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 6.5%, 11.4%, 6.6%, 4.3%, 24.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 19.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-01, 2026-10-23); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 16.4% from the peak ₹40.50 (2026-08-28) to the low ₹33.84 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.4% against the Nifty 500's 4.5% over the same weeks: 3.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.8 months, 2026-08-28 to 2026-10-22 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹33.84 (2026-09-25) is -5.7% against the first ₹35.90 (2026-09-10) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹38.25 (2026-09-17) is 5.6% below the peak ₹40.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹37.90 (2026-09-28) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-09-28 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹31.92 on 2026-10-21, 5.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 34.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹31.92 against the base's midpoint ₹37.17 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹31.92 against the 10-week average ₹35.35 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 15.8% from the pivot ₹37.90 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +4367.9% against the 50-day average on 2026-10-22 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹38.01, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
