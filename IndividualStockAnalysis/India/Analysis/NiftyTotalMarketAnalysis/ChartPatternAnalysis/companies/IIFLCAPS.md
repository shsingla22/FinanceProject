# IIFLCAPS — IIFL Capital Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Saucer with handle: Handle forming for 6 sessions; pivot ₹351.45 is 3.5% above the last close ₹339.65.** Does not qualify — fails clear uptrend, rounded, above 10wk.

![weekly chart with the general market](../charts/IIFLCAPS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +8.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹339.65 | ₹411.30 | ₹240.40 | 17.4% | ₹343.07 | ₹341.13 | 1,692,271 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹368.40 | 2026-05-08 | ₹368.40 |
| saucer low −18% ₹303.05 | 2026-11-23 | ₹303.05 |
| Pivot | 2026-11-30 | ₹351.45 |
| Last close | 2026-12-07 | ₹339.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.4% under the year's high ₹411.30 (2026-01-07) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 77.1% from ₹208.00 (2025-05-07) to ₹368.40 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 3 (range ≤ 5.3%; the stock's usual weekly range 8.8%); ranges 13.1%, 3.4%, 3.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-08) traded 168.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 7.0 months, 2026-05-08 to 2026-12-07 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 17.7% from the left peak ₹368.40 (2026-05-08) to the low ₹303.05 (2026-11-23) | ✅ pass |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 1 of the saucer's 30 weekly closes (3.3%) in its lower third (≤ ₹324.83) | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.7% against the Nifty 500's 10.0% over the same weeks: 1.8x | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹336.35 on 2026-12-07, 0.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 29.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹336.35 against the base's midpoint ₹335.73 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹336.35 against the 10-week average ₹343.07 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 4.3% from the pivot ₹351.45 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹351.45 is 4.6% below the left peak ₹368.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2025-10-27 | Breakout on 2026-01-05 over the pivot ₹386.90 on volume +45.8% vs normal; last close ₹339.65, -12.2% from the pivot | no | clear uptrend, on top, market new lows |
| Flat base | 2025-11-28 | Breakout on 2025-12-30 over the pivot ₹344.70 on volume +222.7% vs normal; last close ₹339.65, -1.5% from the pivot | no | clear uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
