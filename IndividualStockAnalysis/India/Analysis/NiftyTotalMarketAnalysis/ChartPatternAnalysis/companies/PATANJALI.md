# PATANJALI — Patanjali Foods Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Saucer with handle: Handle forming for 18 sessions; pivot ₹435.20 is 9.0% above the last close ₹399.15.** Does not qualify — fails clear uptrend, prior uptrend, saucer shallow, vs market, upper half, heavy selling, rs recovery, rs outperform.

![weekly chart with the general market](../charts/PATANJALI.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -29.1%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-01-24 (6.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.50x the average day of the 10 weeks before them — lighter — week by week 0.47x → 0.57x → 0.38x (mixed), while the price went -1.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,577,967 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,595,382 | 0.47x | -1.0% |
| 2026-12-04 | 5 | 3,160,757 | 0.57x | -1.8% |
| 2026-12-08 (in progress) | 2 | 2,122,897 | 0.38x | +1.6% |
| **The 3 weeks** | 11 | 2,766,464 | **0.50x** | **-1.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹399.15 | ₹582.35 | ₹328.20 | 31.5% | ₹387.70 | ₹385.12 | 4,112,971 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹477.65 | 2026-05-19 | ₹477.65 |
| saucer low −31% ₹328.20 | 2026-07-15 | ₹328.20 |
| Pivot | 2026-11-12 | ₹435.20 |
| Last close | 2026-12-08 | ₹399.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.0% under the year's high ₹653.93 (2025-07-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 9.1% from ₹438.00 (2026-05-12) to ₹477.65 (2026-05-19) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 5.2%, 7.0%, 3.5%, 5.6%, 3.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 32.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31, 2026-09-25, 2026-10-30, 2026-11-08); 1 such down week(s) (2026-07-17) | ✅ pass |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 6.7 months, 2026-05-19 to 2026-12-08 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 31.3% from the left peak ₹477.65 (2026-05-19) to the low ₹328.20 (2026-07-15) | ❌ **fail** |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 15 of the saucer's 26 weekly closes (57.7%) in its lower third (≤ ₹378.02) | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.3% against the Nifty 500's 3.7% over the same weeks: 8.4x | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹388.25 on 2026-12-07, 2.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹388.25 against the base's midpoint ₹402.92 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹388.25 against the 10-week average ₹387.87 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.8% from the pivot ₹435.20 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹435.20 is 8.9% below the left peak ₹477.65 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 31.3% down from the top, 1.9 months from the start (2026-05-19) to the low (2026-07-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 28.0 weeks, 2026-05-19 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-06-05, 2026-07-17); 1 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-17, 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 86 then 94 (first third = 100); -19.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 38.7% over 30 weeks (2025-12-19 → 2026-07-17) and has improved for 21 weeks since; still 30.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -5.0%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-09 | Second base forming for 20 sessions; pivot ₹435.20 is 9.0% above the last close ₹399.15 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-09-22 | Breakout on 2026-11-09 over the pivot ₹420.30 on volume -5.7% vs normal; last close ₹399.15, -5.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-05-19 | Breakout on 2026-11-08 over the pivot ₹412.90 on volume -78.3% vs normal; last close ₹399.15, -3.3% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, breakout volume, heavy selling, rs recovery, rs outperform |
| Flat base | 2026-08-04 | Breakout on 2026-09-21 over the pivot ₹367.40 on volume +288.3% vs normal; last close ₹399.15, +8.6% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Cup with handle | 2026-01-07 | Breakout on 2026-02-18 over the pivot ₹536.65 on volume -29.3% vs normal; last close ₹399.15, -25.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
