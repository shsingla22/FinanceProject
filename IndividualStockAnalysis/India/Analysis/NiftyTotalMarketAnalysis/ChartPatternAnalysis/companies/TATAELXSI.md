# TATAELXSI — Tata Elxsi Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Saucer with handle: Handle forming for 5 sessions; pivot ₹4,182.20 is 10.6% above the last close ₹3,779.80.** Does not qualify — fails clear uptrend, prior uptrend, saucer shallow, rounded, vs market, upper half, above 10wk, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TATAELXSI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -24.1%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-09-17 (23.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.07x the average day of the 10 weeks before them — heavier — week by week 0.61x → 3.88x → 1.20x (mixed), while the price went -2.5%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (445,003 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 271,429 | 0.61x | -1.7% |
| 2026-12-11 | 5 | 1,724,934 | 3.88x | +2.8% |
| 2026-12-15 (in progress) | 2 | 535,375 | 1.20x | -3.5% |
| **The 3 weeks** | 12 | 921,047 | **2.07x** | **-2.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,779.80 | ₹5,950.00 | ₹2,996.00 | 36.5% | ₹3,828.22 | ₹3,722.49 | 579,684 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹4,542.80 | 2026-06-02 | ₹4,542.80 |
| saucer low −34% ₹2,996.00 | 2026-10-08 | ₹2,996.00 |
| Pivot | 2026-12-09 | ₹4,182.20 |
| Last close | 2026-12-15 | ₹3,779.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.5% under the year's high ₹6,735.00 (2025-06-10) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.2% from ₹3,945.00 (2026-05-14) to ₹4,542.80 (2026-06-02) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 9.5%, 5.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 41.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16, 2026-12-11); 0 such down week(s) | ✅ pass |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 6.4 months, 2026-06-02 to 2026-12-15 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 34.0% from the left peak ₹4,542.80 (2026-06-02) to the low ₹2,996.00 (2026-10-08) | ❌ **fail** |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 6 of the saucer's 28 weekly closes (21.4%) in its lower third (≤ ₹3,511.60) | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 34.0% against the Nifty 500's 9.2% over the same weeks: 3.7x | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹3,742.30 on 2026-12-15, 3.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 136.7% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹3,742.30 against the base's midpoint ₹3,769.40 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹3,742.30 against the 10-week average ₹3,828.22 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.5% from the pivot ₹4,182.20 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹4,182.20 is 7.9% below the left peak ₹4,542.80 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 34.0% down from the top, 4.2 months from the start (2026-06-02) to the low (2026-10-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 27.2 weeks, 2026-06-02 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-07-03, 2026-07-17); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-24, 2026-09-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 99 (first third = 100); -18.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 41.9% over 37 weeks (2026-01-09 → 2026-09-25) and has improved for 12 weeks since; still 35.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -7.1%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-08-10 | Ascending base forming for 88 sessions; pivot ₹4,155.00 is 9.9% above the last close ₹3,779.80 | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs recovery, rs outperform |
| Base on top of base | 2026-11-05 | Breakout on 2026-12-07 over the pivot ₹3,967.90 on volume +734.2% vs normal; last close ₹3,779.80, -4.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-08-10 | Breakout on 2026-11-05 over the pivot ₹3,915.00 on volume +13.3% vs normal; last close ₹3,779.80, -3.5% from the pivot | no | clear uptrend, prior uptrend, shakeout, no wedge, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2025-10-27 | Breakout on 2026-01-07 over the pivot ₹5,506.50 on volume +944.4% vs normal; last close ₹3,779.80, -31.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2025-07-16 | Breakout on 2026-01-07 over the pivot ₹5,625.00 on volume +944.4% vs normal; last close ₹3,779.80, -32.8% from the pivot — since fallen below the base's last low (another base of the same kind, from 2025-09-10, broke out the same day) | no | clear uptrend, vs market, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Base on top of base | 2025-12-22 | Breakout on 2026-01-07 over the pivot ₹5,506.50 on volume +944.4% vs normal; last close ₹3,779.80, -31.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2025-10-27 | Breakout on 2025-12-19 over the pivot ₹5,269.00 on volume +561.4% vs normal; last close ₹3,779.80, -28.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
