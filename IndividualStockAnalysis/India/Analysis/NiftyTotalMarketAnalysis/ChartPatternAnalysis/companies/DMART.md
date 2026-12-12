# DMART — Avenue Supermarts Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Saucer with handle: Breakout on 2026-04-17 over the pivot ₹4,562.60 on volume +119.9% vs normal; last close ₹3,535.00, -22.5% from the pivot — since fallen below the base's last low.** Does not qualify — fails saucer shallow, vs market, rs recovery.

**§11:** -22.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/DMART.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -10.6%, Nifty 500 +1.6%, Nifty 100 +0.4%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-03-21 (9.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.70x the average day of the 10 weeks before them — lighter — week by week 0.88x → 0.61x → 0.63x (mixed), while the price went +1.3%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (654,728 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 574,874 | 0.88x | +1.5% |
| 2026-12-04 | 5 | 402,357 | 0.61x | +1.1% |
| 2026-12-11 | 5 | 412,196 | 0.63x | -1.3% |
| **The 3 weeks** | 14 | 455,162 | **0.70x** | **+1.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,535.00 | ₹4,644.00 | ₹3,102.30 | 23.9% | ₹3,422.59 | ₹3,787.85 | 625,981 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹4,949.50 | 2025-09-04 | ₹4,949.50 |
| saucer low −29% ₹3,529.00 | 2026-02-01 | ₹3,529.00 |
| Pivot | 2026-04-06 | ₹4,562.60 |
| Breakout | 2026-04-17 | ₹4,628.50 |
| Last close | 2026-12-11 | ₹3,535.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.8% under the year's high ₹5,484.85 (2024-09-24); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 48.2% from ₹3,340.00 (2025-03-03) to ₹4,949.50 (2025-09-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 11.8%, 5.5%, 7.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-26) traded 46.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-03-27, 2026-04-02, 2026-04-10, 2026-04-17); 0 such down week(s) | ✅ pass |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 7.4 months, 2025-09-04 to 2026-04-17 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 28.7% from the left peak ₹4,949.50 (2025-09-04) to the low ₹3,529.00 (2026-02-01) | ❌ **fail** |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 18 of the saucer's 31 weekly closes (58.1%) in its lower third (≤ ₹4,002.50) | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.7% against the Nifty 500's 6.2% over the same weeks: 4.6x | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-04-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹4,284.20 on 2026-04-13, 1.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 120.0% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹4,284.20 against the base's midpoint ₹4,239.25 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹4,284.20 against the 10-week average ₹4,021.83 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.1% from the pivot ₹4,562.60 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹4,562.60 is 7.8% below the left peak ₹4,949.50 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +119.9% against the 50-day average on 2026-04-17 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,628.50, +1.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 28.7% down from the top, 4.9 months from the start (2025-09-04) to the low (2026-02-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 30.2 weeks, 2025-09-04 to 2026-04-16 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-01-16); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2025-12-05), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 86 then 96 (first third = 100); -6.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.1% over 18 weeks (2025-08-29 → 2026-01-02) and has improved for 15 weeks since; still 7.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-04-16: the stock +2.9%, the Nifty 500 -2.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +13.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-02-10 | Breakout on 2026-04-01 over the pivot ₹4,056.00 on volume +505.7% vs normal; last close ₹3,535.00, -12.8% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Flat base | 2026-01-12 | Breakout on 2026-02-05 over the pivot ₹3,918.60 on volume +91.1% vs normal; last close ₹3,535.00, -9.8% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
