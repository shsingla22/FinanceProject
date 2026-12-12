# ZENSARTECH — Zensar Technolgies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-08 over the pivot ₹582.00 on volume -33.2% vs normal; last close ₹586.05, +0.7% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows, breakout volume, rs recovery.

**§11:** +0.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ZENSARTECH.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -20.1%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-07-09 (23.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.28x the average day of the 10 weeks before them — lighter — week by week 0.27x → 0.25x → 0.40x (mixed), while the price went +10.8%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,786,400 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 744,948 | 0.27x | +1.7% |
| 2026-12-04 | 5 | 701,165 | 0.25x | +3.8% |
| 2026-12-08 (in progress) | 2 | 1,112,652 | 0.40x | +4.9% |
| **The 3 weeks** | 11 | 791,902 | **0.28x** | **+10.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹586.05 | ₹758.90 | ₹416.15 | 22.8% | ₹531.86 | ₹494.18 | 1,506,469 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-14 | ₹490.15 |
| top +18% | 2026-11-05 | ₹570.80 |
| 2nd base low | 2026-11-20 | ₹510.00 |
| Pivot | 2026-11-06 | ₹582.00 |
| Breakout | 2026-12-08 | ₹586.05 |
| Last close | 2026-12-08 | ₹586.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-15): the left peak is 44.8% under the year's high ₹868.95 (2025-09-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-15): up 14.0% from ₹421.00 (2026-09-11) to ₹479.90 (2026-09-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 11.1%, 5.0%, 8.6%, 6.5%, 7.1%, 4.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 73.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-14 over ₹483.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +18.0% over that pivot, to ₹570.80 on 2026-11-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹510.00 is 5.4% above the first base's pivot ₹483.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 22 sessions (4.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-08 the stock did not close at a 52-week high; the Nifty 500 stood 0.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -33.2% against the 50-day average on 2026-12-08 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹586.05, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.7% down from the top, 0.5 months from the start (2026-11-05) to the low (2026-11-20) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-11-05 to 2026-12-07 — a square box (4–7 weeks, 10.7% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 98 (first third = 100); -3.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 40.6% over 38 weeks (2025-12-19 → 2026-09-11) and has improved for 13 weeks since; still 24.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-07: the stock +17.6%, the Nifty 500 +7.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-06 | Breakout on 2026-12-04 over the pivot ₹557.00 on volume -57.6% vs normal; last close ₹586.05, +5.2% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, breakout volume, consolidation, rs recovery |
| Double bottom | 2026-04-21 | Breakout on 2026-11-05 over the pivot ₹558.00 on volume -2.3% vs normal; last close ₹586.05, +5.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume, three bottoms, rs recovery |
| Flat base | 2026-09-15 | Breakout on 2026-10-14 over the pivot ₹483.90 on volume +41.3% vs normal; last close ₹586.05, +21.1% from the pivot | no | clear uptrend, prior uptrend, flat length, rs recovery, rs outperform |
| Flat base | 2026-03-18 | Breakout on 2026-04-16 over the pivot ₹583.00 on volume +82.9% vs normal; last close ₹586.05, +0.5% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
