# JKPAPER — JK Paper Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Saucer with handle: Handle forming for 55 sessions; pivot ₹442.00 is 24.9% above the last close ₹354.00.** Does not qualify — fails clear uptrend, saucer shallow, rounded, handle length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/JKPAPER.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -2.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹354.00 | ₹442.00 | ₹304.85 | 19.9% | ₹365.08 | ₹375.74 | 318,411 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹444.80 | 2025-10-03 | ₹444.80 |
| saucer low −31% ₹304.85 | 2026-03-30 | ₹304.85 |
| Pivot | 2026-09-17 | ₹442.00 |
| Last close | 2026-12-07 | ₹354.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.0% under the year's high ₹523.35 (2024-10-11) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 61.3% from ₹275.75 (2025-03-03) to ₹444.80 (2025-10-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 6.1%, 4.6%, 6.0%, 6.1%, 3.5%, 1.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 45.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-15, 2026-07-24, 2026-10-16); 2 such down week(s) (2026-05-22, 2026-07-31) | ✅ pass |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 14.1 months, 2025-10-03 to 2026-12-07 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 31.5% from the left peak ₹444.80 (2025-10-03) to the low ₹304.85 (2026-03-30) | ❌ **fail** |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 11 of the saucer's 33 weekly closes (33.3%) in its lower third (≤ ₹351.50) | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.5% against the Nifty 500's 14.8% over the same weeks: 2.1x | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 55 sessions (11.0 weeks) from 2026-09-17 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹343.55 on 2026-11-25, 17.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 24.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹343.55 against the base's midpoint ₹374.83 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹343.55 against the 10-week average ₹372.83 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 22.3% from the pivot ₹442.00 (a big base: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹442.00 is 0.6% below the left peak ₹444.80 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-17 | Right side of the W forming for 55 sessions; pivot ₹388.90 is 9.9% above the last close ₹354.00 | no | vs market, base length, second bottom, upper half, above 10wk |
| Base on top of base | 2026-04-22 | Breakout on 2026-05-11 over the pivot ₹391.05 on volume +467.0% vs normal; last close ₹354.00, -9.5% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-02-11 | Breakout on 2026-04-10 over the pivot ₹349.85 on volume -21.2% vs normal; last close ₹354.00, +1.2% from the pivot | no | clear uptrend, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
