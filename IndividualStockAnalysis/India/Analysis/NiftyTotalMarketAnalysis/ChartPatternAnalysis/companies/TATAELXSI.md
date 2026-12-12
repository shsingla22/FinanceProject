# TATAELXSI — Tata Elxsi Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-07 over the pivot ₹3,967.90 on volume +734.2% vs normal; last close ₹3,927.00, -1.0% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows, rs in base, rs recovery, rs outperform.

**§11:** -1.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/TATAELXSI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -23.4%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-09-17 (23.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.43x the average day of the 10 weeks before them — heavier — week by week 0.52x → 0.60x → 5.30x (rising), while the price went +2.0%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (449,036 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 231,529 | 0.52x | +0.7% |
| 2026-12-04 | 5 | 271,429 | 0.60x | -1.7% |
| 2026-12-08 (in progress) | 2 | 2,378,652 | 5.30x | +3.1% |
| **The 3 weeks** | 11 | 640,051 | **1.43x** | **+2.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,927.00 | ₹5,950.00 | ₹2,996.00 | 34.0% | ₹3,764.44 | ₹3,740.60 | 514,144 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹3,920.00 |
| top +1% | 2026-11-05 | ₹3,953.00 |
| 2nd base low | 2026-11-19 | ₹3,638.70 |
| Pivot | 2026-11-06 | ₹3,967.90 |
| Breakout | 2026-12-07 | ₹4,071.00 |
| Last close | 2026-12-08 | ₹3,927.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-10): the left peak is 37.2% under the year's high ₹6,138.50 (2025-07-31) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-10): up 15.0% from ₹3,353.90 (2026-07-24) to ₹3,857.00 (2026-08-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 6.9%, 4.3%, 7.8%, 3.5%, 5.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 123.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-05 over ₹3,915.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.0% over that pivot, to ₹3,953.00 on 2026-11-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,638.70 is 7.1% under the first base's pivot ₹3,915.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 21 sessions (4.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-07 the stock did not close at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +734.2% against the 50-day average on 2026-12-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,071.00, +2.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.0% down from the top, 0.5 months from the start (2026-11-05) to the low (2026-11-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-05 to 2026-12-04 — a square box (4–7 weeks, 8.0% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 97 (first third = 100); -4.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 41.9% over 37 weeks (2026-01-09 → 2026-09-25) and has improved for 10 weeks since; still 34.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-04: the stock -11.3%, the Nifty 500 +7.0% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-10 | Breakout on 2026-11-05 over the pivot ₹3,915.00 on volume +13.3% vs normal; last close ₹3,927.00, +0.3% from the pivot | no | clear uptrend, prior uptrend, shakeout, no wedge, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2025-10-27 | Breakout on 2026-01-07 over the pivot ₹5,506.50 on volume +944.4% vs normal; last close ₹3,927.00, -28.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2025-07-16 | Breakout on 2026-01-07 over the pivot ₹5,625.00 on volume +944.4% vs normal; last close ₹3,927.00, -30.2% from the pivot — since fallen below the base's last low (another base of the same kind, from 2025-09-10, broke out the same day) | no | clear uptrend, vs market, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Base on top of base | 2025-12-22 | Breakout on 2026-01-07 over the pivot ₹5,506.50 on volume +944.4% vs normal; last close ₹3,927.00, -28.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2025-10-27 | Breakout on 2025-12-19 over the pivot ₹5,269.00 on volume +561.4% vs normal; last close ₹3,927.00, -25.5% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
