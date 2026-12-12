# HAL — Hindustan Aeronautics Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-30 over the pivot ₹5,149.90 on volume +287.1% vs normal; last close ₹5,505.00, +6.9% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, three bottoms.

**§11:** +6.9% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/HAL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +22.1%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-03-28 (8.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹3,479.10 on 2026-03-30, with the Nifty 500 in a correction, and is +58.2% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.78x the average day of the 10 weeks before them — heavier — week by week 1.46x → 2.31x → 1.07x (mixed), while the price went +14.5%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (814,454 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,190,191 | 1.46x | +5.5% |
| 2026-12-04 | 5 | 1,880,135 | 2.31x | +7.4% |
| 2026-12-08 (in progress) | 2 | 873,718 | 1.07x | +1.0% |
| **The 3 weeks** | 11 | 1,446,261 | **1.78x** | **+14.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,505.00 | ₹5,573.50 | ₹3,479.10 | 1.2% | ₹4,985.81 | ₹4,737.86 | 970,422 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-21 | ₹4,581.70 |
| top +14% | 2026-08-17 | ₹5,149.90 |
| 2nd base low | 2026-09-29 | ₹4,549.30 |
| Pivot | 2026-08-17 | ₹5,149.90 |
| Breakout | 2026-11-30 | ₹5,274.20 |
| Last close | 2026-12-08 | ₹5,505.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-08): the left peak is 6.4% under the year's high ₹5,165.00 (2025-05-16); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-08): up 39.0% from ₹3,479.10 (2026-03-30) to ₹4,836.30 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 4.9%); ranges 6.3%, 5.9%, 6.2%, 6.6%, 3.9%, 7.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 64.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-08-14, 2026-09-11); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-07-21 over ₹4,535.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.6% over that pivot, to ₹5,149.90 on 2026-08-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹4,549.30 is 0.3% above the first base's pivot ₹4,535.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 71 sessions (14.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-30 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +287.1% against the 50-day average on 2026-11-30 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹5,274.20, +2.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.7% down from the top, 1.4 months from the start (2026-08-17) to the low (2026-09-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 14.2 weeks, 2026-08-17 to 2026-11-27 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 3 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18, 2026-10-30, 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ❌ **fail** |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 100 (first third = 100); -0.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 5.4% under its 52-week high (2026-10-16) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-27: the stock +15.0%, the Nifty 500 +4.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-16 | Breakout on 2026-11-04 over the pivot ₹5,012.00 on volume +66.3% vs normal; last close ₹5,505.00, +9.8% from the pivot | no | second length, market new lows, consolidation, rs in base |
| Double bottom | 2026-08-17 | Breakout on 2026-10-14 over the pivot ₹4,890.00 on volume -21.5% vs normal; last close ₹5,505.00, +12.6% from the pivot | no | depth, base length, upper half, above 10wk, breakout volume |
| Flat base | 2026-05-08 | Breakout on 2026-08-06 over the pivot ₹4,836.30 on volume +492.5% vs normal; last close ₹5,505.00, +13.8% from the pivot | no | clear uptrend, rs outperform |
| Cup with handle | 2026-05-08 | Breakout on 2026-07-21 over the pivot ₹4,535.00 on volume -30.3% vs normal; last close ₹5,505.00, +21.4% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-05-08 | Breakout on 2026-07-21 over the pivot ₹4,524.90 on volume -30.3% vs normal; last close ₹5,505.00, +21.7% from the pivot | no | clear uptrend, vs market, base length, second bottom, shakeout, upper half, breakout volume |
| Base on top of base | 2026-04-17 | Breakout on 2026-05-04 over the pivot ₹4,413.00 on volume +91.1% vs normal; last close ₹5,505.00, +24.7% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-02-01 | Breakout on 2026-04-16 over the pivot ₹4,296.00 on volume +22.0% vs normal; last close ₹5,505.00, +28.1% from the pivot | no | clear uptrend, vs market, base length, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
